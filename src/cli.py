import argparse
from pathlib import Path

from src.models import VALID_LEVELS, Student
from src.registry import StudentRegistry
from src.storage import export_students_csv, load_students_json, save_students_json

DEFAULT_DATA_PATH = Path("data/students.json")
SAMPLE_DATA_PATH = Path("data/students.sample.json")


def _load_registry(data_path: Path) -> StudentRegistry:
    source = data_path if data_path.exists() else SAMPLE_DATA_PATH
    return StudentRegistry(load_students_json(source))


def _print_students(students: list[Student]) -> None:
    if not students:
        print("Список пуст.")
        return
    for i, s in enumerate(students, start=1):
        print(
            f"{i}. {s.last_name} {s.first_name} | {s.phone} | "
            f"{s.university} | {s.major} | {s.study_level} | год: {s.arrival_year}"
        )


def interactive_menu(data_path: Path) -> None:
    registry = _load_registry(data_path)
    while True:
        print("\n=== Управление данными малийских студентов ===")
        print("1. Показать всех студентов")
        print("2. Добавить студента")
        print("3. Поиск")
        print("4. Удалить по телефону")
        print("5. Статистика по уровням обучения")
        print("6. Экспорт в CSV")
        print("7. Сохранить и выйти")
        choice = input("Выбор: ").strip()

        if choice == "1":
            _print_students(registry.students)
        elif choice == "2":
            print("Уровни:", ", ".join(VALID_LEVELS))
            student = Student(
                first_name=input("Имя: "),
                last_name=input("Фамилия: "),
                phone=input("Номер телефона: "),
                university=input("Университет: "),
                major=input("Специальность: "),
                study_level=input("Уровень обучения: "),
                arrival_year=int(input("Год прибытия в Россию: ")),
            )
            registry.add_student(student)
            save_students_json(data_path, registry.students)
            print("Студент добавлен.")
        elif choice == "3":
            query = input("Запрос: ")
            _print_students(registry.search(query))
        elif choice == "4":
            phone = input("Номер телефона: ").strip()
            removed = registry.remove_by_phone(phone)
            if removed:
                save_students_json(data_path, registry.students)
                print("Запись удалена.")
            else:
                print("Запись не найдена.")
        elif choice == "5":
            print(registry.stats_by_level())
        elif choice == "6":
            out = Path("data/students_export.csv")
            export_students_csv(out, registry.students)
            print(f"Экспортировано в {out}")
        elif choice == "7":
            save_students_json(data_path, registry.students)
            break
        else:
            print("Неверный выбор.")


def main() -> None:
    parser = argparse.ArgumentParser(description="Управление данными малийских студентов")
    parser.add_argument("--data", type=Path, default=DEFAULT_DATA_PATH)
    parser.add_argument("--list", action="store_true", help="Показать список студентов")
    args = parser.parse_args()

    if args.list:
        registry = _load_registry(args.data)
        _print_students(registry.students)
    else:
        interactive_menu(args.data)


if __name__ == "__main__":
    main()
