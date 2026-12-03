"""Ujian ringkas: python test_backtest_baseline.py"""
import backtest_baseline as b


def test_box():
    assert b.box_key("3170") == b.box_key("7103")
    assert b.box_size("1234") == 24 and b.box_size("1123") == 12 and b.box_size("1111") == 1


def test_chance_exact():
    assert abs(b.chance_exact(10) - 0.003) < 1e-4  # ~10 x 3 / 10000


def test_binom_sf():
    assert abs(b.binom_sf(0, 10, 0.5) - 1.0) < 1e-12
    assert abs(b.binom_sf(10, 10, 0.5) - 0.5 ** 10) < 1e-12


def test_perfect_model_is_significant():
    results = [["1234", "5678", "9012"]] * 50
    t = b.evaluate_candidate_lists([["1234"]] * 50, results)
    assert t["Exact hit"] == 50 and t["Exact p-value"] < 1e-6


if __name__ == "__main__":
    for n, f in list(globals().items()):
        if n.startswith("test_"):
            f(); print("OK", n)
