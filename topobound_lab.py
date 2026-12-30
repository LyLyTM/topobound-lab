"""Exact (Fraction) audit of the numbers printed in the abstract of
"TopoBound: From Pixel Proximity to Path Topology for Vision-Language
Reasoning on Dense Maps" (arXiv:2612.46826, Yixuan Wang, Pengyang Wang,
submitted 29 Dec 2026).

Only the official abstract was read. No VLM, benchmark or training run
from the paper is reproduced here. The abstract prints exactly ONE
number: TopoBound "improves route planning accuracy by up to 35.9
percentage points" across public benchmarks, "surpassing open-source
and mainstream closed-source models with strong zero-shot
generalization to cross-domain industrial piping diagrams".

Everything else is qualitative: two bottlenecks (vision encoders
aggregate by 2D pixel proximity instead of 1D path connectivity;
outcome-based post-training gives uniform feedback so one step error
invalidates the whole route), and a three-part fix (cross-modal
attention focus + TopoMask topological soft masking before encoding;
process supervised fine-tuning for cold start; Topo-GRPO routing graph
verification signals to decision spans).

This lab computes what the single printed number implies, what range
of realities it is compatible with, and which claims carry no number
at all in the abstract.
"""

import math
from fractions import Fraction

# The one printed number: up to 35.9 percentage points.
MAX_GAIN_PP = Fraction(359, 10)          # percentage points
MAX_GAIN = Fraction(359, 1000)           # as a fraction of routes


def max_baseline_at_max_gain() -> Fraction:
    """Highest baseline accuracy compatible with a +35.9pp gain.

    Final accuracy cannot exceed 100%, so wherever the maximum gain
    was measured the baseline was at most 100 - 35.9 = 64.1%.
    """
    return 1 - MAX_GAIN


def final_accuracy_range() -> tuple[Fraction, Fraction]:
    """Range of final accuracies compatible with the printed gain.

    Baseline in [0, 64.1%] gives final in [35.9%, 100%]: the abstract
    is compatible with a system that still fails almost two thirds of
    routes and with a perfect one.
    """
    return MAX_GAIN, Fraction(1)


def relative_gain(baseline: Fraction) -> Fraction:
    """Final/baseline ratio if the full 35.9pp landed on `baseline`."""
    return (baseline + MAX_GAIN) / baseline


def error_cut_share(baseline: Fraction) -> Fraction:
    """Share of baseline errors removed by a +35.9pp gain."""
    return MAX_GAIN / (1 - baseline)


def rounding_interval_pp() -> tuple[Fraction, Fraction]:
    """True gain interval (pp) that rounds to the printed 35.9."""
    half = Fraction(1, 20)  # 0.05pp
    return MAX_GAIN_PP - half, MAX_GAIN_PP + half


def exact_count_denominator() -> int:
    """Smallest common route count n for an EXACT 35.9pp difference.

    A difference of two proportions on the same n routes is k/n.
    k/n = 359/1000 in lowest terms (359 is prime) forces n to be a
    multiple of 1000. Any smaller benchmark means 35.9 is rounded
    from counts the abstract does not print.
    """
    return MAX_GAIN.denominator


def diff_standard_error_pp(n: int, p: float = 0.5) -> float:
    """Toy standard error (pp) of a difference of two proportions.

    Independent samples of n routes each at rate p. The abstract
    prints no route count, so the uncertainty on 35.9pp is unknown;
    this shows how much n matters.
    """
    return 100.0 * math.sqrt(2.0 * p * (1.0 - p) / n)


def equal_split_gain_pp(components: int = 3) -> Fraction:
    """Toy equal attribution of the gain across the named components.

    The abstract names three ingredients (TopoMask perception,
    process SFT, Topo-GRPO) and prints no ablation, so any split
    from (35.9, 0, 0) to equal thirds is compatible with the text.
    """
    return MAX_GAIN_PP / components


def route_success(per_step: Fraction, steps: int) -> Fraction:
    """Toy: all-steps-correct probability under outcome-only scoring.

    The paper's second bottleneck says one step error invalidates
    the whole route. With per-step accuracy q and L steps, outcome
    reward fires with probability q**L, while process supervision
    can in principle grade each of the L decision spans separately.
    """
    return per_step ** steps


def process_signals_per_route(steps: int) -> int:
    """Toy: graded decision spans per route vs 1 outcome signal."""
    return steps


def up_to_compatible_mean(benchmarks: int, others_pp: Fraction) -> Fraction:
    """Mean gain if one benchmark hits the max and the rest sit lower.

    "Up to" reports a maximum over an unprinted number of public
    benchmarks/settings. With b benchmarks, one at 35.9pp and the
    rest at `others_pp`, the mean can be far below the headline.
    """
    return (MAX_GAIN_PP + (benchmarks - 1) * others_pp) / benchmarks
