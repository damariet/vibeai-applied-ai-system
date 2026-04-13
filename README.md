# 🎵 Music Recommender Simulation

## Project Summary

In this project you will build and explain a small music recommender system.

Your goal is to:

- Represent songs and a user "taste profile" as data
- Design a scoring rule that turns that data into recommendations
- Evaluate what your system gets right and wrong
- Reflect on how this mirrors real world AI recommenders

Replace this paragraph with your own summary of what your version does.

---

## How The System Works

Real platforms like Spotify use collaborative filtering to find patterns across millions of users. My version uses content-based filtering — it compares each song's genre, mood, and energy to a user's taste profile and gives each song a score. The highest-scoring songs become the recommendations.

In my algorithm, every song is scored out of 6.5 points. A genre match contributes 2.0 points, a mood match adds 1.5 points, and numeric features like energy, valence, and acousticness are evaluated using a closeness formula that rewards songs closest to the user’s preferred values.

The system uses five main features: genre, mood, energy, valence, and acousticness. One limitation is that genre carries slightly more weight, so songs within the same genre may rank higher even if songs from other genres better match the user’s mood or energy preferences.

**Algorithm Recipe:**
- Genre match: +2.0 points (exact match only)
- Mood match: +1.5 points (exact match only)
- Energy closeness: up to +1.5 points (1.5 * (1 - abs(song_energy - target_energy)))
- Valence closeness: up to +1.0 points (1.0 * (1 - abs(song_valence - target_valence)))
- Acousticness closeness: up to +0.5 points (0.5 * (1 - abs(song_acousticness - target_acousticness)))
- Max possible score: 6.5 points

**Potential bias:** Genre carries the most weight, so songs from a different genre 
will rarely outscore pop songs even if their mood and energy are a perfect match.

---

## Getting Started

### Setup

1. Create a virtual environment (optional but recommended):

   ```bash
   python -m venv .venv
   source .venv/bin/activate      # Mac or Linux
   .venv\Scripts\activate         # Windows

2. Install dependencies

```bash
pip install -r requirements.txt
```

3. Run the app:

```bash
python -m src.main
```

### Running Tests

Run the starter tests with:

```bash
pytest
```

You can add more tests in `tests/test_recommender.py`.

---

## Experiments You Tried

Use this section to document the experiments you ran. For example:

- What happened when you changed the weight on genre from 2.0 to 0.5
- What happened when you added tempo or valence to the score
- How did your system behave for different types of users

---

## Limitations and Risks

Summarize some limitations of your recommender.

Examples:

- It only works on a tiny catalog
- It does not understand lyrics or language
- It might over favor one genre or mood

You will go deeper on this in your model card.

---

## Reflection

Read and complete `model_card.md`:

[**Model Card**](model_card.md)

Write 1 to 2 paragraphs here about what you learned:

- about how recommenders turn data into predictions
- about where bias or unfairness could show up in systems like this


---

## 7. `model_card_template.md`

Combines reflection and model card framing from the Module 3 guidance. :contentReference[oaicite:2]{index=2}  

```markdown
# 🎧 Model Card - Music Recommender Simulation

## 1. Model Name

Give your recommender a name, for example:

> VibeFinder 1.0

---

## 2. Intended Use

This system recommends up to 5 songs from a small dataset based on a user’s preferences like genre, mood, energy, valence, and acousticness. It’s mainly for learning purposes, not something meant for real-world use.

---

## 3. How It Works (Short Explanation)

The system scores each song by comparing it to the user’s preferences. If the genre matches, it gets 2 points, and if the mood matches, it gets 1.5 points. For energy, valence, and acousticness, it uses a closeness formula — meaning the closer the song is to what the user wants, the more points it earns. After scoring, the songs are ranked and the top 5 are recommended.
---

## 4. Data

The dataset includes 10 songs from data/songs.csv. It covers genres like pop, lofi, rock, jazz, ambient, synthwave, and indie pop, but most only have 1–2 songs. I didn’t remove any songs. However, it’s missing genres like hip-hop, classical, and R&B, so users who like those won’t get good recommendations.

---

## 5. Strengths

The system performs best for genres with more songs, especially pop and lofi. For example, the chill lofi profile correctly ranked Library Rain and Midnight Coding at the top. The intense rock profile also worked well, with Storm Runner coming in first. In those cases, the results felt accurate and matched expectations.

---

## 6. Limitations and Bias

One big issue is that the system relies too much on genre. In the adversarial test, Coffee Shop Stories ranked #1 for a high-energy jazz profile even though its energy was way too low. The genre bonus made up for that mismatch. Also, the dataset is very small, so genres like jazz and ambient don’t have many options. Another limitation is that tempo isn’t considered at all.

---

## 7. Evaluation

I tested three profiles: Chill Lofi, Intense Rock, and a Jazz profile designed to break the system. The first two gave results that made sense. The Jazz test exposed a flaw — genre matching could outweigh a bad energy match, which shows bias in how the scoring is set up.

---

## 8. Future Work

If I kept building this, I would:

Expand the dataset to at least 50 songs so there’s more variety for each genre
Add collaborative filtering so it can learn from other users with similar tastes
Let users rate songs so the system can adjust its weights over time

---

## 9. Personal Reflection

This project helped me understand that recommendation systems are really just structured scoring systems based on user preferences. I used to think apps like Spotify were way more complex, but at the core it’s still about comparing features and assigning weights. The most interesting part was seeing how the adversarial test broke the system — a low-energy song still ranked first just because of genre. That made me realize how easy it is for bias to show up, even unintentionally. It also showed me that human judgment is still important, because the algorithm can’t always tell when something just doesn’t fit.

