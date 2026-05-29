# ============================================================
# generate_data.py
# ------------------------------------------------------------
# This script generates a realistic Netflix dataset with
# 500+ rows and saves it as netflix_raw.csv
# ============================================================

import pandas as pd
import random
from datetime import datetime, timedelta
import uuid
import os

# Ensure reproducibility
random.seed(42)

# ============================================================
# 1. CONSTANTS & SAMPLE DATA
# ============================================================

NUM_ROWS = 550  # You can increase this for more data

TYPES = ["Movie", "TV Show"]

COUNTRIES = [
    "United States", "India", "United Kingdom", "Canada", "France",
    "Germany", "Spain", "Italy", "Japan", "South Korea",
    "Australia", "Brazil", "Mexico", "Turkey", "Indonesia"
]

RATINGS = ["TV-MA", "PG-13", "TV-14", "R", "PG", "G"]

GENRES = [
    "Drama", "Comedy", "Thriller", "Action", "Romance",
    "Documentary", "Horror", "Sci-Fi", "Adventure", "Crime"
]

DIRECTORS = [
    "Christopher Nolan", "Rajkumar Hirani", "Steven Spielberg",
    "Quentin Tarantino", "Zoya Akhtar", "Martin Scorsese",
    "Greta Gerwig", "Anurag Kashyap", "James Cameron",
    "Sanjay Leela Bhansali"
]

ACTORS = [
    "Leonardo DiCaprio", "Shah Rukh Khan", "Scarlett Johansson",
    "Tom Hanks", "Deepika Padukone", "Robert Downey Jr.",
    "Alia Bhatt", "Chris Hemsworth", "Emma Stone", "Ranveer Singh"
]

TITLE_WORDS = [
    "Shadow", "Empire", "Love", "Dark", "Rise", "Legacy",
    "Secrets", "Journey", "Game", "Power", "Dream",
    "War", "Night", "Code", "Mystery"
]

DESCRIPTIONS = [
    "A gripping story of ambition and betrayal.",
    "An emotional journey of love and sacrifice.",
    "A thrilling adventure filled with suspense.",
    "A deep dive into human relationships.",
    "A powerful tale of survival and courage.",
    "A mysterious plot that keeps you guessing."
]

# ============================================================
# 2. HELPER FUNCTIONS
# ============================================================

def generate_title():
    """Generate realistic title"""
    return f"{random.choice(TITLE_WORDS)} {random.choice(TITLE_WORDS)}"


def generate_cast():
    """Generate 2-4 actors"""
    return ", ".join(random.sample(ACTORS, random.randint(2, 4)))


def generate_date():
    """Generate random date between 2010–2024"""
    start_date = datetime(2010, 1, 1)
    end_date = datetime(2024, 12, 31)
    delta = end_date - start_date
    random_days = random.randint(0, delta.days)
    return start_date + timedelta(days=random_days)


def generate_duration(content_type):
    """Generate realistic duration"""
    if content_type == "Movie":
        minutes = random.randint(70, 180)
        return f"{minutes} min"
    else:
        seasons = random.randint(1, 10)
        return f"{seasons} Season" if seasons == 1 else f"{seasons} Seasons"


def generate_genres():
    """Generate 1-3 genres"""
    return ", ".join(random.sample(GENRES, random.randint(1, 3)))


# ============================================================
# 3. DATA GENERATION
# ============================================================

data = []

for i in range(NUM_ROWS):
    content_type = random.choice(TYPES)
    date_added = generate_date()

    row = {
        "show_id": f"s{1000 + i}",
        "type": content_type,
        "title": generate_title(),
        "director": random.choice(DIRECTORS) if random.random() > 0.1 else None,
        "cast": generate_cast() if random.random() > 0.1 else None,
        "country": random.choice(COUNTRIES) if random.random() > 0.05 else None,
        "date_added": date_added.strftime("%B %d, %Y"),
        "release_year": random.randint(1995, date_added.year),
        "rating": random.choice(RATINGS) if random.random() > 0.05 else None,
        "duration": generate_duration(content_type),
        "listed_in": generate_genres(),
        "description": random.choice(DESCRIPTIONS)
    }

    data.append(row)

# ============================================================
# 4. CREATE DATAFRAME
# ============================================================

df = pd.DataFrame(data)

# ============================================================
# 5. CREATE DATA DIRECTORY IF NOT EXISTS
# ============================================================

os.makedirs("data", exist_ok=True)

# ============================================================
# 6. SAVE DATASET
# ============================================================

file_path = "data/netflix_raw.csv"
df.to_csv(file_path, index=False)

# ============================================================
# 7. SUCCESS MESSAGE
# ============================================================

print("✅ Netflix dataset generated successfully!")
print(f"📁 File saved at: {file_path}")
print(f"📊 Total rows: {df.shape[0]}")
print(f"📌 Columns: {list(df.columns)}")