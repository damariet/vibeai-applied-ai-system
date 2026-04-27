from src.recommender import load_songs, recommend_songs, confidence_from_score


def parse_user_input(user_input: str) -> dict:
    user_input = user_input.lower().strip()

    if not user_input:
        print("No input entered. Using default happy music profile.")

    if "calm" in user_input or "study" in user_input or "chill" in user_input or "focus" in user_input:
        return {
            "genre": "lofi",
            "mood": "chill",
            "target_energy": 0.4,
            "target_valence": 0.6,
            "target_acousticness": 0.8,
        }

    if "gym" in user_input or "hype" in user_input or "workout" in user_input or "energy" in user_input:
        return {
            "genre": "pop",
            "mood": "intense",
            "target_energy": 0.9,
            "target_valence": 0.7,
            "target_acousticness": 0.1,
        }

    if "jazz" in user_input or "relax" in user_input or "relaxed" in user_input:
        return {
            "genre": "jazz",
            "mood": "relaxed",
            "target_energy": 0.4,
            "target_valence": 0.7,
            "target_acousticness": 0.8,
        }

    if "sad" in user_input or "moody" in user_input or "night" in user_input:
        return {
            "genre": "synthwave",
            "mood": "moody",
            "target_energy": 0.7,
            "target_valence": 0.5,
            "target_acousticness": 0.2,
        }

    return {
        "genre": "pop",
        "mood": "happy",
        "target_energy": 0.7,
        "target_valence": 0.7,
        "target_acousticness": 0.5,
    }


def main():
    songs = load_songs("data/songs.csv")

    user_input = input("What kind of music do you want? ")
    user_prefs = parse_user_input(user_input)

    recommendations = recommend_songs(user_prefs, songs, k=5)

    print("\n🎧 Recommended Songs:\n")

    for song, score, explanation in recommendations:
        confidence = confidence_from_score(score)

        print(f"{song['title']} by {song['artist']}")
        print(f"Genre: {song['genre']} | Mood: {song['mood']}")
        print(f"Score: {score:.2f} | Confidence: {confidence:.2f}")
        print(f"Why: {explanation}")
        print()


if __name__ == "__main__":
    main()