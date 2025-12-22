# Squaring and Halving Method for Logarithm Computation

The squaring and halving method is a **numerical technique** used to compute
logarithms using only **basic arithmetic operations** such as multiplication,
division, and comparison.

This method was widely used in:
- early calculators
- logarithmic tables
- low-level numerical systems

It is especially important from a **historical and algorithmic perspective**,
showing how logarithms can be computed without built-in log functions.

---

## 1. Problem Statement

Given a positive number `N`, compute:

log(N)

using **iterative arithmetic operations**, without directly using logarithmic
or exponential functions.

Exact computation of logarithms is difficult on basic hardware, so
approximation methods are required.

---

## 2. Mathematical Background

The method relies on fundamental logarithmic identities:

log(a · b) = log(a) + log(b)
log(a²) = 2 log(a)
log(√a) = ½ log(a)


These identities allow us to manipulate numbers using **squaring and halving**
while keeping track of logarithmic values.

---

## 3. Core Idea (Intuition)

The main idea is to repeatedly transform the given number until it approaches
a **known reference value**, usually 1.

- Squaring a number **doubles** its logarithm
- Taking a square root **halves** its logarithm

By tracking these transformations, we can approximate the logarithm of the
original number.

---

## 4. Reference Normalization

To simplify computation:
- The number `N` is scaled to lie within a convenient range
- Typically, values close to 1 are preferred

This makes convergence easier and improves numerical stability.

---

## 5. Algorithm Description

Let:
- `N` be the input number
- `L` be the accumulated logarithm value (initially 0)
- `b` be the base of the logarithm (commonly 2 or 10)

### Steps:

1. Normalize `N` to a manageable range
2. If `N > 1`, repeatedly:
   - take square root of `N`
   - add corresponding fraction to `L`
3. If `N < 1`, repeatedly:
   - square `N`
   - subtract corresponding fraction from `L`
4. Continue until `N` is sufficiently close to 1
5. The accumulated value `L` is the approximate logarithm

---

## 6. Binary Logarithm (log₂) Interpretation

This method is particularly intuitive for base 2 logarithms.

- Squaring → add 1 to exponent
- Square root → subtract 1 from exponent

By breaking the exponent into fractional powers of 2, the logarithm is built
bit by bit.

---

## 7. Worked Example

Compute:

log₂(5)

We know:

2² = 4
2³ = 8

So:

log₂(5) is between 2 and 3


We repeatedly square or take square roots of 5 while tracking how close the
result is to 1, accumulating fractional contributions to the logarithm.

After several iterations, we obtain:

log₂(5) ≈ 2.3219


---

## 8. Stopping Criteria

The iteration is stopped when:
- `N` becomes sufficiently close to 1
- the change in accumulated logarithm is below a tolerance
- a fixed number of iterations is reached

---

## 9. Pseudocode

Input: N, base b, tolerance ε
Output: approximate log_b(N)

L = 0
factor = 1

while |N − 1| > ε:
if N > 1:
N = sqrt(N)
L = L + factor
else:
N = N * N
L = L - factor
factor = factor / 2

return L


---

## 10. Computational Characteristics

- Uses only multiplication and square root
- No need for transcendental functions
- Suitable for hardware with limited instruction sets

---

## 11. Numerical Stability

- Stable for positive values of `N`
- Requires careful handling of floating-point precision
- Accuracy improves with more iterations

---

## 12. Advantages

- Simple arithmetic operations
- No calculus required
- Educationally valuable
- Suitable for early calculators

---

## 13. Limitations

- Slower convergence compared to modern methods
- Requires many iterations for high precision
- Not efficient for large-scale computation

---

## 14. Use in Calculator Design

Early calculators used this method because:
- hardware support was limited
- memory was expensive
- multiplication was faster than transcendental computation

Modern calculators use faster algorithms, but the principle remains important.

---

## 15. Summary

The squaring and halving method demonstrates that logarithms can be computed
using **iterative numerical transformations**.

It highlights:
- the power of logarithmic identities
- the importance of approximation techniques
- the historical evolution of computational mathematics

This method forms an essential part of understanding **how calculators
compute logarithms internally**.

