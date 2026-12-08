# Mock Final 6: the other prediction

**The second-best guess at today's paper.** Same layout as Mock 5, but with **the other versions** of every repeat:
- an 8-to-1 mux and a 4-to-1 mux with external gates, instead of decoders,
- a ripple countdown with **negative-edge D** flip-flops (2023 style),
- a hazard-free design that needs **two** extra terms,
- a **Mealy** detector with **JK** flip-flops,
- a **two-mode** machine with **T** flip-flops (2023 style),
- an asynchronous circuit with **two state variables** and a **race** (2018 style),
- a **ROM** implementation (2019 style).

**2 hours. Answer all five questions. All questions carry equal marks (20 each).** The % next to each part is its share of that question.

Calculator allowed. No formula sheet. Every answer was checked in Python (`tools/check_mocks.py`).

---

## Questions

### Q1. Multiplexers — 20 marks

A combinational circuit is defined by F(A, B, C, D) = Σm(0, 2, 3, 7, 8, 10, 11, 15).

(a) Simplify F using a Karnaugh map, as a minimum sum of products and as a minimum product of sums. (30%)

(b) Implement F using one **8-to-1 multiplexer**, with A, B, C as the select lines. (25%)

(c) Implement F using one **4-to-1 multiplexer**, with A and B as the select lines, and external gates. What do you notice about A? (25%)

(d) Implement the minimum SOP using NAND gates only. (20%)

---

### Q2. Ripple counter and hazards — 20 marks

(a) Draw the logic diagram of a three-bit binary ripple **countdown** counter using **negative-edge-triggered D** flip-flops. Sketch the timing diagram. The clock is 1.2 MHz: give the frequency at each output. (50%)

(b) What is the difference between a static hazard and a dynamic hazard? A logic circuit is defined by F = A'C'D + BC + AB'D'. Find a minimised sum of products for F that does not possess static-1 hazards. (50%)

---

### Q3. Mealy machine — 20 marks

(a) Briefly explain the difference between Moore and Mealy finite state machines. (20%)

(b) Use **JK** flip-flops to design a one-input, one-output synchronous **Mealy** machine that detects the sequence **1011**. The output is 1 when the last bit of the sequence arrives. Overlapping sequences produce a 1. Give the state diagram, state table, JK equations, output equation and logic diagram. Give the output for the input 1011011. (80%)

---

### Q4. Two-mode T flip-flop state machine — 20 marks

(a) Use **T** flip-flops and external gates to design a 3-bit synchronous state machine A B C with two modes of operation depending on its initial state:

| Mode 1 | Mode 2 |
|---|---|
| Initial state 000. It cycles 000 → 001 → 011 → 010 → 110 → back to 000. | Initial state 100. It cycles 100 → 111 → 101 → back to 100. |

Both modes must be operated by **one** circuit block. Give the state table, the T equations and the logic diagram. (80%)

(b) Can the circuit ever move from Mode 2 to Mode 1? How would you make sure it starts in Mode 1 at power-up? (20%)

---

### Q5. Asynchronous circuit and ROM — 20 marks

(a) An asynchronous sequential circuit has one external input x, two internal states y₁ and y₂, and one output z:

Y₁ = xy₂ + x'y₁

Y₂ = x + y₁y₂'

z = y₁

(i) Derive the transition table and show it on a Karnaugh map.

(ii) Obtain a flow table for the circuit.

(iii) Is there a stability issue? Is there a race? If so, is it critical? (60%)

(b) Implement these two functions with an **8 × 2 ROM**. Give the ROM table and the contents at addresses 4 and 7. What well-known circuit is this? (40%)

F₁(x, y, z) = Σm(1, 2, 4, 7)

F₂(x, y, z) = Σm(3, 5, 6, 7)

---

## Answers

<details><summary>Q1 answers</summary>

**(a)**

| AB \ CD | 00 | 01 | 11 | 10 |
|---|---|---|---|---|
| **00** | 1 | 0 | 1 | 1 |
| **01** | 0 | 0 | 1 | 0 |
| **11** | 0 | 0 | 1 | 0 |
| **10** | 1 | 0 | 1 | 1 |

SOP groups:
- the 4 corners 0, 2, 8, 10 → **B'D'**
- the column 3, 7, 11, 15 → **CD**

**F = B'D' + CD**

POS groups (the 0s):
- column CD = 01 (cells 1, 5, 9, 13) → **(C + D')**
- cells 4, 6, 12, 14 (B = 1, D = 0) → **(B' + D)**

**F = (C + D')(B' + D)**

From: Topic 8 §4, Topic 8 §8, Topic 8 Rule 23

<br>

**(b)** A, B, C pick the row pair. D decides inside each pair (Topic 12 Rule 37).

| A B C | rows | F | Input |
|---|---|---|---|
| 000 | 0, 1 | 1, 0 | I₀ = **D'** |
| 001 | 2, 3 | 1, 1 | I₁ = **1** |
| 010 | 4, 5 | 0, 0 | I₂ = **0** |
| 011 | 6, 7 | 0, 1 | I₃ = **D** |
| 100 | 8, 9 | 1, 0 | I₄ = **D'** |
| 101 | 10, 11 | 1, 1 | I₅ = **1** |
| 110 | 12, 13 | 0, 0 | I₆ = **0** |
| 111 | 14, 15 | 0, 1 | I₇ = **D** |

From: Topic 12 Rule 37

<br>

**(c)** A, B pick a row of the K-map. Each input is a function of C, D:

| A B | cells (CD = 00, 01, 11, 10) | Input |
|---|---|---|
| 00 | 1, 0, 1, 1 | I₀ = **C + D'** |
| 01 | 0, 0, 1, 0 | I₁ = **CD** |
| 10 | 1, 0, 1, 1 | I₂ = **C + D'** |
| 11 | 0, 0, 1, 0 | I₃ = **CD** |

External gates: one OR (C + D'), one AND (CD), one NOT (D').

**A makes no difference:** I₀ = I₂ and I₁ = I₃. F doesn't depend on A at all. That's why A isn't in B'D' + CD either.

From: Topic 12 §6, Topic 12 Rule 37

<br>

**(d)** Double-complement the SOP:

**F = ((B'D')' · (CD)')'**

- First level: NAND(B', D') and NAND(C, D).
- Second level: one NAND of those two.
- B' and D' come from NANDs with both inputs tied together.

From: Topic 9 §5, Topic 9 Rule 26

</details>

<details><summary>Q2 answers</summary>

**(a)** Three negative-edge D flip-flops, each with **D = Q'** (so it toggles):
- FF0 is clocked by **CLK**.
- FF1 is clocked by **Q₀'**.
- FF2 is clocked by **Q₁'**.
- Draw the **triangle with a bubble** on each clock input: negative edge.

**How it works:** each stage toggles when the one before it goes **0 → 1** (its Q' falls 1 → 0). That's a **borrow**, so it counts **down**:

000 → 111 → 110 → 101 → 100 → 011 → 010 → 001 → 000

Timing diagram (1 at the top):
- Q₀ flips on every **falling** clock edge.
- Q₁ flips every time Q₀ goes **up**.
- Q₂ flips every time Q₁ goes **up**.

Frequencies: Q₀ = **600 kHz**, Q₁ = **300 kHz**, Q₂ = **150 kHz**.

From: Topic 16 §6, Topic 16 §8, Topic 16 Rule 47, Topic 16 Equation 48

<br>

**(b)** **Static hazard:** the output should not change, but glitches once (1 → 0 → 1). **Dynamic hazard:** the output should change once, but changes 3 or more times (1 → 0 → 1 → 0).

F = Σm(1, 5, 6, 7, 8, 10, 14, 15).

| AB \ CD | 00 | 01 | 11 | 10 |
|---|---|---|---|---|
| **00** | 0 | 1 | 0 | 0 |
| **01** | 0 | 1 | 1 | 1 |
| **11** | 0 | 0 | 1 | 1 |
| **10** | 1 | 0 | 0 | 1 |

The minimum SOP is A'C'D + BC + AB'D' (it's already minimal). It has **two** hazards:

| Hazard | Cells | Change | Cover |
|---|---|---|---|
| A'C'D and BC | 5–7 | C changes, A = 0, B = 1, D = 1 | **A'BD** |
| BC and AB'D' | 10–14 | B changes, A = 1, C = 1, D = 0 | **ACD'** |

**F = A'C'D + BC + AB'D' + A'BD + ACD'**

From: Topic 22 §1, Topic 22 §4, Topic 22 Rule 57

</details>

<details><summary>Q3 answers</summary>

**(a)** **Moore:** the output depends only on the **present state**. It's written inside the state circle (S/z). **Mealy:** the output depends on the **state and the input**. It's written on the arrow (x/z). A Mealy machine usually needs **one state fewer** and reacts in the same clock cycle.

From: Topic 15 §1, Topic 15 Rule 45

<br>

**(b)** 4 states → **2 flip-flops** (Q₁ Q₀):

| State | Means | Code |
|---|---|---|
| S0 | nothing useful | 00 |
| S1 | seen 1 | 01 |
| S2 | seen 10 | 10 |
| S3 | seen 101 | 11 |

State diagram (next state / output):

| State | x = 0 | x = 1 | Why |
|---|---|---|---|
| S0 | S0 / 0 | S1 / 0 | |
| S1 | S2 / 0 | S1 / 0 | 11 still ends in 1 |
| S2 | S0 / 0 | S3 / 0 | 100 is no use |
| S3 | S2 / 0 | **S1 / 1** | 1010 ends in 10. **1011 found**, and it ends in 1 |

JK excitation: 0→0 = 0x, 0→1 = 1x, 1→0 = x1, 1→1 = x0.

| Q₁Q₀ x | next | J₁ K₁ | J₀ K₀ | z |
|---|---|---|---|---|
| 00 0 | 00 | 0 x | 0 x | 0 |
| 00 1 | 01 | 0 x | 1 x | 0 |
| 01 0 | 10 | 1 x | x 1 | 0 |
| 01 1 | 01 | 0 x | x 0 | 0 |
| 10 0 | 00 | x 1 | 0 x | 0 |
| 10 1 | 11 | x 0 | 1 x | 0 |
| 11 0 | 10 | x 0 | x 1 | 0 |
| 11 1 | 01 | x 1 | x 0 | 1 |

K-maps give:

**J₁ = Q₀x', K₁ = Q₀x + Q₀'x'** (that's (Q₀ ⊕ x)', an XNOR)

**J₀ = x, K₀ = x'**

**z = xQ₁Q₀**

All 4 codes are used, so there are no unused states.

**Logic diagram:** 2 JK flip-flops, one clock. One AND for J₁, an XNOR for K₁, J₀ straight from x, K₀ from x', a 3-input AND for z.

**Input 1011011 → output 0001001** ✓ (the second 1011 overlaps the first).

From: Topic 15 §3, Topic 15 §6, Topic 15 Rule 43, Topic 15 Rule 44

</details>

<details><summary>Q4 answers</summary>

**(a)** All 8 codes are used, so there are **no don't cares**. T = present ⊕ next:

| ABC | next | T_A T_B T_C |
|---|---|---|
| 000 | 001 | 0 0 1 |
| 001 | 011 | 0 1 0 |
| 011 | 010 | 0 0 1 |
| 010 | 110 | 1 0 0 |
| 110 | 000 | 1 1 0 |
| 100 | 111 | 0 1 1 |
| 111 | 101 | 0 1 0 |
| 101 | 100 | 0 0 1 |

K-maps:

**T_A = BC'** (cells 2, 6)

**T_B = AB + AC' + A'B'C** (cells 1, 4, 6, 7)

**T_C = B'C' + AB' + A'BC** (cells 0, 3, 4, 5)

**Logic diagram:** 3 T flip-flops, one common clock, the gates for each T. One circuit block for both modes.

From: Topic 15 §12, Topic 15 Rule 43, Topic 15 Rule 44

<br>

**(b)** **No.** Every Mode 2 state goes to another Mode 2 state, so it stays in Mode 2 forever. The two cycles never meet.

**Fix:** use the flip-flops' asynchronous **reset (clear)** at power-up to force 000. Then it starts in Mode 1.

From: Topic 15 §12, Topic 18 §5

</details>

<details><summary>Q5 answers</summary>

**(a)(i)** Put each y₁y₂ and x into the equations. Circle where Y₁Y₂ = y₁y₂.

| y₁y₂ \ x | 0 | 1 |
|---|---|---|
| **00** | (00) | 01 |
| **01** | 00 | 11 |
| **11** | 10 | (11) |
| **10** | 11 | 01 |

**(ii)** a = 00, b = 01, c = 11, d = 10. "next state, z" with z = y₁:

| \ x | 0 | 1 |
|---|---|---|
| **a** | (a), 0 | b, 0 |
| **b** | a, 0 | c, 0 |
| **c** | d, 1 | (c), 1 |
| **d** | c, 1 | b, 1 |

**(iii)** Stable states: **a** with x = 0, **c** with x = 1.

**Stability issue: yes, in column x = 0.**
- Stable in c (x = 1), then x goes to 0: c → d → c → d …
- c and d **oscillate**. They never reach a, the stable state of that column.
- So z = y₁ stays 1, but y₂ keeps switching.

**Race: yes, in column x = 1 from d.** d = 10 must go to b = 01. **Both** bits change.
- If y₁ changes first: 10 → 00 (a) → 01 (b) → 11 (c), stable.
- If y₂ changes first: 10 → 11 (c), stable.
- Both end in **c**, so it's a **noncritical race**.

From: Topic 21 §4, Topic 21 §6, Topic 21 §7, Topic 21 Rule 55, Topic 21 Rule 56

<br>

**(b)** 8 words → **3 address lines** (x, y, z) into a **3 × 8 decoder**. 2 bits per word → **2 OR gates**. Each OR gate connects to the decoder outputs of its minterms.

| Address x y z | F₁ | F₂ |
|---|---|---|
| 000 | 0 | 0 |
| 001 | 1 | 0 |
| 010 | 1 | 0 |
| 011 | 0 | 1 |
| 100 | 1 | 0 |
| 101 | 0 | 1 |
| 110 | 0 | 1 |
| 111 | 1 | 1 |

Address 4 (100): **F₁F₂ = 10**. Address 7 (111): **F₁F₂ = 11**.

It's a **full adder**: F₁ = x ⊕ y ⊕ z is the **sum**, F₂ is the **carry**.

From: Topic 20 §1, Topic 20 §2, Topic 19 §8, Topic 10 §4

</details>
