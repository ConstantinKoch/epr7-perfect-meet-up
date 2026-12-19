"""Kombiniert die anderen Module um eine Pipeline von auslesen, über optimale Kandidaten finden,
zum .kml-Export
"""

from pathlib import Path

from data_classes import Candidate, CandidateData, Student, StudentData
from data_loader import load_data
from geography import distance
from optimization import find_min_sum, find_optimal
from time_filter import filter_by_time
from visualization import export_kml


def _parse_students(
    students: dict[str, StudentData],
) -> list[Student]:
    """Parses a Student objects from a list of dict

    Args:
        students (dict[str, StudentData]): student data in dict form

    Returns:
        list[Student]: List of Student objects
    """
    try:
        parsed_students: list[Student] = [
            Student(name, data["lat"], data["lon"], data["time"])
            for name, data in students.items()
        ]
        return parsed_students
    except ValueError:
        print("ValueError!")
        return []


def _parse_candidates(candidates: list[CandidateData]) -> list[Candidate]:
    """Parses a Candidate objects from a list

    Args:
        candidates: list[CandidateData]: candidate data in list form

    Returns:
        list[Candidate]: List of Student objects
    """
    try:
        parsed_candidates: list[Candidate] = [
            Candidate(name, lat, lon, start, end) for name, lat, lon, start, end in candidates
        ]
        return parsed_candidates
    except ValueError:
        print("ValueError!")
        return []


def run_planner(filepath: Path) -> None:
    """Bekommt einen Dateipfad und liest die .csv Datei an der Stelle ein. Dann werden über
    Zeitfilter und min_sum sowie minimax optimale Kandidaten ausgerechnet und am Schluss als
    als .kml exportiert und in der Konsole ausgegeben

    Args:
        filepath (Path): Pfad zur .csv-Datei
    """
    students, candidates = load_data(filepath)
    filtered_candidates = filter_by_time(candidates, students)
    min_meet = find_min_sum(filtered_candidates, students)
    minimax_meet = find_optimal(filtered_candidates, students)
    if minimax_meet is None or min_meet is None:
        print("Keine passende Location für alle Studenten verfügbar!")
        return
    parsed_students = _parse_students(students)
    p_minimax, p_min = _parse_candidates([minimax_meet, min_meet])

    total_distance = sum(
        distance(student.lat, student.lon, p_min.lat, p_min.lon) for student in parsed_students
    )
    max_distance = max(
        distance(student.lat, student.lon, p_minimax.lat, p_minimax.lon)
        for student in parsed_students
    )

    result = str(Path(__file__).resolve().parent / "result")
    export_kml(result, parsed_students, p_min, p_minimax)

    print(f"MinSum: {p_min.name}")
    print(f"Gesamtdistanz: {total_distance:.2f} km")

    print(f"Minimax: {p_minimax.name}")
    print(f"Maximale Distanz: {max_distance:.2f} km")


def main() -> None:
    """Entry function for run_planner(), calculates the current directory"""
    print("Hallo, lass uns das perfekte Meet Up planen!")
    file_dir = Path(__file__).resolve().parent  # Ordner der aktuellen Python-Datei
    csv_path = file_dir / "Beispiel_csv_kml/meetup.csv"
    run_planner(csv_path)


if __name__ == "__main__":
    main()
