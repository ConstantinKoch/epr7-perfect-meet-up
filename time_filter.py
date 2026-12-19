"""Filter meeting points based on the students' availability."""

__author__ = "9064885, Koch, 8636788, Kontai"
__credits__ = """Thanks to ChatGPT for assistance with project structure,
            debugging, test cases, and documentation."""


def filter_by_time(candidates, students):
    """Return candidates that match the common time window."""
    if len(students) == 0:
        return []

    start_times = []
    end_times = []

    # Collect the start and end times of all students.
    for student in students.values():
        start_times.append(student["time"][0])
        end_times.append(student["time"][1])

    latest_start = max(start_times)
    earliest_end = min(end_times)

    # Check if the students have a common time window.
    if latest_start > earliest_end:
        return []

    valid_candidates = []

    # Check the opening times of each candidate.
    for candidate in candidates:
        start = candidate[3]
        end = candidate[4]

        if start <= earliest_end and end >= latest_start:
            valid_candidates.append(candidate)

    return valid_candidates


if __name__ == "__main__":
    students = {
        "Anna": {"lat": 50.1, "lon": 8.6, "time": ("09:00", "12:00")},
        "Max": {"lat": 50.2, "lon": 8.7, "time": ("10:00", "14:00")},
    }

    candidate1 = ("Cafe A", 50.1, 8.6, "08:00", "14:00")
    candidate2 = ("Cafe B", 50.2, 8.7, "13:00", "18:00")

    # Test 1: Matching time
    assert filter_by_time([candidate1], students) == [candidate1]

    # Test 2: No matching time
    assert filter_by_time([candidate2], students) == []

    # Test 3: Mixed candidates
    assert filter_by_time([candidate1, candidate2], students) == [candidate1]

    # Test 4: No common time window
    students["Max"]["time"] = ("13:00", "15:00")
    assert filter_by_time([candidate1], students) == []

    print("All time filter tests passed.")
