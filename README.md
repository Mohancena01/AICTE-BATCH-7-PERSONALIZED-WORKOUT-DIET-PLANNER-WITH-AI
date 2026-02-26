# StudentFit AI (Python + Flask)

An AI-assisted web app that generates **personalized workout routines and meal plans for students**, considering:

- cultural food preferences (Indian, Asian, Western, Middle Eastern, etc.)
- dietary needs (vegetarian, vegan, halal, or none)
- budget per day for food
- available equipment and weekly time for workouts

The app is built with **Python and Flask only** on the frontend (Jinja templates + Bootstrap), so there is **no React** required.

## 1. Setup

```bash
cd path/to/food
python -m venv .venv
.venv\Scripts\activate  # on Windows
pip install -r requirements.txt
```

## 2. Run the app

```bash
python app.py
```

Then open `http://127.0.0.1:5000` in your browser.

## 3. How the AI logic works

- **Meal planner** (`planners/meal_planner.py`)
  - Loads a small, editable meal dataset from `data/meals.json`.
  - Filters meals based on cultural cuisine and diet tags (veg, vegan, halal).
  - Uses a simple rule-based engine to:
    - estimate target calories from goal + fitness level,
    - pick 3–4 affordable meals within your **daily budget** and close to target calories.

- **Workout planner** (`planners/workout_planner.py`)
  - Loads exercises from `data/exercises.json`.
  - Filters by:
    - fitness level (beginner/intermediate/advanced),
    - goal tags (weight loss, muscle gain, general fitness),
    - equipment you actually have access to,
    - minutes available per session and days per week.
  - Builds a weekly routine with multiple sessions and per-exercise durations.

You can extend both JSON files with more regional foods or campus-specific options to make the recommendations even more culturally aware and realistic.

