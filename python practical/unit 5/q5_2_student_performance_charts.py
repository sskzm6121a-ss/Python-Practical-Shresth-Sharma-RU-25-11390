# Unit: 5
# Question Number: 5.2

import os

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

BASE = os.path.dirname(os.path.abspath(__file__))
rng = np.random.default_rng(7)

subjects = ["Maths", "Physics", "Chemistry", "English", "Computer"]
n = 24
df = pd.DataFrame(rng.integers(30, 100, size=(n, 5)), columns=subjects)
df.insert(0, "Student", [f"Student_{i:02d}" for i in range(1, n + 1)])
df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / (len(subjects) * 100) * 100
df["Grade"] = pd.cut(df["Percentage"], bins=[0, 40, 50, 60, 75, 100.01],
                     labels=["F", "D", "C", "B", "A"], right=False)

print(df.to_string(index=False))
df.to_csv(os.path.join(BASE, "student_scores.csv"), index=False)
avg = df[subjects].mean()
print("\nSubject averages:\n", avg.round(2))
grade_counts = df["Grade"].value_counts().reindex(["A", "B", "C", "D", "F"], fill_value=0)
print("\nGrade distribution:\n", grade_counts)

colors = ["#4C72B0", "#DD8452", "#55A868", "#C44E52", "#8172B3"]

fig, ax = plt.subplots(figsize=(8, 5))
bars = ax.bar(avg.index, avg.values, color=colors, label="Average marks")
ax.bar_label(bars, fmt="%.1f", padding=3)
ax.set_title("Average Marks per Subject")
ax.set_xlabel("Subject")
ax.set_ylabel("Average Marks")
ax.set_ylim(0, 100)
ax.grid(axis="y", linestyle="--", alpha=0.5)
ax.legend()
fig.tight_layout()
fig.savefig(os.path.join(BASE, "bar_chart.png"), dpi=300)
plt.close(fig)

nonzero = grade_counts[grade_counts > 0]
explode = [0.12 if v == nonzero.max() else 0 for v in nonzero.values]
fig, ax = plt.subplots(figsize=(6, 6))
wedges, *_ = ax.pie(nonzero.values, labels=nonzero.index, autopct="%1.1f%%", explode=explode,
                    startangle=90, shadow=True, colors=plt.cm.Set2.colors[:len(nonzero)])
ax.set_title("Grade Distribution")
ax.legend(wedges, [f"Grade {g}" for g in nonzero.index], title="Grades", loc="lower right")
fig.tight_layout()
fig.savefig(os.path.join(BASE, "pie_chart.png"), dpi=300)
plt.close(fig)

fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(df["Percentage"], bins=8, color="#55A868", edgecolor="black", label="Students")
ax.axvline(df["Percentage"].mean(), color="red", linestyle="--", label=f"Mean = {df['Percentage'].mean():.1f}%")
ax.set_title("Distribution of Overall Percentages")
ax.set_xlabel("Percentage")
ax.set_ylabel("Number of Students")
ax.grid(alpha=0.4)
ax.legend()
fig.tight_layout()
fig.savefig(os.path.join(BASE, "histogram.png"), dpi=300)
plt.close(fig)

print("\nSaved: bar_chart.png, pie_chart.png, histogram.png, student_scores.csv")
