from typing import TypedDict


class StudentData(TypedDict):
    """Describes the structure of student data."""

    lat: float
    lon: float
    time: tuple[str, str]


class Student:
    def __init__(
        self,
        name: str = "",
        lat: float = 0,
        lon: float = 0,
        time: tuple[str, str] = ("HH:MM", "HH:MM"),
    ) -> None:
        self.name = name
        self.lat = lat
        self.lon = lon
        self.time = time

    def get_dict(self) -> dict[str, dict]:
        """Erhalte den Studenten in standardisierter dict-Form:

        {name (str): {"lat": float, "lon": float, "time": (start (str), end (str))}}

        Returns:
            dict[str, dict]: Student in dict-Form
        """
        data_dict = {"lat": self.lat, "lon": self.lon, "time": self.time}

        return {self.name: data_dict}


type CandidateData = tuple[str, float, float, str, str]


class Candidate:
    def __init__(self, name: str, lat: float, lon: float, start: str, end: str) -> None:
        self.name = name
        self.lat = lat
        self.lon = lon
        self.start = start
        self.end = end

    def get_tuple(self) -> tuple:
        return (self.name, self.lat, self.lon, self.start, self.end)
