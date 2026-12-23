"""
ui_theme.py
===========
Tema visual Rumah A Predictor: rupa app mudah alih seperti aplikasi kewangan
Malaysia (kad putih bersudut bulat di atas latar biru-kelabu cerah, satu kad
utama berwarna biru tua, fon geometri, nombor besar).

Semua gaya ada di fail ini. Untuk kembali kepada rupa asal Streamlit, buang
panggilan `apply_theme()` dalam app.py. Tiada logik analisis di sini.

Reka bentuk
-----------
Warna   : Biru Rumah #0F4BC4, Biru Tua #0A2463, Kuning #FFC72E (hanya untuk
          hadiah pertama dan butang), latar #F1F4F9, kad #FFFFFF, teks #0B1530.
Fon     : Plus Jakarta Sans (400-800). Nombor guna angka lebar tetap.
Sudut   : kad utama 22px, kad biasa 18px, jubin 14px, input 12px, cip penuh.
Satu elemen utama: kad keputusan terkini berwarna biru tua. Yang lain senyap.
"""

from __future__ import annotations

import html
from datetime import datetime
from typing import Iterable, List, Optional

FONT_IMPORT = (
    "@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:"
    "wght@400;500;600;700;800&display=swap');"
)

THEME_CSS = FONT_IMPORT + """
:root {
  color-scheme: light;
  --canvas: #F1F4F9;
  --surface: #FFFFFF;
  --ink: #0B1530;
  --muted: #3F4E6B;
  --line: #C9D3E5;
  --control: #7487A9;
  --blue: #0F4BC4;
  --navy: #0A2463;
  --sky: #E3EBFF;
  --yellow: #FFC72E;
  --green-ink: #075E41;
  --green-bg: #DDF4E9;
  --slate-bg: #E9EDF4;
  --tabbar: #DEE6F4;
  --tab-ink: #34435F;
  --shadow: 0 8px 24px rgba(10, 36, 99, .08);
}

/* ---------- asas ---------- */
html, body, .stApp {
  font-family: 'Plus Jakarta Sans', system-ui, -apple-system, 'Segoe UI', Roboto, Arial, sans-serif;
  color: var(--ink);
}
button, input, textarea, select { font-family: inherit; }
.stApp, [data-testid="stAppViewContainer"] { background: var(--canvas); }
[data-testid="stHeader"] {
  background: var(--canvas) !important; border: 0 !important; box-shadow: none !important;
}
#MainMenu, footer, [data-testid="stDecoration"], .stDeployButton { display: none !important; }
a[href^="#"] { display: none !important; }

.block-container {
  max-width: 960px;
  padding: 6rem 1rem 4rem !important;   /* 6rem: ruang untuk palang atas Streamlit yang legap */
}
h1, h2, h3, h4 { color: var(--ink); font-weight: 800; letter-spacing: -0.01em; }
h4 { font-size: 1.05rem; margin: 1.6rem 0 .5rem; }
p, li, label, .stMarkdown { line-height: 1.55; }
[data-testid="stCaptionContainer"], [data-testid="stCaptionContainer"] * {
  color: var(--muted) !important; opacity: 1 !important; font-size: .86rem;
}
[data-testid="stWidgetLabel"], [data-testid="stWidgetLabel"] p, label {
  color: var(--ink) !important; opacity: 1 !important; font-weight: 600 !important;
}

/* ---------- kad keputusan terkini (elemen utama) ---------- */
.rh-hero {
  background: linear-gradient(135deg, #0A2463 0%, #0F4BC4 100%);
  color: #fff;
  border-radius: 22px;
  padding: 18px 18px 20px;
  box-shadow: 0 14px 32px rgba(10, 36, 99, .28);
  margin-bottom: 16px;
}
.rh-hero-top { display: flex; align-items: center; justify-content: space-between; gap: 12px; flex-wrap: wrap; }
.rh-brand { display: flex; align-items: center; gap: 11px; }
.rh-mark {
  width: 38px; height: 38px; border-radius: 12px; background: var(--yellow); color: var(--navy);
  display: grid; place-items: center; font-weight: 800; font-size: 1.15rem;
}
.rh-title { font-weight: 800; font-size: 1.1rem; line-height: 1.2; }
.rh-sub { font-size: .82rem; opacity: .92; }
.rh-status { display: flex; gap: 6px; flex-wrap: wrap; }
.rh-pill {
  display: inline-flex; align-items: center; gap: 6px; background: rgba(255,255,255,.14);
  border-radius: 999px; padding: 4px 10px; font-size: .74rem; font-weight: 600;
}
.rh-dot { width: 7px; height: 7px; border-radius: 50%; background: #5BF0B0; display: inline-block; }
.rh-draw { display: flex; justify-content: space-between; align-items: flex-end; margin: 18px 2px 10px; gap: 10px; }
.rh-draw small { display: block; font-size: .78rem; font-weight: 600; opacity: .92; }
.rh-draw b { font-size: 1.05rem; font-weight: 800; }
.rh-draw span { font-size: .85rem; opacity: .95; white-space: nowrap; }
.rh-prizes { display: grid; grid-template-columns: repeat(3, 1fr); gap: 10px; }
.rh-prize {
  background: rgba(255,255,255,.12); border-radius: 14px; padding: 11px 8px 12px; text-align: center;
}
.rh-prize small { display: block; font-size: .78rem; font-weight: 700; opacity: .95; margin-bottom: 2px; }
.rh-prize strong {
  display: block; font-size: 1.95rem; font-weight: 800; letter-spacing: .04em;
  font-variant-numeric: tabular-nums; line-height: 1.15;
}
.rh-prize.first { background: var(--yellow); color: var(--navy); }
.rh-prize.first small { opacity: 1; }

/* ---------- kad umum ---------- */
.rh-card {
  background: var(--surface); border: 1px solid var(--line); border-radius: 18px;
  padding: 16px 16px 14px; box-shadow: var(--shadow); margin: 0 0 16px;
}
.rh-card-title { font-weight: 800; font-size: 1.02rem; }
.rh-card-sub { color: var(--muted); font-size: .86rem; margin-top: 2px; }
.rh-foot { color: var(--muted); font-size: .84rem; margin-top: 10px; }

/* ---------- baris asal nombor ---------- */
.rh-row {
  display: grid; grid-template-columns: 44px 84px 1fr; gap: 10px; align-items: center;
  padding: 11px 0; border-top: 1px solid var(--line);
}
.rh-card-head + .rh-row { margin-top: 10px; }
.rh-rank { font-size: .85rem; font-weight: 700; color: var(--muted); }
.rh-num { font-size: 1.35rem; font-weight: 800; letter-spacing: .05em; font-variant-numeric: tabular-nums; }
.rh-chips { display: flex; flex-wrap: wrap; gap: 6px; }
.rh-chip {
  border-radius: 999px; padding: 4px 11px; font-size: .78rem; font-weight: 600;
  background: var(--green-bg); color: var(--green-ink);
}
.rh-chip.none { background: var(--slate-bg); color: var(--muted); }
.rh-route { grid-column: 3; color: var(--muted); font-size: .82rem; margin-top: -2px; }

/* ---------- ringkasan signal ---------- */
.rh-signals { display: grid; grid-template-columns: repeat(3, 1fr); gap: 10px; margin: 8px 0 12px; }
.rh-sig {
  background: var(--surface); border: 1px solid var(--line); border-radius: 14px; padding: 12px 12px 11px;
}
.rh-sig-label { color: var(--muted); font-size: .82rem; font-weight: 600; }
.rh-sig-value { font-size: 1.45rem; font-weight: 800; margin: 2px 0 0; color: var(--navy); line-height: 1.15; }
.rh-sig-kind { font-size: .8rem; font-weight: 600; color: var(--blue); margin: 0 0 8px; }
.rh-sig.none .rh-sig-value { color: var(--control); }
.rh-sig.none .rh-sig-kind { color: var(--muted); }
.rh-dots { display: flex; gap: 4px; }
.rh-dots i { width: 18px; height: 5px; border-radius: 3px; background: #C9D3E5; display: block; }
.rh-dots i.on { background: var(--blue); }
.rh-sig-note { color: var(--muted); font-size: .8rem; margin-top: 5px; }
.rh-infos { display: flex; flex-wrap: wrap; gap: 8px; margin-bottom: 8px; }
.rh-info { background: var(--sky); border-radius: 12px; padding: 7px 12px; font-size: .84rem; }
.rh-info span { color: var(--muted); font-weight: 600; margin-right: 6px; }
.rh-info b { color: var(--navy); font-weight: 800; }

/* ---------- rekod pilihan ---------- */
.rh-log-head, .rh-log-row { display: grid; grid-template-columns: 1.1fr 1fr 1fr; gap: 10px; align-items: start; }
.rh-log-head { color: var(--muted); font-size: .8rem; font-weight: 700; margin-top: 10px; padding-bottom: 6px; }
.rh-log-row { padding: 10px 0; border-top: 1px solid var(--line); }
.rh-log-draw b { display: block; font-size: .98rem; }
.rh-log-draw span { color: var(--muted); font-size: .84rem; font-variant-numeric: tabular-nums; }
.rh-log-cell summary {
  cursor: pointer; list-style: none; display: inline-flex; align-items: center; gap: 6px;
  border-radius: 999px; padding: 4px 11px; font-weight: 700; font-size: .85rem;
  background: var(--slate-bg); color: var(--muted);
}
.rh-log-cell summary::-webkit-details-marker { display: none; }
.rh-log-cell summary.hit { background: var(--green-bg); color: var(--green-ink); }
.rh-log-picks { display: flex; flex-wrap: wrap; gap: 5px; margin-top: 8px; }
.rh-log-picks .p {
  background: var(--sky); border: 1px solid #A9BFF2; color: var(--navy); border-radius: 8px;
  padding: 3px 8px; font-weight: 800; font-size: .9rem; font-variant-numeric: tabular-nums;
}
.rh-log-picks .p.hit { background: var(--green-bg); border-color: #0E9F6E; color: var(--green-ink); }
.rh-log-note { width: 100%; font-size: .82rem; color: var(--muted); margin-top: 2px; }
.rh-log-none { color: var(--muted); font-size: .85rem; }

/* ---------- cip nombor (ganti kotak kod) ---------- */
.rh-nums { display: flex; flex-wrap: wrap; gap: 8px; margin: 6px 0 10px; }
.rh-n {
  background: var(--sky); border: 1px solid #A9BFF2; color: var(--navy); border-radius: 10px;
  padding: 7px 11px; font-weight: 800; font-size: 1.08rem; letter-spacing: .06em;
  font-variant-numeric: tabular-nums; line-height: 1.2;
}
.rh-n.top { background: var(--navy); border-color: var(--navy); color: #fff; }
.rh-n.more { background: transparent; border: 0; color: var(--muted); font-weight: 600; font-size: .86rem; letter-spacing: 0; }
.rh-empty { color: var(--muted); font-size: .9rem; margin: 6px 0 10px; }

/* ---------- tajuk bahagian (kelas lama dikekalkan) ---------- */
.rap-panel-title { font-size: 1.05rem; font-weight: 800; color: var(--ink); margin: 1.5rem 0 .5rem; }
.rap-section-kicker {
  font-size: .9rem; font-weight: 700; color: var(--muted); margin: 2.4rem 0 .6rem;
  padding-top: 1.1rem; border-top: 1px solid var(--line);
}
.engine-head {
  font-size: .95rem; font-weight: 800; color: var(--navy); background: var(--sky);
  border-radius: 12px; padding: 9px 14px; margin: 1.3rem 0 .6rem; border-left: 5px solid var(--blue);
}
.engine-head.engine-v2 { border-left-color: var(--green); }
.engine-head.engine-chart { border-left-color: var(--yellow); }
.rap-badge { font-size: .75rem; font-weight: 600; }

/* ---------- komponen Streamlit ---------- */
/* Tab: guna peranan ARIA (role) dan bukan jenis elemen, supaya sah untuk BaseWeb lama dan komponen baharu */
[role="tablist"] {
  gap: 8px !important; background: var(--tabbar) !important; padding: 5px !important;
  border-radius: 16px !important; border: 0 !important; box-shadow: none !important;
  overflow-x: auto; scrollbar-width: none;
}
[role="tablist"]::after, [role="tablist"]::before { display: none !important; }
[role="tab"] {
  height: 42px !important; min-height: 42px !important; padding: 0 18px !important; margin: 0 !important;
  border-radius: 12px !important; border: 0 !important; box-shadow: none !important; outline: 0;
  font-weight: 600 !important; color: var(--tab-ink) !important; background: transparent !important;
  white-space: nowrap !important; flex: 0 0 auto; display: inline-flex; align-items: center; justify-content: center;
}
[role="tab"]::after, [role="tab"]::before { display: none !important; }
[role="tab"]:hover { background: rgba(255,255,255,.6) !important; color: var(--navy) !important; }
[role="tab"][aria-selected="true"] {
  background: var(--surface) !important; color: var(--blue) !important; box-shadow: 0 2px 8px rgba(10,36,99,.16) !important;
}
[role="tab"] p, [role="tab"] span, [role="tab"] div {
  white-space: nowrap !important; margin: 0 !important; font-weight: 700 !important; font-size: .92rem !important;
  color: inherit !important;
}
[data-baseweb="tab-highlight"], [data-baseweb="tab-border"] { display: none !important; }
[role="tabpanel"] { padding-top: 1rem !important; }

[data-testid="stExpander"], [data-testid="stExpander"] details {
  background: var(--surface) !important; border: 1px solid var(--line) !important; border-radius: 14px !important;
  overflow: hidden; margin-bottom: 8px;
}
[data-testid="stExpander"] summary { font-weight: 600; }

[data-testid="stForm"] {
  background: var(--surface); border: 1px solid var(--line); border-radius: 18px; padding: 16px;
  box-shadow: var(--shadow);
}
[data-testid="stForm"] input {
  text-align: center; font-size: 1.35rem; font-weight: 800; letter-spacing: .2em;
  font-variant-numeric: tabular-nums; border-radius: 12px;
}

.stButton > button, .stDownloadButton > button, [data-testid="stFormSubmitButton"] > button {
  border-radius: 12px !important; font-weight: 700; border: 1px solid var(--line); min-height: 44px;
  background: var(--surface); color: var(--navy);
}
.stButton > button:hover, .stDownloadButton > button:hover { border-color: var(--blue); color: var(--blue); }
[data-testid="stFormSubmitButton"] > button {
  width: 100%; min-height: 50px; font-size: 1.02rem; background: var(--blue); color: #fff; border: 0;
  box-shadow: 0 8px 18px rgba(15, 75, 196, .3);
}
[data-testid="stFormSubmitButton"] > button:hover { background: #0B3B9E; color: #fff; }

[data-baseweb="select"] > div, [data-baseweb="input"], [data-baseweb="base-input"] {
  background: var(--surface) !important; border: 1.5px solid var(--control) !important;
  border-radius: 12px !important; min-height: 46px; color: var(--ink) !important;
}
[data-baseweb="base-input"] input { background: transparent !important; color: var(--ink) !important; }
[data-baseweb="select"] > div:focus-within, [data-baseweb="input"]:focus-within {
  border-color: var(--blue) !important; box-shadow: 0 0 0 3px rgba(15, 75, 196, .2) !important;
}
[data-testid="stDataFrame"] { border: 1px solid var(--line); border-radius: 14px; overflow: hidden; margin-bottom: .8rem; }
[data-testid="stCode"] pre, [data-testid="stCode"] code {
  background: #FFFFFF !important; color: var(--ink) !important; font-weight: 700; letter-spacing: .04em;
  white-space: pre-wrap !important; word-break: break-word;
}
[data-testid="stCode"] { border: 1px solid var(--control); border-radius: 12px; overflow: hidden; }
[data-testid="stAlert"] { border-radius: 12px; }
[data-testid="stMetric"] {
  background: var(--surface); border: 1px solid var(--line); border-radius: 14px; padding: 12px 14px;
}
[data-testid="stMetricValue"] { font-weight: 800; color: var(--navy); font-variant-numeric: tabular-nums; }
[data-testid="stMetricLabel"] { color: var(--muted); }

@media (max-width: 640px) {
  .block-container { padding-left: .7rem !important; padding-right: .7rem !important; padding-top: 5.5rem !important; }
  [role="tab"] { padding: 0 13px !important; height: 40px !important; min-height: 40px !important; }
  [role="tab"] p, [role="tab"] span, [role="tab"] div { font-size: .84rem !important; }
  [role="tablist"] { gap: 6px !important; flex-wrap: wrap !important; overflow-x: visible !important; }
  .rh-prize strong { font-size: 1.55rem; }
  .rh-row { grid-template-columns: 38px 74px 1fr; gap: 8px; }
  .rh-log-head, .rh-log-row { grid-template-columns: 1fr 1fr; }
  .rh-log-head div:first-child { display: none; }
  .rh-log-draw { grid-column: 1 / -1; }
  .rh-num { font-size: 1.2rem; }
  .rh-signals { gap: 8px; }
  .rh-sig-value { font-size: 1.25rem; }
}
"""

_MONTHS = ["Jan", "Feb", "Mac", "Apr", "Mei", "Jun", "Jul", "Ogo", "Sep", "Okt", "Nov", "Dis"]


def apply_theme(st) -> None:
    """Suntik CSS tema. Panggil sekali selepas st.set_page_config."""
    st.markdown(f"<style>{THEME_CSS}</style>", unsafe_allow_html=True)


def _e(value) -> str:
    return html.escape(str(value), quote=True)


def format_draw_date(value) -> str:
    """20261025 -> 25 Okt 2026. Jika format tidak dikenali, kembalikan teks asal."""
    text = str(value).strip().split(".")[0]
    for fmt in ("%Y%m%d", "%Y-%m-%d", "%d/%m/%Y"):
        try:
            d = datetime.strptime(text[:10] if "-" in fmt or "/" in fmt else text[:8], fmt)
            return f"{d.day} {_MONTHS[d.month - 1]} {d.year}"
        except ValueError:
            continue
    return text


def hero_html(draw_no, draw_date, first, second, third,
              sync_active: bool = False, source: str = "") -> str:
    """Kad utama: keputusan terkini dengan tiga hadiah, status sambungan di atas."""
    pills = []
    if sync_active:
        pills.append('<span class="rh-pill"><i class="rh-dot"></i>GitHub aktif</span>')
    else:
        pills.append('<span class="rh-pill">GitHub belum diset</span>')
    if source:
        pills.append(f'<span class="rh-pill">Sumber: {_e(source)}</span>')
    return (
        '<div class="rh-hero">'
        '<div class="rh-hero-top">'
        '<div class="rh-brand"><div class="rh-mark">R</div>'
        '<div><div class="rh-title">Rumah A Predictor</div>'
        '<div class="rh-sub">Analisis corak nombor Top 3</div></div></div>'
        f'<div class="rh-status">{"".join(pills)}</div>'
        '</div>'
        f'<div class="rh-draw"><div><small>Keputusan terkini</small><b>Draw {_e(draw_no)}</b></div>'
        f'<span>{_e(format_draw_date(draw_date))}</span></div>'
        '<div class="rh-prizes">'
        f'<div class="rh-prize first"><small>1st</small><strong>{_e(first)}</strong></div>'
        f'<div class="rh-prize"><small>2nd</small><strong>{_e(second)}</strong></div>'
        f'<div class="rh-prize"><small>3rd</small><strong>{_e(third)}</strong></div>'
        '</div></div>'
    )


def origin_html(rows: Iterable[dict], source_draw, source_result, summary: str) -> str:
    """
    Kad "Nombor terkini naik daripada mana".
    rows: [{"Hadiah","No","Dijana oleh","Laluan"}]; "Tiada engine menjana" dipaparkan kelabu.
    """
    body = []
    for r in rows:
        engines = str(r.get("Dijana oleh", ""))
        if engines.startswith("Tiada"):
            chips = f'<span class="rh-chip none">{_e(engines)}</span>'
        else:
            chips = "".join(f'<span class="rh-chip">{_e(x.strip())}</span>' for x in engines.split(",") if x.strip())
        route = str(r.get("Laluan", "-"))
        route_html = ""
        if route not in ("-", "", "nan"):
            parts = [p.strip() for p in route.split(" | ") if p.strip()]
            shown = " | ".join(parts[:3]) + (f"  (+{len(parts) - 3} lagi)" if len(parts) > 3 else "")
            route_html = f'<div class="rh-route">{_e(shown)}</div>'
        body.append(
            '<div class="rh-row">'
            f'<div class="rh-rank">{_e(r.get("Hadiah", ""))}</div>'
            f'<div class="rh-num">{_e(r.get("No", ""))}</div>'
            f'<div class="rh-chips">{chips}</div>{route_html}</div>'
        )
    return (
        '<div class="rh-card">'
        '<div class="rh-card-head"><div class="rh-card-title">Nombor terkini naik daripada mana</div>'
        f'<div class="rh-card-sub">Ramalan daripada draw {_e(source_draw)}, hasil {_e(source_result)}</div></div>'
        f'{"".join(body)}'
        f'<div class="rh-foot">{_e(summary)}</div></div>'
    )


def signal_tiles_html(items: List[dict]) -> str:
    """items: [{"label","value","kind","support"(0-4),"none"(bool)}] -> tiga jubin signal."""
    tiles = []
    for it in items:
        support = max(0, min(4, int(it.get("support", 0))))
        dots = "".join(f'<i class="{"on" if i < support else ""}"></i>' for i in range(4))
        cls = "rh-sig none" if it.get("none") else "rh-sig"
        tiles.append(
            f'<div class="{cls}"><div class="rh-sig-label">{_e(it.get("label", ""))}</div>'
            f'<div class="rh-sig-value">{_e(it.get("value", ""))}</div>'
            f'<div class="rh-sig-kind">{_e(it.get("kind", ""))}</div>'
            f'<div class="rh-dots">{dots}</div>'
            f'<div class="rh-sig-note">Sokongan {support}/4</div></div>'
        )
    return f'<div class="rh-signals">{"".join(tiles)}</div>'


def number_chips_html(numbers, highlight: int = 0, max_items: int = 120) -> str:
    """Senarai nombor sebagai cip besar. `highlight` = bilangan pertama yang digelapkan (kedudukan teratas)."""
    items = [str(n).strip() for n in numbers if str(n).strip()]
    if not items:
        return '<div class="rh-empty">Tiada nombor</div>'
    chips = [
        f'<span class="rh-n{" top" if i < highlight else ""}">{_e(n)}</span>'
        for i, n in enumerate(items[:max_items])
    ]
    if len(items) > max_items:
        chips.append(f'<span class="rh-n more">+{len(items) - max_items} lagi (guna Salin)</span>')
    return f'<div class="rh-nums">{"".join(chips)}</div>'


def info_row_html(pairs: List[tuple]) -> str:
    """pairs: [("Bridge","V1"),("Laluan","Triple Match V1")]"""
    cells = "".join(f'<div class="rh-info"><span>{_e(k)}</span><b>{_e(v)}</b></div>' for k, v in pairs)
    return f'<div class="rh-infos">{cells}</div>'


# --------------------------------------------------------------------------
# Pembaiki kawalan: tidak bergantung pada struktur HTML dalaman Streamlit
# --------------------------------------------------------------------------
CONTROL_FIX_JS = r"""
(function () {
  var doc;
  try { doc = window.parent.document; } catch (e) { return; }
  if (!doc || !doc.body) { return; }
  if (!doc.getElementById('rh-ctl-style')) {
    var css = doc.createElement('style');
    css.id = 'rh-ctl-style';
    css.textContent =
      '.rh-ctl{background:#fff!important;border:1.5px solid #7487A9!important;border-radius:12px!important;box-shadow:none!important}' +
      '.rh-ctl:focus-within{border-color:#0F4BC4!important;box-shadow:0 0 0 3px rgba(15,75,196,.2)!important}' +
      '.rh-in{background:transparent!important}';
    doc.head.appendChild(css);
  }
  var SEL = '[data-testid="stSelectbox"],[data-testid="stMultiSelect"],[data-testid="stTextInput"],' +
            '[data-testid="stNumberInput"],[data-testid="stTextArea"],[data-testid="stDateInput"]';
  function clear(c) { return !c || c === 'transparent' || /rgba\(\s*0,\s*0,\s*0,\s*0\s*\)/.test(c); }
  function mark() {
    var widgets = doc.querySelectorAll(SEL);
    for (var w = 0; w < widgets.length; w++) {
      var box = widgets[w], wr = box.getBoundingClientRect();
      if (!wr.width) { continue; }
      var label = box.querySelector('[data-testid="stWidgetLabel"]');
      var els = box.querySelectorAll('div,input,textarea,button');
      for (var i = 0; i < els.length; i++) {
        var el = els[i];
        if (label && label.contains(el)) { continue; }
        var wrapped = el.parentElement ? el.parentElement.closest('.rh-ctl') : null;
        var bg = window.parent.getComputedStyle(el).backgroundColor;
        if (wrapped && box.contains(wrapped)) {
          var orig = wrapped.getAttribute('data-rh-bg');
          if (orig && bg === orig) { el.classList.add('rh-in'); }
          continue;
        }
        var r = el.getBoundingClientRect();
        if (r.width < wr.width * 0.5 || r.height < 28) { continue; }
        if (!clear(bg) && !el.classList.contains('rh-in')) {
          if (!el.getAttribute('data-rh-bg')) { el.setAttribute('data-rh-bg', bg); }
          el.classList.add('rh-ctl');
        }
      }
    }
  }
  try { if (window.parent.__rhObs) { window.parent.__rhObs.disconnect(); } } catch (e) {}
  var timer = null;
  var obs = new MutationObserver(function () {
    if (timer) { return; }
    timer = setTimeout(function () { timer = null; mark(); }, 120);
  });
  obs.observe(doc.body, { childList: true, subtree: true });
  window.parent.__rhObs = obs;
  mark();
  setTimeout(mark, 600);
})();
"""

DIAGNOSTIC_JS = r"""
function rhRun() {
  var out = document.getElementById('out'), doc;
  try { doc = window.parent.document; } catch (e) { out.textContent = 'Tidak boleh akses halaman induk: ' + e; return; }
  var lines = [];
  var ua = window.parent.navigator.userAgent;
  lines.push('Pelayar: ' + ua);
  lines.push('Fon badan: ' + window.parent.getComputedStyle(doc.body).fontFamily.slice(0, 80));
  lines.push('Kawalan dibaiki (.rh-ctl): ' + doc.querySelectorAll('.rh-ctl').length);
  lines.push('Tab [role=tab]: ' + doc.querySelectorAll('[role="tab"]').length +
             ' | button[role=tab]: ' + doc.querySelectorAll('button[role="tab"]').length +
             ' | [data-baseweb=tab]: ' + doc.querySelectorAll('[data-baseweb="tab"]').length);
  lines.push('[data-baseweb=select]: ' + doc.querySelectorAll('[data-baseweb="select"]').length +
             ' | [role=combobox]: ' + doc.querySelectorAll('[role="combobox"]').length);
  var sb = doc.querySelector('[data-testid="stSelectbox"]');
  function walk(el, depth) {
    if (depth > 6 || lines.length > 70) { return; }
    var cs = window.parent.getComputedStyle(el), r = el.getBoundingClientRect();
    var a = [el.tagName.toLowerCase()];
    ['data-testid', 'data-baseweb', 'role', 'aria-haspopup'].forEach(function (k) {
      if (el.getAttribute(k)) { a.push(k + '=' + el.getAttribute(k)); }
    });
    a.push('bg=' + cs.backgroundColor, 'border=' + cs.borderTopWidth + ' ' + cs.borderTopColor,
           'radius=' + cs.borderTopLeftRadius, Math.round(r.width) + 'x' + Math.round(r.height));
    lines.push(new Array(depth + 1).join('  ') + a.join(' '));
    for (var i = 0; i < el.children.length; i++) { walk(el.children[i], depth + 1); }
  }
  if (sb) { lines.push('--- struktur kotak pilihan pertama ---'); walk(sb, 0); }
  else { lines.push('Tiada kotak pilihan dijumpai di halaman ini.'); }
  out.textContent = lines.join('\n');
}
setTimeout(rhRun, 700);
"""


def control_fix_html() -> str:
    """HTML (iframe tinggi 0) yang menjalankan pembaiki kawalan pada halaman induk."""
    return f"<script>{CONTROL_FIX_JS}</script>"


def diagnostic_html() -> str:
    """HTML paparan diagnostik: struktur HTML sebenar kotak pilihan dan tab dalam app."""
    return (
        '<button onclick="rhRun()" style="margin:4px 0 8px;padding:7px 14px;border:0;border-radius:10px;'
        'background:#0F4BC4;color:#fff;font:600 13px system-ui;cursor:pointer">Kemas kini</button>'
        '<pre id="out" style="font:12px/1.45 ui-monospace,Menlo,Consolas,monospace;white-space:pre-wrap;'
        'margin:0;padding:10px;background:#fff;color:#0B1530">Mengumpul maklumat...</pre>'
        f"<script>{DIAGNOSTIC_JS}</script>"
    )


def pick_log_html(log: dict) -> str:
    """Kad Rekod Pilihan: Top-n route dan Top-n 3D setiap draw lalu dan sama ada ada yang naik."""
    n = int(log.get("n", 10))
    rows = log.get("rows", [])

    def cell(block):
        if not block:
            return '<div class="rh-log-cell"><span class="rh-log-none">tiada data</span></div>'
        hit_idx = {h["index"] for h in block["hits"]}
        chips = "".join(
            f'<span class="p{" hit" if i in hit_idx else ""}">{_e(num)}</span>'
            for i, num in enumerate(block["numbers"])
        )
        if block["hits"]:
            first = block["hits"][0]
            label = (f'✓ {_e(first["pick"])} naik ({_e(first["prize"])})' if len(block["hits"]) == 1
                     else f'✓ {len(block["hits"])} nombor naik')
            notes = "".join(
                f'<div class="rh-log-note">{_e(h["pick"])} sepadan dengan {_e(h["number"])} ({_e(h["prize"])})</div>'
                for h in block["hits"]
            )
            return (f'<div class="rh-log-cell"><details><summary class="hit">{label}</summary>'
                    f'<div class="rh-log-picks">{chips}{notes}</div></details></div>')
        return (f'<div class="rh-log-cell"><details><summary>✗ tiada naik</summary>'
                f'<div class="rh-log-picks">{chips}</div></details></div>')

    body = []
    for r in rows:
        body.append(
            '<div class="rh-log-row">'
            f'<div class="rh-log-draw"><b>Draw {_e(r["draw"])}</b><span>{_e(" / ".join(r["result"]))}</span></div>'
            f'{cell(r["route"])}{cell(r["d3"])}</div>'
        )
    if not body:
        body.append('<div class="rh-foot">Belum ada ramalan yang boleh disemak.</div>')
    summary = log.get("summary", {})
    notes = []
    for field, label in (("route", "Route"), ("d3", "3D")):
        sm = summary.get(field, {})
        if sm.get("draws"):
            notes.append(f'{label}: ada nombor naik pada {sm["hit_draws"]} daripada {sm["draws"]} draw.')
    chances = [summary[f]["avg_chance"] for f in ("route", "d3") if summary.get(f, {}).get("draws")]
    if chances and sum(chances) > 0:
        notes.append(f'Secara kebetulan, {n} nombor akan kena kira-kira sekali dalam {round(len(chances) / sum(chances))} draw.')
    if log.get("missing"):
        notes.append(f'{len(log["missing"])} draw belum dikira.')
    return (
        '<div class="rh-card">'
        '<div class="rh-card-head"><div class="rh-card-title">Rekod Pilihan</div>'
        f'<div class="rh-card-sub">Top {n} yang app pilih sebelum setiap draw, dan sama ada ada yang naik. '
        'Klik untuk melihat kesepuluh nombor.</div></div>'
        f'<div class="rh-log-head"><div>Keputusan</div><div>Top {n} route</div><div>Top {n} 3D</div></div>'
        f'{"".join(body)}<div class="rh-foot">{_e(" ".join(notes))}</div></div>'
    )
