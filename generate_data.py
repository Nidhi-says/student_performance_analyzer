"""Generates data/students.csv with fictional student records (fixed random seed)."""
import numpy as np
import pandas as pd

rng = np.random.default_rng(42)

first = ["Arun", "Divya", "Karthik", "Meena", "Rahul", "Priya", "Sanjay", "Nisha",
         "Vikram", "Anjali", "Harini", "Naveen", "Keerthi", "Dinesh", "Swetha", "Gokul"]
last = ["Kumar", "Lakshmi", "Raj", "S", "V", "N", "M", "R", "T", "P"]
departments = ["CSE", "ECE", "IT", "MECH"]
subjects = ["Mathematics", "Programming", "Electronics", "Communication"]

n = 40
names = [f"{rng.choice(first)} {rng.choice(last)}" for _ in range(n)]
dept = rng.choice(departments, size=n)
attendance = rng.integers(60, 100, size=n)

# Marks depend on attendance plus a per-student "ability" factor, so subjects are
# correlated with each other and the data has realistic patterns to analyse
base = 52 + (attendance - 60) * 0.8
ability = rng.normal(0, 9, n)
marks = {s: np.clip(base + ability + rng.normal(0, 6, n), 35, 100).round().astype(int)
         for s in subjects}

df = pd.DataFrame({"student_id": np.arange(1001, 1001 + n), "name": names,
                   "department": dept, "attendance": attendance, **marks})

# Introduce a few missing values on purpose, to demonstrate data cleaning
for col, idx in [("Mathematics", 3), ("Programming", 11), ("Electronics", 20), ("Communication", 29)]:
    df[col] = df[col].astype("float")
    df.loc[idx, col] = np.nan

df.to_csv("data/students.csv", index=False)
print(f"Wrote {len(df)} rows to data/students.csv")
