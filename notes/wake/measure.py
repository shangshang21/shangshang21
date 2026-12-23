"""Estimate dimensionless wake frequencies directly from the saved probe data."""

import sys
from pathlib import Path
import numpy as np


def read(path):
    series = np.genfromtxt(path, delimiter=",", names=True)
    t, v = series["tU_D"], series["vy_U"]
    if (
        not np.isfinite(v).all()
        or not np.all(np.diff(t) > 0)
        or abs(t[-1] - 144) > 1e-6
    ):
        raise ValueError(f"Expected a complete 144-unit run: {path}")
    return t, v


def measure(t, v):
    v = v[t >= 72]
    t = t[t >= 72]
    rms = np.sqrt(np.mean(v**2))
    if rms < 1.0e-3:
        return rms, np.array([]), None, None
    i = np.flatnonzero((v[:-1] <= 0) & (v[1:] > 0))
    cross = t[i] - v[i] * np.diff(t)[i] / np.diff(v)[i]
    if len(cross) < 4:
        raise ValueError("Too few full periods")
    freq = 1 / np.diff(cross).mean()
    # Independent spectral estimate. Zero padding interpolates the peak, not the signal.
    padded = 2**16
    power = np.abs(np.fft.rfft((v - v.mean()) * np.hanning(len(t)), n=padded))
    peak = np.argmax(power[1:]) + 1
    spectral = peak / (padded * np.mean(np.diff(t)))
    return rms, cross, freq, spectral


if __name__ == "__main__":
    for path in sys.argv[1:]:
        t, v = read(path)
        rms, cross, f, spec = measure(t, v)
        print(f"{Path(path).stem}: RMS={rms:.6g}", end=" ")
        if f is None:
            print("below amplitude threshold")
        else:
            print(
                f"periods={len(cross)-1} St={f:.6f} FFT={spec:.6f} period_range={np.ptp(np.diff(cross)):.5g}"
            )
