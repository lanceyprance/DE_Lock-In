# Mock Final 4

**The new layout:** a classmate says the lecturer described this year's paper as **5 questions: 1 on combinational logic (such as multiplexers), the rest on sequential logic.** This mock follows that layout. The 2023 paper had 4 questions, so treat the layout as likely, not certain.

**2 hours. Answer all five questions, 20 marks each.** About 24 minutes per question.

Calculator allowed. No formula sheet. Every answer was checked in Python (`tools/check_mocks.py`).

Timed, closed book.

---

## Questions

### Q1. Multiplexers — 20 marks

(a) Implement F(A, B, C, D) = Σm(1, 2, 6, 7, 9, 10, 12, 13) with one **8-to-1 multiplexer**. Use A, B, C as the select lines. Give the value on each data input I₀ to I₇. (8 marks)

(b) Implement G(X, Y, Z) = Σm(0, 3, 5, 6) with one **4-to-1 multiplexer**, using X and Y as the select lines. What function is G? (6 marks)

(c) Show how to build an 8-to-1 multiplexer from 4-to-1 and 2-to-1 multiplexers. (6 marks)

---

### Q2. Synchronous counter — 20 marks

(a) Design a synchronous counter with **T flip-flops** A, B, C that goes 000 → 011 → 110 → 101 → back to 000. Treat the unused states as don't cares. Give the state table and the T equations. (10 marks)

(b) Check every unused state. Does the counter self-start? If not, fix the design and give the new equations. (10 marks)

---

### Q3. Moore sequence detector — 20 marks

Design a **Moore** machine with one input X and one output Z. Z = 1 when the last three inputs were **110**. Overlapping is allowed. Use **D** flip-flops.

Give the state diagram, the state table with the state assignment, the D equations, the output equation, and the output for the input 0110110. (20 marks)

---

### Q4. Asynchronous circuit — 20 marks

An asynchronous circuit has inputs A, B, one internal state y, and output z:

Y = AB' + B'y'

z = Ay

(a) Derive the transition table and circle the stable states. (8 marks)

(b) Obtain the flow table, with the output. (4 marks)

(c) Is there a stability issue? Where? The circuit is stable with AB = 10. Then A goes to 0. What happens? (8 marks)

---

### Q5. Analysis, Johnson counter and shift register — 20 marks

(a) Two JK flip-flops A and B, one input x:

J_A = Bx, K_A = x', J_B = x, K_B = A.

Derive the state table and describe what the circuit does for x = 1 and for x = 0. (10 marks)

(b) Give the state sequence of a 4-bit Johnson counter (A B C E) starting from 0000. Which 2-input AND gate decodes the state 1100? (5 marks)

(c) A 4-bit right-shift register holds 1010. The serial input gets 0, then 1, then 1. Give the contents after each clock. (5 marks)

---

## Answers

<details><summary>Q1 answers</summary>

**(a)** Each pair of rows (D = 0, D = 1) with the same ABC gives one data input: 0, 1, D or D' (Topic 12 Rule 37).

| A B C | rows | F | Input |
|---|---|---|---|
| 000 | 0, 1 | 0, 1 | I₀ = **D** |
| 001 | 2, 3 | 1, 0 | I₁ = **D'** |
| 010 | 4, 5 | 0, 0 | I₂ = **0** |
| 011 | 6, 7 | 1, 1 | I₃ = **1** |
| 100 | 8, 9 | 0, 1 | I₄ = **D** |
| 101 | 10, 11 | 1, 0 | I₅ = **D'** |
| 110 | 12, 13 | 1, 1 | I₆ = **1** |
| 111 | 14, 15 | 0, 0 | I₇ = **0** |

From: Topic 12 Rule 37

<br>

**(b)** Pairs by XY, with Z as the data variable:

| X Y | rows | G | Input |
|---|---|---|---|
| 00 | 0, 1 | 1, 0 | I₀ = **Z'** |
| 01 | 2, 3 | 0, 1 | I₁ = **Z** |
| 10 | 4, 5 | 0, 1 | I₂ = **Z** |
| 11 | 6, 7 | 1, 0 | I₃ = **Z'** |

G = 1 when an **even** number of inputs are 1. **G = (X ⊕ Y ⊕ Z)'**, the even-parity (XNOR) function.

From: Topic 12 Rule 37

<br>

**(c)** Two 4-to-1 muxes: the first takes I₀ to I₃, the second I₄ to I₇. Both use the two low select lines S₁ S₀.

Their two outputs go into a **2-to-1 mux** whose select is the top line S₂. S₂ = 0 passes the first, S₂ = 1 the second.

From: Topic 12 §4

</details>

<details><summary>Q2 answers</summary>

**(a)** T = 1 where the bit changes. Unused: 001, 010, 100, 111 (x).

| A B C | next | T_A T_B T_C |
|---|---|---|
| 000 | 011 | 0 1 1 |
| 011 | 110 | 1 0 1 |
| 110 | 101 | 0 1 1 |
| 101 | 000 | 1 0 1 |

**T_A = C. T_B = C'. T_C = 1.**

From: Topic 16 Rule 46

<br>

**(b)** Put each unused state into the equations:

001 → T = 1 0 1 → **100**

100 → T = 0 1 1 → **111**

111 → T = 1 0 1 → **010**

010 → T = 0 1 1 → **001**

They form their **own loop**: 001 → 100 → 111 → 010 → 001. It **never** reaches the count. **Not self-starting.**

<br>

**Fix:** give one unused state a real next state. Send **001 → 101** (in the count). Then T_C must be 0 for 001, so 001 is no longer a don't care for T_C:

**T_A = C. T_B = C'. T_C = A + B + C'.**

Check: 001 → 101 ✓. 010 → 001 → 101 ✓. 100 → 111 → 010 → 001 → 101 ✓. Every unused state now reaches the count.

From: Topic 16 §5, Topic 16 Rule 46

</details>

<details><summary>Q3 answers</summary>

**States** (Moore: output inside the circle):

S0 = nothing (00, Z = 0). S1 = seen 1 (01, Z = 0). S2 = seen 11 (10, Z = 0). S3 = seen 110 (11, **Z = 1**).

**Arrows:**

S0: 0 → S0, 1 → S1.

S1: 0 → S0, 1 → S2.

S2: 0 → **S3**, 1 → S2 (111 still ends in 11).

S3: 0 → S0, 1 → S1.

<br>

| Q1 Q0 | X | next = D1 D0 |
|---|---|---|
| 00 | 0 | 00 |
| 00 | 1 | 01 |
| 01 | 0 | 00 |
| 01 | 1 | 10 |
| 10 | 0 | 11 |
| 10 | 1 | 10 |
| 11 | 0 | 00 |
| 11 | 1 | 01 |

<br>

**D1 = Q1Q0' + Q1'Q0X**

**D0 = Q1'Q0'X + Q1Q0'X' + Q1Q0X**

**Z = Q1Q0**

<br>

**Input 0110110:**

| X | 0 | 1 | 1 | 0 | 1 | 1 | 0 |
|---|---|---|---|---|---|---|---|
| Z | 0 | 0 | 0 | **1** | 0 | 0 | **1** |

(Moore: Z = 1 in the clock period after the 0 that completes 110.)

From: Topic 15 §9, Topic 15 Rule 45

</details>

<details><summary>Q4 answers</summary>

**(a)**

| y \ AB | 00 | 01 | 11 | 10 |
|---|---|---|---|---|
| **0** | 1 | (0) | (0) | 1 |
| **1** | 0 | 0 | 0 | (1) |

From: Topic 21 Rule 55

<br>

**(b)** a = (y = 0), b = (y = 1). "next state, z" with z = Ay:

| \ AB | 00 | 01 | 11 | 10 |
|---|---|---|---|---|
| **a** | b, 0 | (a), 0 | (a), 0 | b, 0 |
| **b** | a, 0 | a, 0 | a, 1 | (b), 1 |

From: Topic 21 §4

<br>

**(c)** **Yes.** Column **AB = 00** has no stable state: y = 0 → Y = 1, y = 1 → Y = 0.

Stable in b with AB = 10. A goes to 0 → AB = 00 → Y = y' → it **oscillates** between a and b for as long as AB = 00. The period is twice the loop delay.

From: Topic 21 Rule 56

</details>

<details><summary>Q5 answers</summary>

**(a)**

| A B | x | J_A K_A | J_B K_B | next |
|---|---|---|---|---|
| 00 | 0 | 0 1 | 0 0 | 00 |
| 00 | 1 | 0 0 | 1 0 | 01 |
| 01 | 0 | 0 1 | 0 0 | 01 |
| 01 | 1 | 1 0 | 1 0 | 11 |
| 10 | 0 | 0 1 | 0 1 | 00 |
| 10 | 1 | 0 0 | 1 1 | 11 |
| 11 | 0 | 0 1 | 0 1 | 00 |
| 11 | 1 | 1 0 | 1 1 | 10 |

**x = 1:** 00 → 01 → 11 → 10 → 11 → 10 ... It climbs to 11, then **swaps between 11 and 10**.

**x = 0:** A is reset every clock. 10 and 11 go to **00**. 00 and 01 stay put.

From: Topic 14 Rule 41

<br>

**(b)** 0000 → 1000 → 1100 → 1110 → 1111 → 0111 → 0011 → 0001 → 0000 (8 states).

1100 is decoded by **BC'** (B = 1, C = 0 is the edge between the 1s and the 0s).

From: Topic 18 Rule 51

<br>

**(c)** The new bit enters on the left:

1010 → **0101** → **1010** → **1101**

From: Topic 17 Rule 50

</details>
