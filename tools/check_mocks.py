# Recompute every answer in mock/final-1.md to final-6.md.
# Run through tools/check_numbers.py (it execs this file with its helpers loaded).

cols = ((0, 0), (0, 1), (1, 1), (1, 0))


def async_rows(Yf):
    return [[int(Yf(y, a, b)) for a, b in cols] for y in (0, 1)]


def run(step, s0, n=8):
    seq = [s0]
    for _ in range(n):
        seq.append(step(seq[-1]))
    return [format(s, '03b') for s in seq]


def jk_step(eqs):
    """eqs(A,B,C) -> (JA,KA,JB,KB,JC,KC); returns next-state function."""
    def step(s):
        a, b, c = (s >> 2) & 1, (s >> 1) & 1, s & 1
        ja, ka, jb, kb, jc, kc = eqs(a, b, c)
        return (jk(a, ja, ka) << 2) | (jk(b, jb, kb) << 1) | jk(c, jc, kc)
    return step


print('--- Mock 1')
# Q1: G1 = NOR(A, C), G2 = AND(B, D'), G3 = NAND(A, B', D), G4 = OR(G1, G2), F = AND(G3, G4)
f = lambda a, b, c, d: int((not (a and not b and d)) and ((not (a or c)) or (b and not d)))
m = mins_of(f, 4)
check('M1 Q1 minterms', m, [0, 1, 4, 5, 6, 12, 14])
check('M1 Q1 maxterms', [i for i in range(16) if i not in m], [2, 3, 7, 8, 9, 10, 11, 13, 15])
check('M1 Q1 SOP', str(sop([A, B, C, D], m)), '(B & ~D) | (~A & ~C)')
# Q2a: positive-edge JK (J = K = 1), next stage clocked from Q' -> counts up
Q = [0, 0, 0]; seq = []
for _ in range(9):
    seq.append(Q[2] * 4 + Q[1] * 2 + Q[0])
    o = 1 - Q[0]; Q[0] ^= 1          # Q0' before / after
    if o == 0 and 1 - Q[0] == 1:      # rising edge of Q0'
        o = 1 - Q[1]; Q[1] ^= 1
        if o == 0 and 1 - Q[1] == 1:
            Q[2] ^= 1
check('M1 Q2a count', seq, [0, 1, 2, 3, 4, 5, 6, 7, 0])
check('M1 Q2a 12 kHz divided', [12 / 2, 12 / 4, 12 / 8], [6.0, 3.0, 1.5])
# Q2b: F = A'(D' + BD) + ABD
f = lambda a, b, c, d: int((not a and ((not d) or (b and d))) or (a and b and d))
m = mins_of(f, 4)
check('M1 Q2b minterms', m, [0, 2, 4, 5, 6, 7, 13, 15])
check('M1 Q2b min SOP', str(sop([A, B, C, D], m)), '(B & D) | (~A & ~D)')
check('M1 Q2b hazard-free', hazard_free_sop(m, 4), ['-1-1', '0--0', '01--'])
# Q3: mode 1 000 -> 011 -> 101 -> 110 -> 000, mode 2 001 -> 010 -> 100 -> 111 -> 001 (JK)
nxt = {0: 3, 3: 5, 5: 6, 6: 0, 1: 2, 2: 4, 4: 7, 7: 1}
J, K = jk_table(nxt)
check('M1 Q3 JK', [str(sop([A, B, C], *J[b])) + ' / ' + str(sop([A, B, C], *K[b])) for b in (2, 1, 0)],
      ['B / B', 'True / True', '~B / ~B'])
st = jk_step(lambda a, b, c: (b, b, 1, 1, 1 - b, 1 - b))
check('M1 Q3 mode 1', run(st, 0, 4), ['000', '011', '101', '110', '000'])
check('M1 Q3 mode 2', run(st, 1, 4), ['001', '010', '100', '111', '001'])
# Q4: Y = A'B + By', z = A'y
check('M1 Q4 rows', async_rows(lambda y, a, b: (not a and b) or (b and not y)), [[0, 1, 1, 0], [0, 1, 0, 0]])

print('--- Mock 2')
# Q1: F = sum m(1, 3, 7, 11, 15) + d(0, 2, 5)
ms, dc = [1, 3, 7, 11, 15], [0, 2, 5]
check('M2 Q1 SOP', str(sop([A, B, C, D], ms, dc)), '(C & D) | (~A & ~B)')
check('M2 Q1 POS', str(pos([A, B, C, D], ms, dc)), 'D & (C | ~A)')
# Q2a: JK counter 000 -> 010 -> 011 -> 101 -> 110 -> 000, unused 001, 100, 111
nxt = {0: 2, 2: 3, 3: 5, 5: 6, 6: 0}
J, K = jk_table(nxt)
dcs = [1, 4, 7]
eq = [str(sop([A, B, C], J[b][0], J[b][1] + dcs)) + ' / ' + str(sop([A, B, C], K[b][0], K[b][1] + dcs)) for b in (2, 1, 0)]
check('M2 Q2a JK', eq, ['C / ~C', 'True / A | C', 'B & ~A / ~B'])
st = jk_step(lambda a, b, c: (c, 1 - c, 1, int(a or c), int(b and not a), 1 - b))
check('M2 Q2a cycle', run(st, 0, 5), ['000', '010', '011', '101', '110', '000'])
check('M2 Q2a unused 001, 100, 111 go to', [format(st(s), '03b') for s in (1, 4, 7)], ['110', '010', '101'])
# Q2b: F = (A + C)(A' + B)(B' + D'): hazard-free POS via the 0s
fz = lambda a, b, c, d: int((a or c) and (not a or b) and (not b or not d))
z = [i for i in range(16) if i not in mins_of(fz, 4)]
check('M2 Q2b zeros', z, [0, 1, 4, 5, 7, 8, 9, 10, 11, 13, 15])
check('M2 Q2b min POS', str(pos([A, B, C, D], mins_of(fz, 4))), '(A | C) & (B | ~A) & (~B | ~D)')
check('M2 Q2b hazard-free (on the 0s)', hazard_free_sop(z, 4), ['-00-', '-1-1', '0-0-', '1--1', '10--'])
# Q3: 1101 Mealy detector, overlapping, JK. A=00 none, B=01 '1', C=10 '11', D=11 '110'
n = {(0, 0): (0, 0), (0, 1): (1, 0), (1, 0): (0, 0), (1, 1): (2, 0), (2, 0): (3, 0), (2, 1): (2, 0), (3, 0): (0, 0), (3, 1): (1, 1)}
J = {1: ([], []), 0: ([], [])}; K = {1: ([], []), 0: ([], [])}
for (s, x), (nx, zz) in n.items():
    r = s * 2 + x
    for b in (1, 0):
        q, q1 = (s >> b) & 1, (nx >> b) & 1
        if q == 0:
            (J[b][0] if q1 else []).append(r); K[b][1].append(r)
        else:
            J[b][1].append(r); (K[b][0] if not q1 else []).append(r)
check('M2 Q3 JK', [str(sop([Q1, Q0, X], *J[1])), str(sop([Q1, Q0, X], *K[1])), str(sop([Q1, Q0, X], *J[0])), str(sop([Q1, Q0, X], *K[0]))],
      ['Q0 & X', 'Q0', '(Q1 & ~X) | (X & ~Q1)', '~Q1 | ~X'])
# simulate the JK equations
def det_jk(bits):
    q1 = q0 = 0; out = []
    for x in bits:
        out.append(int(q1 and q0 and x))
        j1, k1, j0, k0 = q0 and x, q0, q1 ^ x, int(not q1 or not x)
        q1, q0 = jk(q1, j1, k1), jk(q0, j0, k0)
    return out
check('M2 Q3 JK circuit on 1101101011', det_jk([1, 1, 0, 1, 1, 0, 1, 0, 1, 1]), [0, 0, 0, 1, 0, 0, 1, 0, 0, 0])
check('M2 Q3 Z', str(sop([Q1, Q0, X], [s * 2 + x for (s, x), (nx, zz) in n.items() if zz])), 'Q0 & Q1 & X')
# simulate the detector on a test string
def det(bits):
    s, out = 0, []
    for x in bits:
        nx, zz = n[(s, x)]; out.append(zz); s = nx
    return out
check('M2 Q3 on 1101101011', det([1, 1, 0, 1, 1, 0, 1, 0, 1, 1]), [0, 0, 0, 1, 0, 0, 1, 0, 0, 0])
# Q4: Y1 = x y1 + x y2', Y2 = x y1' + x y2
tt = {(y1, y2, x): (int(x and (y1 or not y2)), int(x and (not y1 or y2))) for y1, y2 in product((0, 1), repeat=2) for x in (0, 1)}
check('M2 Q4 table rows 00, 01, 11, 10 (x = 0 | x = 1)',
      [''.join(f'{tt[(y1, y2, x)][0]}{tt[(y1, y2, x)][1]}' for x in (0, 1)) for y1, y2 in ((0, 0), (0, 1), (1, 1), (1, 0))],
      ['0011', '0001', '0011', '0010'])

print('--- Mock 3')
# Q1: G1 = NAND(X, Y), G2 = OR(Y, Z'), F = AND(G1, G2)
f = lambda x, y, z: int(not ((x and y) or not (y or not z)))
m = mins_of(f, 3)
check('M3 Q1 minterms', m, [0, 2, 3, 4])
check('M3 Q1 SOP', str(sop([X, Y, Z], m)), '(Y & ~X) | (~Y & ~Z)')
check('M3 Q1 POS', str(pos([X, Y, Z], m)), '(Y | ~Z) & (~X | ~Y)')
# Q2a: positive-edge T flip-flops (T = 1), clocked from Q: counts down
Q = [0, 0, 0]; seq = []
for _ in range(9):
    seq.append(Q[2] * 4 + Q[1] * 2 + Q[0])
    o = Q[0]; Q[0] ^= 1
    if o == 0 and Q[0] == 1:
        o = Q[1]; Q[1] ^= 1
        if o == 0 and Q[1] == 1:
            Q[2] ^= 1
check('M3 Q2a count', seq, [0, 7, 6, 5, 4, 3, 2, 1, 0])
check('M3 Q2a 1 MHz divided (kHz)', [1000 / 2, 1000 / 4, 1000 / 8], [500.0, 250.0, 125.0])
# Q2b: F = B'C' + BD
m = mins_of(lambda a, b, c, d: int((not b and not c) or (b and d)), 4)
check('M3 Q2b minterms', m, [0, 1, 5, 7, 8, 9, 13, 15])
check('M3 Q2b hazard-free', hazard_free_sop(m, 4), ['--01', '-00-', '-1-1'])
# Q3: D flip-flops, mode 1 000 -> 001 -> 011 -> 111 -> 110 -> 100 -> 000, mode 2 010 -> 101 -> 010
nxt = {0: 1, 1: 3, 3: 7, 7: 6, 6: 4, 4: 0, 2: 5, 5: 2}
check('M3 Q3 D', [str(sop([A, B, C], [s for s in nxt if (nxt[s] >> b) & 1])) for b in (2, 1, 0)], ['B', 'C', '~A'])
check('M3 Q3 JK', [str(sop([A, B, C], *jk_table(nxt)[0][b])) + ' / ' + str(sop([A, B, C], *jk_table(nxt)[1][b])) for b in (2, 1, 0)],
      ['B / ~B', 'C / ~C', '~A / A'])
# Q4: Y = By + AB', z = Ay
check('M3 Q4 rows', async_rows(lambda y, a, b: (b and y) or (a and not b)), [[0, 0, 0, 1], [0, 1, 1, 1]])
check('M3 Q4 z rows', async_rows(lambda y, a, b: a and y), [[0, 0, 0, 0], [0, 0, 1, 1]])

print('--- Mock 4 (5-question layout)')
def mux_inputs(ms, n):
    lab = {(0, 0): '0', (1, 1): '1', (0, 1): 'v', (1, 0): "v'"}
    return [lab[(2 * r in ms, 2 * r + 1 in ms)] for r in range(2 ** (n - 1))]
check('M4 Q1a 8-to-1 inputs (v = D)', mux_inputs([1, 2, 6, 7, 9, 10, 12, 13], 4), ['v', "v'", '0', '1', 'v', "v'", '1', '0'])
check('M4 Q1b 4-to-1 inputs (v = Z)', mux_inputs([0, 3, 5, 6], 3), ["v'", 'v', 'v', "v'"])
check('M4 Q1b is even parity', mins_of(lambda x, y, z: int((x ^ y ^ z) == 0), 3), [0, 3, 5, 6])
cyc = {0: 3, 3: 6, 6: 5, 5: 0}
check('M4 Q2a T', [str(sop([A, B, C], [s for s in cyc if ((s ^ cyc[s]) >> b) & 1], [1, 2, 4, 7])) for b in (2, 1, 0)], ['C', '~C', 'True'])
t1 = lambda s: s ^ ((((s & 1)) << 2) | ((1 - (s & 1)) << 1) | 1)
check('M4 Q2b unused before fix', [format(t1(s), '03b') for s in (1, 4, 7, 2)], ['100', '111', '010', '001'])
fixed = dict(cyc); fixed[1] = 5
check('M4 Q2b T after fix', [str(sop([A, B, C], [s for s in fixed if ((s ^ fixed[s]) >> b) & 1], [2, 4, 7])) for b in (2, 1, 0)], ['C', '~C', 'A | B | ~C'])
def t2(s):
    a, b, c = (s >> 2) & 1, (s >> 1) & 1, s & 1
    return s ^ ((c << 2) | ((1 - c) << 1) | int(a or b or not c))
check('M4 Q2b fixed cycle', run(t2, 0, 4), ['000', '011', '110', '101', '000'])
check('M4 Q2b unused after fix', [format(t2(s), '03b') for s in (1, 2, 4, 7)], ['101', '001', '111', '010'])
Q1s, Q0s = symbols('Q1 Q0')
n3 = {(0, 0): 0, (0, 1): 1, (1, 0): 0, (1, 1): 2, (2, 0): 3, (2, 1): 2, (3, 0): 0, (3, 1): 1}
check('M4 Q3 D1', str(sop([Q1s, Q0s, X], [s * 2 + x for (s, x), v in n3.items() if v & 2])), '(Q1 & ~Q0) | (Q0 & X & ~Q1)')
check('M4 Q3 D0', str(sop([Q1s, Q0s, X], [s * 2 + x for (s, x), v in n3.items() if v & 1])), '(Q0 & Q1 & X) | (Q1 & ~Q0 & ~X) | (X & ~Q0 & ~Q1)')
s, outz = 0, []
for x in [0, 1, 1, 0, 1, 1, 0]:
    s = n3[(s, x)]; outz.append(int(s == 3))
check('M4 Q3 Z on 0110110', outz, [0, 0, 0, 1, 0, 0, 1])
check('M4 Q4 rows', async_rows(lambda y, a, b: (a and not b) or (not b and not y)), [[1, 0, 0, 1], [0, 0, 0, 1]])
check('M4 Q5a next', [f'{jk(a, b and x, not x)}{jk(b, x, a)}' for a, b, x in product([0, 1], repeat=3)], ['00', '01', '01', '11', '00', '11', '00', '10'])
st4 = (0, 0, 0, 0); js = []
for _ in range(9):
    js.append(''.join(map(str, st4))); st4 = (1 - st4[3], st4[0], st4[1], st4[2])
check('M4 Q5b Johnson', js, ['0000', '1000', '1100', '1110', '1111', '0111', '0011', '0001', '0000'])
r = '1010'; sh = []
for si in '011':
    r = si + r[:-1]; sh.append(r)
check('M4 Q5c shift', sh, ['0101', '1010', '1101'])

print('--- Mock 5 (prediction)')
x5, y5, z5 = symbols('x y z')
m = mins_of(lambda x, y, z: int((not x and not y) or (x and not z) or (not x and y and z)), 3)
check('M5 Q1a minterms', m, [0, 1, 3, 4, 6])
check('M5 Q1a maxterms', [i for i in range(8) if i not in m], [2, 5, 7])
check('M5 Q1b SOP is 3 terms of 2 literals', len(str(sop([x5, y5, z5], m)).split('|')), 3)
check('M5 Q1c mux inputs (x y select)', mux_inputs(m, 3), ['1', 'v', "v'", "v'"])
check('M5 Q1d AND of maxterm outputs', mins_of(lambda x, y, z: int((x, y, z) not in [(0, 1, 0), (1, 0, 1), (1, 1, 1)]), 3), m)
Q = [0, 0, 0]; seq = []
for _ in range(9):
    seq.append(Q[2] * 4 + Q[1] * 2 + Q[0])
    o0 = Q[0]; Q[0] ^= 1
    if o0 == 0 and Q[0] == 1:            # Q0 rose -> clocks FF1 (positive edge)
        o1 = Q[1]; Q[1] ^= 1
        if o1 == 0 and Q[1] == 1:
            Q[2] ^= 1
check('M5 Q2a positive-edge JK from Q counts down', seq, [0, 7, 6, 5, 4, 3, 2, 1, 0])
m = mins_of(lambda a, b, c, d: int((not a and not d) or (b and d) or (a and c and d)), 4)
check('M5 Q2b minterms', m, [0, 2, 4, 5, 6, 7, 11, 13, 15])
check('M5 Q2b hazard-free SOP', hazard_free_sop(m, 4), ['-1-1', '0--0', '01--', '1-11'])
check('M5 Q2b hazard-free POS (cubes of 0s)', hazard_free_sop([i for i in range(16) if i not in m], 4), ['-001', '00-1', '1--0', '100-'])
spec5 = {'a': ('d', 'b'), 'b': ('d', 'c'), 'c': ('f', 'c'), 'd': ('d', 'e'), 'e': ('d', 'g'), 'f': ('d', 'e'), 'g': ('f', 'c')}
code5 = {'a': 0, 'd': 1, 'e': 2, 'b': 3, 'f': 5, 'g': 6, 'c': 7}
def step5m(s_, x_):
    a, b, c = (s_ >> 2) & 1, (s_ >> 1) & 1, s_ & 1
    ta = (a and not b) or (b and x_ and not a); tb = b ^ x_; tc = (a and not c) or (x_ and not b) or (not c and not x_)
    return s_ ^ ((int(ta) << 2) | (int(tb) << 1) | int(tc))
check('M5 Q3 T equations give every transition', all(step5m(code5[s_], x_) == code5[spec5[s_][x_]] for s_ in spec5 for x_ in (0, 1)), True)
Xs = symbols('X')
for nm, bit, want in (('T_A', 2, '(A & ~B) | (B & X & ~A)'), ('T_B', 1, '(B & ~X) | (X & ~B)'), ('T_C', 0, '(A & ~C) | (X & ~B) | (~C & ~X)')):
    ones = [code5[s_] * 2 + x_ for s_ in spec5 for x_ in (0, 1) if ((code5[s_] ^ code5[spec5[s_][x_]]) >> bit) & 1]
    check('M5 Q3 ' + nm, str(sop([A, B, C, Xs], ones, [8, 9])), want)
check('M5 Q3 unused 100 (X = 0, 1)', [format(step5m(4, x_), '03b') for x_ in (0, 1)], ['001', '011'])
st5, o5 = 0, []
for x_ in [1, 1, 0, 1, 1, 1, 0, 0, 1, 1]:
    st5 = step5m(st5, x_); a, b, c = (st5 >> 2) & 1, (st5 >> 1) & 1, st5 & 1
    o5.append(f'{int(a and not b)}{int(a and not c)}')
check('M5 Q3 outputs on 1101110011', o5, ['00', '00', '10', '00', '01', '00', '10', '00', '00', '01'])
cyc5 = {0: 2, 2: 3, 3: 5, 5: 6, 6: 0}
J5, K5 = jk_table(cyc5)
check('M5 Q4a J, K', [(str(sop([A, B, C], J5[b][0], J5[b][1] + [1, 4, 7])), str(sop([A, B, C], K5[b][0], K5[b][1] + [1, 4, 7]))) for b in (2, 1, 0)],
      [('C', '~C'), ('True', 'A | C'), ('B & ~A', '~B')])
st4f = jk_step(lambda a, b, c: (c, not c, 1, a or c, (not a) and b, not b))
check('M5 Q4a cycle', run(st4f, 0, 5), ['000', '010', '011', '101', '110', '000'])
check('M5 Q4a unused 001, 100, 111', [format(st4f(s_), '03b') for s_ in (1, 4, 7)], ['110', '010', '101'])
j3 = (0, 0, 0); js3 = []
for _ in range(7):
    js3.append(''.join(map(str, j3))); j3 = (1 - j3[2], j3[0], j3[1])
check('M5 Q4b Johnson', js3, ['000', '100', '110', '111', '011', '001', '000'])
dec = {'000': lambda a, b, c: not a and not c, '100': lambda a, b, c: a and not b, '110': lambda a, b, c: b and not c,
       '111': lambda a, b, c: a and c, '011': lambda a, b, c: not a and b, '001': lambda a, b, c: not b and c}
check('M5 Q4b each AND decodes one state', all(sum(bool(g(*map(int, s_))) for s_ in js3[:6]) == 1 and g(*map(int, k)) for k, g in dec.items()), True)
check('M5 Q5 rows', async_rows(lambda y, a, b: (a and not b) or (not a and y) or (b and not y)), [[0, 1, 1, 1], [1, 1, 0, 1]])

print('--- Mock 6 (the other prediction)')
F6 = [0, 2, 3, 7, 8, 10, 11, 15]
check('M6 Q1a SOP', str(sop([A, B, C, D], F6)), '(C & D) | (~B & ~D)')
check('M6 Q1a POS', str(pos([A, B, C, D], F6)), '(C | ~D) & (D | ~B)')
check('M6 Q1b 8-to-1 inputs', mux_inputs(F6, 4), ["v'", '1', '0', 'v', "v'", '1', '0', 'v'])
check('M6 Q1c 4-to-1 rows (C + D\', CD)', [[int(4 * r + k in F6) for k in range(4)] for r in range(4)],
      [[int(c or not d) for c, d in ((0, 0), (0, 1), (1, 0), (1, 1))], [int(c and d) for c, d in ((0, 0), (0, 1), (1, 0), (1, 1))]] * 2)
Q = [0, 0, 0]; seq = []
for _ in range(9):
    seq.append(Q[2] * 4 + Q[1] * 2 + Q[0])
    o0 = Q[0]; Q[0] ^= 1
    if (1 - o0) == 1 and (1 - Q[0]) == 0:   # Q0' fell -> negative edge clocks FF1
        o1 = Q[1]; Q[1] ^= 1
        if (1 - o1) == 1 and (1 - Q[1]) == 0:
            Q[2] ^= 1
check('M6 Q2a negative-edge D from Q\' counts down', seq, [0, 7, 6, 5, 4, 3, 2, 1, 0])
G6 = mins_of(lambda a, b, c, d: int((not a and not c and d) or (b and c) or (a and not b and not d)), 4)
check('M6 Q2b minterms', G6, [1, 5, 6, 7, 8, 10, 14, 15])
check('M6 Q2b hazard-free SOP', hazard_free_sop(G6, 4), ['-11-', '0-01', '01-1', '1-10', '10-0'])
nx6 = {0: (0, 1), 1: (2, 1), 2: (0, 3), 3: (2, 1)}
def m6step(s_, x_):
    q1, q0 = s_ >> 1, s_ & 1
    return (jk(q1, q0 and not x_, (q0 and x_) or (not q0 and not x_)) << 1) | jk(q0, x_, not x_)
check('M6 Q3 JK equations give every transition', all(m6step(s_, x_) == nx6[s_][x_] for s_ in nx6 for x_ in (0, 1)), True)
s6, z6 = 0, []
for x_ in [1, 0, 1, 1, 0, 1, 1]:
    z6.append(int(x_ and s6 == 3)); s6 = m6step(s6, x_)
check('M6 Q3 output on 1011011', z6, [0, 0, 0, 1, 0, 0, 1])
nx4m = {0: 1, 1: 3, 3: 2, 2: 6, 6: 0, 4: 7, 7: 5, 5: 4}
check('M6 Q4 T', [str(sop([A, B, C], [s_ for s_ in nx4m if ((s_ ^ nx4m[s_]) >> b) & 1])) for b in (2, 1, 0)],
      ['B & ~C', '(A & B) | (A & ~C) | (C & ~A & ~B)', '(A & ~B) | (~B & ~C) | (B & C & ~A)'])
Y6 = lambda x_, y1, y2: f'{int((x_ and y2) or (not x_ and y1))}{int(x_ or (y1 and not y2))}'
check('M6 Q5 transition table (rows 00 01 11 10, x = 0, 1)', [[Y6(x_, int(r[0]), int(r[1])) for x_ in (0, 1)] for r in ('00', '01', '11', '10')],
      [['00', '01'], ['00', '11'], ['10', '11'], ['11', '01']])
check('M6 Q5b sum and carry', (mins_of(lambda x, y, z: x ^ y ^ z, 3), mins_of(lambda x, y, z: int(x + y + z >= 2), 3)), ([1, 2, 4, 7], [3, 5, 6, 7]))
