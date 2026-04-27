from typing import List, Dict, Tuple
from dataclasses import dataclass


@dataclass
class Song:
    id: int
    title: str
    artist: str
    genre: str
    mood: str
    energy: float
    tempo_bpm: float
    valence: float
    danceability: float
    acousticness: float


@dataclass
class UserProfile:
    favorite_genre: str
    favorite_mood: str
    target_energy: float
    likes_acoustic: bool


class Recommender:
    def __init__(self, songs: List[Song]):
        self.songs = songs

    def _score_song_object(self, user: UserProfile, song: Song) -> float:
        score = 0.0

        if song.genre.lower() == user.favorite_genre.lower():
            score += 2.0

        if song.mood.lower() == user.favorite_mood.lower():
            score += 1.5

        score += max(0.0, 1.5 * (1 - abs(song.energy - user.target_energy)))

        if user.likes_acoustic:
            score += 0.5 * song.acousticness
        else:
            score += 0.5 * (1 - song.acousticness)

        return score

    def recommend(self, user: UserProfile, k: int = 5) -> List[Song]:
        scored = [(song, self._score_song_object(user, song)) for song in self.songs]
        scored.sort(key=lambda item: item[1], reverse=True)
        return [song for song, _ in scored[:k]]

    def explain_recommendation(self, user: UserProfile, song: Song) -> str:
        return f"Recommended because it matches {song.genre}, has a {song.mood} mood, and fits the target energy."


# ---------- DATA LOADING (FIXED) ----------
def load_songs(csv_path: str) -> List[Dict]:
    import csv
    songs = []

    with open(csv_path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)

        for row in reader:
            for col in ["energy", "tempo_bpm", "valence", "danceability", "acousticness"]:
                if col in row and row[col] != "":
                    try:
                        row[col] = float(row[col])
                    except:
                        row[col] = 0.0
                else:
                    row[col] = 0.0

            songs.append(row)

    return songs


# ---------- SCORING ----------
def score_song(user_prefs: Dict, song: Dict) -> Tuple[float, List[str]]:
    score = 0.0
    reasons = []

    if song["genre"].lower() == user_prefs["genre"].lower():
        score += 2.0
        reasons.append("genre match (+2.0)")

    if song["mood"].lower() == user_prefs["mood"].lower():
        score += 1.5
        reasons.append("mood match (+1.5)")

    energy_score = max(0.0, 1.5 * (1 - abs(song["energy"] - user_prefs["target_energy"])))
    valence_score = max(0.0, 1.0 * (1 - abs(song["valence"] - user_prefs["target_valence"])))
    acoustic_score = max(0.0, 0.5 * (1 - abs(song["acousticness"] - user_prefs["target_acousticness"])))

    score += energy_score + valence_score + acoustic_score

    reasons.append(f"energy closeness (+{energy_score:.2f})")
    reasons.append(f"valence closeness (+{valence_score:.2f})")
    reasons.append(f"acousticness closeness (+{acoustic_score:.2f})")

    return score, reasons


# ---------- RECOMMENDER ----------
def recommend_songs(user_prefs: Dict, songs: List[Dict], k: int = 5):
    scored = []

    for song in songs:
        score, reasons = score_song(user_prefs, song)
        explanation = ", ".join(reasons)
        scored.append((song, score, explanation))

    return sorted(scored, key=lambda x: x[1], reverse=True)[:k]


# ---------- CONFIDENCE ----------
def confidence_from_score(score: float, max_score: float = 6.5) -> float:
    return max(0.0, min(1.0, score / max_score))