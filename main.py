from pathlib import Path

from data_loader import load_data
from optimization import find_min_sum, find_optimal
from time_filter import filter_by_time


def _parse_students(students: list):  # -> list[Student]:
    pass


def run_planner(filepath: Path) -> None:
    print("Lets go")
    students, candidates = load_data(filepath)
    filtered_candidates = filter_by_time(candidates, students)
    min_meet = find_min_sum(filtered_candidates, students)
    minimax_meet = find_optimal(filtered_candidates, students)


def main() -> None:
    print("Hallo, lass uns das perfekte Meet Up planen!")
    file_dir = Path(__file__).resolve().parent  # Ordner der aktuellen Python-Datei
    csv_path = file_dir / "blubb/bla.csv"
    run_planner(csv_path)


if __name__ == "__main__":
    main()
