"""Charts saved as PNG files using Matplotlib."""
import os

import matplotlib
matplotlib.use("Agg")          # no display needed; just write image files
import matplotlib.pyplot as plt
import numpy as np

from models import SUBJECTS


def _save(fig, folder, name):
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, name)
    fig.tight_layout()
    fig.savefig(path, dpi=130)
    plt.close(fig)
    return path


def department_bar(summary, folder="charts"):
    fig, ax = plt.subplots(figsize=(6, 4))
    bars = ax.bar(summary.index, summary["avg_marks"], color="#4C78A8")
    ax.bar_label(bars, fmt="%.1f")
    ax.set_title("Average Marks by Department")
    ax.set_xlabel("Department"); ax.set_ylabel("Average marks")
    ax.set_ylim(0, 100)
    return _save(fig, folder, "department_avg.png")


def grade_pie(dist, folder="charts"):
    fig, ax = plt.subplots(figsize=(5, 5))
    dist = dist[dist > 0]
    ax.pie(dist, labels=dist.index, autopct="%1.0f%%", startangle=90)
    ax.set_title("Grade Distribution")
    return _save(fig, folder, "grade_distribution.png")


def average_histogram(df, folder="charts"):
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.hist(df["average"], bins=8, color="#59A14F", edgecolor="white")
    ax.axvline(df["average"].mean(), color="red", linestyle="--", label="Mean")
    ax.set_title("Distribution of Student Averages")
    ax.set_xlabel("Average marks"); ax.set_ylabel("Number of students")
    ax.legend()
    return _save(fig, folder, "average_histogram.png")


def attendance_scatter(df, folder="charts"):
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.scatter(df["attendance"], df["average"], alpha=0.7)
    slope, intercept = np.polyfit(df["attendance"], df["average"], 1)   # trend line
    xs = np.linspace(df["attendance"].min(), df["attendance"].max(), 50)
    ax.plot(xs, slope * xs + intercept, color="red", label=f"Trend (slope {slope:.2f})")
    ax.set_title("Attendance vs Average Marks")
    ax.set_xlabel("Attendance (%)"); ax.set_ylabel("Average marks")
    ax.legend()
    return _save(fig, folder, "attendance_vs_marks.png")


def subject_heatmap(df, folder="charts"):
    corr = df[SUBJECTS].corr().to_numpy()
    fig, ax = plt.subplots(figsize=(5.5, 4.5))
    im = ax.imshow(corr, cmap="Blues", vmin=0, vmax=1)
    ax.set_xticks(range(len(SUBJECTS)), SUBJECTS, rotation=30, ha="right")
    ax.set_yticks(range(len(SUBJECTS)), SUBJECTS)
    for i in range(len(SUBJECTS)):
        for j in range(len(SUBJECTS)):
            ax.text(j, i, f"{corr[i, j]:.2f}", ha="center", va="center",
                    color="white" if corr[i, j] > 0.85 else "black")
    ax.set_title("Correlation Between Subjects")
    fig.colorbar(im, ax=ax)
    return _save(fig, folder, "subject_correlation.png")
