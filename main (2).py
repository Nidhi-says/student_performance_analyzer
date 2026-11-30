"""Student Performance Analyzer: runs the full pipeline."""
import analysis
import plots
from dsa import Stack, binary_search, merge_sort, top_n
from models import StudentRegistry


def main():
    # 1. Load and clean data (Pandas)
    df = analysis.load_data("data/students.csv")
    print(f"Loaded {len(df)} students")
    df, missing = analysis.clean_data(df)
    print("Missing values filled with subject median:")
    print(missing.to_string(), "\n")

    # 2. Compute metrics (NumPy + Pandas)
    df = analysis.add_metrics(df)
    print("Department summary")
    print(analysis.department_summary(df).to_string(), "\n")
    print("Subject statistics")
    print(analysis.subject_stats(df).to_string(), "\n")
    print("Grade distribution")
    print(analysis.grade_distribution(df).to_string(), "\n")
    r = analysis.attendance_correlation(df)
    print(f"Correlation between attendance and average marks: {r:.2f}")
    print(f"Students with attendance below 75%: {int(df['low_attendance'].sum())}\n")

    # 3. Build objects (OOP)
    registry = StudentRegistry.from_dataframe(df)
    students = registry.all()
    print(f"Created {len(registry)} Student objects\n")

    # 4. Rank, search and review using our own algorithms (DSA)
    ranked = merge_sort(students, key=lambda s: s.average(), reverse=True)
    print("Top 5 by merge sort:")
    for s in ranked[:5]:
        print("  ", s.describe())

    heap_top = top_n(students, 5, key=lambda s: s.average())
    assert [s.person_id for s in heap_top] == [s.person_id for s in ranked[:5]]
    print("Heap-based top 5 matches merge sort result\n")

    by_id = merge_sort(students, key=lambda s: s.person_id)
    target = 1015
    idx = binary_search(by_id, target, key=lambda s: s.person_id)
    print(f"Binary search for id {target}: {by_id[idx].describe() if idx != -1 else 'not found'}\n")

    stack = Stack()
    for s in ranked[-3:]:                        # three lowest scorers
        stack.push(s)
    print("Students needing support (stack, lowest first):")
    while not stack.is_empty():
        print("  ", stack.pop().describe())

    # 5. Charts (Matplotlib)
    paths = [
        plots.department_bar(analysis.department_summary(df)),
        plots.grade_pie(analysis.grade_distribution(df)),
        plots.average_histogram(df),
        plots.attendance_scatter(df),
        plots.subject_heatmap(df),
    ]
    print("\nCharts saved:", ", ".join(paths))


if __name__ == "__main__":
    main()
