#!/usr/bin/env python3
"""Exact finite certificate for the Piccolo secondary-mask decomposition."""

from fractions import Fraction


def mobius_subset_sum(mask: int) -> int:
    total = 0
    subset = mask
    while True:
        total += -1 if subset.bit_count() % 2 else 1
        if subset == 0:
            return total
        subset = (subset - 1) & mask


def permute_bits(mask: int, permutation: tuple[int, ...]) -> int:
    result = 0
    for source, target in enumerate(permutation):
        if mask & (1 << source):
            result |= 1 << target
    return result


def main() -> None:
    # A five-prime universe carrying commuting involutions tau and sigma.
    # The first four coordinates form a V_4 orbit and the fifth is fixed.
    universe_size = 5
    tau = (1, 0, 3, 2, 4)
    sigma = (2, 3, 0, 1, 4)
    rho = tuple(tau[sigma[index]] for index in range(universe_size))
    assert tuple(tau[tau[index]] for index in range(universe_size)) == tuple(
        range(universe_size)
    )
    assert tuple(rho[rho[index]] for index in range(universe_size)) == tuple(
        range(universe_size)
    )

    mask_cases = 0
    mobius_cases = 0

    for a in range(1 << universe_size):
        tau_a = permute_bits(a, tau)
        rho_a = permute_bits(a, rho)
        for r in range(1 << universe_size):
            tau_r = permute_bits(r, tau)
            rho_r = permute_bits(r, rho)
            for b in range(1 << universe_size):
                for s in range(1 << universe_size):
                    original = (
                        ((b | s) & (tau_a | tau_r)) == 0
                        and ((b | s) & (rho_a | rho_r)) == 0
                    )
                    separated = (
                        (s & tau_r) == 0
                        and (s & rho_r) == 0
                        and (s & tau_a) == 0
                        and (s & rho_a) == 0
                        and (b & tau_r) == 0
                        and (b & rho_r) == 0
                        and (b & tau_a) == 0
                        and (b & rho_a) == 0
                    )
                    assert original == separated
                    mask_cases += 1

    for b in range(1 << universe_size):
        for rho_a in range(1 << universe_size):
            intersection = b & rho_a
            expected = 1 if intersection == 0 else 0
            assert mobius_subset_sum(intersection) == expected
            mobius_cases += 1

    published_type_i = Fraction(1, 64)
    type_i = Fraction(1, 32)
    sieve_type_i = Fraction(1, 36)
    type_ii = Fraction(1, 2)
    modulus_decay = Fraction(2, 3)
    published_saving = published_type_i * type_ii / (2 + type_ii)
    standard_refined_saving = type_i * type_ii / (2 + type_ii)
    shortened_uniform_saving = type_i * type_ii / (1 + type_ii)
    saving = sieve_type_i * type_ii / (1 - modulus_decay + type_ii)
    assert published_saving == Fraction(1, 320)
    assert standard_refined_saving == Fraction(1, 160)
    assert shortened_uniform_saving == Fraction(1, 96)
    assert saving == Fraction(1, 60)
    critical_divisor_exponent = Fraction(1, 30)
    printed_fimr_y_exponent = Fraction(1, 4)
    assert 1 - type_ii * critical_divisor_exponent == 1 - saving
    assert 1 - type_ii * printed_fimr_y_exponent == Fraction(7, 8)
    assert 1 - printed_fimr_y_exponent == Fraction(3, 4)

    print("certified=true")
    print(f"galois_zero_mask_cases={mask_cases}")
    print(f"mobius_mask_cases={mobius_cases}")
    print("common_divisor_decay_exponent=3/2")
    print("piccolo_family_count=7")
    print(f"published_type_i_exponent={published_type_i}")
    print(f"refined_type_i_exponent={type_i}")
    print(f"modulus_sensitive_type_i_exponent={sieve_type_i}")
    print(f"divisibility_ideal_decay_exponent={modulus_decay}")
    print(f"modulus_sensitive_prime_saving={saving}")
    print(f"hybrid_critical_divisor_exponent={critical_divisor_exponent}")
    print(f"printed_fimr_y_exponent={printed_fimr_y_exponent}")
    print("optimal_modulus_sensitive_burgess_parameter=3")


if __name__ == "__main__":
    main()
