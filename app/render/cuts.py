"""Corte en el silencio real, portado de valor.py (Dylan) sin rutas del Mac ni estilo en el codigo.

Los valores de estilo (percentil de ruido, dB sobre el ruido, paso, pausa minima, cola, cabeza,
extension del final) vienen de la plantilla. Las constantes de abajo son internas del algoritmo.
"""
import wave
from pathlib import Path

import numpy as np

from app.templates.schema import Cortes, ReglaCorte

VENTANA_S = 0.03           # ventana de energia (RMS)
ARRANQUE_DB = 3            # un arranque de voz sube este margen sobre el umbral de silencio
MAX_ADELANTO_FIN_S = 0.35  # cuanto se busca el final real de la voz tras la ultima palabra
MIN_PIEZA_S = 0.06

Palabra = tuple[str, float, float]
Pieza = tuple[float, float]


def calcular_db(wav: Path, paso_s: float) -> np.ndarray:
    """Energia en dB cada `paso_s`, con ventana de 30 ms. El wav es PCM de 16 bits mono."""
    with wave.open(str(wav)) as w:
        sr = w.getframerate()
        a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float64) / 32768
    win, hop = int(sr * VENTANA_S), int(sr * paso_s)
    if len(a) <= win:
        return np.array([-120.0])
    cs = np.concatenate([[0.0], np.cumsum(a * a)])
    ini = np.arange(0, len(a) - win, hop)
    ms = (cs[ini + win] - cs[ini]) / win
    return 20 * np.log10(np.sqrt(ms + 1e-12))


class Cortador:
    def __init__(self, db: np.ndarray, words: list[Palabra], cortes: Cortes, regla: ReglaCorte,
                 sin_huecos: bool = False):
        self.db, self.words, self.regla = db, words, regla
        self.step = cortes.paso_s
        self.th = float(np.percentile(db, cortes.percentil_ruido)) + cortes.umbral_sobre_ruido_db
        self.min_gap = 99.0 if sin_huecos else regla.pausa_minima_s

    def _next_onset(self, t: float) -> float:
        """Primer arranque real de voz despues de t (para no colar el inicio de la palabra siguiente)."""
        db, i = self.db, int(t / self.step)
        while i < len(db) - 3 and not np.all(db[i:i + 3] >= self.th + ARRANQUE_DB):
            i += 1
        return i * self.step

    def _end_snap(self, e: float) -> float:
        db, st = self.db, self.step
        nxt = min([s for _, s, _ in self.words if s >= e + 0.01] or [1e9])
        i, lim = int(e / st), int(min(e + MAX_ADELANTO_FIN_S, nxt - 0.03) / st)
        while i < lim and not np.all(db[i:i + 4] < self.th):
            i += 1
        voz = min(i * st, e + MAX_ADELANTO_FIN_S)  # donde de verdad termina la voz
        extra = self.regla.final_extra_s
        if extra == 0:  # final pegado a la voz
            return min(i * st + 0.05, e + MAX_ADELANTO_FIN_S, max(e, nxt - 0.03))
        lim2 = self._next_onset(voz + 0.05) - 0.10  # nunca hasta el arranque de la palabra siguiente
        return max(voz, min(voz + extra, nxt - 0.12, lim2))

    def _start_snap(self, s: float) -> float:
        # no retroceder hasta la palabra anterior (puede ser justo lo que se quito)
        db, st = self.db, self.step
        prev = max([e for _, _, e in self.words if e <= s - 0.01] or [0])
        i, lim = int(s / st), int(max(0, s - 0.25, prev + 0.03) / st)
        while i > lim and not np.all(db[i - 4:i] < self.th):
            i -= 1
        return max(0, i * st - 0.04)

    def calcular(self, keep: list[Pieza], tope: list[float] = (), piso: list[float] = ()) -> list[Pieza]:
        db, st, r = self.db, self.step, self.regla
        pieces: list[list[float]] = []
        for s, e in keep:
            s2, e2 = self._start_snap(s), self._end_snap(e)
            i0, i1 = int(s2 / st), int(e2 / st)
            q = db[i0:i1] < self.th
            cur, j, n = s2, 0, len(q)
            while j < n:
                if q[j]:
                    k = j
                    while k < n and q[k]:
                        k += 1
                    t0, t1 = (i0 + j) * st, (i0 + k) * st
                    if t1 - t0 > self.min_gap and t0 > s2 + 0.05 and t1 < e2 - 0.05:
                        pieces.append([cur, t0 + r.cola_s])
                        cur = t1 - r.cabeza_s
                    j = k
                else:
                    j += 1
            pieces.append([cur, e2])
        for t in tope:  # cortes fijados a mano
            pieces = [[p, t if p < t < q < t + 1.5 else q] for p, q in pieces]
        for t in piso:  # inicios fijados a mano
            pieces = [[t if t - 1.5 < p < t < q else p, q] for p, q in pieces]
        fixed: list[list[float]] = []
        for p, q in pieces:
            if fixed and p < fixed[-1][1]:
                fixed[-1][1] = p
            fixed.append([p, q])
        return [(round(p, 3), round(q, 3)) for p, q in fixed if q - p > MIN_PIEZA_S]
