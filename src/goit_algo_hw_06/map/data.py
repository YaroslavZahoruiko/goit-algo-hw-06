from typing import Dict, List, Tuple

CITY_COORDINATES: Dict[str, Tuple[float, float]] = {
    "Seoul": (126.9780, 37.5665),  # Seoul - capital
    "Incheon": (126.7052, 37.4563),  # Incheon - west of Seoul
    "Daejeon": (127.3845, 36.3504),  # Daejeon - central region
    "Gangneung": (128.8960, 37.7519),  # Gangneung - east coast
    "Daegu": (128.5911, 35.8714),  # Daegu - central region
    "Gwangju": (126.8531, 35.1595),  # Gwangju - southwest region
    "Busan": (129.0756, 35.1796),  # Busan - southeast coast
    "Ulsan": (129.3114, 35.5384),  # Ulsan - between Busan and Pohang
    "Pohang": (129.3650, 36.0322),  # Pohang - east coast
}

TRANSPORT_ROUTES: List[Tuple[str, str, float]] = [
    # Central line - Seoul as center
    ("Incheon", "Seoul", 30),  # Incheon - Seoul: ~30 km
    ("Seoul", "Daejeon", 160),  # Seoul - Daejeon: ~160 km
    ("Seoul", "Gangneung", 230),  # Seoul - Gangneung: ~230 km
    ("Seoul", "Daegu", 280),  # Seoul - Daegu: ~280 km
    ("Seoul", "Gwangju", 270),  # Seoul - Gwangju: ~270 km
    ("Seoul", "Busan", 325),  # Seoul - Busan: ~325 km
    # Daejeon connections
    ("Daejeon", "Daegu", 120),  # Daejeon - Daegu: ~120 km
    ("Daejeon", "Gwangju", 140),  # Daejeon - Gwangju: ~140 km
    # Southeast line
    ("Daegu", "Ulsan", 80),  # Daegu - Ulsan: ~80 km
    ("Daegu", "Busan", 90),  # Daegu - Busan: ~90 km
    ("Daegu", "Pohang", 90),  # Daegu - Pohang: ~90 km
    # East line
    ("Gangneung", "Pohang", 150),  # Gangneung - Pohang: ~150 km
    ("Pohang", "Ulsan", 60),  # Pohang - Ulsan: ~60 km
    # South line
    ("Ulsan", "Busan", 50),  # Ulsan - Busan: ~50 km
    ("Gwangju", "Busan", 200),  # Gwangju - Busan: ~200 km
]
