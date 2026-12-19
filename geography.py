"""Calculate geographic distances using the Haversine formula."""

__author__ = "9064885, Koch, 8636788, Kontai"
__credits__ = """Thanks to ChatGPT for assistance with project structure,
            debugging, test cases, and documentation."""

import math


def distance(lat1: float, lon1: float, lat2: float, lon2: float, mode: str = "air") -> float:
    """Berechnung des Abstands zwischen zwei Koordinaten mithilfe der Haversine-Formel,
    um die Erdkrümmung zu berücksichtigen

    Args:
        lat1 (float): Breitengrad (latitude) von Koordinate 1
        lon1 (float): Längengrad (longitude) von Koordinate 1
        lat2 (float): Breitengrad (latitude) von Koordinate 2
        lon2 (float): Längengrad (longitude) von Koordinate 2
        mode (str, optional): Für optionale Modi wie "bike" oder "car". Defaults to "air".

    Raises:
        NotImplementedError: Für andere Modi als "air", die noch nicht implementiert sind.

    Returns:
        float: Der Abstand in Kilometer zwischen den beiden Punkten.
    """
    if mode != "air":
        raise NotImplementedError("Andere Modi als 'air' sind noch nicht implementiert")

    radius: int = 6371  # Radius der Erde
    lat1_rad = math.radians(lat1)
    lat2_rad = math.radians(lat2)
    lon1_rad = math.radians(lon1)
    lon2_rad = math.radians(lon2)

    delta_lat = lat2_rad - lat1_rad
    delta_lon = lon2_rad - lon1_rad

    intermediate_val = math.cos(lat1_rad) * math.cos(lat2_rad) * (math.sin(delta_lon / 2) ** 2)
    intermediate_val += math.sin(delta_lat / 2) ** 2
    intermediate_val = 2 * math.asin(math.sqrt(intermediate_val))

    distance: float = intermediate_val * radius

    return distance


if __name__ == "__main__":
    assert distance(50, 8, 50, 8) == 0

    assert math.isclose(distance(0, 0, 0, 1), 111.1949, abs_tol=0.001)

    assert math.isclose(distance(0, 0, 0, 180), 20015.0868, abs_tol=0.001)

    print("All geography tests passed.")
