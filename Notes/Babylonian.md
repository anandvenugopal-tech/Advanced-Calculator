# Babylonian Method for Square Root Calculation

The Babylonian method is an **iterative numerical algorithm** used to compute
the square root of a positive number.  
It is one of the **oldest known algorithms**, originating in ancient Babylon,
and is still used today due to its **simplicity, speed, and accuracy**.

Modern calculators and computer systems use methods derived from this algorithm.

---

## 1. Problem Statement

Given a positive number `N`, compute:

√N

Exact computation is often not possible using basic arithmetic alone.
The Babylonian method provides an efficient **approximation**.

---

## 2. Historical Background

The Babylonian method dates back to **1800–1600 BCE**.
Clay tablets show that Babylonians computed square roots with
remarkable accuracy using iterative refinement.

This makes it one of the earliest examples of **numerical analysis**.

---

## 3. Core Idea (Intuition)

Suppose we guess a number `x` as √N.

- If `x` is **too large**, then `N / x` is **too small**
- If `x` is **too small**, then `N / x` is **too large**

By **averaging** `x` and `N/x`, we obtain a better approximation.

---

## 4. Mathematical Formulation

Let:
- `N` be the number whose square root we want
- `xₖ` be the approximation at iteration `k`

The update rule is:

xₖ₊₁ = ( xₖ + N / xₖ ) / 2


This formula is applied repeatedly until convergence.

---

## 5. Algorithm Description

1. Choose an initial approximation `x₀ > 0`
2. Compute the next approximation:
x_new = (x + N/x) / 2
3. Check for convergence:
|x_new − x| < ε
4. Update `x = x_new`
5. Repeat until convergence is achieved

---

## 6. Convergence Properties

- The Babylonian method converges **very rapidly**
- Each iteration significantly reduces the error
- Only a few iterations are required for high accuracy

This makes it ideal for real-time numerical computation.

---

## 7. Worked Example

Find √25.

Initial guess:
x₀ = 6


Iterations:

x₁ = (6 + 25/6) / 2 ≈ 5.0833
x₂ = (5.0833 + 25/5.0833) / 2 ≈ 5.0007
x₃ ≈ 5.0000

Result:

√25 = 5


---

## 8. Stopping Criterion

The iteration is stopped when one of the following is satisfied:
- The difference between successive approximations is small
- The square of the approximation is sufficiently close to `N`
- A fixed number of iterations is reached

---

## 9. Pseudocode

Input: N, tolerance ε
Output: approximate value of √N

x = initial_guess
while |x*x − N| > ε:
x = (x + N/x) / 2
return x


---

## 10. Computational Efficiency

- Uses only addition, division, and averaging
- Requires very little memory
- Suitable for hardware and software calculators

---

## 11. Numerical Stability

- Stable for all positive values of `N`
- Requires `x ≠ 0`
- Does not suffer from oscillations

---

## 12. Advantages

- Simple to implement
- Fast convergence
- High accuracy
- Low computational cost

---

## 13. Limitations

- Works only for square roots
- Cannot compute roots of negative numbers in real arithmetic
- Requires an initial approximation

---

## 14. Summary

The Babylonian method is a powerful example of how
**simple iterative rules can produce highly accurate results**.

Its historical significance, computational efficiency, and ease of
implementation make it an ideal choice for **advanced calculator systems**.



