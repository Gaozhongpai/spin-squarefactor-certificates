#!/usr/bin/env python3
"""Exact exponent audit for the averaged Type-I critical-scale track."""

from fractions import Fraction


def main() -> None:
    type_ii = Fraction(1, 2)
    savings = {}
    critical_scales = {}

    for r in range(2, 129):
        pointwise_saving = Fraction(r - 1, 8 * r * r)
        modulus_sum_growth = Fraction(1, r)
        critical_scale = pointwise_saving / (
            modulus_sum_growth + type_ii
        )
        hybrid_saving = type_ii * critical_scale
        critical_scales[r] = critical_scale
        savings[r] = hybrid_saving

    optimal_r = max(savings, key=savings.get)
    assert optimal_r == 3
    assert max(critical_scales, key=critical_scales.get) == 3
    assert critical_scales[optimal_r] <= Fraction(1, 16)

    critical_scale = critical_scales[optimal_r]
    saving = savings[optimal_r]
    assert critical_scale == Fraction(1, 30)
    assert saving == Fraction(1, 60)

    pointwise_type_i = Fraction(1, 36)
    modulus_shell_growth = Fraction(1, 3)
    type_i_at_crossover = (
        1 - pointwise_type_i + modulus_shell_growth * critical_scale
    )
    type_ii_at_crossover = 1 - type_ii * critical_scale
    type_ii_secondary = (1 + critical_scale) / 2
    exceptional_at_crossover = Fraction(3, 4) + critical_scale
    assert type_i_at_crossover == Fraction(59, 60)
    assert type_ii_at_crossover == Fraction(59, 60)
    assert type_ii_secondary == Fraction(31, 60)
    assert exceptional_at_crossover == Fraction(47, 60)

    # Use FIMR Proposition 5.1 as printed: Nd <= y^2.  With y=X^(1/4),
    # the hybrid averaged congruence bound remains X^(59/60), while the
    # ordinary Type-II and initial-segment terms are strictly smaller.
    fimr_y = Fraction(1, 4)
    congruence_cutoff = 2 * fimr_y
    hybrid_endpoint = (1 + congruence_cutoff) / 2
    fimr_type_ii_error = 1 - type_ii * fimr_y
    initial_segment = 1 - fimr_y
    assert congruence_cutoff == Fraction(1, 2)
    assert hybrid_endpoint == Fraction(3, 4)
    assert fimr_type_ii_error == Fraction(7, 8)
    assert initial_segment == Fraction(3, 4)
    assert max(
        1 - saving,
        hybrid_endpoint,
        fimr_type_ii_error,
        initial_segment,
    ) == Fraction(59, 60)

    # Squaring the r=3 pointwise bound and summing O(D) ideals gives the
    # baseline critical-shell second moment T^(35/18) D^(-1/3).
    second_moment_t = 2 * (1 - pointwise_type_i)
    second_moment_d = 1 - 2 * Fraction(2, 3)
    assert second_moment_t == Fraction(35, 18)
    assert second_moment_d == Fraction(-1, 3)

    print("certified=true")
    print(f"optimal_burgess_parameter={optimal_r}")
    print(f"critical_divisor_scale={critical_scale}")
    print(f"hybrid_averaged_saving={saving}")
    print(f"type_i_crossover_error={type_i_at_crossover}")
    print(f"type_ii_crossover_error={type_ii_at_crossover}")
    print(f"exceptional_crossover_error={exceptional_at_crossover}")
    print(f"printed_fimr_y_exponent={fimr_y}")
    print(f"printed_fimr_congruence_cutoff={congruence_cutoff}")
    print(f"printed_fimr_type_ii_error={fimr_type_ii_error}")
    print(f"printed_fimr_initial_segment={initial_segment}")
    print(f"baseline_second_moment_T_exponent={second_moment_t}")
    print(f"baseline_second_moment_D_exponent={second_moment_d}")
    print("power_gain_from_existing_inputs=0")


if __name__ == "__main__":
    main()
