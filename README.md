# 🎧 VibeAI — Applied Music Recommendation System

## Original Project

This project is based on my Module 3 Music Recommender Simulation. The original version used a small song dataset and a scoring formula to recommend music based on genre, mood, energy, valence, and acousticness.

VibeAI extends that prototype into a more complete applied AI system with input parsing, recommendation scoring, explanations, confidence scores, guardrails, and an evaluation script.

## Project Summary

VibeAI recommends songs based on a user's mood, activity, or listening goal. A user can type requests like “calm study music,” “gym workout,” or “jazz,” and the system converts that request into structured preferences.

The system then scores each song, ranks the strongest matches, explains why each recommendation was selected, and provides a confidence score.

## Why It Matters

Music recommendations are useful because people often want songs for a specific situation, such as studying, working out, relaxing, or focusing. This project shows how an AI-style recommendation system can turn user intent into explainable results.

## AI Feature Used

This project uses a retrieval-style recommendation workflow:

1. User input is parsed into music preferences.
2. Songs are retrieved from a structured dataset.
3. Songs are scored based on similarity.
4. Top recommendations are returned with explanations.
5. Confidence scores help show how strong each recommendation is.

## System Architecture

![System Architecture](assets/system-architecture.png)

The system follows this flow:

User Input → Input Parser → Preference Builder → Song Dataset Loader → Scoring Engine → Top-K Recommender → Explanation Generator → Confidence Score → Final Output

An evaluation script tests the system across multiple user scenarios.

## Setup Instructions

Clone the repo:

```bash
git clone https://github.com/damariet/vibeai-applied-ai-system.git
cd vibeai-applied-ai-system

## 🎥 Demo Video
[Watch Demo](https://www.loom.com/share/830908450f81407f9b32a96d60408e3b)