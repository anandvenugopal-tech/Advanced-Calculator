# Newton–Raphson Method for Root Finding

The Newton–Raphson method is an **iterative numerical algorithm** used to find
an approximate solution (root) of an equation of the form:

f(x) = 0

It is one of the most widely used numerical methods due to its
**fast convergence and high accuracy**.

This method is commonly implemented in:
- scientific calculators
- computer algebra systems
- optimization algorithms

---

## 1. Problem Statement

Given a function `f(x)`, find a value `x = r` such that:

f(r) = 0

In many real-world problems, such equations **cannot be solved analytically**.
The Newton–Raphson method provides an efficient numerical solution.

---

## 2. Fundamental Idea (Geometric Intuition)

The idea of the Newton–Raphson method is based on **tangent lines**.

1. Start with an initial guess `x₀`
2. Draw the tangent to the curve `y = f(x)` at `x₀`
3. The point where the tangent intersects the x-axis is a better approximation
4. Repeat the process until convergence

Each iteration moves closer to the actual root.

---

## 3. Mathematical Formula

Let:
- `xₖ` = current approximation
- `f(x)` = given function
- `f′(x)` = derivative of the function

The update rule is:
xₖ₊₁ = xₖ − f(xₖ) / f′(xₖ)


This formula is applied repeatedly until the value of `x` stabilizes.

---

## 4. Algorithm Description

1. Choose an initial guess `x₀`
2. Evaluate `f(x₀)` and `f′(x₀)`
3. Compute the next approximation:

x_new = x − f(x) / f′(x)

4. Check convergence:
|x_new − x| < ε

5. Update `x = x_new`
6. Repeat until convergence

---

## 5. Convergence Behavior

- The Newton–Raphson method converges **very rapidly**
- Once close to the root, accuracy increases dramatically
- Convergence is usually **quadratic**

This makes it much faster than many other numerical methods.

---

## 6. Worked Example

Find the root of:

f(x) = x² − 5

Initial guess:

x₀ = 2

Derivative:

f′(x) = 2x

Iterations:

x₁ = 2 − (4 − 5) / 4 = 2.25
x₂ = 2.25 − (5.0625 − 5) / 4.5 ≈ 2.2361
x₃ ≈ 2.23607

Result:

√5 ≈ 2.23607


---

## 7. Stopping Criteria

The iteration can be stopped when:
- The change between successive values is small
- The function value is close to zero
- A fixed number of iterations is reached

---

## 8. Pseudocode

Input: function f, derivative f′, initial guess x₀, tolerance ε
Output: approximate root

x = x₀
while |f(x)| > ε:
x = x − f(x) / f′(x)
return x


---

## 9. Computational Efficiency

- Very fast convergence
- Requires fewer iterations
- Each iteration involves function and derivative evaluation

This makes it efficient but slightly more complex than simpler methods.

---

## 10. Numerical Stability

- Requires `f′(x) ≠ 0`
- Poor initial guesses may cause divergence
- Sensitive near points where derivative is small

Proper input validation is required in calculator implementations.

---

## 11. Advantages

- Extremely fast convergence
- High accuracy
- Widely applicable

---

## 12. Limitations

- Requires derivative of the function
- May fail if derivative is zero
- Convergence depends on initial guess

---

## 13. Use in Calculators

Advanced calculators:
- accept a function input
- compute derivatives internally or numerically
- apply Newton–Raphson iterations automatically

This allows accurate root finding with minimal user input.

---

## 14. Summary

The Newton–Raphson method is a powerful numerical technique that
combines geometry and calculus to find roots efficiently.

Its speed and precision make it one of the most important algorithms
in numerical computation and calculator design.


