## Part II

### Experiment A

| Seed | Final Score |
|------|-------------|
| 1    | 0.212       |
| 2    | 0.154       |
| 3    | 0.053       |
| 4    | 0.092       |
| 5    | 0.094       |
| 6    | 0.054       |
| 7    | 0.171       |
| 8    | 0.124       |
| 9    | 0.079       |
| 10   | 0.069       |

Mean: 0.110, Std: 0.054
Best Score: 0.053 (Run 3), Worst Score: 0.212 (Run 1)

### Expermiment B

| m_rate | Mean Score (n=5) |
|--------|------------------|
| 0.1    | 0.137            |
| 0.3    | 0.137            |
| 0.5    | 0.121            |
| 0.7    | 0.121            |
| 0.9    | 0.116            |

## Part III Analysis

### 3.1 Results Table
**Experiment A**

| Seed | Final Score |
|------|-------------|
| 1    | 0.212       |
| 2    | 0.154       |
| 3    | 0.053       |
| 4    | 0.092       |
| 5    | 0.094       |
| 6    | 0.054       |
| 7    | 0.171       |
| 8    | 0.124       |
| 9    | 0.079       |
| 10   | 0.069       |

Mean: 0.110, Std: 0.054
Best Score: 0.053 (Run 3), Worst Score: 0.212 (Run 1)

**Expermiment B**

| m_rate | Mean Score (n=5) |
|--------|------------------|
| 0.1    | 0.137            |
| 0.3    | 0.137            |
| 0.5    | 0.121            |
| 0.7    | 0.121            |
| 0.9    | 0.116            |

### 3.2 Why Accept Worse Solutions?
Simulated annealing sometimes accepts worse solutions on purpose to escape local optima. If the algorithm only accepts improvements like the hill climbing method, it stops making progress when it reaches a point where every small change makes the score worse, even if there are much better solutions separated by a slight temporary score decline. SA fixes this by occasionally accepting worse solutions and then gradually becoming stricter as the temperature cools.
As a concrete example, imagine two hills with a valley between them. First hill is small, and the second hill is taller. In the case of hill climbing, once it reaches the top of the first hill (a local optima) and encounters the downhill slope leading to the valley, it will stop searching and remain there. However, SA can cross the valley early in the run because it accepts worse moves with probability exp((current_energy - new_energy) / temperature), and allows it to eventually discover the global optimum.

### 3.3 Mutation Rate Analysis
Based on Experiement B, the best-performing mutation rate was m_rate=0.9 with a mean score of 0.116, and the second best was m_rate=0.5 and 0.7 with a mean score of 0.121.
Low mutation rates can perform poorly because if you mutate only a small fraction of the decision variables at each step, the next candidate becomes extremely similar to the current solution. This limits exploration and makes it harder to escape local optima, which leads to poor performance.
Although high mutation rates showed best performance in our experiment, they can still perform poorly because they mutate too many variables at once. Too many mutations can act like a random restart at each step, and make the algorithm behave more like random search, preventing the algorithm from improving a solution gradually.

## Part IV Analysis

## Ablation Study

**Simulated Annealing**
Mean: 0.109
Standard Deviation: 0.039
Stuck Runs: 0/20

**Greedy**
Mean: 0.118
Standard Deviation: 0.040
Stuck Runs: 0/20

Over 20 seeds, simulated annealing achieved a lower mean final score (0.109 ± 0.039) compared to greedy hill climbing (0.118 ± 0.040).
No runs in either method became stuck (final score > 0.2), though SA consistently found better optima.
This supports the theory from Section A1 that the Metropolis criterion allows occasional downhill moves, allowing escape from local maxima and improving solution quality.
