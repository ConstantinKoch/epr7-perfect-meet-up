from pathlib import Path

from data_classes import Candidate, CandidateData, Student, StudentData
from data_loader import load_data
from optimization import find_min_sum, find_optimal
from time_filter import filter_by_time
from visualization import export_kml


def _parse_students(
    students: dict[str, StudentData],
) -> list[Student]:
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
    try:
        parsed_candidates: list[Candidate] = [
            Candidate(name, lat, lon, start, end) for name, lat, lon, start, end in candidates
        ]
        return parsed_candidates
    except ValueError:
        print("ValueError!")
        return []


def run_planner(filepath: Path) -> None:
    print("Lets go")
    students, candidates = load_data(filepath)
    filtered_candidates = filter_by_time(candidates, students)
    min_meet = find_min_sum(filtered_candidates, students)
    minimax_meet = find_optimal(filtered_candidates, students)
    if minimax_meet is None or min_meet is None:
        raise ValueError
    parsed_students = _parse_students(students)
    p_minimax, p_min = _parse_candidates([minimax_meet, min_meet])
    export_kml(parsed_students, p_min, p_minimax)
    print(minimax_meet, min_meet)


def main() -> None:
    print("Hallo, lass uns das perfekte Meet Up planen!")
    file_dir = Path(__file__).resolve().parent  # Ordner der aktuellen Python-Datei
    csv_path = file_dir / "Beispiel_csv_kml/meetup.csv"
    run_planner(csv_path)


if __name__ == "__main__":
    main()
