// precision_test.cpp
// Written by Claude (AI assistant, Anthropic) for a project by Alex Yang
// Date: November 27, 2026
// Description: Shows how the number type limits the accuracy of the left
// Riemann sum, the right Riemann sum, the trapezoid rule and Simpson's
// rule. Every calculation uses the type Real. To compare the types,
// change float in the typedef line below to double or to long double,
// compile again and run again. The program integrates
// f(x) = 6x^5 + 5x^4 + 4x^3 + 3x^2 + 2x + 1 from 0 to 1 (the exact
// value is 6) with n = 2, 4, 8, ..., 16777216 subintervals.

#include <iostream>
#include <iomanip>
using namespace std;

typedef float Real;         // <-- change float to double or long double
// The line above makes Real another name for float. Every number in this
// program has the type Real, so this one line chooses the type for all.

const Real A = 0;           // left end of the interval
const Real B = 1;           // right end of the interval
const Real EXACT = 6;       // exact value of the integral of f from A to B
const int MAX_N = 16777216; // the largest number of subintervals (2^24)

// The whole numbers 6, 5, 4, ... below are written without a decimal
// point on purpose. A constant such as 6.0 is a double, and it would make
// the computer do the arithmetic in double even when Real is float.

Real f(Real x);
// Returns the value of the function that is integrated.

Real leftRiemann(int n);
// Returns the left Riemann sum of f on [A, B] with n subintervals.

Real rightRiemann(int n);
// Returns the right Riemann sum of f on [A, B] with n subintervals.

Real trapezoid(int n);
// Returns the trapezoid rule for f on [A, B] with n subintervals.

Real simpson(int n);
// Returns Simpson's rule for f on [A, B] with n subintervals.
// n must be even.

int main()
{
    // sizeof(Real) is the number of bytes that one Real takes:
    // 4 for float and 8 for double
    cout << "Size of Real: " << sizeof(Real) << " bytes" << endl;
    cout << "error = approximation - exact value" << endl;
    cout << setw(10) << "n" << setw(13) << "left" << setw(13) << "right"
         << setw(13) << "trapezoid" << setw(13) << "Simpson" << endl;
    cout << scientific << setprecision(2);

    for (int n = 2; n <= MAX_N; n = n * 2)
    {
        cout << setw(10) << n
             << setw(13) << leftRiemann(n) - EXACT
             << setw(13) << rightRiemann(n) - EXACT
             << setw(13) << trapezoid(n) - EXACT
             << setw(13) << simpson(n) - EXACT << endl;
    }

    return 0;
}

Real f(Real x)
{
    return 6*x*x*x*x*x + 5*x*x*x*x + 4*x*x*x + 3*x*x + 2*x + 1;
}

Real leftRiemann(int n)
{
    Real h = (B - A) / n;               // width of one subinterval
    Real sum = 0;

    for (int i = 0; i < n; i++)         // x_0, x_1, ..., x_(n-1)
        sum = sum + f(A + i * h);

    return h * sum;
}

Real rightRiemann(int n)
{
    Real h = (B - A) / n;
    Real sum = 0;

    for (int i = 1; i <= n; i++)        // x_1, x_2, ..., x_n
        sum = sum + f(A + i * h);

    return h * sum;
}

Real trapezoid(int n)
{
    Real h = (B - A) / n;
    Real sum = f(A) + f(B);             // the two ends are counted once

    for (int i = 1; i < n; i++)         // the points inside are counted twice
        sum = sum + 2 * f(A + i * h);

    return h / 2 * sum;
}

Real simpson(int n)
{
    Real h = (B - A) / n;
    Real sum = f(A) + f(B);             // the two ends are counted once

    for (int i = 1; i < n; i++)
    {
        if (i % 2 == 1)                 // odd i: weight 4
            sum = sum + 4 * f(A + i * h);
        else                            // even i: weight 2
            sum = sum + 2 * f(A + i * h);
    }

    return h / 3 * sum;
}
