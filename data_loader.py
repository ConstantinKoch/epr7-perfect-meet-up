"""Load students and candidates from a CSV file."""

__author__ = "9064885, Koch, 8636788, Kontai"
__credits__ = """Thanks to ChatGPT for assistance with project structure,
            debugging, test cases, and documentation."""

from pathlib import Path
from tempfile import TemporaryDirectory


def load_data(path):
    """Read students and candidates from a CSV file."""
    students = {}
    candidates = []
    section = None

    with open(path, "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()

            if line == "":
                continue

            if line == "[STUDENTS]":
                section = "students"
                continue

            if line == "[CANDIDATES]":
                section = "candidates"
                continue

            parts = line.split(";")

            name = parts[0]
            lat = float(parts[1])
            lon = float(parts[2])
            start = parts[3]
            end = parts[4]

            if section == "students":
                students[name] = {"lat": lat, "lon": lon, "time": (start, end)}
            elif section == "candidates":
                candidates.append((name, lat, lon, start, end))
    return students, candidates


if __name__ == "__main__":
    path = Path(__file__).resolve().parent
    students, candidates = load_data(path / "Beispiel_csv_kml" / "meetup.csv")

    # Test 1: Check the number of students
    assert len(students) == 9

    # Test 2: Check the number of candidates
    assert len(candidates) == 6

    # Test 3: Check the coordinate data type
    assert isinstance(students["Anna"]["lat"], float)

    with TemporaryDirectory() as tmp:
        test_path = Path(tmp) / "test.csv"

        # Test: Single entries and blank lines
        test_path.write_text(
            "[STUDENTS]\n\nAnna;50.1;8.6;09:00;12:00\n\n[CANDIDATES]\nCafe;50.1;8.6;08:00;18:00\n",
            encoding="utf-8",
        )

        students, candidates = load_data(test_path)

        assert len(students) == 1
        assert len(candidates) == 1
        assert students["Anna"]["lat"] == 50.1

        # Test: Empty sections
        test_path.write_text(
            "[STUDENTS]\n[CANDIDATES]\n",
            encoding="utf-8",
        )

        assert load_data(test_path) == ({}, [])

    print("All tests passed.")
