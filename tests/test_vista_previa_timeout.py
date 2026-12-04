import subprocess
from pathlib import Path

import pytest

from app.render import vista_previa


@pytest.mark.parametrize("stage", ["probe", "encode"])
def test_preview_stalled_process_has_bound_and_domain_error(monkeypatch, tmp_path, stage):
    if stage == "encode":
        monkeypatch.setattr(vista_previa, "sondear", lambda _: {
            "duracion_s": 10, "ancho": 1080, "alto": 1920, "audio": False,
        })

    def stalled(cmd, **kwargs):
        assert 0 < kwargs.get("timeout", 0) <= 1800
        raise subprocess.TimeoutExpired(cmd, kwargs["timeout"])

    monkeypatch.setattr(vista_previa.subprocess, "run", stalled)
    with pytest.raises(vista_previa.VistaPreviaError, match="tiempo"):
        if stage == "probe":
            vista_previa.sondear(Path("synthetic.mp4"))
        else:
            vista_previa.generar(Path("synthetic.mp4"), tmp_path / "preview.mp4")
