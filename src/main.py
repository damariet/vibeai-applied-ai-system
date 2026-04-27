from src.recommender import load_songs, recommend_songs, confidence_from_score


def main():
    songs = load_songs("data/songs.csv")

    user_input = input("What kind of music do you want? ").lower()

    # SIMPLE AI PARSING
    if "calm" in user_input or "study" in user_input or "chill" in user_input:
        user_prefs = {
            "genre": "lofi",
            "mood": "chill",
            "target_energy": 0.4,
            "target_valence": 0.6,
            "target_acousticness": 0.8
        }

    elif "gym" in user_input or "hype" in user_input or "workout" in user_input:
        user_prefs = {
            "genre": "pop",
            "mood": "intense",
            "target_energy": 0.9,
            "target_valence": 0.7,
            "target_acousticness": 0.1
        }

    elif "jazz" in user_input:
        user_prefs = {
            "genre": "jazz",
            "mood": "relaxed",
            "target_energy": 0.4,
            "target_valence": 0.7,
            "target_acousticness": 0.8
        }

    else:
        user_prefs = {
            "genre": "pop",
            "mood": "happy",
            "target_energy": 0.7,
            "target_valence": 0.7,
            "target_acousticness": 0.5
        }

    recommendations = recommend_songs(user_prefs, songs, k=5)

    print("\n🎧 Recommended Songs:\n")

    for song, score, explanation in recommendations:
        confidence = confidence_from_score(score)

        print(f"{song['title']} by {song['artist']}")
        print(f"Score: {score:.2f} | Confidence: {confidence:.2f}")
        print(f"Why: {explanation}\n")


if __name__ == "__main__":
    main()