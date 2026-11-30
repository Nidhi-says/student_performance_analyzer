"""Object-oriented model of students and a registry to manage them."""
from abc import ABC, abstractmethod

SUBJECTS = ["Mathematics", "Programming", "Electronics", "Communication"]


class Person(ABC):
    """Abstract base class: anything with an id and a name."""

    def __init__(self, person_id: int, name: str):
        self.person_id = person_id
        self.name = name

    @abstractmethod
    def describe(self) -> str:
        """Each subclass describes itself differently."""


class Student(Person):
    """A student with marks in several subjects (inheritance from Person)."""

    def __init__(self, person_id: int, name: str, department: str,
                 attendance: int, marks: dict):
        super().__init__(person_id, name)
        self.department = department
        self._attendance = 0
        self.attendance = attendance          # goes through the validating setter
        self.marks = dict(marks)

    # Encapsulation: validate attendance through a property
    @property
    def attendance(self) -> int:
        return self._attendance

    @attendance.setter
    def attendance(self, value: int) -> None:
        if not 0 <= value <= 100:
            raise ValueError("Attendance must be between 0 and 100")
        self._attendance = value

    def average(self) -> float:
        return sum(self.marks.values()) / len(self.marks)

    def grade(self) -> str:
        avg = self.average()
        if avg >= 90: return "A+"
        if avg >= 80: return "A"
        if avg >= 70: return "B"
        if avg >= 60: return "C"
        return "D"

    def describe(self) -> str:                # polymorphism: implements Person.describe
        return (f"{self.name} ({self.department}) - avg {self.average():.1f}, "
                f"grade {self.grade()}, attendance {self.attendance}%")

    def __repr__(self) -> str:
        return f"Student(id={self.person_id}, name={self.name!r}, avg={self.average():.1f})"

    def __lt__(self, other: "Student") -> bool:   # lets Students be compared and sorted
        return self.average() < other.average()


class StudentRegistry:
    """Stores students; a dict gives O(1) lookup by id."""

    def __init__(self):
        self._by_id = {}

    def add(self, student: Student) -> None:
        if student.person_id in self._by_id:
            raise ValueError(f"Duplicate student id {student.person_id}")
        self._by_id[student.person_id] = student

    def get(self, person_id: int):
        return self._by_id.get(person_id)

    def all(self) -> list:
        return list(self._by_id.values())

    def __len__(self) -> int:
        return len(self._by_id)

    @classmethod
    def from_dataframe(cls, df) -> "StudentRegistry":
        registry = cls()
        for row in df.itertuples(index=False):
            marks = {s: int(getattr(row, s)) for s in SUBJECTS}
            registry.add(Student(int(row.student_id), row.name, row.department,
                                 int(row.attendance), marks))
        return registry
