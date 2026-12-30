# Literature baseline for the two least split prime thresholds

**Private research note | 30 December 2026**  
The public-facing source archives omit this note. All checks for this package used the supplied source snapshots, bibliographic records and referee report. No external service was contacted during preparation.

## Claim and comparison convention

Write `D = -d` for a negative fundamental discriminant and `b(d) = r_D` for the least prime with Kronecker symbol `(D/p) = 1`. The two last failures are `(d,b) = (5460,37)` for `4 b^2 < d` and `(1154008,73)` for `4 b^3 < d`. Set `A = 5460`, `C = 1,154,008`, `B = 4 * 199^3 = 31,522,396` and `N = 40,000,000,000`. The count of the terms in `4 b^2 < d < 4 b^3` is a consequence. A bounded count alone cannot exclude a later failure of the square inequality.

## Closest prior work

| Source and location | What it establishes | Relation to this paper |
| --- | --- | --- |
| Jianing Song, [A330162](https://oeis.org/A330162/internal), 4 December 2019, comments and [table](https://oeis.org/A330162/b330162.txt) | Proposes the two bounds, cardinality 810 and largest term 1,154,008. Uses `b(-d)`. | Song supplied the terms. We reconstruct every index independently before comparing and exclude later terms. |
| Yi Yu, [Small prime quadratic residues and non-residues under GRH](https://doi.org/10.5281/zenodo.24658307), v1.1, 29 November 2026, Theorem 5, p. 2 and Sec. 7.4, p. 18. Alternate identifier [aiXiv:2611.03572](https://aixiv.online/abs/2611.03572). | Under RH and quadratic Dirichlet GRH, `r_D < (6/5) log^2 abs(D)` outside six explicit cases. The unconditional finite sieve considers both signs up to `10^15` and all primes through 199. | The negative output already certifies the fixed-prime step on `(B,N]`. The theorem also gives a short alternative for the infinite range. The varying power tests are separate. |
| Deep Bhattacharjee, [Split primes and the exponent of imaginary quadratic class groups](https://www.preprints.org/manuscript/202611.1131), November 2026, [archived v1.0.0](https://doi.org/10.5281/zenodo.24093928), 9 November, Sec. 6, pp. 11-12 | Direct square sieve on `10^6 < d <= 2^40` without squarefreeness, primes below 1000. The smaller range uses reduced forms to study class group exponent. | This already gives the square bound on that interval, and gives the cube for `3,964,107,892 = 4 * 997^3 < d <= 2^40`. It leaves the low square and varying cubic checks. |
| A.-S. Elsenhans, J. Klueners and F. Nicolae, [Imaginary quadratic number fields with class groups of small exponent](https://arxiv.org/abs/1803.02056v1), 2018, Lemma 1 and Theorem 3, p. 2, Algorithms 4-5, pp. 11-14 | A split prime with `4 p^c < d` forces class order above `c` for the ideal above it. The work includes an ERH estimate and a bit-vector search involving eighth powers. | The order implication goes one way. A large exponent alone supplies no prime of the required size. The sieve method has precedent. |
| L. Grenie and G. Molteni, [Conditional upper bound for the k-th prime ideal with given Artin symbol](https://arxiv.org/abs/1906.01994v2), 2020, theorem on p. 2 | Under Dedekind ERH the first prime uses `k = 0`, with the logarithmic product set to zero. The norm uses the base field, the absolute discriminant the top field. | For the identity class of a quadratic extension of the rationals, `g = 2` gives `((43/40) log d + 19)^2`. The estimate and specialization are established tools. |
| L. Grenie and G. Molteni, [Explicit smoothed prime ideals theorems under GRH](https://arxiv.org/abs/1312.4465v5), 2015, pp. 1-3, Theorem 1.1 | First smoothed prime ideal sum with weight `x - norm` and main term `x^2/2` for `x >= 3`. | Divide by `x`, use degree 2 and factor the field zeta function. Comparing inert and ramified contributions proves a strict split below `(d/4)^(1/3)`. |

The earlier bounded Lean verification is also prior work. The supplied public contribution records identify GitHub contributors `xor2k` (no. 178221, merged 5 December 2026) and `thread3d` (no. 230051, merged 9 December 2026) for the bounded count. The earlier reduction and small-prime cases likewise carry no novelty claim here. The full theorem and the present proof have not been formalized in Lean.

## How much follows by substitution?

- Yu's `anc/search/search3.c` and `anc/data/s3_neg_1e15.txt` enumerate non-splitting candidates in the signed classes `5, 8, 12, 13 mod 16` up to the exclusive upper limit `10^15`. The list contains 22 negative survivors. The smallest absolute value is 75,804,607,844,532. This is greater than `N`. It would be incorrect to infer a split through 199 for every discriminant all the way to `10^15`.
- A uniform bound of 199 proves the strict cube only once `d > B`. At `C + 3` the allowed primes stop at 61, since `4 * 61^3 < C + 3 < 4 * 67^3`. Yu's direct computations below `10^7` use a logarithmic filter. The change to the two strict power tests matters.
- For `d >= N`, put `t = log(d/N)/6`. Yu's Theorem 5 gives `b(d) < 750 exp(2t)` since `log d < 25 exp(t)`, and `4 * 750^3 < N`. Thus existing results plus a direct test through `B` suffice. We give both Grenie-Molteni deductions and recompute the whole finite range to avoid any dependence on imported sieve output.
- Bhattacharjee's `anc/sieve.c` explicitly enforces `4 p^2 < d`. Tests of class group exponent below one million do not reverse the ideal-order implication.

## External formal results

The paper states both implications independently of the status accorded to the formal results. For the unconditional reading, one external formal proof suffices. Machine checking concerns the formal statements. The identification of those statements with the analytic hypotheses and all further deductions are mathematical arguments in the paper.

| Input | Formal statement | Independent checks |
| --- | --- | --- |
| Dedekind ERH | OpenAI, family 384, [revision 0a7d702ba75d](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ExtendedRiemannHypothesis/FormalConjectures.lean#L200-L244), Lean 4.34.1, Mathlib d13f23b7. `OAI.NumberTheory.ERH.extended_riemann_hypothesis` covers each number field and every holomorphic continuation off 1 agreeing with the convergent series. | Andrew V. Sutherland's [report](https://math.mit.edu/~drew/erh/index.html), [axiom output](https://math.mit.edu/~drew/erh/logs/axioms.log) and [24 December 2026 isolated ERH rerun](https://math.mit.edu/~drew/erh/rerun/check-erh/check.out) record eight successful ERH checks. |
| RH and Dirichlet GRH | Sernau and collaborators, shorter development based on the work of Alpoge with Claude, revision 72fead10, Lean 4.35.0, Mathlib 56a00585. [Statements](https://github.com/lsernau/grh-lean/blob/72fead10/grh-compact/src/Statements.lean) and [Main](https://github.com/lsernau/grh-lean/blob/72fead10/grh-compact/src/Main.lean) give `riemannHypothesis` and `LFunction_eq_zero_re` for the full open strip and all positive moduli. | Sutherland's [report](https://math.mit.edu/~drew/shortgrh/), [axiom output](https://math.mit.edu/~drew/shortgrh/compact-axioms.log) and [24 December 2026 isolated rerun](https://math.mit.edu/~drew/shortgrh/rerun/check-shortgrh/check.out) record fifteen successful checks across both editions. |

The axiom lists contain `propext`, `Classical.choice` and `Quot.sound`. The conclusions have no field, modulus or height restriction relevant here. The conventional continuation supplies the ERH predicate. In the quadratic route the Euler product identity and continuation reduce the field statement to RH and the relevant primitive character. Neither external library was rebuilt for this package. No claim of journal refereeing or universal acceptance is made.

## Evidence and limits

The supplied review dated 30 December 2026 searched the sequence identifier, both thresholds, Kronecker symbol formulations, least split prime, prime quadratic residues, imaginary quadratic class group exponent and idoneal numbers. It covered OEIS, research archives, public proof records and linked preprints. This package uses that dated search as context and makes no priority claim.

The bibliography was checked against the archived PDFs, theorem files, verification pages, run records and OEIS entry. The two Zenodo deposits matched the file checksums in the supplied metadata. Bhattacharjee's PDF matches the paper in the source archive. The alternate aiXiv and Preprints.org identifiers come from the supplied review. The primary texts checked here were the archived versions. No third-party sieve was executed. No new live link or literature search was performed.

The defensible contribution is the single sharp pair, the strict finite transition checks, two explicit analytic deductions with exact constants, and the independently reproducible computation through `N`. The table, fixed-prime coverage, analytic estimates and sieve ideas are credited above.
