"""
scoreboard.py
=============
Rekod pilihan: untuk setiap draw terkini, apakah Top 10 route dan Top 10 3D yang app pilih
SEBELUM draw itu, dan adakah ada nombor yang naik.

Cache (`scoreboard_cache.json`) menyimpan, bagi setiap draw sumber:
    {"top": [keluarga box Top-30 route], "top_no": [nombor Top-30 route seperti yang dipaparkan],
     "d3": [keluarga box Top-30 3D], "d3_no": [nombor Top-30 3D seperti yang dipaparkan]}
Kunci ialah nombor draw sumber. Keputusan ramalan itu ialah draw SETERUSNYA dalam sejarah.

Modul ini tidak mengimport streamlit.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Dict, Iterable, List, Optional

import pandas as pd

from ranking_engine import key4, route_chance

PRIZE_LABELS = ("1st", "2nd", "3rd")


def draw_id(value) -> str:
    """Seragamkan nombor draw: '621426', 621426.0 -> '621426'."""
    return str(int(float(str(value).strip())))


def pad4(value) -> str:
    return str(int(float(str(value).strip()))).zfill(4)


def load_cache(path) -> Dict[str, dict]:
    try:
        data = json.loads(Path(path).read_text(encoding="utf-8"))
        return {str(k): v for k, v in data.items()} if isinstance(data, dict) else {}
    except (OSError, ValueError):
        return {}


def save_cache(cache: Dict[str, dict], path) -> bool:
    try:
        Path(path).write_text(json.dumps(cache, separators=(",", ":")), encoding="utf-8")
        return True
    except OSError:
        return False


def make_entry(ranked_keys: Iterable[str], ranked_numbers: Iterable[str],
               d3_keys: Optional[Iterable[str]] = None, d3_numbers: Optional[Iterable[str]] = None,
               top_n: int = 30) -> dict:
    entry = {"top": [str(k) for k in list(ranked_keys)[:top_n]],
             "top_no": [str(n) for n in list(ranked_numbers)[:top_n]]}
    if d3_keys is not None:
        entry["d3"] = [str(k) for k in list(d3_keys)[:top_n]]
        entry["d3_no"] = [str(n) for n in list(d3_numbers or [])[:top_n]]
    return entry


def history_index(history: pd.DataFrame):
    """(senarai nombor draw mengikut tertib, peta nombor draw -> 3 nombor hadiah (teks 4 digit))."""
    ids, prizes = [], {}
    for _, row in history.reset_index(drop=True).iterrows():
        d = draw_id(row["draw_no"])
        ids.append(d)
        prizes[d] = [pad4(row["first"]), pad4(row["second"]), pad4(row["third"])]
    return ids, prizes


def completed_sources(history: pd.DataFrame, window: int) -> List[str]:
    """Draw sumber (yang ada draw seterusnya) dalam `window` draw terakhir yang lengkap."""
    ids, _ = history_index(history)
    return ids[:-1][-int(window):]


def _match(keys: List[str], numbers: List[str], prizes: List[str]) -> List[dict]:
    """Nombor pilihan yang sepadan (keluarga box sama) dengan hadiah sebenar."""
    hits = []
    prize_keys = [key4(p) for p in prizes]
    for idx, k in enumerate(keys):
        for label, pk, pn in zip(PRIZE_LABELS, prize_keys, prizes):
            if k == pk:
                hits.append({"pick": numbers[idx] if idx < len(numbers) else k, "prize": label,
                             "number": pn, "index": idx})
    return hits


def _list_block(entry: dict, keys_field: str, nums_field: str, prizes: List[str], n: int) -> Optional[dict]:
    keys = (entry.get(keys_field) or [])[:n]
    if not keys:
        return None
    numbers = (entry.get(nums_field) or keys)[:n]
    return {"numbers": numbers, "keys": keys, "hits": _match(keys, numbers, prizes),
            "chance": route_chance(keys)}


def pick_log(cache: Dict[str, dict], history: pd.DataFrame, window: int = 15, n: int = 10) -> dict:
    """
    Rekod `window` draw terakhir yang sudah ada keputusan, terbaru dahulu.
    Setiap baris: draw yang diramal, hadiah sebenar, dan keputusan Top-n route dan Top-n 3D.
    Pulangan: {"rows": [...], "missing": [...], "n": n, "summary": {...}}.
    """
    ids, prizes = history_index(history)
    nxt = {ids[i]: ids[i + 1] for i in range(len(ids) - 1)}
    sources = completed_sources(history, window)
    rows, missing = [], []
    for s in reversed(sources):
        entry = cache.get(s)
        if not entry:
            missing.append(s)
            continue
        result = prizes[nxt[s]]
        rows.append({"source": s, "draw": nxt[s], "result": result,
                     "route": _list_block(entry, "top", "top_no", result, n),
                     "d3": _list_block(entry, "d3", "d3_no", result, n)})
    summary = {}
    for field in ("route", "d3"):
        blocks = [r[field] for r in rows if r[field]]
        summary[field] = {
            "draws": len(blocks),
            "hit_draws": sum(1 for b in blocks if b["hits"]),
            "avg_chance": (sum(b["chance"] for b in blocks) / len(blocks)) if blocks else 0.0,
        }
    return {"rows": rows, "missing": missing, "n": n, "summary": summary}
