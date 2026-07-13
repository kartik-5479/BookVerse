import pandas as pd
from pathlib import Path


# -----------------------------
# File Paths
# -----------------------------
BASE_DIR = Path(__file__).resolve().parent.parent

BOOKS_PATH = BASE_DIR / "data" / "books.csv"
RATINGS_PATH = BASE_DIR / "data" / "ratings.csv"


# -----------------------------
# Load Datasets
# -----------------------------
def load_data():
    """Load books and ratings datasets safely."""

    books = pd.read_csv(
        BOOKS_PATH,
        encoding="latin-1",
        low_memory=False
    )

    ratings = pd.read_csv(
        RATINGS_PATH,
        encoding="latin-1",
        low_memory=False
    )

    return books, ratings


# -----------------------------
# Explore Dataset
# -----------------------------
def explore_data(books, ratings):

    print("\n" + "=" * 60)
    print("BOOKS DATASET")
    print("=" * 60)

    print(f"Shape : {books.shape}")

    print("\nColumns:")
    print(books.columns.tolist())

    print("\nFirst 5 Rows:")
    print(books.head())

    print("\nMissing Values:")
    print(books.isnull().sum())

    print("\nDuplicate Rows:")
    print(books.duplicated().sum())


    print("\n" + "=" * 60)
    print("RATINGS DATASET")
    print("=" * 60)

    print(f"Shape : {ratings.shape}")

    print("\nColumns:")
    print(ratings.columns.tolist())

    print("\nFirst 5 Rows:")
    print(ratings.head())

    print("\nMissing Values:")
    print(ratings.isnull().sum())

    print("\nDuplicate Rows:")
    print(ratings.duplicated().sum())

# -----------------------------
# Dataset Statistics
# -----------------------------
def dataset_statistics(books, ratings):

    print("\n" + "=" * 60)
    print("DATASET STATISTICS")
    print("=" * 60)

    # Books Statistics
    print("\n📚 BOOKS")
    print(f"Total Books        : {books.shape[0]}")
    print(f"Unique ISBNs       : {books['ISBN'].nunique()}")
    print(f"Unique Authors     : {books['Book-Author'].nunique()}")
    print(f"Unique Publishers  : {books['Publisher'].nunique()}")

    # Ratings Statistics
    print("\n⭐ RATINGS")
    print(f"Total Ratings      : {ratings.shape[0]}")
    print(f"Unique Users       : {ratings['User-ID'].nunique()}")
    print(f"Books Rated        : {ratings['ISBN'].nunique()}")


# -----------------------------
# Rating Distribution
# -----------------------------
def rating_distribution(ratings):

    print("\n" + "=" * 60)
    print("RATING DISTRIBUTION")
    print("=" * 60)

    print(ratings["Book-Rating"].value_counts().sort_index())


# -----------------------------
# Most Rated Books
# -----------------------------
def most_rated_books(ratings):

    print("\n" + "=" * 60)
    print("TOP 10 MOST RATED BOOKS")
    print("=" * 60)

    top_books = ratings["ISBN"].value_counts().head(10)

    print(top_books)

# -----------------------------
# Most Active Users
# -----------------------------
def most_active_users(ratings):

    print("\n" + "=" * 60)
    print("TOP 10 ACTIVE USERS")
    print("=" * 60)

    top_users = ratings["User-ID"].value_counts().head(10)

    print(top_users)


# -----------------------------
# Publication Year Analysis
# -----------------------------
def publication_year_analysis(books):

    print("\n" + "=" * 60)
    print("PUBLICATION YEAR")
    print("=" * 60)

    print("Minimum Year :", books["Year-Of-Publication"].min())
    print("Maximum Year :", books["Year-Of-Publication"].max())

# -----------------------------
# Clean Books Dataset
# -----------------------------
def clean_books(books):

    print("\n" + "=" * 60)
    print("CLEANING BOOKS DATASET")
    print("=" * 60)

    # Make a copy
    books = books.copy()

    # Remove leading/trailing spaces
    books["Book-Title"] = books["Book-Title"].str.strip()
    books["Book-Author"] = books["Book-Author"].str.strip()
    books["Publisher"] = books["Publisher"].str.strip()

    # Convert publication year to numeric
    books["Year-Of-Publication"] = pd.to_numeric(
        books["Year-Of-Publication"],
        errors="coerce"
    )

    # Replace invalid years with NaN
    books.loc[
        (books["Year-Of-Publication"] < 1450) |
        (books["Year-Of-Publication"] > 2025),
        "Year-Of-Publication"
    ] = pd.NA

    # Fill missing publication years with median
    median_year = int(books["Year-Of-Publication"].median())

    books["Year-Of-Publication"] = books["Year-Of-Publication"].fillna(
        median_year
    )

    # Fill missing authors
    books["Book-Author"] = books["Book-Author"].fillna("Unknown")

    # Fill missing publisher
    books["Publisher"] = books["Publisher"].fillna("Unknown")

    # Image URL
    books["Image-URL-L"] = books["Image-URL-L"].fillna(
        books["Image-URL-M"]
    )

    print("Books cleaned successfully!")

    return books

# -----------------------------
# Save Clean Dataset
# -----------------------------
def save_clean_books(books):

    output_path = BASE_DIR / "data" / "cleaned" / "books_clean.csv"

    books.to_csv(output_path, index=False)

    print(f"\nSaved cleaned books dataset to:\n{output_path}")


# -----------------------------
# Clean Ratings Dataset
# -----------------------------
def clean_ratings(ratings, books):

    print("\n" + "=" * 60)
    print("CLEANING RATINGS DATASET")
    print("=" * 60)

    ratings = ratings.copy()

    print(f"\nOriginal Ratings : {len(ratings):,}")

    # Keep only explicit ratings (1-10)
    ratings = ratings[ratings["Book-Rating"] > 0]

    print(f"After Removing Rating 0 : {len(ratings):,}")

    # Keep only ratings for books present in our books dataset
    ratings = ratings[
        ratings["ISBN"].isin(books["ISBN"])
    ]

    print(f"After ISBN Matching : {len(ratings):,}")

    print(f"\nUnique Users : {ratings['User-ID'].nunique():,}")
    print(f"Unique Books : {ratings['ISBN'].nunique():,}")

    return ratings


# -----------------------------
# Save Clean Ratings
# -----------------------------
def save_clean_ratings(ratings):

    output_path = BASE_DIR / "data" / "cleaned" / "ratings_clean.csv"

    ratings.to_csv(output_path, index=False)

    print(f"\nSaved cleaned ratings dataset to:\n{output_path}")


# -----------------------------
# Main
# -----------------------------
if __name__ == "__main__":

    books_df, ratings_df = load_data()

    explore_data(books_df, ratings_df)

    dataset_statistics(books_df, ratings_df)

    rating_distribution(ratings_df)

    most_rated_books(ratings_df)

    most_active_users(ratings_df)

    publication_year_analysis(books_df)

    books_clean = clean_books(books_df)

    save_clean_books(books_clean)
    
    ratings_clean = clean_ratings(
    ratings_df,
    books_clean
    )

save_clean_ratings(ratings_clean)