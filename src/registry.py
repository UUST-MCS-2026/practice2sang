from src.models import Student


class StudentRegistry:
    def __init__(self, students: list[Student] | None = None) -> None:
        self.students: list[Student] = list(students) if students else []

    def add_student(self, student: Student) -> None:
        student.validate()
        if any(s.phone == student.phone for s in self.students):
            raise ValueError(f"Студент с номером {student.phone} уже существует.")
        self.students.append(student)

    def remove_by_phone(self, phone: str) -> bool:
        before = len(self.students)
        self.students = [s for s in self.students if s.phone != phone]
        return len(self.students) < before

    def update_student(self, phone: str, updated: Student) -> bool:
        updated.validate()
        for idx, s in enumerate(self.students):
            if s.phone == phone:
                self.students[idx] = updated
                return True
        return False

    def search(self, query: str) -> list[Student]:
        needle = query.strip().lower()
        if not needle:
            return list(self.students)
        return [
            s
            for s in self.students
            if needle in s.first_name.lower()
            or needle in s.last_name.lower()
            or needle in s.phone.lower()
            or needle in s.university.lower()
            or needle in s.major.lower()
            or needle in s.study_level.lower()
            or needle in str(s.arrival_year)
        ]

    def filter_by_university(self, university: str) -> list[Student]:
        needle = university.strip().lower()
        return [s for s in self.students if needle in s.university.lower()]

    def filter_by_level(self, study_level: str) -> list[Student]:
        return [s for s in self.students if s.study_level == study_level]

    def filter_by_arrival_year(self, arrival_year: int) -> list[Student]:
        return [s for s in self.students if s.arrival_year == arrival_year]

    def stats_by_level(self) -> dict[str, int]:
        counts: dict[str, int] = {}
        for s in self.students:
            counts[s.study_level] = counts.get(s.study_level, 0) + 1
        return counts
