# Student Performance Analyzer (Python)

A Python project that loads student marks from a CSV file, cleans and analyses the data, models students as objects, ranks and searches them using algorithms written from scratch, and visualises the results.

It combines **NumPy, Pandas, Matplotlib, Data Structures and Algorithms, and Object-Oriented Programming** in one pipeline.

## Project structure

| File | What it does |
|---|---|
| `generate_data.py` | Creates `data/students.csv` (40 fictional students, fixed random seed, a few missing values on purpose) |
| `models.py` | **OOP:** abstract base class `Person`, subclass `Student`, and `StudentRegistry` |
| `dsa.py` | **DSA:** merge sort, binary search, heap-based top-N, and a stack, all implemented manually |
| `analysis.py` | **Pandas + NumPy:** loading, cleaning, metrics, group-by summaries, statistics |
| `plots.py` | **Matplotlib:** five charts saved to `charts/` |
| `main.py` | Runs the whole pipeline and prints the results |
| `test_dsa.py` | Tests for the algorithms, checked against Python's built-in functions |

## How each skill is used

**Pandas:** reads the CSV, finds and fills missing marks with each subject's median, and uses `groupby().agg()` for department summaries and `value_counts()` for grade distribution.

**NumPy:** vectorised average per student (`mean(axis=1)`), z-scores, `np.select` for grades, `np.percentile`, `np.corrcoef` for the attendance-marks correlation, and `np.polyfit` for the trend line.

**Matplotlib:** bar chart (department averages), pie chart (grades), histogram (distribution of averages), scatter plot with trend line (attendance vs marks) and a correlation heatmap.

**OOP:** abstraction (`Person` is an abstract class), inheritance (`Student` extends `Person`), encapsulation (attendance is validated through a property setter), polymorphism (`describe()`), and operator overloading (`__lt__` so students can be compared). `StudentRegistry` builds objects from a DataFrame using a class method.

**Data Structures and Algorithms:**
- Merge sort: stable, O(n log n), used to rank students by average marks
- Binary search: O(log n), used to look up a student by id in a sorted list
- Min-heap (via `heapq`): finds the top N students in O(m log n), and `main.py` checks it gives the same answer as merge sort
- Stack: reviews the lowest-scoring students in reverse order
- Dictionary (hash map): O(1) lookup by id inside `StudentRegistry`

## Sample findings

- Marks and attendance are strongly related (correlation about 0.86), so attendance is a good early indicator of performance.
- Students with attendance below 75% are flagged automatically.
- Department averages, subject statistics and the grade distribution are printed and charted.

## Charts

| | |
|---|---|
| ![Department averages](charts/department_avg.png) | ![Grades](charts/grade_distribution.png) |
| ![Histogram](charts/average_histogram.png) | ![Attendance vs marks](charts/attendance_vs_marks.png) |
| ![Subject correlation](charts/subject_correlation.png) | |

## How to run

```bash
pip install -r requirements.txt
python generate_data.py     # optional: the CSV is already included
python main.py              # runs the full analysis and saves charts
python test_dsa.py          # runs the algorithm tests (or: python -m pytest)
```

## Tech

Python 3, NumPy, Pandas, Matplotlib

## Note

All student data is fictional and randomly generated.
