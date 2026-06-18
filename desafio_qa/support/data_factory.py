import calendar
from dataclasses import dataclass
from random import SystemRandom
from uuid import uuid4


@dataclass
class Student:
    first_name: str
    last_name: str
    email: str
    gender: str
    mobile: str
    birth_day: int
    birth_month: str
    birth_year: int
    subject: str
    hobby: str
    address: str
    state: str
    city: str


@dataclass
class Employee:
    first_name: str
    last_name: str
    email: str
    age: str
    salary: str
    department: str


class DataFactory:
    _random = SystemRandom()
    _state_cities = {
        "NCR": ("Delhi", "Gurgaon", "Noida"),
        "Uttar Pradesh": ("Agra", "Lucknow", "Merrut"),
        "Haryana": ("Karnal", "Panipat"),
        "Rajasthan": ("Jaipur", "Jaiselmer"),
    }

    @staticmethod
    def unique_suffix() -> str:
        return uuid4().hex[:12]

    @staticmethod
    def bookstore_user() -> tuple[str, str]:
        suffix = DataFactory.unique_suffix()
        username = f"qa_elvis_{suffix}"
        password = f"Qa@{suffix}Teste1!"
        return username, password

    @staticmethod
    def student() -> Student:
        suffix = DataFactory.unique_suffix()
        state = DataFactory._random.choice(tuple(DataFactory._state_cities))
        month_number = DataFactory._random.randint(1, 12)
        return Student(
            first_name="Elvis",
            last_name=f"Lisboa{suffix[-5:]}",
            email=f"elvis.qa.{suffix}@teste.com",
            gender=DataFactory._random.choice(("Male", "Female", "Other")),
            mobile=f"41{DataFactory._random.randint(10_000_000, 99_999_999)}",
            birth_day=DataFactory._random.randint(1, 28),
            birth_month=calendar.month_name[month_number],
            birth_year=DataFactory._random.randint(1985, 2002),
            subject=DataFactory._random.choice(
                ("Computer Science", "English", "Maths")
            ),
            hobby=DataFactory._random.choice(
                ("Sports", "Reading", "Music")
            ),
            address=f"Rua de Teste, {DataFactory._random.randint(1, 9999)}",
            state=state,
            city=DataFactory._random.choice(
                DataFactory._state_cities[state]
            ),
        )

    @staticmethod
    def employee(prefix: str = "ElvisQA") -> Employee:
        suffix = DataFactory.unique_suffix()
        return Employee(
            first_name=f"{prefix}{suffix[-5:]}",
            last_name="Lisboa",
            email=f"{prefix.lower()}{suffix[-7:]}@qa.com",
            age=str(DataFactory._random.randint(25, 55)),
            salary=str(DataFactory._random.randrange(3500, 9501, 100)),
            department="Qualidade",
        )

    @staticmethod
    def employees(quantity: int, prefix: str) -> list[Employee]:
        return [
            Employee(
                first_name=f"{prefix}{index:02d}",
                last_name="Lisboa",
                email=f"{prefix.lower()}{index:02d}@qa.com",
                age=str(25 + index),
                salary=str(3700 + (index * 250)),
                department="Qualidade",
            )
            for index in range(1, quantity + 1)
        ]
