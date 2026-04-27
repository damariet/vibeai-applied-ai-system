from src.recommender import load_songs, recommend_songs, confidence_from_score


def run_evaluation():
    songs = load_songs("data/songs.csv")

    test_cases = [
        {
            "name": "Calm Study Music",
            "prefs": {
                "genre": "lofi",
                "mood": "chill",
                "target_energy": 0.4,
                "target_valence": 0.6,
                "target_acousticness": 0.8,
            },
            "expected_top_genre": "lofi",
        },
        {
            "name": "Gym Workout Music",
            "prefs": {
                "genre": "pop",
                "mood": "intense",
                "target_energy": 0.9,
                "target_valence": 0.7,
                "target_acousticness": 0.1,
            },
            "expected_top_genre": "pop",
        },
        {
            "name": "Jazz Relaxation",
            "prefs": {
                "genre": "jazz",
                "mood": "relaxed",
                "target_energy": 0.4,
                "target_valence": 0.7,
                "target_acousticness": 0.8,
            },
            "expected_top_genre": "jazz",
        },
        {
            "name": "Default Happy Music",
            "prefs": {
                "genre": "pop",
                "mood": "happy",
                "target_energy": 0.7,
                "target_valence": 0.7,
                "target_acousticness": 0.5,
            },
            "expected_top_genre": "pop",
        },
    ]

    passed = 0
    total_confidence = 0.0

    print("\n🔍 VibeAI Evaluation Results\n")

    for test in test_cases:
        results = recommend_songs(test["prefs"], songs, k=3)

        top_song, top_score, top_explanation = results[0]
        confidence = confidence_from_score(top_score)
        total_confidence += confidence

        did_pass = top_song["genre"].lower() == test["expected_top_genre"].lower()

        status = "PASS" if did_pass else "FAIL"

        if did_pass:
            passed += 1

        print(f"Test: {test['name']}")
        print(f"Status: {status}")
        print(f"Top Recommendation: {top_song['title']} by {top_song['artist']}")
        print(f"Score: {top_score:.2f}")
        print(f"Confidence: {confidence:.2f}")
        print(f"Why: {top_explanation}")
        print("-" * 40)

    average_confidence = total_confidence / len(test_cases)

    print("\n📊 Summary")
    print(f"{passed} / {len(test_cases)} tests passed")
    print(f"Average confidence: {average_confidence:.2f}")


if __name__ == "__main__":
    run_evaluation()