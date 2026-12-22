import tempfile
import unittest
from pathlib import Path

from src.models import Student
from src.registry import StudentRegistry
from src.storage import export_students_csv, load_students_json, save_students_json


class TestStudentRegistry(unittest.TestCase):
    def setUp(self) -> None:
        self.s1 = Student(
            first_name="Moussa",
            last_name="Diarra",
            phone="+79000000001",
            university="УУНиТ",
            major="Прикладная математика",
            study_level="Бакалавриат",
            arrival_year=2023,
        )
        self.s2 = Student(
            first_name="Aminata",
            last_name="Traore",
            phone="+79000000002",
            university="УГНТУ",
            major="Информатика",
            study_level="Магистратура",
            arrival_year=2024,
        )

    def test_add_and_duplicate_phone(self) -> None:
        reg = StudentRegistry()
        reg.add_student(self.s1)
        self.assertEqual(len(reg.students), 1)
        with self.assertRaises(ValueError):
            reg.add_student(self.s1)

    def test_search_and_filters(self) -> None:
        reg = StudentRegistry([self.s1, self.s2])
        self.assertEqual(len(reg.search("traore")), 1)
        self.assertEqual(len(reg.filter_by_university("УУНиТ")), 1)
        self.assertEqual(len(reg.filter_by_arrival_year(2024)), 1)
        self.assertEqual(reg.stats_by_level()["Бакалавриат"], 1)

    def test_remove_and_update(self) -> None:
        reg = StudentRegistry([self.s1])
        updated = Student(
            first_name="Moussa",
            last_name="Diarra",
            phone="+79000000001",
            university="УУНиТ",
            major="Компьютерные науки",
            study_level="Магистратура",
            arrival_year=2023,
        )
        self.assertTrue(reg.update_student("+79000000001", updated))
        self.assertEqual(reg.students[0].study_level, "Магистратура")
        self.assertTrue(reg.remove_by_phone("+79000000001"))
        self.assertEqual(len(reg.students), 0)

    def test_json_and_csv_storage(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            json_path = Path(tmp) / "students.json"
            csv_path = Path(tmp) / "students.csv"
            save_students_json(json_path, [self.s1, self.s2])
            loaded = load_students_json(json_path)
            self.assertEqual(len(loaded), 2)
            export_students_csv(csv_path, loaded)
            self.assertTrue(csv_path.exists())


if __name__ == "__main__":
    unittest.main()
