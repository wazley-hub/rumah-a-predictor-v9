"""Ujian ringkas: python test_machine_audit.py"""
import numpy as np
import pandas as pd
import machine_audit as ma


def _frame(n=1500, seed=3, bias=None):
    rng = np.random.default_rng(seed)
    data = rng.integers(0, 10000, size=(n, 23))
    if bias:                               # digit pertama = 7 pada peratusan tertentu (berat sebelah)
        mask = rng.random(size=(n, 23)) < bias
        data = np.where(mask, 7000 + data % 1000, data)
    df = pd.DataFrame(data, columns=ma.PRIZE_COLUMNS)
    dates = pd.date_range("2010-01-02", periods=n, freq="3D")
    df.insert(0, "DrawDate", dates.strftime("%Y%m%d").astype(int))
    df.insert(0, "DrawNo", np.arange(n))
    return df


def test_chi2_sf_known_critical_values():
    for df, x in ((1, 3.841), (9, 16.919), (99, 123.225)):
        assert abs(ma.chi2_sf(x, df) - 0.05) < 1e-3
    assert ma.chi2_sf(0, 5) == 1.0 and ma.chi2_sf(1000, 5) < 1e-100


def test_fair_data_is_not_flagged():
    r = ma.run_audit(_frame())
    assert r["n_tests"] >= 19 and r["n_adj"] == 0 and r["verdict"].startswith("Tiada penyimpangan")


def test_biased_machine_is_detected():
    r = ma.run_audit(_frame(bias=0.04))             # digit pertama 7 lebih kerap
    assert r["n_adj"] >= 1 and r["verdict"].startswith("AMARAN")


def test_last_n_limits_the_data():
    r = ma.run_audit(_frame(n=900), last_n=400)
    assert r["n_draws"] == 400 and r["n_numbers"] == 400 * 23


if __name__ == "__main__":
    for n, f in list(globals().items()):
        if n.startswith("test_"):
            f(); print("OK", n)
