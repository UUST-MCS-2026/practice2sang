import csv
import json
from pathlib import Path
from typing import Iterable

from src.models import Student

FIELDNAMES = [
    "first_name",
    "last_name",
    "phone",
    "university",
    "major",
    "study_level",
    "arrival_year",
]


def load_students_json(path: Path) -> list[Student]:
    if not path.exists():
        return []
    raw = json.loads(path.read_text(encoding="utf-8"))
    return [Student.from_dict(item) for item in raw]


def save_students_json(path: Path, students: Iterable[Student]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = [s.to_dict() for s in students]
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def export_students_csv(path: Path, students: Iterable[Student]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8-sig") as fh:
        writer = csv.DictWriter(fh, fieldnames=FIELDNAMES)
        writer.writeheader()
        for student in students:
            writer.writerow(student.to_dict())
