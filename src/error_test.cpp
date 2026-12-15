// error_test.cpp
// Written by Claude (AI assistant, Anthropic) for a project by Alex Yang
// Date: November 27, 2026
// Description: Checks the error formulas for the left Riemann sum, the
// right Riemann sum, the trapezoid rule and Simpson's rule. The program
// integrates f(x) = 6x^5 + 5x^4 + 4x^3 + 3x^2 + 2x + 1 from 0 to 1 (the
// exact value is 6) with n = 4, 8, ..., 1024 subintervals and prints
// three tables: the errors, the error ratios and the scaled errors.

#include <iostream>
#include <iomanip>
using namespace std;

const double A = 0.0;       // left end of the interval
const double B = 1.0;       // right end of the interval
const double EXACT = 6.0;   // exact value of the integral of f from A to B
const int MAX_N = 1024;     // the largest number of subintervals

double f(double x);
// Returns the value of the function that is integrated.

double leftRiemann(int n);
// Returns the left Riemann sum of f on [A, B] with n subintervals.

double rightRiemann(int n);
// Returns the right Riemann sum of f on [A, B] with n subintervals.

double trapezoid(int n);
// Returns the trapezoid rule for f on [A, B] with n subintervals.

double simpson(int n);
// Returns Simpson's rule for f on [A, B] with n subintervals.
// n must be even.

int main()
{
    // Errors: error = approximation - exact value
    cout << "Errors: approximation - exact value" << endl;
    cout << setw(6) << "n" << setw(14) << "left" << setw(14) << "right"
         << setw(14) << "trapezoid" << setw(14) << "Simpson" << endl;
    cout << scientific << setprecision(4);
    for (int n = 4; n <= MAX_N; n = n * 2)
    {
        cout << setw(6) << n
             << setw(14) << leftRiemann(n) - EXACT
             << setw(14) << rightRiemann(n) - EXACT
             << setw(14) << trapezoid(n) - EXACT
             << setw(14) << simpson(n) - EXACT << endl;
    }

    // Ratios: when n doubles, the error should be divided by 2, 2, 4, 16
    cout << endl << "Ratios: (error with n/2) / (error with n)" << endl;
    cout << setw(6) << "n" << setw(14) << "left" << setw(14) << "right"
         << setw(14) << "trapezoid" << setw(14) << "Simpson" << endl;
    cout << fixed << setprecision(3);
    for (int n = 8; n <= MAX_N; n = n * 2)
    {
        cout << setw(6) << n
             << setw(14) << (leftRiemann(n / 2) - EXACT) / (leftRiemann(n) - EXACT)
             << setw(14) << (rightRiemann(n / 2) - EXACT) / (rightRiemann(n) - EXACT)
             << setw(14) << (trapezoid(n / 2) - EXACT) / (trapezoid(n) - EXACT)
             << setw(14) << (simpson(n / 2) - EXACT) / (simpson(n) - EXACT) << endl;
    }

    // Scaled errors: the error times n, n, n^2, n^4 should approach a
    // constant. dn is a double because n * n * n * n is too large for an int.
    cout << endl << "Scaled errors: error times n, n, n^2, n^4" << endl;
    cout << setw(6) << "n" << setw(14) << "left" << setw(14) << "right"
         << setw(14) << "trapezoid" << setw(14) << "Simpson" << endl;
    cout << fixed << setprecision(4);
    for (int n = 4; n <= MAX_N; n = n * 2)
    {
        double dn = n;
        cout << setw(6) << n
             << setw(14) << (leftRiemann(n) - EXACT) * dn
             << setw(14) << (rightRiemann(n) - EXACT) * dn
             << setw(14) << (trapezoid(n) - EXACT) * dn * dn
             << setw(14) << (simpson(n) - EXACT) * dn * dn * dn * dn << endl;
    }

    return 0;
}

double f(double x)
{
    return 6*x*x*x*x*x + 5*x*x*x*x + 4*x*x*x + 3*x*x + 2*x + 1;
}

double leftRiemann(int n)
{
    double h = (B - A) / n;             // width of one subinterval
    double sum = 0;

    for (int i = 0; i < n; i++)         // x_0, x_1, ..., x_(n-1)
        sum = sum + f(A + i * h);

    return h * sum;
}

double rightRiemann(int n)
{
    double h = (B - A) / n;
    double sum = 0;

    for (int i = 1; i <= n; i++)        // x_1, x_2, ..., x_n
        sum = sum + f(A + i * h);

    return h * sum;
}

double trapezoid(int n)
{
    double h = (B - A) / n;
    double sum = f(A) + f(B);           // the two ends are counted once

    for (int i = 1; i < n; i++)         // the points inside are counted twice
        sum = sum + 2 * f(A + i * h);

    return h / 2 * sum;
}

double simpson(int n)
{
    double h = (B - A) / n;
    double sum = f(A) + f(B);           // the two ends are counted once

    for (int i = 1; i < n; i++)
    {
        if (i % 2 == 1)                 // odd i: weight 4
            sum = sum + 4 * f(A + i * h);
        else                            // even i: weight 2
            sum = sum + 2 * f(A + i * h);
    }

    return h / 3 * sum;
}
