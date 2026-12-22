from dataclasses import asdict, dataclass

VALID_LEVELS = ("Бакалавриат", "Магистратура", "Специалитет", "Аспирантура")


@dataclass
class Student:
    first_name: str
    last_name: str
    phone: str
    university: str
    major: str
    study_level: str
    arrival_year: int

    def validate(self) -> None:
        if not self.first_name.strip() or not self.last_name.strip():
            raise ValueError("Имя и фамилия обязательны.")
        if not self.phone.strip():
            raise ValueError("Номер телефона обязателен.")
        if not self.university.strip() or not self.major.strip():
            raise ValueError("Университет и специальность обязательны.")
        if self.study_level not in VALID_LEVELS:
            raise ValueError(f"Некорректный уровень обучения: {self.study_level}")
        if not (1990 <= self.arrival_year <= 2030):
            raise ValueError("Некорректный год прибытия в Россию.")

    def to_dict(self) -> dict:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict) -> "Student":
        student = cls(
            first_name=str(data["first_name"]).strip(),
            last_name=str(data["last_name"]).strip(),
            phone=str(data["phone"]).strip(),
            university=str(data["university"]).strip(),
            major=str(data["major"]).strip(),
            study_level=str(data["study_level"]).strip(),
            arrival_year=int(data["arrival_year"]),
        )
        student.validate()
        return student
