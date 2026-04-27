# Model Card: VibeAI Applied Music Recommendation System

## System Purpose

VibeAI recommends songs from a small dataset based on user intent, mood, genre, and listening context.

The system is designed as an educational applied AI project. It demonstrates input parsing, content-based scoring, explanations, confidence scoring, and evaluation.

## Intended Use

This system is intended for:

- Learning how recommendation systems work
- Demonstrating applied AI design
- Showing explainable scoring logic
- Building a portfolio-ready AI project

It is not intended to replace a real commercial music recommender.

## Data

The system uses a small CSV dataset of songs with attributes such as:

- Title
- Artist
- Genre
- Mood
- Energy
- Tempo
- Valence
- Danceability
- Acousticness

## How It Works

The system converts user input into structured preferences. It then compares each song against those preferences using a weighted scoring formula.

Songs receive points for genre match, mood match, energy closeness, valence closeness, and acousticness closeness.

The highest-scoring songs are returned as recommendations.

## Confidence Scoring

Each recommendation score is converted into a confidence value between 0 and 1.

This helps communicate how strong the match is instead of only returning a song title.

## Strengths

VibeAI is explainable because every recommendation includes a reason. It is also easy to test because the scoring rules are transparent.

The system works best when user input maps clearly to supported categories, such as calm study music, gym workout music, jazz, or happy music.

## Limitations

The dataset is very small and does not include many genres. It may not perform well for unsupported requests like hip-hop, R&B, classical, or country.

The system also uses keyword-based input parsing, so it does not fully understand natural language.

## Biases

The system may favor genres that are better represented in the dataset. It may also reflect bias from the scoring weights, such as giving genre and mood more importance than other features.

## Misuse Risks

The system has low misuse risk because it recommends music. However, it could still create repetitive recommendations or exclude certain music styles if the dataset is not diverse.

## Guardrails

The project includes safer CSV loading to prevent crashes from missing or malformed numeric fields. It also uses confidence scoring and evaluation testing to make the system easier to inspect.

## Reliability Testing

The evaluation script tests multiple user scenarios and reports pass/fail results and average confidence.

Test scenarios include:

- Calm study music
- Gym workout music
- Jazz relaxation
- Default happy music

## AI Collaboration Reflection

AI helped me organize the project into clearer parts, including the recommender, scoring logic, confidence scoring, and evaluation script.

One helpful AI suggestion was adding confidence scores to make the recommendations easier to interpret. One flawed AI suggestion was assuming every dataset column would always exist, which caused a CSV loading error. I fixed this by adding safer data handling.

## What I Learned

This project taught me that applied AI systems need more than a working output. They need documentation, reliability testing, guardrails, and clear explanations.

I also learned that recommendation systems can show bias through data limitations and scoring weights, even when the project is simple.