import statistics
import subprocess

DATASET = "auto93.csv"
SEEDS = [_ for _ in range(1,20)]

def run_sa(seed,m_h):
    m_h_val = "t" if m_h else "f"
    result = subprocess.run(
        ["python", "sa.py", str(seed), DATASET, "0.5",m_h_val],
        capture_output=True,
                text=True,
                check=True
    )
    lines = [line for line in result.stdout.split("\n") if line.strip()]
    last_line = lines[-1]

    final_score = float(last_line.split()[0])
    return final_score

def main():
    m_h_vals=[]
    greedy_vals=[]
    for s in SEEDS:

        m_h_vals.append(run_sa(s,True))
        print(s,"m_h",m_h_vals[-1])
        greedy_vals.append(run_sa(s,False))
        print(s,"greedy",greedy_vals[-1])

    def stats(vals):
        stuck = sum([True if v > 0.2 else False for v in vals])
        mean = statistics.mean(vals)
        sd = statistics.stdev(vals)
        return stuck,mean,sd


    m_h_stuck,m_h_mean, m_h_sd = stats(m_h_vals)
    greedy_stuck,greedy_mean,greedy_sd = stats(greedy_vals)

    print(f"|            | greedy |  m_h  |")
    print(f"| mean       | {greedy_mean:.3f} | {m_h_mean:.3f} |")
    print(f"| sd         | {greedy_sd:.3f} | {m_h_sd:.3f} |")
    print(f"| stuck runs |  {greedy_stuck}  |  {m_h_stuck}  ")

if __name__ == "__main__":
    main()
