"""Find optimal meeting points based on distances."""

from geography import distance

def find_min_sum(candidates, students):
    """Return the candidate with the smallest total distance."""
    if len(candidates) == 0:
        return None

    best_candidate = None
    best_sum = float("inf")

    for candidate in candidates:
        total_distance = 0

        # Calculate the total distance for each candidate.
        for student in students.values():
            total_distance += distance(
                student["lat"],
                student["lon"],
                candidate[1],
                candidate[2]
            )

        # Save the candidate with the smallest total distance.
        if total_distance < best_sum:
            best_sum = total_distance
            best_candidate = candidate

    return best_candidate

def _max_distance(candidate, students):
    """Return the largest distance to a student."""
    max_distance = 0

    for student in students.values():
        current_distance = distance(
            student["lat"],
            student["lon"],
            candidate[1],
            candidate[2]
        )

        if current_distance > max_distance:
            max_distance = current_distance

    return max_distance
  
def _find_optimal_recursive(candidates, students):
    """Find the best candidate recursively."""

    # Base case: Only one candidate remains.
    if len(candidates) == 1:
        return candidates[0]

    # Base case: Compare two candidates.
    if len(candidates) == 2:
        if _max_distance(candidates[0], students) <= \
                _max_distance(candidates[1], students):
            return candidates[0]
        else:
            return candidates[1]

    # Divide the list into two halves.
    mid = len(candidates) // 2

    left = candidates[:mid]
    right = candidates[mid:]

    # Find the best candidate in each half.
    best_left = _find_optimal_recursive(left, students)
    best_right = _find_optimal_recursive(right, students)

    # Compare the results of both halves.
    if _max_distance(best_left, students) <= \
            _max_distance(best_right, students):
        return best_left
    else:
        return best_right
      
  def find_optimal(candidates, students):
    """Return the candidate with the smallest maximum distance."""
    if len(candidates) == 0:
        return None

    return _find_optimal_recursive(candidates, students)

if __name__ == "__main__":
    students = {
        "Anna": {
            "lat": 50.0,
            "lon": 8.0,
            "time": ("09:00", "12:00")
        },
        "Max": {
            "lat": 50.0,
            "lon": 8.0,
            "time": ("10:00", "14:00")
        },
        "Lisa": {
            "lat": 52.0,
            "lon": 8.0,
            "time": ("10:00", "13:00")
        }
    }

    candidate1 = ("Cafe A", 50.0, 8.0, "08:00", "14:00")
    candidate2 = ("Cafe B", 51.0, 8.0, "08:00", "14:00")
    candidate3 = ("Cafe C", 52.0, 8.0, "08:00", "14:00")

    candidates = [candidate1, candidate2, candidate3]

    # Tests for find_min_sum
    assert find_min_sum([], students) is None
    assert find_min_sum([candidate1], students) == candidate1
    assert find_min_sum(candidates, students) == candidate1

    # Tests for _max_distance
    assert _max_distance(candidate1, {}) == 0
    assert _max_distance(candidate1, students) > 0
    assert _max_distance(candidate2, students) < \
        _max_distance(candidate1, students)

    # Tests for _find_optimal_recursive
    assert _find_optimal_recursive(
        [candidate1], students
    ) == candidate1

    assert _find_optimal_recursive(
        [candidate1, candidate2], students
    ) == candidate2

    assert _find_optimal_recursive(
        candidates, students
    ) == candidate2

    # Tests for find_optimal
    assert find_optimal([], students) is None
    assert find_optimal([candidate1], students) == candidate1
    assert find_optimal(candidates, students) == candidate2

    print("All optimization tests passed.")
