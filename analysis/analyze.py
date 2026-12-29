"""Validate the AIONA failover trials and plot estimated interruption."""
import csv
from pathlib import Path
from statistics import mean, median
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

folder = Path(__file__).resolve().parent
interval_ms = 200
groups = {"suspend": [], "silent": []}
with (folder / "trials.csv").open() as source:
    for row in csv.DictReader(source):
        start = int(row["first_failed_seq"])
        recovery = int(row["first_recovered_seq"])
        sent = int(row["sent"])
        lost = sent - int(row["received"])
        # Each test should have just one block of unanswered probes.
        if not (0 < start < recovery < sent == 350 and recovery - start == lost):
            raise ValueError(f"Review probe counts for {row}")
        seconds = lost * interval_ms / 1000
        groups[row["scenario"]].append((int(row["trial"]), seconds, lost))

fig, ax = plt.subplots(figsize=(10, 4.8))
for index, (scenario, trials) in enumerate(groups.items()):
    ids, durations, losses = zip(*sorted(trials))
    if ids != (1, 2, 3, 4, 5):
        raise ValueError(f"Review trial numbers for {scenario}")
    print(scenario, f"mean {mean(durations):.2f}s, median {median(durations):.2f}s,"
          f" range {min(durations)}–{max(durations)}s,"
          f" loss {sum(losses)}/{350*len(ids)} ({100*sum(losses)/(350*len(ids)):.2f}%)")
    positions = [i + (index - 0.5)*0.36 for i in ids]
    bars = ax.bar(positions, durations, width=0.33, color=["#08796D","#274B82"][index],
                  label=["Suspend Link","Silent failure"][index])
    ax.bar_label(bars, fmt="%.1f", padding=4)
ax.set(xticks=range(1,6), xlabel="Trial", ylabel="Estimated interruption (seconds)", ylim=(0,43))
ax.set_title("AIONA   /   OSPF failover from Jakarta to Bandung", loc="left", weight="bold", pad=36)
ax.legend(loc="lower left", bbox_to_anchor=(0,1), ncol=2, frameon=False)
ax.grid(axis="y", alpha=0.18)
ax.set_axisbelow(True)
for edge in ("top","right","left"):
    ax.spines[edge].set_visible(False)
fig.tight_layout()
fig.savefig(folder / "failover.png", dpi=180)
