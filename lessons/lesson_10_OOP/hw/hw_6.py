import copy
import re
from abc import ABC, abstractmethod
from typing import Any

# DESCRIPTOR
class ValidatedAttribute:
    """Validate a value before storing it."""

    def __init__(
        self,
        expected_type: type,
        min_value: int | float | None = None,
        max_value: int | float | None = None,
        pattern: str | None = None,
    ) -> None:
        """Set the validation rules."""
        self.expected_type = expected_type
        self.min_value = min_value
        self.max_value = max_value
        self.pattern = pattern
        self.storage_name = ""

    def __set_name__(self, owner: type, name: str) -> None:
        """Set the private storage name for the attribute."""
        self.storage_name = f"_{name}"

    def __get__(self, instance: object | None, owner: type) -> Any:
        """Return the saved value."""
        if instance is None:
            return self
        return getattr(instance, self.storage_name)

    def __set__(self, instance: object, value: Any) -> None:
        """Validate and save the value."""
        if isinstance(value, bool) and self.expected_type is int:
            raise TypeError("Value cannot be bool")

        if not isinstance(value, self.expected_type):
            raise TypeError(f"Expected {self.expected_type.__name__}")

        if isinstance(value, str) and self.pattern:
            if not re.fullmatch(self.pattern, value):
                raise ValueError("Invalid format")

        if self.min_value is not None and value < self.min_value:
            raise ValueError(f"Value must be at least {self.min_value}")

        if self.max_value is not None and value > self.max_value:
            raise ValueError(f"Value must be at most {self.max_value}")

        setattr(instance, self.storage_name, value)


class Person:
    """Store information shared by people."""

    age = ValidatedAttribute(int, min_value=0, max_value=120)
    email = ValidatedAttribute(str, pattern=r"[^@\s]+@[^@\s]+\.[^@\s]+")

    def __init__(self, name: str, surname: str, age: int, email: str) -> None:
        """Create a person."""
        self.name = name
        self.surname = surname
        self.age = age
        self.email = email

    def __str__(self) -> str:
        """Return a readable description."""
        return f"{self.name} {self.surname}, age {self.age}"

    def __repr__(self) -> str:
        """Return a technical description."""
        return (
            f"{type(self).__name__}("
            f"name={self.name!r}, surname={self.surname!r}, "
            f"age={self.age!r}, email={self.email!r})"
        )


class Student(Person):
    """Store student information."""

    average_grade = ValidatedAttribute(float, min_value=0, max_value=100)

    def __init__(
        self,
        name: str,
        surname: str,
        age: int,
        email: str,
        group_number: str,
        courses: list[str],
        average_grade: float,
    ) -> None:
        """Create a student."""
        super().__init__(name, surname, age, email)
        self.group_number = group_number
        self.courses = courses
        self.average_grade = average_grade

    def __lt__(self, other: object) -> bool:
        """Compare students by average grade."""
        if not isinstance(other, Student):
            return NotImplemented
        return self.average_grade < other.average_grade


class Teacher(Person):
    """Store teacher information."""

    experience = ValidatedAttribute(int, min_value=0)
    hourly_rate = ValidatedAttribute(float, min_value=0)

    def __init__(
        self,
        name: str,
        surname: str,
        age: int,
        email: str,
        specialization: str,
        experience: int,
        hourly_rate: float,
    ) -> None:
        """Create a teacher."""
        super().__init__(name, surname, age, email)
        self.specialization = specialization
        self.experience = experience
        self.hourly_rate = hourly_rate

    def __lt__(self, other: object) -> bool:
        """Compare teachers by experience."""
        if not isinstance(other, Teacher):
            return NotImplemented
        return self.experience < other.experience


class Administrator(Person):
    """Store administrator information."""

    def __init__(
        self,
        name: str,
        surname: str,
        age: int,
        email: str,
        position: str,
        access_level: int,
    ) -> None:
        """Create an administrator."""
        super().__init__(name, surname, age, email)
        self.position = position
        self.access_level = access_level


class Prototype:
    """Allow objects to be copied."""

    def clone(self) -> Any:
        """Return an independent deep copy."""
        return copy.deepcopy(self)


class StudyGroup(Prototype):
    """Store a study group and its students."""

    def __init__(self, name: str, students: list[Student]) -> None:
        """Create a study group."""
        self.name = name
        self.students = students


class CourseTemplate(Prototype):
    """Store a course template."""

    def __init__(
        self,
        title: str,
        sections: list[str],
        metadata: dict[str, Any],
    ) -> None:
        """Create a course template."""
        self.title = title
        self.sections = sections
        self.metadata = metadata


class StudyPlan(Prototype):
    """Store a study plan."""

    def __init__(
        self,
        name: str,
        courses: list[str],
        details: dict[str, Any],
    ) -> None:
        """Create a study plan."""
        self.name = name
        self.courses = courses
        self.details = details


class ReportGenerator(ABC):
    """Generate reports using the same sequence of steps."""

    def generate(self, items: list[Any]) -> str:
        """Collect, check, and format report data."""
        data = self.collect(items)
        self.validate(data)
        return self.format_report(data)

    @abstractmethod
    def collect(self, items: list[Any]) -> list[Any]:
        """Select items for the report."""
        raise NotImplementedError

    @abstractmethod
    def validate(self, data: list[Any]) -> None:
        """Check that there is data to report."""
        raise NotImplementedError

    @abstractmethod
    def format_report(self, data: list[Any]) -> str:
        """Format the report text."""
        raise NotImplementedError


class StudentReport(ReportGenerator):
    """Generate a report about students."""

    def collect(self, items: list[Any]) -> list[Student]:
        """Select students."""
        return [item for item in items if isinstance(item, Student)]

    def validate(self, data: list[Student]) -> None:
        """Check that at least one student was found."""
        if not data:
            raise ValueError("No students found")

    def format_report(self, data: list[Student]) -> str:
        """Format student names and grades."""
        lines = [
            f"{student.name} {student.surname}: {student.average_grade}"
            for student in data
        ]
        return "Student report" + "\n".join(lines)


class TeacherReport(ReportGenerator):
    """Generate a report about teachers."""

    def collect(self, items: list[Any]) -> list[Teacher]:
        """Select teachers."""
        return [item for item in items if isinstance(item, Teacher)]

    def validate(self, data: list[Teacher]) -> None:
        """Check that at least one teacher was found."""
        if not data:
            raise ValueError("No teachers found")

    def format_report(self, data: list[Teacher]) -> str:
        """Format teacher names and experience."""
        lines = [
            f"{teacher.name} {teacher.surname}: {teacher.experience} years"
            for teacher in data
        ]
        return "Teacher report" + "\n".join(lines)


class StudyGroupReport(ReportGenerator):
    """Generate a report about study groups."""

    def collect(self, items: list[Any]) -> list[StudyGroup]:
        """Select study groups."""
        return [item for item in items if isinstance(item, StudyGroup)]

    def validate(self, data: list[StudyGroup]) -> None:
        """Check that at least one group was found."""
        if not data:
            raise ValueError("No study groups found")

    def format_report(self, data: list[StudyGroup]) -> str:
        """Format group names and student counts."""
        lines = [
            f"{group.name}: {len(group.students)} students"
            for group in data
        ]
        return "Study group report" + "\n".join(lines)


anna = Student(
    "Anna", "Koval", 20, "anna@example.com",
    "A-1", ["Python", "Math"], 92.5,
)
oleh = Student(
    "Oleh", "Shevchenko", 22, "oleh@example.com",
    "A-1", ["Python"], 85.0,
)

teacher1 = Teacher(
    "Iryna", "Bondar", 35, "iryna@example.com",
    "Programming", 10, 800.0,
)
teacher2 = Teacher(
    "Mark", "Tkachenko", 40, "mark@example.com",
    "Math", 15, 950.0,
)

admin = Administrator(
    "Olena", "Melnyk", 30, "olena@example.com",
    "Manager", 2,
)

print(anna)
print(repr(anna))
print("Anna has a lower grade than Oleh:", anna < oleh)
print("Teacher 1 has less experience:", teacher1 < teacher2)

group = StudyGroup("A-1", [anna, oleh])
group_copy = group.clone()
group_copy.students.append(
    Student("Maria", "Ivanenko", 19, "maria@example.com", "A-1", [], 88.0)
)

print("Original group size:", len(group.students))
print("Copied group size:", len(group_copy.students))

course = CourseTemplate(
    "Python Basics",
    ["Variables", "Classes"],
    {"level": "beginner"},
)
course_copy = course.clone()
course_copy.metadata["level"] = "advanced"

print("Original course level:", course.metadata["level"])
print("Copied course level:", course_copy.metadata["level"])

plan = StudyPlan(
    "Python Plan",
    ["Python Basics"],
    {"weeks": 8},
)
plan_copy = plan.clone()
plan_copy.details["weeks"] = 10

print("Original plan weeks:", plan.details["weeks"])
print("Copied plan weeks:", plan_copy.details["weeks"])

people = [anna, oleh, teacher1, teacher2, admin]
groups = [group]

print()
print(StudentReport().generate(people))
print()
print(TeacherReport().generate(people))
print()
print(StudyGroupReport().generate(groups))