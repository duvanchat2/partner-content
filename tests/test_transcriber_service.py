import shutil
import subprocess
from types import SimpleNamespace

import pytest

from app.transcribe.service import AudioExtractionError, Transcriber, extract_audio

pytestmark = pytest.mark.skipif(shutil.which("ffmpeg") is None, reason="requiere ffmpeg")


def _video(path):
    subprocess.run(
        ["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "lavfi", "-i", "testsrc=d=1:s=64x64:r=10",
         "-f", "lavfi", "-i", "sine=f=440:d=1", "-shortest", str(path)],
        check=True,
    )


class FakeModel:
    def transcribe(self, audio, **kw):
        w = SimpleNamespace(word=" hola ", start=0.123, end=0.456)
        seg = SimpleNamespace(words=[w])
        return [seg], SimpleNamespace(language="es", duration=1.0)


def _transcriber(settings):
    t = Transcriber(settings)
    t._model = FakeModel()
    return t


def test_extrae_audio_16k_mono(tmp_path):
    v = tmp_path / "v.mp4"
    _video(v)
    wav = tmp_path / "a.wav"
    extract_audio(v, wav)
    assert wav.stat().st_size > 1000


def test_transcribe_y_borra_temporales(settings):
    v = settings.media_dir / "v.mp4"
    _video(v)
    out = _transcriber(settings).transcribe(v)
    assert out["words"] == [{"word": "hola", "start": 0.12, "end": 0.46}]
    assert out["timing"]["total_s"] >= out["timing"]["transcribe_s"]
    assert list((settings.work_dir / "jobs").iterdir()) == []


def test_borra_temporales_aunque_falle(settings):
    bad = settings.media_dir / "malo.mp4"
    bad.write_bytes(b"no es un video")
    with pytest.raises(AudioExtractionError):
        _transcriber(settings).transcribe(bad)
    assert list((settings.work_dir / "jobs").iterdir()) == []
