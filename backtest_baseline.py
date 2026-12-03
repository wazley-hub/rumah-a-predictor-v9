"""
backtest_baseline.py
====================
Modul backtest jujur untuk Rumah A Predictor.

Tujuan: setiap model dibandingkan dengan PELUANG RAWAK (chance baseline), bukan
hanya dilaporkan "hit rate" kosong. Dua cara padanan diasingkan:

  * EXACT : nombor tepat sama (contoh 7103 == 7103)
  * BOX   : digit disusun semula dikira sama (contoh 3170 == 7103)

Padanan box meliputi sehingga 24 nombor bagi setiap calon, jadi hit rate
boleh nampak tinggi (50%+) walaupun ia sama sahaja dengan kebetulan. Modul
ini menghitung "jangkaan kalau rawak" berdasarkan liputan sebenar setiap
senarai calon, kemudian beri p-value (binomial, satu hala).

Modul ini TIDAK import streamlit, jadi boleh diuji berasingan. Ia digunakan oleh
Backtest Bridge V1 + V2 (bandingan dengan peluang rawak) dan Papan Prestasi.
"""

from __future__ import annotations

import math
from collections import Counter
from typing import Iterable, Sequence

import pandas as pd

SPACE = 10_000  # semua nombor 0000-9999
PRIZES_PER_DRAW = 3  # 1st, 2nd, 3rd


# --------------------------------------------------------------------------
# Utiliti asas
# --------------------------------------------------------------------------
def pad4(value) -> str:
    return str(value).strip().split(".")[0].zfill(4)[-4:]


def box_key(number: str) -> str:
    return "".join(sorted(pad4(number)))


def box_size(number: str) -> int:
    """Bilangan nombor berbeza yang sama box dengan `number` (1..24)."""
    counts = Counter(pad4(number))
    size = math.factorial(4)
    for c in counts.values():
        size //= math.factorial(c)
    return size


def chance_exact(k: int) -> float:
    """Kebarangkalian sekurang-kurangnya satu daripada k nombor (berbeza) tepat
    sama dengan salah satu daripada 3 hadiah (hypergeometrik)."""
    k = max(0, min(k, SPACE))
    return 1.0 - math.comb(SPACE - k, PRIZES_PER_DRAW) / math.comb(SPACE, PRIZES_PER_DRAW)


def coverage_box(numbers: Iterable[str]) -> float:
    """Nisbah ruang 0000-9999 yang dilindungi (padanan box) oleh senarai ini."""
    seen = {}
    for n in numbers:
        seen[box_key(n)] = box_size(n)
    return min(1.0, sum(seen.values()) / SPACE)


def chance_box(numbers: Iterable[str]) -> float:
    cov = coverage_box(numbers)
    return 1.0 - (1.0 - cov) ** PRIZES_PER_DRAW


def binom_sf(hits: int, n: int, p: float) -> float:
    """P(X >= hits), X ~ Binomial(n, p). Tepat, tanpa scipy."""
    if n <= 0:
        return float("nan")
    if hits <= 0:
        return 1.0
    if p <= 0.0:
        return 0.0
    if p >= 1.0:
        return 1.0
    log_p, log_q = math.log(p), math.log1p(-p)
    total = 0.0
    for i in range(hits, n + 1):
        log_term = (math.lgamma(n + 1) - math.lgamma(i + 1) - math.lgamma(n - i + 1)
                    + i * log_p + (n - i) * log_q)
        total += math.exp(log_term)
        if i > hits + 50 and math.exp(log_term) < 1e-18 * max(total, 1e-300):
            break
    return min(1.0, total)


# --------------------------------------------------------------------------
# Penilai generik: boleh dipakai untuk enjin APA-APA (termasuk Bridge V1/V2)
# --------------------------------------------------------------------------
def evaluate_candidate_lists(
    candidate_lists: Sequence[Sequence[str]],
    results: Sequence[Sequence[str]],
    label: str = "model",
) -> dict:
    """
    candidate_lists[i] = calon yang dijana SEBELUM draw i
    results[i]         = [first, second, third] sebenar draw i
    Mengembalikan hit exact & box berbanding jangkaan rawak + p-value.
    """
    n = len(results)
    if n != len(candidate_lists):
        raise ValueError("Bilangan senarai calon mesti sama dengan bilangan keputusan.")
    ex_hits = bx_hits = 0
    ex_exp = bx_exp = 0.0
    cov_sum = 0.0
    used = 0
    for cands, res in zip(candidate_lists, results):
        cands = [pad4(c) for c in cands]
        if not cands:
            continue
        used += 1
        res = [pad4(r) for r in res]
        cset = set(cands)
        bset = {box_key(c) for c in cands}
        ex_hits += any(r in cset for r in res)
        bx_hits += any(box_key(r) in bset for r in res)
        ex_exp += chance_exact(len(cset))
        bx_exp += chance_box(cands)
        cov_sum += coverage_box(cands)
    if used == 0:
        return {"Model": label, "Draw diuji": 0}
    p_ex, p_bx = ex_exp / used, bx_exp / used
    return {
        "Model": label,
        "Draw diuji": used,
        "Purata calon": round(sum(len(set(c)) for c in candidate_lists if c) / used, 1),
        "Liputan box %": round(cov_sum / used * 100, 2),
        "Exact hit": ex_hits,
        "Exact %": round(ex_hits / used * 100, 2),
        "Exact rawak %": round(p_ex * 100, 2),
        "Exact p-value": binom_sf(ex_hits, used, p_ex),
        "Box hit": bx_hits,
        "Box %": round(bx_hits / used * 100, 2),
        "Box rawak %": round(p_bx * 100, 2),
        "Box p-value": binom_sf(bx_hits, used, p_bx),
    }


def bridge_vs_chance(detail_df: pd.DataFrame, result_col: str = "Next Result") -> pd.DataFrame:
    """
    Bandingkan Bridge V1 / V2 (daripada jadual Detail backtest sedia ada)
    dengan peluang rawak. Hanya draw yang sudah selesai (ada keputusan) dikira.
    """
    specs = [("Bridge V1", "Bridge List"), ("Bridge V2", "Bridge V2 List")]
    rows = []
    done = detail_df[detail_df[result_col].astype(str).str.contains("/", na=False)]
    done = done[done["Bridge Hit"].isin(["YES", "NO"])] if "Bridge Hit" in done else done
    results = [[x.strip() for x in str(r).split("/")][:3] for r in done[result_col]]
    for label, col in specs:
        if col not in done.columns:
            continue
        lists = [[x.strip() for x in str(v).split("/") if x.strip().isdigit()]
                 for v in done[col]]
        rows.append(evaluate_candidate_lists(lists, results, label))
    out = pd.DataFrame(rows)
    return add_adjusted_p(out)


def add_adjusted_p(table: pd.DataFrame) -> pd.DataFrame:
    """Tambah p-value terlaras Bonferroni (didarab bilangan model diuji)."""
    if table.empty:
        return table
    m = len(table)
    for col in ("Exact p-value", "Box p-value"):
        if col in table:
            table[col.replace("p-value", "p terlaras")] = (table[col] * m).clip(upper=1.0)
    return table


# --------------------------------------------------------------------------
# Strategi top-K (walk-forward, hanya guna data SEBELUM draw)
# --------------------------------------------------------------------------


# --------------------------------------------------------------------------
# Ringkasan kesimpulan (teks) untuk paparan di app
# --------------------------------------------------------------------------


# --------------------------------------------------------------------------
# CLI
# --------------------------------------------------------------------------


