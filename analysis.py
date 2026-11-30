"""Data loading, cleaning and analysis with Pandas and NumPy."""
import numpy as np
import pandas as pd

from models import SUBJECTS


def load_data(path: str) -> pd.DataFrame:
    return pd.read_csv(path)


def clean_data(df: pd.DataFrame):
    """Fill missing marks with each subject's median. Returns (clean_df, missing_counts)."""
    missing = df[SUBJECTS].isna().sum()
    clean = df.copy()
    clean[SUBJECTS] = clean[SUBJECTS].fillna(clean[SUBJECTS].median())
    clean[SUBJECTS] = clean[SUBJECTS].astype(int)
    return clean, missing[missing > 0]


def add_metrics(df: pd.DataFrame) -> pd.DataFrame:
    """Add average, grade, z-score and attendance flag using vectorised NumPy operations."""
    out = df.copy()
    marks = out[SUBJECTS].to_numpy()
    out["average"] = marks.mean(axis=1).round(2)

    avg = out["average"].to_numpy()
    out["z_score"] = ((avg - avg.mean()) / avg.std()).round(2)
    out["grade"] = np.select([avg >= 90, avg >= 80, avg >= 70, avg >= 60],
                             ["A+", "A", "B", "C"], default="D")
    out["low_attendance"] = out["attendance"] < 75
    return out


def department_summary(df: pd.DataFrame) -> pd.DataFrame:
    return (df.groupby("department")
              .agg(students=("student_id", "count"),
                   avg_marks=("average", "mean"),
                   best=("average", "max"),
                   avg_attendance=("attendance", "mean"))
              .round(2)
              .sort_values("avg_marks", ascending=False))


def subject_stats(df: pd.DataFrame) -> pd.DataFrame:
    marks = df[SUBJECTS].to_numpy()
    return pd.DataFrame({
        "mean": marks.mean(axis=0),
        "median": np.median(marks, axis=0),
        "std": marks.std(axis=0),
        "p90": np.percentile(marks, 90, axis=0),
    }, index=SUBJECTS).round(2)


def grade_distribution(df: pd.DataFrame) -> pd.Series:
    order = ["A+", "A", "B", "C", "D"]
    return df["grade"].value_counts().reindex(order, fill_value=0)


def attendance_correlation(df: pd.DataFrame) -> float:
    return float(np.corrcoef(df["attendance"], df["average"])[0, 1])
