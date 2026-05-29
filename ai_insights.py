# ============================================================
# ai_insights.py (FINAL PRODUCTION VERSION)
# ============================================================

from google import genai
import pandas as pd
import time
import os

# ============================================================
# 🔑 SECURE API KEY (FROM ENV VARIABLE)
# ============================================================

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

# ============================================================
# 🤖 AI CALL FUNCTION (FIXED + STABLE)
# ============================================================

def call_ai(prompt):
    try:
        print("🤖 Gemini AI is thinking...")
        time.sleep(1)

        response = client.models.generate_content(
            model="gemini-1.5-flash",   # ✅ stable model
            contents=[prompt]           # ✅ correct format
        )

        return response.text

    except Exception as e:
        return f"❌ AI Error: {str(e)}"


# ============================================================
# 📊 FEATURE 1: DATASET SUMMARY
# ============================================================

def generate_dataset_summary(df):
    try:
        total_titles = len(df)
        movies = len(df[df['type'] == 'Movie'])
        shows = len(df[df['type'] == 'TV Show'])

        top_countries = df['country'].value_counts().head(5).to_dict()
        top_genres = df['Primary_Genre'].value_counts().head(5).to_dict()

        year_range = f"{df['Year_Added'].min()} - {df['Year_Added'].max()}"
        rating = df['rating'].mode()[0]

        prompt = f"""
        Analyze this Netflix dataset:

        Total Titles: {total_titles}
        Movies: {movies}
        TV Shows: {shows}

        Top Countries: {top_countries}
        Top Genres: {top_genres}

        Year Range: {year_range}
        Most Common Rating: {rating}

        Provide 3–4 professional insights in paragraph form.
        """

        return call_ai(prompt)

    except Exception as e:
        return str(e)


# ============================================================
# 📈 FEATURE 2: TREND INSIGHTS
# ============================================================

def generate_trend_insights(df):
    try:
        yearly = df.groupby('Year_Added').size()
        peak_year = yearly.idxmax()

        prompt = f"""
        Netflix content peaked in the year: {peak_year}

        Provide 5 concise insights about trends in Netflix content.
        """

        return call_ai(prompt)

    except Exception as e:
        return str(e)


# ============================================================
# 🎯 FEATURE 3: RECOMMENDATIONS
# ============================================================

def get_content_recommendations(genre, country, content_type):
    try:
        prompt = f"""
        Suggest 3 strategic recommendations for Netflix:

        Genre: {genre}
        Country: {country}
        Content Type: {content_type}

        Keep explanations short and practical.
        """

        return call_ai(prompt)

    except Exception as e:
        return str(e)


# ============================================================
# 💬 FEATURE 4: CHAT WITH DATA
# ============================================================

def chat_with_data(question, df):
    try:
        summary = f"""
        Total Titles: {len(df)}
        Movies: {len(df[df['type'] == 'Movie'])}
        TV Shows: {len(df[df['type'] == 'TV Show'])}
        """

        prompt = f"""
        You are a data analyst.

        Dataset Summary:
        {summary}

        Answer the following question clearly:

        {question}
        """

        return call_ai(prompt)

    except Exception as e:
        return str(e)


# ============================================================
# 🧪 TEST RUN
# ============================================================

if __name__ == "__main__":
    df = pd.read_csv("data/netflix_cleaned.csv")
    print(generate_dataset_summary(df))