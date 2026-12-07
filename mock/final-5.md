# Mock Final 5: the prediction

**This is my best guess at tomorrow's paper.**

It copies:
- **the lecturer's layout:** 5 questions. 1 combinational (such as multiplexers), 4 sequential.
- **the style of the 2018 and 2019 papers** (same lecturer, same 5-question layout): the same wording, the % on each part, "show the design procedure".
- **every repeat** from 2018, 2019 and 2023:
  - active-low decoders,
  - a ripple countdown counter,
  - a hazard-free design,
  - a sequence detector in **one** circuit block,
  - a synchronous counter with unused states,
  - an asynchronous circuit with a stability question,
  - static vs dynamic memory.

**2 hours. Answer all five questions. All questions carry equal marks (20 each).** The % next to each part is its share of that question.

Calculator allowed. No formula sheet. Every answer was checked in Python (`tools/check_mocks.py`).

Do it **timed and closed book**. About 24 minutes a question.

---

## Questions

### Q1. Multiplexers and decoders — 20 marks

A combinational circuit is defined by F(x, y, z) = x'y' + xz' + x'yz.

(a) Express F as a sum of minterms and as a product of maxterms, using shorthand format. (20%)

(b) Simplify F using a Karnaugh map. (20%)

(c) Implement F using one **4-to-1 multiplexer**, with x and y as the select lines, and a NOT gate if needed. (25%)

(d) Implement F using two **2-to-4 active-low decoders** and external gates. Show the design procedure and sketch the logic diagram. (35%)

---

### Q2. Ripple counter and hazards — 20 marks

(a) Draw the logic diagram of a three-bit binary ripple **countdown** counter using **positive-edge-triggered JK** flip-flops. Briefly explain how it works and sketch the timing diagram. The clock is 2 MHz: give the frequency at each output. (50%)

(b) A logic circuit is defined by F = A'D' + BD + ACD.

(i) Find a minimised sum of products for F that does not possess static-1 hazards.

(ii) Find a minimised product of sums for F that does not possess static-0 hazards. (50%)

---

### Q3. Two-sequence Moore detector — 20 marks

Design a one-input, one-output synchronous binary **Moore** machine that detects two 3-bit sequences, **110** and **011** (left-hand bit first):

1) If no sequence is detected, the output is 00.
2) If 110 is detected, the output is 10.
3) If 011 is detected, the output is 01.
4) Both sequences must be detected by **ONE** circuit block. Two separate circuits will NOT receive marks.
5) Overlapping sequences should be detected.
6) Use **T** flip-flops, with a minimum number of flip-flops and external gates.

Give the design procedure: state diagram, state table, binary representation, simplification and logic circuit diagram. (100%)

---

### Q4. Synchronous counter and Johnson counter — 20 marks

(a) Use **JK** flip-flops A, B, C to design a synchronous counter that goes 000 → 010 → 011 → 101 → 110 → back to 000. Give the state table, the J and K equations, and the logic diagram. Check whether the counter is self-starting. (70%)

(b) Give the state sequence of a 3-bit **Johnson** counter (A B C, shifting right) starting from 000. How many states does it have? Give the 2-input AND gate that decodes each state. (30%)

---

### Q5. Asynchronous circuit and memory — 20 marks

(a) An asynchronous sequential circuit has two external inputs A and B, one internal state y and one output z:

Y = AB' + A'y + By'

z = Ay

(i) Derive the transition table and show it on a Karnaugh map.

(ii) Obtain a flow table for the circuit.

(iii) Check whether there is a stability issue in this circuit. If there is, explain where. Describe what the circuit does. (60%)

(b) Explain the difference between static memory and dynamic memory. (40%)

---

## Answers

<details><summary>Q1 answers</summary>

**(a)** Expand each term:
- x'y' → 000, 001 → m₀, m₁
- xz' → 100, 110 → m₄, m₆
- x'yz → 011 → m₃

**F = Σm(0, 1, 3, 4, 6)**

**F = ΠM(2, 5, 7)**

From: Topic 7 §4, Topic 7 §6, Topic 7 Rule 20

<br>

**(b)**

| x \ yz | 00 | 01 | 11 | 10 |
|---|---|---|---|---|
| **0** | 1 | 1 | 1 | 0 |
| **1** | 1 | 0 | 0 | 1 |

Groups:
- cells 1, 3 → **x'z**
- cells 4, 6 (wrap round) → **xz'**
- cell 0 pairs with 1 → **x'y'**, or with 4 → **y'z'**

**F = x'y' + x'z + xz'** (or x'z + xz' + y'z', which is just as good).

Note x'z + xz' = x ⊕ z.

From: Topic 8 §3, Topic 8 Rule 21

<br>

**(c)** x, y pick the row pair. z decides inside each pair (Topic 12 Rule 37).

| x y | rows | F | Input |
|---|---|---|---|
| 00 | 0, 1 | 1, 1 | I₀ = **1** |
| 01 | 2, 3 | 0, 1 | I₁ = **z** |
| 10 | 4, 5 | 1, 0 | I₂ = **z'** |
| 11 | 6, 7 | 1, 0 | I₃ = **z'** |

One NOT gate makes z'.

From: Topic 12 Rule 37

<br>

**(d)** Make a 3-to-8 decoder from the two 2-to-4 active-low decoders:
- y and z go to the inputs of **both** decoders.
- Decoder 0: enable = **x** (on when x = 0) → outputs m₀' to m₃'.
- Decoder 1: enable = **x'** (on when x = 1, one NOT gate) → outputs m₄' to m₇'.

The selected output goes **low**.

**Way 1, NAND the minterms:**

**F = NAND(D0 out 0, D0 out 1, D0 out 3, D1 out 0, D1 out 2)** = m₀ + m₁ + m₃ + m₄ + m₆ ✓

**Way 2, fewer inputs: AND the maxterms.** F = 0 only for m₂, m₅, m₇. When one of those is selected, its output goes 0, so the AND gives 0:

**F = AND(D0 out 2, D1 out 1, D1 out 3)** ✓

Either earns full marks. Way 2 uses a 3-input gate instead of a 5-input one, so say so.

From: Topic 11 §6, Topic 11 §7, Topic 11 Rule 34

</details>

<details><summary>Q2 answers</summary>

**(a)** Three positive-edge JK flip-flops, all with **J = K = 1** (each toggles):
- FF0 is clocked by **CLK**.
- FF1 is clocked by **Q₀**.
- FF2 is clocked by **Q₁**.
- Draw the **triangle with no bubble** on each clock input.

**How it works:** Q₀ toggles on every rising clock edge. Each later stage toggles when the stage before it goes **0 → 1**. Flipping when the bit below goes 0 → 1 is a **borrow**, so it counts **down**:

000 → 111 → 110 → 101 → 100 → 011 → 010 → 001 → 000

Timing diagram (**1 at the top**):
- Q₀ flips on every rising clock edge.
- Q₁ flips every time Q₀ goes **up**.
- Q₂ flips every time Q₁ goes **up**.
- The first edge takes all three high (000 → 111).

Frequencies: Q₀ = **1 MHz**, Q₁ = **500 kHz**, Q₂ = **250 kHz**.

From: Topic 16 §6, Topic 16 §7, Topic 16 Rule 47, Topic 16 Equation 48

<br>

**(b)** F = A'D' + BD + ACD = Σm(0, 2, 4, 5, 6, 7, 11, 13, 15).

| AB \ CD | 00 | 01 | 11 | 10 |
|---|---|---|---|---|
| **00** | 1 | 0 | 0 | 1 |
| **01** | 1 | 1 | 1 | 1 |
| **11** | 0 | 1 | 1 | 0 |
| **10** | 0 | 0 | 1 | 0 |

**(i)** The minimum SOP is A'D' + BD + ACD.

Hazard: A'D' and BD touch at cells 4–5 and 6–7 (A = 0, B = 1, D changes). No group covers both cells.

Add the consensus of A'D' and BD on D: **A'B** (cells 4, 5, 6, 7).

**F = A'D' + BD + ACD + A'B**

**(ii)** Group the 0s (cells 1, 3, 8, 9, 10, 12, 14):
- cells 8, 10, 12, 14 → **(A' + D)**
- cells 1, 3 → **(A + B + D')**
- cells 1, 9 → **(B + C + D')**

The minimum POS is (A' + D)(A + B + D')(B + C + D').

Hazard: (A' + D) and (B + C + D') touch at cells 8–9 (D changes). No group covers both.

Add the consensus on D: **(A' + B + C)** (cells 8, 9).

**F = (A' + D)(A + B + D')(B + C + D')(A' + B + C)**

From: Topic 22 §4, Topic 22 §5, Topic 22 Rule 57, Topic 22 Rule 58

</details>

<details><summary>Q3 answers</summary>

**States.** Remember only the useful ending of the input (the longest ending that is a start of 110 or 011):

| State | Means | Output |
|---|---|---|
| a | start, nothing useful | 00 |
| b | seen 1 | 00 |
| c | seen 11 | 00 |
| d | seen 0 | 00 |
| e | seen 01 | 00 |
| f | **110 found** | **10** |
| g | **011 found** | **01** |

7 states → **3 flip-flops** (2³ = 8), 1 unused code.

**State diagram** (next state for input 0 / input 1):

| State | X = 0 | X = 1 | Why |
|---|---|---|---|
| a | d | b | |
| b | d | c | 10 ends in 0 |
| c | f | c | 110 found. 111 still ends in 11 |
| d | d | e | 00 ends in 0 |
| e | d | g | 010 ends in 0. 011 found |
| f | d | e | 1100 ends in 0. 1101 ends in 01 |
| g | f | c | 0110 ends in 110, found. 0111 ends in 11 |

The two overlap arrows people miss: **f → e** on 1, and **g → f** on 0.

**Binary representation.** Any assignment earns full marks. This one gives short equations:

a = 000, d = 001, e = 010, b = 011, f = 101, g = 110, c = 111. **100 is unused.**

**State table with T** (T = present ⊕ next):

| ABC | X = 0: next | T_A T_B T_C | X = 1: next | T_A T_B T_C | z₁ z₀ |
|---|---|---|---|---|---|
| a 000 | d 001 | 001 | b 011 | 011 | 00 |
| d 001 | d 001 | 000 | e 010 | 011 | 00 |
| e 010 | d 001 | 011 | g 110 | 100 | 00 |
| b 011 | d 001 | 010 | c 111 | 100 | 00 |
| f 101 | d 001 | 100 | e 010 | 111 | 10 |
| g 110 | f 101 | 011 | c 111 | 001 | 01 |
| c 111 | f 101 | 010 | c 111 | 000 | 00 |

**Simplification** (K-maps in A B C X, with 100 as don't cares):

T_A = Σm(5, 7, 10, 11) + d(8, 9) → **T_A = AB' + A'BX**

T_B = Σm(1, 3, 4, 6, 11, 12, 14) + d(8, 9) → **T_B = BX' + B'X = B ⊕ X**

T_C = Σm(0, 1, 3, 4, 11, 12, 13) + d(8, 9) → **T_C = AC' + B'X + C'X'**

Outputs (K-maps in A B C, 100 don't care):

**z₁ = AB'** (only f = 101)

**z₀ = AC'** (only g = 110)

**Unused state 100:** with X = 0 it goes to 001 (d). With X = 1 it goes to 011 (b). **Self-starting** ✓

**Logic diagram:** 3 T flip-flops, one clock. Gates for T_A, T_B (one XOR), T_C, and two 2-input ANDs for z₁, z₀.

**Check on 1101110011:** outputs 00, 00, **10**, 00, **01**, 00, **10**, 00, 00, **01** ✓

From: Topic 15 §9, Topic 15 §11, Topic 15 Rule 43, Topic 15 Rule 44

</details>

<details><summary>Q4 answers</summary>

**(a)** JK excitation (Topic 15 Rule 44): 0→0 = 0x, 0→1 = 1x, 1→0 = x1, 1→1 = x0.

| ABC | next | J_A K_A | J_B K_B | J_C K_C |
|---|---|---|---|---|
| 000 | 010 | 0 x | 1 x | 0 x |
| 010 | 011 | 0 x | x 0 | 1 x |
| 011 | 101 | 1 x | x 1 | x 0 |
| 101 | 110 | x 0 | 1 x | x 1 |
| 110 | 000 | x 1 | x 1 | 0 x |

Unused 001, 100, 111 → don't cares.

**J_A = C, K_A = C'**

**J_B = 1, K_B = A + C**

**J_C = A'B, K_C = B'**

**Unused states:**
- 001 → 110 ✓ (in the count)
- 100 → 010 ✓
- 111 → 101 ✓

**Self-starting** ✓

**Logic diagram:** 3 JK flip-flops, one common clock. J_B tied to 1. One OR gate (A + C), one AND gate (A'B), inverters for C' and B' (or use the flip-flops' Q' outputs).

From: Topic 16 §3, Topic 16 §5, Topic 16 Rule 46, Topic 15 Rule 44

<br>

**(b)** A gets C', B gets A, C gets B.

000 → 100 → 110 → 111 → 011 → 001 → back to 000

**6 states** (2k with k = 3).

| State | Decode |
|---|---|
| 000 | A'C' |
| 100 | AB' |
| 110 | BC' |
| 111 | AC |
| 011 | A'B |
| 001 | B'C |

Each pair only matches one state in the count. The others it matches (010, 101) never happen.

From: Topic 18 §3, Topic 18 §4, Topic 18 Rule 51

</details>

<details><summary>Q5 answers</summary>

**(a)(i)** Put each y and AB into Y = AB' + A'y + By'. Circle where Y = y (stable).

| y \ AB | 00 | 01 | 11 | 10 |
|---|---|---|---|---|
| **0** | (0) | 1 | 1 | 1 |
| **1** | (1) | (1) | 0 | (1) |

**(ii)** a = (y = 0), b = (y = 1). "next state, z" with z = Ay:

| \ AB | 00 | 01 | 11 | 10 |
|---|---|---|---|---|
| **a** | (a), 0 | b, 0 | b, 0 | b, 0 |
| **b** | (b), 0 | (b), 0 | a, 1 | (b), 1 |

**(iii)** **Yes, there's a stability issue, in column AB = 11.**
- That column has **no circled state**.
- In a, Y = 1, so it goes to b. In b, Y = 0, so it goes back to a.
- So with AB = 11 it **oscillates** between a and b, and z switches on and off.

Elsewhere it's stable:
- AB = **00 holds** y (both rows stable). It remembers.
- AB = **01** and **10 set** y to 1.
- Only one state variable, so **no races** are possible.

From: Topic 21 §4, Topic 21 §6, Topic 21 §7, Topic 21 Rule 55, Topic 21 Rule 56

<br>

**(b)**

| | Static RAM (SRAM) | Dynamic RAM (DRAM) |
|---|---|---|
| Stores a bit as | a **latch** (flip-flops) | **charge on a capacitor** |
| Refresh | not needed: holds while powered | **needed**: the charge leaks away |
| Cell | about **6 transistors** | **1 transistor + 1 capacitor** |
| Size | big | about **¼** of SRAM, so far more bits per chip |

Both lose their data when the power goes off (**volatile**).

Write it as: SRAM is a latch, so it holds its data as long as the power is on. DRAM is a capacitor, which leaks, so it must be refreshed. DRAM's cell is much smaller.

From: Topic 19 §3, Topic 19 §6, Topic 19 §7

</details>
