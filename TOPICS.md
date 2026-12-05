# EEEN20050 Digital Electronics: Topic Tracker (final exam)

**Exam:** Tuesday 8 December. **2 hours. Reported: 5 questions, 1 on combinational logic (such as multiplexers), the rest on sequential logic.** (A classmate passed this on from the lecturer. The 2023 final, the only past paper we have, had 4 questions of 25 marks.)

**No formula sheet.** Calculator allowed. So everything in the "Learn by heart" lists must be learned: [all of them on one page](formula-sheet.md).

**Plan:** [PLAN.md](PLAN.md) (day by day to Tue 8 Dec).

**Weight** = how much it matters for the final, judged from the 2023 paper, the syllabus and the reported 5-question layout (1 combinational, 4 sequential). Only one past paper exists, so weights are a best guess. ●●● = must know · ●● = should know · ● = skim · ✗ = skip

Mark progress by changing `☐` to `✅`. (Only ticked when you say a topic is done.)

## 🔁 Relearn

Questions you got lost on. Redo these before the exam.

(none yet)

## Chapter 1: Numbers and codes (Lectures 1 to 3)

Mid-term material. Not in the 2023 final, but in the learning outcomes.

| # | Topic | Slides | Slide exercises and past-final Qs | Weight | Notes | Qs done |
|---|---|---|---|---|---|---|
| 1 | [History, Moore's law, chip facts](notes/01-overview.md) | L1 all | [no exercises](questions/01-overview.md) | ● | ☐ | ☐ |
| 2 | [Number systems: binary, octal, hex, conversions](notes/02-number-systems.md) | L2 4–18, 22–25 | [L2 s22, s24](questions/02-number-systems.md) | ●● | ☐ | ☐ |
| 3 | [Binary arithmetic: + − × ÷](notes/03-binary-arithmetic.md) | L2 19–21, 26–29 | [L2 s19, s26, s28](questions/03-binary-arithmetic.md) | ● | ☐ | ☐ |
| 4 | [Negative numbers, ranges, overflow](notes/04-signed-numbers.md) | L3 4–19 | [L3 s8, s10–12, s16, s18](questions/04-signed-numbers.md) | ●● | ☐ | ☐ |
| 5 | [Binary codes: BCD, Gray, one-hot](notes/05-binary-codes.md) | L3 20–24 | [L3 s21, s22](questions/05-binary-codes.md) | ● | ☐ | ☐ |

## Chapter 2: Boolean logic (Lectures 4 to 6)

Q1 of the 2023 final (a whole question) is this chapter. With only one combinational question reported this year, K-maps (Topic 8) matter most: every sequential design uses them.

| # | Topic | Slides | Slide exercises and past-final Qs | Weight | Notes | Qs done |
|---|---|---|---|---|---|---|
| 6 | [Gates, truth tables, Boolean algebra](notes/06-boolean-algebra.md) | L4 2–13 | [L4 s7, s12 · 2023 Q1a](questions/06-boolean-algebra.md) | ●● | ☐ | ☐ |
| 7 | [SOP, POS, minterms and maxterms](notes/07-minterms-maxterms.md) | L4 14–21, L5 2–9 | [L4 s16–21, L5 s9 · 2023 Q1c](questions/07-minterms-maxterms.md) | ●● | ☐ | ☐ |
| 8 | [Karnaugh maps (SOP and POS)](notes/08-karnaugh-maps.md) | L5 10–27 | [L5 s23–27 · 2023 Q1b](questions/08-karnaugh-maps.md) | ●●● (used everywhere) | ☐ | ☐ |
| 9 | [Don't cares, NAND-NAND and NOR-NOR](notes/09-dont-cares-nand-nor.md) | L6 all | [L6 s3, s14, s15 · 2023 Q1d](questions/09-dont-cares-nand-nor.md) | ●●● (don't cares used in every design) | ☐ | ☐ |

## Chapter 3: Combinational circuits (Lectures 7 to 10)

The lecturer reportedly named **multiplexers** as an example of this year's combinational question.

| # | Topic | Slides | Slide exercises and past-final Qs | Weight | Notes | Qs done |
|---|---|---|---|---|---|---|
| 10 | [Adders, carry lookahead, subtractors, multipliers](notes/10-adders.md) | L7/8 all | [L7/8 s12–17, s32](questions/10-adders.md) | ●● | ☐ | ☐ |
| 11 | [Decoders and encoders](notes/11-decoders-encoders.md) | L9 all | [L9 s6, s9, s12](questions/11-decoders-encoders.md) | ●●● (the other likely Q1) | ☐ | ☐ |
| 12 | [Multiplexers and demultiplexers](notes/12-multiplexers.md) | L10 all | [L10 s7, s8](questions/12-multiplexers.md) | ●●● (named for this year's Q1) | ☐ | ☐ |

## Chapter 4: Sequential logic (Lectures 11 to 16)

Q3 of the 2023 final (a whole question) is Topic 15. Topic 13 is needed for every sequential question.

| # | Topic | Slides | Slide exercises and past-final Qs | Weight | Notes | Qs done |
|---|---|---|---|---|---|---|
| 13 | [Latches and flip-flops: SR, D, JK, T](notes/13-latches-flip-flops.md) | L11/12 all | [L11/12 s10–13, s34–36](questions/13-latches-flip-flops.md) | ●●● (needed for Q2, Q3) | ☐ | ☐ |
| 14 | [Analysing clocked sequential circuits](notes/14-sequential-analysis.md) | L13 all | [L13 s4–17](questions/14-sequential-analysis.md) | ●●● (4 sequential questions) | ☐ | ☐ |
| 15 | [Designing state machines: excitation tables, Moore, Mealy](notes/15-state-machine-design.md) | L14/15/16 all | [L14–16 s6–35 · 2023 Q3](questions/15-state-machine-design.md) | ●●● (a whole question) | ☐ | ☐ |

## Chapter 5: Counters and registers (Lectures 17 to 20)

Q2a of the 2023 final is Topic 16.

| # | Topic | Slides | Slide exercises and past-final Qs | Weight | Notes | Qs done |
|---|---|---|---|---|---|---|
| 16 | [Counters: synchronous and ripple, frequency dividers](notes/16-counters.md) | L17/18 all | [L17/18 s4–10, s16 · 2023 Q2a](questions/16-counters.md) | ●●● | ☐ | ☐ |
| 17 | [Registers and shift registers](notes/17-registers.md) | L19 all | [L19 s11, s13–14](questions/17-registers.md) | ●●● (4 sequential questions) | ☐ | ☐ |
| 18 | [Ring counters and Johnson counters](notes/18-ring-johnson.md) | L20 all | [L20 s6–10](questions/18-ring-johnson.md) | ●●● (4 sequential questions) | ☐ | ☐ |

## Chapter 6: Memory and programmable logic (Lectures 21 and 22)

Not in the 2023 final. In the syllabus: expect short parts at most.

| # | Topic | Slides | Slide exercises and past-final Qs | Weight | Notes | Qs done |
|---|---|---|---|---|---|---|
| 19 | [Memory: RAM, ROM, flash](notes/19-memory.md) | L21 all | [L21 s5, s13, s23–25](questions/19-memory.md) | ● | ☐ | ☐ |
| 20 | [Programmable logic: PROM, PAL, PLA, CPLD, FPGA](notes/20-programmable-logic.md) | L22 all | [L22 s5, s7–11](questions/20-programmable-logic.md) | ● | ☐ | ☐ |

## Chapter 7: Asynchronous logic and hazards (Lectures 23 and 24)

Q4 of the 2023 final (a whole question) is Topic 21. Q2b is Topic 22.

| # | Topic | Slides | Slide exercises and past-final Qs | Weight | Notes | Qs done |
|---|---|---|---|---|---|---|
| 21 | [Asynchronous circuits: transition and flow tables, stability, races](notes/21-asynchronous-circuits.md) | L23/24 1–29 | [L23/24 s15–23 · 2023 Q4](questions/21-asynchronous-circuits.md) | ●●● (a whole question) | ☐ | ☐ |
| 22 | [Hazards: static-1, static-0, dynamic](notes/22-hazards.md) | L23/24 30–39 | [L23/24 s33–38 · 2023 Q2b](questions/22-hazards.md) | ●●● | ☐ | ☐ |

## Chapter 8: Physical transistor logic (Lecture 25)

| # | Topic | Slides | Slide exercises and past-final Qs | Weight | Notes | Qs done |
|---|---|---|---|---|---|---|
| 23 | [NMOS and CMOS gates, transmission gates](notes/23-transistor-logic.md) | L25 all | [L25 s15–20](questions/23-transistor-logic.md) | ● | ☐ | ☐ |

## Past finals

The real paper, with my worked answers (there are no official answers). Do it **timed (2 hours)**, closed book, calculator only. Each answer says which topic to go back to.

| Paper | Done |
|---|---|
| [Final 2023](papers/2023.md) (Q1 combinational + NAND, Q2 ripple counter + hazards, Q3 JK state machine, Q4 asynchronous) | ☐ |

## Mock finals

Do these **after** the 2023 paper. Mocks 1 to 3 copy the 2023 layout (4 × 25 marks). **Mock 4 copies the reported 2026 layout (5 × 20 marks): do it first if you only have time for one.**

| Mock | Done |
|---|---|
| [Mock Final 1](mock/final-1.md) | ☐ |
| [Mock Final 2](mock/final-2.md) | ☐ |
| [Mock Final 3](mock/final-3.md) | ☐ |
| [Mock Final 4](mock/final-4.md) (the reported 5-question layout: 1 mux question + 4 sequential, 20 marks each) | ☐ |

## Skip / skim

| Topic | Slides | Verdict |
|---|---|---|
| Course admin, timetable, rooms | L1 35–41 | ✗ skip (but know the % split) |
| Photos of each Intel chip | L1 10–29 | ● skim: just know 4004 and Xeon 8180 numbers |
| ASCII table | L3 24 | ✗ skip |
| 4×4 multiplier wiring diagram | L7/8 33 | ● skim: know the idea, not the wiring |
| Memory register hex dump | L19 7, L21 6 | ✗ skip |
| Xilinx FPGA family names | L22 22 | ✗ skip |
| MOSFET physics (substrate, wells) | L25 5–7 | ● skim: just "NMOS on when high, PMOS on when low" |

---
**Progress:** 0 / 23 topics
