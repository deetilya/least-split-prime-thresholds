# Sharp thresholds for the least split prime in imaginary quadratic fields

**Raditya Muhyidin Wijaya**  
Independent Researcher | [ORCID 0009-0000-7625-6596](https://orcid.org/0009-0000-7625-6596)  
Preprint & Verification Release (`v1.0`) · 30 December 2026

[Paper](paper/manuscript.pdf) | [TeX](paper/manuscript.tex) | [Verification record](code/verification_log.txt) | [Checksums](SHA256SUMS)

## Result

For a negative fundamental discriminant `-d`, let `b(d)` denote the least rational prime splitting in the field of discriminant `-d`. It is the first prime at which the Kronecker symbol `(-d/p)` is 1. Theorem 1.1 gives both strict inequalities proposed in Jianing Song's [OEIS A330162](https://oeis.org/A330162).

| Bound | Range | Failure at the endpoint |
| --- | --- | --- |
| `4 b(d)^2 < d` | `d > 5,460` | `b(5460) = 37` and `4 * 37^2 = 5,476` |
| `4 b(d)^3 < d` | `d > 1,154,008` | `b(1154008) = 73` and `4 * 73^3 = 1,556,068` |

The set defined by `4 b(d)^2 < d < 4 b(d)^3` has **810 terms** and maximum **1,154,008**. The [reconstructed table](code/b330162.txt) agrees with [Song's table](https://oeis.org/A330162/b330162.txt) at every index. The cubic bound rules out all later terms.

## Scope of the proof

The finite argument uses elementary congruences, squarefree enumeration and exact integer arithmetic through `N = 40,000,000,000`. The two endpoint proofs are in Section 4. For `d >= N` either of two analytic inputs suffices.

- Under Dedekind ERH, the [Grenie-Molteni Chebotarev estimate](https://arxiv.org/abs/1906.01994v2) gives `b(d) <= ((43/40) log d + 19)^2`.
- Under RH and Dirichlet GRH for primitive quadratic characters, the [smoothed prime ideal estimate](https://arxiv.org/abs/1312.4465v5) applied to the quadratic field gives the same cubic conclusion. The two coefficients in the contradiction are respectively above 249 and below 244.

The reader can take the theorem conditionally on either input or unconditionally by invoking the corresponding external Lean 4 proof. Andrew V. Sutherland's independent [Dedekind ERH](https://math.mit.edu/~drew/erh/index.html) and [RH and Dirichlet GRH](https://math.mit.edu/~drew/shortgrh/) reports include isolated rechecks on 24 December 2026. These are machine-verified formal artifacts. We make no claim of journal refereeing and did not rebuild the external developments. **This paper has no Lean 4 formalization.**

[Yi Yu](https://doi.org/10.5281/zenodo.24658307) published sieve data for primes through 199 up to `10^15`, already sufficient on `(31,522,396, N]`. [Deep Bhattacharjee](https://doi.org/10.5281/zenodo.24093928) checked the square inequality on `(10^6, 2^40]`. [Elsenhans, Klueners and Nicolae](https://arxiv.org/abs/1803.02056v1) relate small split primes to class group orders. The paper treats both sharp thresholds together, including the low square range and the varying cubic threshold on `(1,154,008, 31,522,396]`. The independent checks repeat the overlap with earlier work.

## Reproduce the proof

Run from [code/](code/) using Python 3.10 or later with assertions enabled. All four programs use only the standard library. They read no network data.

```sh
python -B constants.py
python -B boundary_spot_checks.py
python -B verify_masks.py
python -B reconstruct_table.py --compare b330162.txt
```

| Program | Expected result |
| --- | --- |
| [constants.py](code/constants.py) | Exact arithmetic gives `N - 4 * 46^6 = 2,102,812,416` and `1321251731/5290000 > 249 > 244 > 2192/9`. |
| [boundary_spot_checks.py](code/boundary_spot_checks.py) | 4,982 fundamental inputs in four windows, 54 primes each, plus 347 extra probes with possible overlap. |
| [verify_masks.py](code/verify_masks.py) | After small-prime filtering, 10,205 square and 355,399,052 cubic candidates. No uncovered values. |
| [reconstruct_table.py](code/reconstruct_table.py) | 350,782 fundamental inputs through 1,154,008, 65 square failures, 810 terms. |

Each program should exit with status 0 and print a final `PASS` line. The table program works without arguments. With `--compare FILE` it reads the reference only after finishing the enumeration. Use `--emit` to print the computed index-value pairs alone. The original [table log](code/logs/reconstruct_table.log) contains the mask output followed by the comparison output. Appendix A also gives a single executable version of the finite proof.

### Independent C++ checks

On a system with a C++20 compiler supporting `__builtin_ctzll`, 32-bit `int` and 64-bit `unsigned long long`, run the following from `code/`. GCC and Clang on typical 64-bit Linux installations are suitable.

```sh
c++ -O3 -std=c++20 sieve_residue.cpp -o sieve_residue
./sieve_residue
c++ -O3 -std=c++20 audit_wordscan.cpp -o audit_wordscan
./audit_wordscan
```

The [residue sieve](code/sieve_residue.cpp) checks 9,581,670 fundamental discriminants through 31,522,396 and 97,518,245 filtered candidates above that point. The [word scan](code/audit_wordscan.cpp) covers 19,999,997,270 inputs of the forms `4n` and `4n-1`. Only 5868 and 7392 lack witnesses, and both fail the discriminant congruences. Compare with the [sieve record](code/logs/sieve_residue.log) and [word-scan record](code/logs/audit_wordscan.log).

All four Python programs and the appendix were run locally for this package. Both C++ sources and the six [original logs](code/logs/) are byte-for-byte copies checked against the recorded hashes. The C++ scans were not repeated during packaging.

## Build and integrity

From `paper/`, with Tectonic 0.17.0 and the same TeX resources, use the following PowerShell commands.

```powershell
$env:SOURCE_DATE_EPOCH = '1798588800'
tectonic --keep-logs -Z deterministic-mode manuscript.tex
```

The [tar archive](arxiv/least-split-prime-thresholds-arxiv.tar.gz) and [ZIP archive](arxiv/least-split-prime-thresholds-arxiv.zip) each contain just `manuscript.tex` at the root. The bibliography and executable appendix are inline. Each archive was independently extracted and rebuilt to the same PDF bytes. These files are private preparation copies.

To verify the package from the root on a system with GNU Coreutils, run `sha256sum -c SHA256SUMS` before rebuilding. The manifest covers every other supplied file.

## Disclosure of AI assistance

OpenAI Codex and Google Antigravity assisted with mathematical development, verification, programming and manuscript preparation. The human author takes full responsibility for the mathematics, computations, references and text.
