# ============================================================
# eda.py
# ------------------------------------------------------------
# Exploratory Data Analysis + Visualization
# Saves charts to /outputs folder
# ============================================================

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# ============================================================
# GLOBAL STYLE (Dark Netflix Theme)
# ============================================================

plt.style.use("dark_background")
sns.set(style="darkgrid")

# ============================================================
# LOAD DATA
# ============================================================

def load_data():
    try:
        df = pd.read_csv("data/netflix_cleaned.csv")
        print("✅ Cleaned data loaded successfully")
        return df
    except:
        print("❌ Run data_cleaning.py first")
        exit()

# ============================================================
# CREATE OUTPUT FOLDER
# ============================================================

def create_output_folder():
    os.makedirs("outputs", exist_ok=True)

# ============================================================
# 1. CONTENT TYPE DISTRIBUTION
# ============================================================

def content_type_plot(df):
    plt.figure(figsize=(6,4))
    df['type'].value_counts().plot(kind='bar', color=['red','blue'])
    plt.title("Content Type Distribution")
    plt.xlabel("Type")
    plt.ylabel("Count")
    plt.savefig("outputs/content_type.png")
    plt.close()

# ============================================================
# 2. TOP COUNTRIES
# ============================================================

def top_countries_plot(df):
    data = df[df['country'] != "Unknown"]['country'].value_counts().head(15)

    plt.figure(figsize=(8,6))
    data.plot(kind='barh', color='red')
    plt.title("Top 15 Countries")
    plt.xlabel("Count")
    plt.ylabel("Country")
    plt.gca().invert_yaxis()
    plt.savefig("outputs/top_countries.png")
    plt.close()

# ============================================================
# 3. YEARLY TREND
# ============================================================

def yearly_trend_plot(df):
    trend = df.groupby(['Year_Added','type']).size().unstack()

    trend.plot(figsize=(10,5))
    plt.title("Yearly Content Addition")
    plt.xlabel("Year")
    plt.ylabel("Count")
    plt.savefig("outputs/yearly_trend.png")
    plt.close()

# ============================================================
# 4. TOP GENRES
# ============================================================

def genres_plot(df):
    data = df['Primary_Genre'].value_counts().head(15)

    plt.figure(figsize=(8,6))
    data.plot(kind='barh', color='orange')
    plt.title("Top Genres")
    plt.xlabel("Count")
    plt.ylabel("Genre")
    plt.gca().invert_yaxis()
    plt.savefig("outputs/top_genres.png")
    plt.close()

# ============================================================
# 5. RATING DISTRIBUTION
# ============================================================

def ratings_plot(df):
    plt.figure(figsize=(8,5))
    df['rating'].value_counts().plot(kind='bar', color='purple')
    plt.title("Rating Distribution")
    plt.xlabel("Rating")
    plt.ylabel("Count")
    plt.savefig("outputs/ratings.png")
    plt.close()

# ============================================================
# 6. MONTHLY PATTERN
# ============================================================

def monthly_pattern_plot(df):
    data = df.groupby(['Month_Num','Month_Added']).size().reset_index(name='Count')
    data = data.sort_values('Month_Num')

    plt.figure(figsize=(10,5))
    sns.barplot(x='Month_Added', y='Count', data=data, color='red')
    plt.xticks(rotation=45)
    plt.title("Monthly Content Addition")
    plt.savefig("outputs/monthly_pattern.png")
    plt.close()

# ============================================================
# 7. MOVIE DURATION
# ============================================================

def movie_duration_plot(df):
    movies = df[df['type'] == "Movie"]

    plt.figure(figsize=(8,5))
    sns.histplot(movies['Duration_Int'], bins=20, color='red')
    plt.title("Movie Duration Distribution")
    plt.xlabel("Minutes")
    plt.savefig("outputs/movie_duration.png")
    plt.close()

# ============================================================
# 8. TV SEASONS
# ============================================================

def tv_seasons_plot(df):
    tv = df[df['type'] == "TV Show"]

    plt.figure(figsize=(8,5))
    tv['Duration_Int'].value_counts().sort_index().plot(kind='bar', color='red')
    plt.title("TV Show Seasons Distribution")
    plt.xlabel("Seasons")
    plt.ylabel("Count")
    plt.savefig("outputs/tv_seasons.png")
    plt.close()

# ============================================================
# SUMMARY REPORT
# ============================================================

def print_summary(df):
    print("\n" + "="*50)
    print("📊 EDA SUMMARY REPORT")
    print("="*50)

    print(f"Total Titles: {len(df)}")
    print(f"Movies: {len(df[df['type']=='Movie'])}")
    print(f"TV Shows: {len(df[df['type']=='TV Show'])}")

    print("\nTop Countries:")
    print(df['country'].value_counts().head(5))

    print("\nTop Genres:")
    print(df['Primary_Genre'].value_counts().head(5))

# ============================================================
# MAIN
# ============================================================

def main():
    df = load_data()
    create_output_folder()

    content_type_plot(df)
    top_countries_plot(df)
    yearly_trend_plot(df)
    genres_plot(df)
    ratings_plot(df)
    monthly_pattern_plot(df)
    movie_duration_plot(df)
    tv_seasons_plot(df)

    print_summary(df)

    print("\n✅ All charts saved in /outputs folder")

# ============================================================

if __name__ == "__main__":
    main()