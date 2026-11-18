import os
import time

from app.cleanup import sweep


def test_borra_solo_temporales_viejos(tmp_path):
    jobs = tmp_path / "jobs"
    old, new = jobs / "viejo", jobs / "nuevo"
    for d in (old, new):
        d.mkdir(parents=True)
        (d / "audio.wav").write_bytes(b"x")
    hace_25h = time.time() - 25 * 3600
    os.utime(old, (hace_25h, hace_25h))

    assert sweep(tmp_path, ttl_hours=24) == 1
    assert not old.exists()
    assert new.exists()


def test_sin_carpeta_de_trabajos_no_falla(tmp_path):
    assert sweep(tmp_path, ttl_hours=24) == 0
