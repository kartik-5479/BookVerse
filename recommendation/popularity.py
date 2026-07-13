import pandas as pd
from pathlib import Path

# -----------------------------
# File Paths
# -----------------------------
BASE_DIR = Path(__file__).resolve().parent.parent

BOOKS_PATH = BASE_DIR / "data" / "cleaned" / "books_clean.csv"
RATINGS_PATH = BASE_DIR / "data" / "cleaned" / "ratings_clean.csv"
OUTPUT_PATH = BASE_DIR / "data" / "cleaned" / "popular_books.csv"

# Load Data:
def load_data():
    """Load cleaned datasets."""
    books = pd.read_csv(BOOKS_PATH)
    ratings = pd.read_csv(RATINGS_PATH)
    return books, ratings

#Calculate Average Ratings:
def calculate_average_rating(ratings):
    """
    Calculate the average rating for each book.
    """

    average_rating = (
        ratings
        .groupby("ISBN")["Book-Rating"]
        .mean()
        .reset_index()
        .rename(columns={"Book-Rating": "Average-Rating"})
    )

    return average_rating 

#Calculate Rating : how many users rated each book
def calculate_rating_count(ratings):
    """
    Calculate total number of ratings for each book.
    """

    rating_count = (
        ratings
        .groupby("ISBN")["Book-Rating"]
        .count()
        .reset_index()
        .rename(columns={"Book-Rating": "Rating-Count"})
    )

    return rating_count

#Combine data frames into one
def merge_rating_data(average_rating, rating_count):
    """
    Merge average rating and rating count.
    """

    popular_books = average_rating.merge(
        rating_count,
        on="ISBN"
    )

    return popular_books

def merge_book_details(popular_books, books):
    """
    Merge popularity data with book details.
    """

    popular_books = popular_books.merge(
        books,
        on="ISBN"
    )
    return popular_books

# Filter popular books:
def filter_popular_books(popular_books, min_ratings=50):
    """
    Keep books having at least 'min_ratings' ratings.
    """

    popular_books = popular_books[
        popular_books["Rating-Count"] >= min_ratings
    ]
    return popular_books

def sort_popular_books(popular_books):
    """
    Sort books by average rating and rating count.
    """

    popular_books = popular_books.sort_values(
        by=["Average-Rating", "Rating-Count"],
        ascending=[False, False]
    )
    return popular_books

#save popular books
def save_popular_books(popular_books):
    """
    Save popular books dataset.
    """

    popular_books.to_csv(
        OUTPUT_PATH,
        index=False
    )

    print(f"\nPopular books saved successfully!")
    print(f"Location: {OUTPUT_PATH}")

if __name__ == "__main__":
    books_df, ratings_df = load_data()

    average_rating_df = calculate_average_rating(ratings_df)
    rating_count_df = calculate_rating_count(ratings_df)

    popular_books_df = merge_rating_data(
        average_rating_df,
        rating_count_df
    )

    popular_books_df = merge_book_details(
        popular_books_df,
        books_df
    )

    popular_books_df = filter_popular_books(popular_books_df)
    print(popular_books_df.shape)
    print(popular_books_df.head())
    popular_books_df = sort_popular_books(popular_books_df)
    save_popular_books(popular_books_df)

    print(popular_books_df[
    [
        "Book-Title",
        "Book-Author",
        "Average-Rating",
        "Rating-Count"
    ]].head(10)
    )