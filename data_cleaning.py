# ============================================================
# data_cleaning.py
# ------------------------------------------------------------
# This script cleans the Netflix dataset and prepares it for EDA
# ============================================================

import pandas as pd
import os

# ============================================================
# 1. LOAD DATA
# ============================================================

def load_data():
    """
    Load raw Netflix dataset
    """
    file_path = "data/netflix_raw.csv"
    
    try:
        df = pd.read_csv(file_path)
        print("✅ Data loaded successfully")
        return df
    except FileNotFoundError:
        print("❌ File not found. Please run generate_data.py first.")
        exit()


# ============================================================
# 2. HANDLE MISSING VALUES
# ============================================================

def handle_missing_values(df):
    """
    Fill or remove missing values based on column importance
    """

    print("\n🔍 Handling missing values...")

    # Count nulls before
    nulls_before = df.isnull().sum()

    # Fill categorical missing values
    df['director'] = df['director'].fillna("Unknown")
    df['cast'] = df['cast'].fillna("Unknown")
    df['country'] = df['country'].fillna("Unknown")

    # Fill rating with most frequent value (mode)
    if df['rating'].isnull().sum() > 0:
        mode_rating = df['rating'].mode()[0]
        df['rating'] = df['rating'].fillna(mode_rating)

    # Drop rows where date_added is missing
    df = df.dropna(subset=['date_added'])

    # Count nulls after
    nulls_after = df.isnull().sum()

    # Calculate removed nulls
    removed_nulls = nulls_before - nulls_after

    print("📊 Null values handled:")
    print(removed_nulls)

    return df


# ============================================================
# 3. DATE CONVERSION & FEATURE EXTRACTION
# ============================================================

def process_dates(df):
    """
    Convert date_added to datetime and extract features
    """

    print("\n📅 Processing dates...")

    # Convert to datetime
    df['date_added'] = pd.to_datetime(df['date_added'], errors='coerce')

    # Drop invalid dates
    df = df.dropna(subset=['date_added'])

    # Extract year
    df['Year_Added'] = df['date_added'].dt.year

    # Extract month name
    df['Month_Added'] = df['date_added'].dt.month_name()

    # Extract month number (for sorting)
    df['Month_Num'] = df['date_added'].dt.month

    return df


# ============================================================
# 4. CLEAN DURATION COLUMN
# ============================================================

def clean_duration(df):
    """
    Extract numeric duration
    """

    print("\n⏱ Cleaning duration column...")

    def extract_duration(value):
        try:
            return int(value.split(" ")[0])
        except:
            return None

    df['Duration_Int'] = df['duration'].apply(extract_duration)

    return df


# ============================================================
# 5. EXTRACT PRIMARY GENRE
# ============================================================

def extract_genre(df):
    """
    Extract first genre from listed_in column
    """

    print("\n🎭 Extracting primary genre...")

    df['Primary_Genre'] = df['listed_in'].apply(lambda x: x.split(",")[0].strip())

    return df


# ============================================================
# 6. CLEAN STRING COLUMNS
# ============================================================

def clean_strings(df):
    """
    Remove unwanted spaces from string columns
    """

    print("\n🧹 Cleaning string columns...")

    str_cols = df.select_dtypes(include='object').columns

    for col in str_cols:
        df[col] = df[col].str.strip()

    return df


# ============================================================
# 7. REMOVE DUPLICATES
# ============================================================

def remove_duplicates(df):
    """
    Remove duplicate rows
    """

    print("\n🧽 Removing duplicates...")

    before = df.shape[0]
    df = df.drop_duplicates()
    after = df.shape[0]

    print(f"🧾 Duplicates removed: {before - after}")

    return df


# ============================================================
# 8. FINAL REPORT
# ============================================================

def generate_report(df_before, df_after):
    """
    Print cleaning summary
    """

    print("\n" + "="*50)
    print("📊 DATA CLEANING REPORT")
    print("="*50)

    print(f"Rows before cleaning: {df_before.shape[0]}")
    print(f"Rows after cleaning:  {df_after.shape[0]}")
    print(f"Final shape: {df_after.shape}")

    print("\nColumns:")
    print(df_after.columns.tolist())


# ============================================================
# 9. SAVE CLEAN DATA
# ============================================================

def save_data(df):
    """
    Save cleaned dataset
    """

    os.makedirs("data", exist_ok=True)

    file_path = "data/netflix_cleaned.csv"
    df.to_csv(file_path, index=False)

    print(f"\n💾 Cleaned data saved at: {file_path}")


# ============================================================
# 10. MAIN EXECUTION PIPELINE
# ============================================================

def main():
    """
    Full cleaning pipeline
    """

    df = load_data()
    df_before = df.copy()

    df = handle_missing_values(df)
    df = process_dates(df)
    df = clean_duration(df)
    df = extract_genre(df)
    df = clean_strings(df)
    df = remove_duplicates(df)

    generate_report(df_before, df)
    save_data(df)


# ============================================================
# RUN SCRIPT
# ============================================================

if __name__ == "__main__":
    main()