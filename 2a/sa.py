#!/usr/bin/env python3 -B
"""
sa.py: simulated annealing optimizer
Homework skeleton - complete the TODOs
"""
import sys, math, random
from ezr import csv, distx, disty, gauss, sd, pick, Data, nearest, o,clone

def sa(data, k=4000, m_rate=0.5, loud=False, m_h=True):
  # Extract bounds for numeric columns


  def mutate(c, v):
    """TODO 1: Return mutated value.
    - For symbolic cols ("has" in c): use pick(c.has, c.n)
    - For numeric cols: Gaussian mutation within [LO, HI] bounds
      Use: LO[c.at] + (gauss(v, sd(c)) - LO[c.at]) % (HI[c.at] - LO[c.at] + 1E-32)
    """
    if "has" in c:
        return pick(c.has, c.n)
    return LO[c.at] + (gauss(v, sd(c)) - LO[c.at]) % (HI[c.at] - LO[c.at] + 1E-32)
    # <- Replace this


  random.shuffle(data.rows)
  scoring = clone(data,data.rows[:50])
  data = clone(data, data.rows[50:])

  LO, HI = {}, {}
  for c in data.cols.x:
    if "mu" in c:
      LO[c.at], *_, HI[c.at] = sorted(r[c.at] for r in data.rows if r[c.at] != "?")



  def score(row):
    """TODO 2: Estimate row's quality using nearest neighbor surrogate.
    - Prior to running SA, take 50 rows at random and place them in a seperate space.
      - `random.shuffle(data.rows)`
      - `scoring = clone(data,data.rows[:50])`
    - Reset data from rest:
      - `data = clone(data, data.rows[:50])` # do not shuffle again
      - Use data to control (e.g.) the mutation rates in `mutate`.
    - To score a mutant:
      - Find nearest neighbor in scoring.rows using `near=nearest(scoring, row, scoring.rows)`
    - Copy neighbor's y-values to row:
      - `for y in data.cols.y: new[y.at] = near[y.at]`
    - Return `disty(scoring, new)` # i.e. new's scrore comes from `scoring`.
    """
    near = nearest(scoring,row,scoring.rows)
    new=row[:]
    for y in data.cols.y:
        new[y.at] = near[y.at]
    return disty(scoring,new)

  # Initialize: random starting point
  s = random.choice(data.rows)[:]
  e, best = score(s), s[:]

  for heat in range(k):
    # Generate neighbor by mutating some features
    sn = s[:]
    for c in random.choices(data.cols.x, k=max(1, int(m_rate * len(data.cols.x)))):
      sn[c.at] = mutate(c, sn[c.at])

    en = score(sn)

    # TODO 3: Replace "False" with Metropolis-Hastings acceptance criterion
    # Accept if: (1) en < e (better), OR (2) random.random() < exp((e - en) / T)
    # where T = 1 - heat/k (temperature that cools from 1 to 0)
    T = 1 - heat/k
    if en < e or (m_h is True and random.random() < math.exp((e - en) / (T + 1E-32))):  # <- Replace this condition
      s, e = sn, en
      if en < disty(data, best):
        best = s[:]
        if loud: print(f"{heat:<5} {e:.3f}", o(best))
  print(f"{e:.3f}")
  return best

if __name__ == "__main__":
  seed, file, m_rate, m_h = sys.argv[1:]
  m_rate=float(m_rate)
  random.seed(int(seed))
  m_h = False if m_h=="f" else True
  sa(Data(csv(file)), m_rate=m_rate, loud=True,m_h=m_h)
