"""Visualize meeting points and student locations using KML."""

__author__ = "9064885, Koch, 8636788, Kontai"
__credits__ = """Thanks to ChatGPT for assistance with project structure,
            debugging, test cases, and documentation."""

from pathlib import Path

from data_classes import Candidate, Student


def export_kml(
    filename: str,
    students: list[Student],
    min_sum_candidate: Candidate,
    minimax_candidate: Candidate,
) -> None:
    """Export students and optimal meeting points to a KML file."""
    kml_string = """<?xml version="1.0" encoding="UTF-8"?>
        <kml xmlns="http://www.opengis.net/kml/2.2">
        <Document>
        <name>Meet-up</name>
        <Style id="studentStyle"><IconStyle><color>ffff0000</color></IconStyle></Style>
        <Style id="minSumStyle"><IconStyle><color>ff0000ff</color></IconStyle></Style>
        <Style id="minimaxStyle"><IconStyle><color>ff00ff00</color></IconStyle></Style>
        <Style id="lineStyle">
            <LineStyle><color>ff00ff00</color><width>2</width></LineStyle>
        </Style>"""

    for student in students:
        kml_string += f"""<Placemark><name>{student.name}</name><styleUrl>#studentStyle</styleUrl>
        <Point><coordinates>{student.lon},{student.lat},0</coordinates>
        </Point></Placemark>"""

    kml_string += f"""<Placemark><name>MinSum: {min_sum_candidate.name}</name>
    <styleUrl>#minSumStyle</styleUrl><Point>
    <coordinates>{min_sum_candidate.lon},{min_sum_candidate.lat},0</coordinates>
    </Point></Placemark>
    <Placemark><name>Minimax: {minimax_candidate.name}</name><styleUrl>#minimaxStyle
    </styleUrl><Point><coordinates>{minimax_candidate.lon},{minimax_candidate.lat},0</coordinates>
    </Point></Placemark>"""

    for student in students:
        kml_string += f"""<Placemark><name>Linie zu {student.name}</name><styleUrl>#lineStyle
        </styleUrl><LineString><coordinates>{minimax_candidate.lon},{minimax_candidate.lat},0
        {student.lon},{student.lat},0</coordinates></LineString></Placemark>"""

    kml_string += "</Document></kml>"

    Path(filename).with_suffix(".kml").write_text(kml_string, encoding="utf-8")


def main():
    """Erstellt eine Test-.kml-datei für testing."""
    export_kml(
        "result",
        [
            Student("Noah", 27.5555, 90.54, ("00:00", "12:00")),
            Student("Nah0", 20.5555, 40.54, ("03:00", "13:00")),
        ],
        Candidate("bar", 10, 10, "10:00", "12:00"),
        Candidate("Bib", 12, 12, "04:00", "05:00"),
    )


if __name__ == "__main__":
    main()

    # Test 1: Check format
    path = Path("result.kml")
    assert path.is_file()

    content = path.read_text(encoding="utf-8")

    assert "MinSum: bar" in content
    assert "Minimax: Bib" in content
    assert content.count("<LineString>") == 2

    # Test 2: Single student
    students = [Student("Anna", 50.1, 8.6, ("09:00", "12:00"))]
    cafe = Candidate("Cafe", 50.2, 8.7, "08:00", "18:00")
    library = Candidate("Library", 50.3, 8.8, "08:00", "18:00")

    export_kml("result", students, cafe, library)
    content = path.read_text(encoding="utf-8")

    assert content.count("<LineString>") == 1
    assert content.count("<Point>") == 3

    # Test 3: Identical optimal meeting points
    export_kml("result", students, cafe, cafe)
    content = path.read_text(encoding="utf-8")

    assert "MinSum: Cafe" in content
    assert "Minimax: Cafe" in content

    print("All visualization checks passed.")
