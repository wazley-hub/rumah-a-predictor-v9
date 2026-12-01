"""
machine_audit.py
================
Audit Mesin Cabutan: menguji sama ada keputusan cabutan masih setara rawak yang adil.

Menggunakan SEMUA 23 nombor setiap draw (3 hadiah, 10 Special, 10 Consolation) daripada
`TotoFullResult.xlsx`, iaitu kira-kira tujuh kali ganda lebih banyak data daripada 3 hadiah
sahaja, supaya kecenderungan kecil lebih mudah dikesan.

20 ujian dijalankan dan nilai p dibetulkan untuk banyak ujian (Bonferroni). Secara kebetulan,
kira-kira satu ujian akan nampak p < 0.05 walaupun mesin sempurna; hanya keputusan yang lulus
SELEPAS pembetulan patut dianggap sebagai penyimpangan sebenar.

Tidak memerlukan scipy atau streamlit.
"""

from __future__ import annotations

import itertools
import math
from collections import Counter
from typing import Dict, List, Optional

import numpy as np
import pandas as pd

PRIZE_COLUMNS = (
    ["1stPrizeNo", "2ndPrizeNo", "3rdPrizeNo"]
    + [f"SpecialNo{i}" for i in range(1, 11)]
    + [f"ConsolationNo{i}" for i in range(1, 11)]
)


# --------------------------------------------------------------------------
# Taburan khi-kuasa dua tanpa scipy
# --------------------------------------------------------------------------
def _gammainc_upper(a: float, x: float) -> float:
    """Q(a, x): gamma tak lengkap atas, teraturkan (Numerical Recipes)."""
    if x <= 0:
        return 1.0
    gln = math.lgamma(a)
    if x < a + 1.0:                         # siri bagi P, kemudian 1 - P
        ap, s, delta = a, 1.0 / a, 1.0 / a
        for _ in range(10000):
            ap += 1.0
            delta *= x / ap
            s += delta
            if abs(delta) < abs(s) * 1e-14:
                break
        return max(0.0, 1.0 - s * math.exp(-x + a * math.log(x) - gln))
    b = x + 1.0 - a                         # pecahan berterusan bagi Q
    c, d = 1e300, 1.0 / b
    h = d
    for i in range(1, 10000):
        an = -i * (i - a)
        b += 2.0
        d = an * d + b
        d = 1e-300 if abs(d) < 1e-300 else d
        c = b + an / c
        c = 1e-300 if abs(c) < 1e-300 else c
        d = 1.0 / d
        delta = d * c
        h *= delta
        if abs(delta - 1.0) < 1e-14:
            break
    return min(1.0, math.exp(-x + a * math.log(x) - gln) * h)


def chi2_sf(x: float, df: int) -> float:
    """P(X >= x) bagi taburan khi-kuasa dua dengan `df` darjah kebebasan."""
    return _gammainc_upper(df / 2.0, x / 2.0)


# --------------------------------------------------------------------------
# Data
# --------------------------------------------------------------------------
def load_numbers(full: pd.DataFrame) -> np.ndarray:
    """Matriks (draw, 23) nombor bulat daripada TotoFullResult."""
    return full[PRIZE_COLUMNS].astype(int).to_numpy()


def _digits(m: np.ndarray) -> np.ndarray:
    return np.stack([(m // 1000) % 10, (m // 100) % 10, (m // 10) % 10, m % 10], axis=-1)   # (draw, 23, 4)


def _chi_uniform(counts: np.ndarray) -> tuple:
    expected = counts.sum() / len(counts)
    return float(((counts - expected) ** 2 / expected).sum()), len(counts) - 1


def _chi_table(table: np.ndarray) -> tuple:
    e = table.sum(1, keepdims=True) * table.sum(0, keepdims=True) / table.sum()
    mask = e > 0
    return float(((table - e) ** 2 / np.where(mask, e, 1))[mask].sum()), (table.shape[0] - 1) * (table.shape[1] - 1)


def _pattern(n: int) -> tuple:
    s = f"{n:04d}"
    return tuple(sorted((s.count(c) for c in set(s)), reverse=True))


_PATTERN_P = {(4,): 0.001, (3, 1): 0.036, (2, 2): 0.027, (2, 1, 1): 0.432, (1, 1, 1, 1): 0.504}


def _digit_sum_probs() -> np.ndarray:
    pr = np.zeros(37)
    for d in itertools.product(range(10), repeat=4):
        pr[sum(d)] += 1
    return pr / 10000


# --------------------------------------------------------------------------
# Audit
# --------------------------------------------------------------------------
def run_audit(full: pd.DataFrame, last_n: Optional[int] = None) -> dict:
    """
    Jalankan 20 ujian. `last_n` = hanya `last_n` draw terakhir (untuk mengesan perubahan baru-baru ini).
    Pulangan: {"rows": [...], "n_draws", "n_numbers", "n_tests", "n_raw", "n_adj", "verdict"}.
    """
    f = full.copy()
    if last_n:
        f = f.tail(int(last_n))
    m = load_numbers(f)
    nd = len(m)
    d = _digits(m)
    tests: List[tuple] = []          # (nama, statistik, df)

    for label, sl in (("3 hadiah teratas", slice(0, 3)), ("Special", slice(3, 13)), ("Consolation", slice(13, 23))):
        x, df = _chi_uniform(np.bincount(d[:, sl, :].ravel(), minlength=10).astype(float))
        tests.append((f"Digit seragam: {label}", x, df))
    for p in range(4):
        x, df = _chi_uniform(np.bincount(d[:, :, p].ravel(), minlength=10).astype(float))
        tests.append((f"Digit seragam: kedudukan {p + 1}", x, df))
    for p in range(3):
        pair = (d[:, :, p] * 10 + d[:, :, p + 1]).ravel()
        x, df = _chi_uniform(np.bincount(pair, minlength=100).astype(float))
        tests.append((f"Pasangan digit kedudukan {p + 1}-{p + 2}", x, df))

    cnt = Counter(_pattern(int(n)) for n in m.ravel())
    total = m.size
    x = sum((cnt.get(k, 0) - v * total) ** 2 / (v * total) for k, v in _PATTERN_P.items())
    tests.append(("Jenis corak nombor (AAAA, AAAB, AABB, AABC, ABCD)", float(x), 4))

    dup = sum(sum(v * (v - 1) // 2 for v in Counter(row).values()) for row in m)
    lam = nd * math.comb(23, 2) / 10000
    tests.append(("Nombor sama dalam satu draw", (dup - lam) ** 2 / lam if lam > 0 else 0.0, 1))

    rep = sum(len(set(m[t]) & set(m[t + 1])) for t in range(nd - 1))
    lam2 = (nd - 1) * 23 * 23 / 10000
    tests.append(("Nombor sama antara draw bersebelahan", (rep - lam2) ** 2 / lam2 if lam2 > 0 else 0.0, 1))

    for p in range(4):
        tab = np.zeros((10, 10))
        for u, v in zip(d[:-1, 0, p], d[1:, 0, p]):
            tab[u, v] += 1
        x, df = _chi_table(tab)
        tests.append((f"Digit 1st kedudukan {p + 1} bergantung pada draw sebelumnya", x, df))

    dates = pd.to_datetime(f["DrawDate"].astype(str), format="%Y%m%d", errors="coerce") if "DrawDate" in f else None
    if dates is not None:
        wd = dates.dt.dayofweek.to_numpy()
        ok = (~np.isnan(wd)) & (dates.dt.year >= 2000).to_numpy()
        days = sorted(set(wd[ok].astype(int)))
        if len(days) >= 2:
            tab = np.array([np.bincount(d[(wd == day) & ok].ravel(), minlength=10) for day in days], float)
            x, df = _chi_table(tab)
            tests.append((f"Digit mengikut hari cabutan ({len(days)} hari)", x, df))
    half = nd // 2
    tab = np.array([np.bincount(d[:half].ravel(), minlength=10), np.bincount(d[half:].ravel(), minlength=10)], float)
    x, df = _chi_table(tab)
    tests.append(("Digit separuh pertama berbanding separuh kedua", x, df))

    sums = d.sum(axis=2).ravel()
    obs = np.bincount(sums, minlength=37).astype(float)
    pr = _digit_sum_probs()
    mask = pr * m.size >= 5
    x = float(((obs[mask] - pr[mask] * m.size) ** 2 / (pr[mask] * m.size)).sum())
    tests.append(("Hasil tambah digit", x, int(mask.sum()) - 1))

    k = len(tests)
    rows = []
    for name, x, df in tests:
        p = chi2_sf(x, df)
        rows.append({"ujian": name, "p": p, "p_adj": min(1.0, p * k)})
    rows.sort(key=lambda r: r["p"])
    n_raw = sum(r["p"] < 0.05 for r in rows)
    n_adj = sum(r["p_adj"] < 0.05 for r in rows)
    if n_adj:
        names = ", ".join(r["ujian"] for r in rows if r["p_adj"] < 0.05)
        verdict = f"AMARAN: {n_adj} ujian menyimpang daripada rawak selepas pembetulan ({names})."
    else:
        verdict = ("Tiada penyimpangan. Mesin cabutan setara rawak yang adil dalam semua ukuran yang diuji"
                   f" ({n_raw} daripada {k} ujian p < 0.05 sebelum pembetulan; kira-kira {0.05 * k:.0f} dijangka secara kebetulan).")
    return {"rows": rows, "n_draws": nd, "n_numbers": int(m.size), "n_tests": k,
            "n_raw": n_raw, "n_adj": n_adj, "verdict": verdict}
