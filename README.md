# Spin squarefactor certificates

Exact finite-combinatorial and rational-arithmetic certificates accompanying
Zhongpai Gao's paper *Squarefactor Completion and a Type-I Refinement for
16-Rank Spin Sums*.

The programs use only the Python standard library.  They are deliberately
small, deterministic, and assertion-driven: a successful run ends with
`certified=true`; a failed identity raises an exception.

## Programs

| Program | What it checks |
| --- | --- |
| `spin_typeii_squarefactor_certificate.py` | The six-prime zero-mask identity, balanced Type-II exponent `3/2`, refined Type-I exponents, and the hybrid prime-saving arithmetic through `1/60`. |
| `spin_averaged_typei_boundary_certificate.py` | Optimization of the averaged Type-I critical scale, including `D=X^(1/30)` and the common error exponent `59/60`. |
| `piccolo_galois_mask_certificate.py` | The two Galois zero-mask decompositions, finite Möbius inversion, and the exponent arithmetic for Piccolo's seven families. |

These programs certify the finite identities and exponent bookkeeping stated
in the paper.  They do **not** replace the number-field arguments or prove the
analytic estimates themselves.

## Run

Python 3.8 or later is sufficient; no packages need to be installed.

```sh
python spin_typeii_squarefactor_certificate.py
python spin_averaged_typei_boundary_certificate.py
python piccolo_galois_mask_certificate.py
```

The first program exhausts 16,777,216 mask cases and may take a little longer
than the other two.

## Reproducible release

The exact scripts submitted with each paper version are also stored in the
root `anc/` directory of that version's arXiv source package.  arXiv's copy is
the immutable record for the corresponding paper version.  This repository is
the readable development home for the same files and any later corrections.

Before publishing the repository, create a release tag such as `v1.0-arxiv`
from the exact commit uploaded with arXiv.  Record the arXiv identifier in this
README once assigned.

## Citation

Citation metadata are provided in [`CITATION.cff`](CITATION.cff).  Until the
paper receives an arXiv identifier, cite the paper by title and identify the
software release or commit used.

## License

The certificate programs and repository documentation are released under the
[MIT License](LICENSE).
