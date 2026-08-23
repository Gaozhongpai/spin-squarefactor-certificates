#!/usr/bin/env python3
"""Exact combinatorial/exponent certificate for the spin Type-II transfer."""

from fractions import Fraction


def main() -> None:
    # Exhaust the zero-mask identity on a six-prime toy universe.  A fixed
    # Galois permutation is immaterial, so its action is absorbed into the
    # names of the row masks a,r.
    universe_size = 6
    for a in range(1 << universe_size):
        for b in range(1 << universe_size):
            for r in range(1 << universe_size):
                for s in range(1 << universe_size):
                    original_coprime = ((b | s) & (a | r)) == 0
                    separated = (
                        (s & r) == 0
                        and (s & a) == 0
                        and (b & r) == 0
                        and (b & a) == 0
                    )
                    assert original_coprime == separated

    published_type_i = Fraction(1, 64)
    type_i = Fraction(1, 32)
    type_ii = Fraction(1, 2)
    sieve_burgess_parameter = 3
    sieve_type_i = Fraction(1, 36)
    modulus_decay = Fraction(2, 3)
    standard_prime_saving = type_i * type_ii / (2 + type_ii)
    shortened_uniform_prime_saving = type_i * type_ii / (1 + type_ii)
    modulus_sensitive_prime_saving = (
        sieve_type_i * type_ii / (1 - modulus_decay + type_ii)
    )
    published_prime_saving_with_new_type_ii = (
        published_type_i * type_ii / (2 + type_ii)
    )
    assert published_prime_saving_with_new_type_ii == Fraction(1, 320)
    assert standard_prime_saving == Fraction(1, 160)
    assert shortened_uniform_prime_saving == Fraction(1, 96)
    assert modulus_sensitive_prime_saving == Fraction(1, 60)

    # In the hybrid congruence average, the r=3 pointwise Type-I shell and
    # the dual Type-II shell meet at D=X^(1/30), both at X^(59/60).
    critical_divisor_exponent = (
        sieve_type_i / (1 - modulus_decay + type_ii)
    )
    sharpened_error_exponent = 1 - modulus_sensitive_prime_saving
    assert critical_divisor_exponent == Fraction(1, 30)
    assert (
        1
        - sieve_type_i
        + (1 - modulus_decay) * critical_divisor_exponent
        == sharpened_error_exponent
    )
    assert (
        1 - type_ii * critical_divisor_exponent
        == sharpened_error_exponent
    )
    assert (
        Fraction(1, 2) + critical_divisor_exponent / 2
        < sharpened_error_exponent
    )
    assert (
        Fraction(3, 4) + critical_divisor_exponent
        < sharpened_error_exponent
    )

    # Proposition 5.1 as printed uses Nd<=y^2.  The hybrid average permits
    # y=X^(1/4): its endpoint term, ordinary Type-II term, and initial segment
    # are X^(3/4), X^(7/8), and X^(3/4), below X^(59/60).
    printed_fimr_y_exponent = Fraction(1, 4)
    printed_congruence_cutoff = 2 * printed_fimr_y_exponent
    hybrid_average_endpoint = (1 + printed_congruence_cutoff) / 2
    printed_type_ii_error = 1 - type_ii * printed_fimr_y_exponent
    printed_initial_segment = 1 - printed_fimr_y_exponent
    assert printed_congruence_cutoff == Fraction(1, 2)
    assert hybrid_average_endpoint == Fraction(3, 4)
    assert printed_type_ii_error == Fraction(7, 8)
    assert printed_initial_segment == Fraction(3, 4)
    assert max(
        sharpened_error_exponent,
        hybrid_average_endpoint,
        printed_type_ii_error,
        printed_initial_segment,
    ) == sharpened_error_exponent

    # In the refined Type-I summation, r=2 gives radical weight 5/8.
    # Counting B with d^2 | B leaves the convergent exponent -11/8.
    radical_weight = Fraction(5, 8)
    radical_series_exponent = radical_weight - 2
    assert radical_series_exponent == Fraction(-11, 8)
    assert radical_series_exponent < -1

    # For r=3, retaining the g0-progression length gives radical weight 1/9.
    sensitive_radical_weight = Fraction(1, 9)
    sensitive_radical_series_exponent = sensitive_radical_weight - 2
    assert sensitive_radical_series_exponent == Fraction(-17, 9)
    assert sensitive_radical_series_exponent < -1

    # The compatible beta lattice has index J=D/k.  Combining its factor
    # J^(-1)=k/D with the r=3 Burgess progression factor k^(-2/3) gives
    # k^(1/3)/D <= D^(-2/3), since k <= D.
    compatible_lattice_decay = modulus_decay
    assert compatible_lattice_decay == Fraction(2, 3)

    # Local input to the compatible-lattice lemma: x^2+y^2 == 0 mod p^2
    # occupies O(p^2), rather than O(p^4), residue classes.
    norm_zero_counts = {}
    for prime in (3, 5, 7, 11, 13):
        modulus = prime * prime
        count = sum(
            1
            for x in range(modulus)
            for y in range(modulus)
            if (x * x + y * y) % modulus == 0
        )
        assert count <= 3 * prime * prime
        norm_zero_counts[prime] = count

    # With L=X^(1/4) and J<=D<=X^(1/16)=L^(1/4), both lattice-boundary
    # terms are smaller than the L^3/J main term.
    small_boundary_ratio = -Fraction(7, 16) + Fraction(7, 16) * Fraction(1, 4)
    tail_boundary_ratio = -Fraction(7, 16) + Fraction(23, 16) * Fraction(1, 4)
    assert small_boundary_ratio == Fraction(-21, 64)
    assert tail_boundary_ratio == Fraction(-5, 64)

    # For general Burgess parameter r, the refined Type-I saving is
    # (r-1)/(8r^2), maximized at r=2.
    burgess_savings = {
        r: Fraction(r - 1, 8 * r * r) for r in range(2, 129)
    }
    assert max(burgess_savings, key=burgess_savings.get) == 2
    assert burgess_savings[2] == type_i
    assert Fraction(3, 4) < 1 - type_i

    # Once D^(-1+1/r) is included, r=3 maximizes the hybrid Type-I/Type-II
    # saving (r-1)/(8r(r+2)).
    modulus_sensitive_savings = {
        r: Fraction(r - 1, 8 * r * (r + 2)) for r in range(2, 129)
    }
    assert max(
        modulus_sensitive_savings, key=modulus_sensitive_savings.get
    ) == sieve_burgess_parameter
    assert modulus_sensitive_savings[3] == Fraction(1, 60)

    # In a balanced squarefree block, sqrt(AB)sqrt(A+B) has exponent 3/2.
    balanced_block_exponent = Fraction(1, 2) + Fraction(1, 2) + Fraction(1, 2)
    assert balanced_block_exponent == Fraction(3, 2)

    # Published balanced exponent: (M+N)^(1/24)(MN)^(23/24).
    published_exponent = Fraction(1, 24) + 2 * Fraction(23, 24)
    assert published_exponent == Fraction(47, 24)

    print("certified=true")
    print("zero_mask_cases=16777216")
    print(f"published_balanced_exponent={published_exponent}")
    print(f"squarefactor_balanced_exponent={balanced_block_exponent}")
    print(f"published_type_i_exponent={published_type_i}")
    print(f"refined_type_i_exponent={type_i}")
    print(f"modulus_sensitive_type_i_exponent={sieve_type_i}")
    print(f"type_ii_exponent={type_ii}")
    print(
        "published_type_i_with_new_type_ii_saving="
        f"{published_prime_saving_with_new_type_ii}"
    )
    print(f"standard_fimr_prime_saving={standard_prime_saving}")
    print(f"shortened_uniform_fimr_prime_saving={shortened_uniform_prime_saving}")
    print(f"modulus_sensitive_fimr_prime_saving={modulus_sensitive_prime_saving}")
    print(f"hybrid_critical_divisor_exponent={critical_divisor_exponent}")
    print(f"printed_fimr_y_exponent={printed_fimr_y_exponent}")
    print(f"printed_fimr_congruence_cutoff={printed_congruence_cutoff}")
    print(f"printed_fimr_type_ii_error={printed_type_ii_error}")
    print(f"printed_fimr_initial_segment={printed_initial_segment}")
    print(f"divisibility_ideal_decay_exponent={modulus_decay}")
    print(f"weighted_radical_series_exponent={radical_series_exponent}")
    print(
        "sensitive_radical_series_exponent="
        f"{sensitive_radical_series_exponent}"
    )
    print(f"local_norm_zero_counts={norm_zero_counts}")
    print(f"lattice_tail_to_main_exponent={tail_boundary_ratio}")
    print("optimal_pointwise_burgess_parameter=2")
    print("optimal_modulus_sensitive_burgess_parameter=3")


if __name__ == "__main__":
    main()
