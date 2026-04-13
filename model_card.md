# 🎧 Model Card: Music Recommender Simulation

## 1. Model Name  

Diesel's Finder 1.0

---

## 2. Intended Use  

This recommender suggests songs that match a user's taste profile based 
on genre, mood, and numeric features like energy and valence. It assumes 
the user can describe their preferences in advance. This is a classroom 
simulation, not a production app. 

---

## 3. How the Model Works  

The system compares each song to the user's profile and gives it a score. 
Genre and mood are worth the most — if they match, the song gets bonus 
points. Features like energy and valence are scored based on how close 
the song's value is to what the user wants. All songs are then sorted 
by score and the top 5 are shown.

---

## 4. Data  

The catalog has 10 songs. Genres include pop, lofi, rock, jazz, ambient, 
synthwave, and indie pop. Most genres have only 1-2 songs. No songs were 
removed. The dataset is missing hip-hop, classical, and R&B entirely.

---

## 5. Strengths  

The system works well for pop and lofi users since those genres have 
the most songs. The chill lofi and intense rock profiles both returned 
results that matched musical intuition — Library Rain and Storm Runner 
ranked first for those profiles respectively. 

---

## 6. Limitations and Bias 

Where the system struggles or behaves unfairly. 
The system over-relies on genre matching. In the adversarial test (jazz/happy with high energy target), Coffee Shop Stories ranked first despite having energy of 0.37 against a target of 0.90 — a terrible energy fit. The 2.0 genre bonus compensated for this mismatch. The dataset is also small (10 songs), meaning some genres like jazz and ambient have only 1 song each, leaving users with few real alternatives.


---

## 7. Evaluation  

Three profiles were tested: Chill Lofi, Intense Rock, and an adversarial 
Jazz profile with conflicting energy preferences. The first two worked as 
expected. The adversarial profile revealed that genre match can override 
a poor energy fit, which was surprising.


---

## 8. Future Work  

1. Expand the dataset to 50+ songs with more genre diversity.
2. Add collaborative filtering alongside content-based scoring.
3. Allow users to rate results so weights adjust over time.

---

## 9. Personal Reflection  

Biggest learning moment:
My biggest learning moment was seeing how the adversarial profile still ranked Coffee Shop Stories #1 even though the energy didn’t match at all. It made me realize how one weight, like genre, can overpower everything else in the system.

How AI tools helped (and limits):
I used Copilot to understand different filtering methods and help suggest weights, but I couldn’t just trust it. I had to actually run my profiles and check if the results made sense.

What surprised me:
I was surprised that such a simple algorithm could still feel accurate. The lofi and rock profiles gave really good recommendations just based on basic weighted scoring.

What I’d try next:
Next, I’d probably expand the dataset and maybe add a feature where users can rate songs so the system can adjust the weights over time.
