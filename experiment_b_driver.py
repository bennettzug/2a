import statistics
import subprocess

DATASET = "auto93.csv"
M_RATES = [0.1, 0.3, 0.5, 0.7, 0.9]
SEEDS = [_ for _ in range(1,6)]

def run_sa(seed, m_rate):
    result = subprocess.run(
        ["python", "sa.py", str(seed), DATASET, str(m_rate)],
        capture_output=True,
                text=True,
                check=True
    )
    lines = [line for line in result.stdout.split("\n") if line.strip()]
    last_line = lines[-1]

    final_score = float(last_line.split()[1])
    return final_score

def main():
    mean_scores=[]
    for m in M_RATES:
        scores = []
        for seed in SEEDS:
            score = run_sa(seed, m)
            scores.append(score)

        mean_score = statistics.mean(scores)
        mean_scores.append(mean_score)

        print(f"m_rate = {m}")
        print(f"  scores = {[round(s,4) for s in scores]}")
        print(f"  mean   = {round(mean_score,4)}\n")

    print("| m_rate | Mean Score (n=5) |")
    print("|--------|------------------|")
    for i in range(5):
        print(f"| {M_RATES[i]}    | {mean_scores[i]:.3f}            |")


if __name__ == "__main__":
    main()
