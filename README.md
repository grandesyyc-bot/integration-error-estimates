# Error Estimates for Riemann Sums, the Trapezoid Rule and Simpson's Rule

*An elementary proof and a numerical check in C++*

Alex Yang, 2026

This repository contains a paper and two C++ programs. The paper proves how fast four numerical integration rules approach the exact value of an integral as the number of subintervals *n* grows: the left and right Riemann sums, the trapezoid rule and Simpson's rule. The proofs use only first-year calculus. The programs check the results numerically and show where the precision of `float` and `double` stops the theory from describing the computation.

- **Paper:** [`paper/error-estimates.pdf`](paper/error-estimates.pdf) (Word source: [`paper/error-estimates.docx`](paper/error-estimates.docx))
- **Programs:** [`src/error_test.cpp`](src/error_test.cpp) and [`src/precision_test.cpp`](src/precision_test.cpp)
- **Program output:** [`results/`](results/)

## What the paper proves

Let *f* have enough continuous derivatives on [*a*, *b*], let *I* be the integral of *f* from *a* to *b*, and let *L<sub>n</sub>*, *R<sub>n</sub>*, *T<sub>n</sub>*, *S<sub>n</sub>* be the four rules with *n* subintervals. Then, for some point *δ* of [*a*, *b*] (a different point for each rule and each *n*),

```math
L_n - I = -\frac{(b-a)^2}{2n}\,f'(\delta), \qquad R_n - I = \frac{(b-a)^2}{2n}\,f'(\delta),
```

```math
T_n - I = \frac{(b-a)^3}{12n^2}\,f''(\delta), \qquad S_n - I = \frac{(b-a)^5}{180n^4}\,f^{(4)}(\delta).
```

The paper also finds the limits of *n*, *n*, *n*², *n*⁴ times these errors as *n* → ∞ (Theorem 5).

These formulas are classical, and the paper does not claim a new theorem. It offers three things: one argument at the level of first-year calculus that covers all four rules; a numerical check of the rates and of the constants; and a measurement of the point at which rounding errors hide the theory.

### The idea of the proofs

All four proofs follow the same three steps.

1. **One subinterval, variable width.** Look at one subinterval and let its width (or half of its width) be a variable *t*. The error on this piece becomes a function Δ(*t*) with Δ(0) = 0.
2. **Differentiate.** Differentiate Δ(*t*) until the Mean Value Theorem turns the derivative into *c t<sup>k</sup>* times a value of *f*′, *f*″ or *f*⁽⁴⁾.
3. **Go back and add up.** Recover Δ from its derivative (Lemma 2), then add the errors of all subintervals (Lemma 3).

## What the programs show

`error_test.cpp` uses the test integral

```math
\int_0^1 \left(6x^5 + 5x^4 + 4x^3 + 3x^2 + 2x + 1\right)dx = 6
```

with *n* = 4, 8, …, 1024 and compares the errors with the theory:

| | Left Riemann | Right Riemann | Trapezoid | Simpson |
|---|---:|---:|---:|---:|
| Error divided by, when *n* doubles (theory) | 2 | 2 | 4 | 16 |
| Same, measured from *n* = 256 to 512 | 1.998 | 2.002 | 4.000 | 16.000 |
| Limit of *n*, *n*, *n*², *n*⁴ × error (theory) | −10 | 10 | 17/3 ≈ 5.6667 | 8/3 ≈ 2.6667 |
| Same, measured at *n* = 512 | −9.9889 | 10.0111 | 5.6667 | 2.6666 |
| Smallest *n* for an error below 10⁻⁶ | 10,000,000 | 10,000,001 | 2,381 | 42 |

![Errors of the four rules against n, on logarithmic axes](figures/fig4_convergence.png)

`precision_test.cpp` repeats the computation with *n* up to 2²⁴ and a chosen number type. With 32-bit `float`, the error of Simpson's rule stops decreasing at *n* = 128, at about 5 × 10⁻⁷, and then grows again: at *n* = 2²⁴ it is about 6 × 10⁻². With 64-bit `double`, it reaches about 10⁻¹⁴ at *n* = 4096 and then wanders between about 5 × 10⁻¹⁵ and 5 × 10⁻¹³. The statement "the error is proportional to *n*⁻⁴" holds for the computed numbers only in a window of values of *n*, and the window depends on the number type.

![Errors with float and double for n up to 2^24](figures/fig5_precision.png)

## Build and run

Each program is a single file and uses only the standard library.

**Windows, Visual Studio**

1. Create a new **Empty Project** for C++.
2. In Solution Explorer, right-click **Source Files**, choose **Add → Existing Item…** and add `src/error_test.cpp`.
3. Press **Ctrl+F5**. The output should match [`results/error_test_output.txt`](results/error_test_output.txt).

Use a second project for `src/precision_test.cpp`. To compare number types, change `float` in the line `typedef float Real;` to `double` or `long double` and run again. In Visual Studio, `long double` is the same type as `double`.

**g++ (Linux, macOS, or MinGW on Windows)**

```
g++ -std=c++17 -o error_test src/error_test.cpp
./error_test
g++ -std=c++17 -o precision_test src/precision_test.cpp
./precision_test
```

The files in [`results/`](results/) were produced with g++ 13.3.0 on x86-64 Linux, without optimization. The last digits of the `float` results may differ with other compilers.

**Figures.** `python figures/make_figures.py` draws the five figures of the paper again. It needs Python 3 with matplotlib, NumPy and Pillow, and it reads the data from `results/`.

## Repository layout

```
paper/      the paper (PDF) and its Word source
src/        the two C++ programs
results/    what the programs print, and how each file was made
figures/    the five figures of the paper and the script that draws them
```

## How this project was made

This project grew out of a programming exercise. In November 2026 I was writing a C++ program that compares integration rules, following a step-by-step guide written by Claude, an AI assistant made by Anthropic. The errors shrank by factors of about 2, 4 and 16 when *n* was doubled, and I asked whether this could be proved.

- **Claude** answered on November 17, 2026 with a complete derivation that uses the method of this paper.
- **I** gave Claude three pages of handwritten proofs for the four rules on November 18. Sections 4 to 6 of the paper follow these notes.
- **Claude** pointed out a gap in my notes (I had integrated as if the point λ given by the Mean Value Theorem were a constant), proposed Lemma 2 to close it, found three slips, and added Theorem 5 with its proof. It made the figures and the tables, wrote the two programs, including their comments, and ran them. It also typeset the notes, drafted the text of the other sections and searched for the references. It prepared this repository as well: this README, `CITATION.cff` and `figures/make_figures.py`.
- **Frank Tang** read the first draft and asked for the motivation, the study of floating-point precision, the comparison with related work and the list of open questions. Sections 1, 9, 10 and 12 of the paper exist because of his comments.

I am responsible for any errors that remain.

## License

The programs and the figure script are released under the [MIT License](LICENSE). The paper and the figures are released under the [Creative Commons Attribution 4.0 International License (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/).

## How to cite

Use the **Cite this repository** button on the GitHub page, which reads [`CITATION.cff`](CITATION.cff).
