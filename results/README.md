# Program output

These files are what the programs in [`src/`](../src/) print. They were produced with g++ 13.3.0 on x86-64 Linux, without optimization (`g++ -std=c++17`), and they are the data behind the tables and Figures 4 and 5 of the paper.

| File | Program | Change made before compiling |
|---|---|---|
| `error_test_output.txt` | `error_test.cpp` | none |
| `error_test_output_exp.txt` | `error_test.cpp` | add `#include <cmath>`; `f` returns `exp(x)`; `EXACT = exp(1.0) - 1.0` |
| `error_test_output_sqrt.txt` | `error_test.cpp` | add `#include <cmath>`; `f` returns `sqrt(x)`; `EXACT = 2.0 / 3.0` |
| `precision_output_float.txt` | `precision_test.cpp` | none (`typedef float Real;`) |
| `precision_output_double.txt` | `precision_test.cpp` | `typedef double Real;` |
| `precision_output_long_double.txt` | `precision_test.cpp` | `typedef long double Real;` |

The two `exp` and `sqrt` files belong to Section 8.4 of the paper. In Visual Studio, `long double` is the same type as `double`, so the last file cannot be reproduced there.
