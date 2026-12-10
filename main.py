import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

skills = ["Python", "SQL", "Statistics", "ML modeling", "Charts and communication",
          "Deployment", "Git and software habits", "Business sense"]

# What each role usually needs (0-5). Illustrative placeholders, not official numbers.
needed = pd.DataFrame({
    "Data Analyst":      [3, 5, 3, 2, 5, 1, 2, 4],
    "Data Scientist":    [4, 4, 4, 4, 4, 2, 3, 4],
    "ML Engineer":       [5, 3, 3, 4, 3, 5, 5, 3],
}, index=skills)

# A sample learner right after finishing the course. Replace with your own honest ratings.
mine = pd.Series([3, 2, 3, 3, 3, 2, 3, 1], index=skills, name="my level")

gaps = needed.sub(mine, axis=0).clip(lower=0)            # only count skills where I am below the need
summary = pd.DataFrame({"total gap": gaps.sum(), "skills below target": (gaps > 0).sum()})
summary = summary.sort_values("total gap")
print("Distance to each role (smaller = closer):")
print(summary.to_string())

closest = summary.index[0]
print(f"\nClosest role for this learner: {closest}")
print(f"Biggest gaps for {closest}, in order:")
top = gaps[closest][gaps[closest] > 0].sort_values(ascending=False)
for name, g in top.items():
    print(f"  {name}: need {int(needed.loc[name, closest])}, have {int(mine[name])}  (gap {int(g)})")


BLUE, ORANGE, INK_SOFT = "#2a6fdb", "#e8663a", "#555555"
order = needed[closest].sub(mine).sort_values().index           # smallest gap first, biggest at the top of the chart
y = np.arange(len(order))
fig, ax = plt.subplots(figsize=(8.5, 4.2))
ax.barh(y + 0.19, needed.loc[order, closest], height=0.36, color=ORANGE, label=f"typical need: {closest}")
ax.barh(y - 0.19, mine[order], height=0.36, color=BLUE, label="my level")
ax.set_yticks(y)
ax.set_yticklabels(order)
ax.set_xlim(0, 5.6)
ax.set_xlabel("level (0 = none, 5 = can teach it)")
ax.set_title(f"Sample skills gap for the closest role ({closest})", loc="left")
ax.legend(frameon=False, loc="lower right")
ax.grid(axis="x", alpha=0.25)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
plt.tight_layout()
plt.show()