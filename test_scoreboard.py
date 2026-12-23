"""Ujian ringkas: python test_scoreboard.py"""
import pandas as pd
import scoreboard as sb
import ranking_engine as re_
import ui_theme as ui


def _history(rows):
    return pd.DataFrame(rows, columns=["draw_no", "first", "second", "third"])


def test_draw_id_normalises():
    assert sb.draw_id("621426") == "621426" and sb.draw_id(621426.0) == "621426"


def test_hits_report_the_displayed_number_and_prize():
    h = _history([[str(100 + i), "1234", "5678", "9012"] for i in range(30)])
    # ramalan dipaparkan sebagai 4321 (keluarga sama dengan 1234) dan 8765 (keluarga 5678)
    cache = {str(100 + i): sb.make_entry([re_.key4("4321"), re_.key4("0000")], ["4321", "0000"],
                                         [re_.key4("8765")], ["8765"]) for i in range(29)}
    log = sb.pick_log(cache, h, window=10, n=10)
    row = log["rows"][0]
    assert row["draw"] == "129" and row["result"] == ["1234", "5678", "9012"]
    assert row["route"]["hits"] == [{"pick": "4321", "prize": "1st", "number": "1234", "index": 0}]
    assert row["d3"]["hits"][0]["prize"] == "2nd" and row["d3"]["hits"][0]["pick"] == "8765"
    assert log["summary"]["route"]["hit_draws"] == 10 and not log["missing"]


def test_misses_and_missing_entries():
    h = _history([[str(100 + i), "1234", "5678", "9012"] for i in range(30)])
    cache = {str(100 + i): sb.make_entry([re_.key4("1111")], ["1111"], [re_.key4("2222")], ["2222"]) for i in range(20)}
    log = sb.pick_log(cache, h, window=10, n=10)
    assert log["missing"] and all(not r["route"]["hits"] for r in log["rows"])
    assert log["summary"]["route"]["hit_draws"] == 0


def test_only_completed_draws_count_and_order_is_newest_first():
    h = _history([[str(100 + i), "1234", "5678", "9012"] for i in range(10)])
    assert sb.completed_sources(h, 100) == [str(100 + i) for i in range(9)]
    cache = {str(100 + i): sb.make_entry([re_.key4("1111")], ["1111"]) for i in range(9)}
    draws = [r["draw"] for r in sb.pick_log(cache, h, window=5, n=10)["rows"]]
    assert draws == sorted(draws, reverse=True)


def test_html_shows_hits_without_percentages():
    h = _history([[str(100 + i), "1234", "5678", "9012"] for i in range(30)])
    cache = {str(100 + i): sb.make_entry([re_.key4("4321")], ["4321"], [re_.key4("0000")], ["0000"]) for i in range(29)}
    html = ui.pick_log_html(sb.pick_log(cache, h, window=5, n=10))
    assert "4321" in html and "naik (1st)" in html and "tiada naik" in html
    assert "%" not in html and "kira-kira sekali dalam" in html


if __name__ == "__main__":
    for n, f in list(globals().items()):
        if n.startswith("test_"):
            f(); print("OK", n)
