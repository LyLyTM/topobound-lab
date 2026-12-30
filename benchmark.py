"""Print the audit tables for topobound-lab (arXiv:2612.46826)."""

from fractions import Fraction

import topobound_lab as tb


def main() -> None:
    print("Bang 1: con so duy nhat in trong abstract")
    print(f"  tang toi da            : {float(tb.MAX_GAIN_PP)} diem phan tram"
          f" (lam tron tu [{float(tb.rounding_interval_pp()[0])},"
          f" {float(tb.rounding_interval_pp()[1])}))")
    print(f"  baseline toi da noi do : {float(tb.max_baseline_at_max_gain()):.1%}")
    lo, hi = tb.final_accuracy_range()
    print(f"  accuracy cuoi tuong thich: {float(lo):.1%} .. {float(hi):.0%}")

    print("\nBang 2: cung +35,9 diem, y nghia tuy baseline (do choi)")
    for base in (Fraction(1, 10), Fraction(3, 10), Fraction(1, 2),
                 Fraction(3, 5), tb.max_baseline_at_max_gain()):
        print(f"  baseline {float(base):6.1%} -> {float(base + tb.MAX_GAIN):6.1%}"
              f"  ({float(tb.relative_gain(base)):.2f}x,"
              f" cat {float(tb.error_cut_share(base)):.1%} loi)")

    print("\nBang 3: 'up to' la max tren so benchmark khong in")
    for b in (2, 4, 8):
        for others in (Fraction(0), Fraction(5)):
            print(f"  {b} benchmark, con lai +{float(others):.0f} diem:"
                  f" trung binh {float(tb.up_to_compatible_mean(b, others)):.2f} diem")

    print("\nBang 4: mau so va do bat dinh (do choi, p=0,5)")
    print(f"  chenh lech dung 35,9 diem can n la boi cua"
          f" {tb.exact_count_denominator()} tuyen")
    for n in (100, 500, 1000, 5000):
        print(f"  n={n:5d} tuyen/ben: SE chenh lech"
              f" ~ {tb.diff_standard_error_pp(n):.2f} diem")

    print("\nBang 5: ba thanh phan, khong ablation trong abstract")
    print(f"  chia deu do choi: moi thanh phan"
          f" {float(tb.equal_split_gain_pp(3)):.2f} diem;"
          f" (35,9, 0, 0) cung khop cau chu")

    print("\nBang 6: nut that outcome-feedback (do choi q^L)")
    for q, steps in ((Fraction(95, 100), 10), (Fraction(95, 100), 20),
                     (Fraction(9, 10), 20), (Fraction(99, 100), 50)):
        print(f"  q={float(q):.0%}/buoc, L={steps:2d} buoc:"
              f" tuyen dung tron {float(tb.route_success(q, steps)):.1%},"
              f" tin hieu process {tb.process_signals_per_route(steps)}"
              f" vs outcome 1")


if __name__ == "__main__":
    main()
