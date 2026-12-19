"""Holds classes for Student and Candidates"""

__author__ = "9064885, Koch, 8636788, Kontai"
__credits__ = """Thanks to ChatGPT for assistance with project structure,
            debugging, test cases, and documentation."""

from typing import TypedDict


class StudentData(TypedDict):
    """Describes the structure of student data."""

    lat: float
    lon: float
    time: tuple[str, str]


class Student:
    """Represent a student and their availability."""

    def __init__(
        self,
        name: str = "",
        lat: float = 0,
        lon: float = 0,
        time: tuple[str, str] = ("HH:MM", "HH:MM"),
    ) -> None:
        """Initialize a student."""
        self.name = name
        self.lat = lat
        self.lon = lon
        self.time = time

    def get_dict(self) -> dict[str, dict]:
        """Get a student as dict:

        {name (str): {"lat": float, "lon": float, "time": (start (str), end (str))}}

        Returns:
            dict[str, dict]: Student as dict
        """
        data_dict = {"lat": self.lat, "lon": self.lon, "time": self.time}

        return {self.name: data_dict}


type CandidateData = tuple[str, float, float, str, str]


class Candidate:
    """Represent a potential meeting point."""

    def __init__(self, name: str, lat: float, lon: float, start: str, end: str) -> None:
        """Initialize a meeting point."""
        self.name = name
        self.lat = lat
        self.lon = lon
        self.start = start
        self.end = end

    def get_tuple(self) -> tuple:
        """Return the candidate as a tuple."""
        return (self.name, self.lat, self.lon, self.start, self.end)


if __name__ == "__main__":
    # Student test cases
    student_cases = [
        ("Anna", 50.1, 8.6, ("09:00", "12:00")),
        ("Ben", 0.0, 0.0, ("00:00", "23:59")),
        ("Lisa", -33.9, 151.2, ("14:00", "16:00")),
    ]

    for name, lat, lon, time in student_cases:
        student = Student(name, lat, lon, time)

        # Test constructor
        assert student.name == name
        assert student.lat == lat
        assert student.lon == lon
        assert student.time == time

        # Test dictionary conversion
        assert student.get_dict() == {
            name: {
                "lat": lat,
                "lon": lon,
                "time": time,
            }
        }

    # Candidate test cases
    candidate_cases = [
        ("Cafe", 50.1, 8.6, "08:00", "18:00"),
        ("Library", 0.0, 0.0, "00:00", "23:59"),
        ("Park", -33.9, 151.2, "12:00", "16:00"),
    ]

    for name, lat, lon, start, end in candidate_cases:
        candidate = Candidate(name, lat, lon, start, end)

        # Test constructor
        assert candidate.name == name
        assert candidate.lat == lat
        assert candidate.lon == lon
        assert candidate.start == start
        assert candidate.end == end

        # Test tuple conversion
        assert candidate.get_tuple() == (name, lat, lon, start, end)

    print("All data class tests passed.")
