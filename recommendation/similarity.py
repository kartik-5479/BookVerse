import pickle
from sklearn.metrics.pairwise import cosine_similarity
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

BOOKS_PATH = BASE_DIR / "data" / "cleaned" / "books_clean.csv"
RATINGS_PATH = BASE_DIR / "data" / "cleaned" / "ratings_clean.csv"
MATRIX_PATH = BASE_DIR / "recommendation" / "user_book_matrix.pkl"
SIMILARITY_PATH = BASE_DIR / "recommendation" / "similarity.pkl"

books = pd.read_csv(BOOKS_PATH)
ratings = pd.read_csv(RATINGS_PATH)

def create_user_book_matrix():

    merged = ratings.merge(books, on="ISBN")

    # Active users
    active_users = merged["User-ID"].value_counts()
    active_users = active_users[active_users >= 50].index

    merged = merged[
        merged["User-ID"].isin(active_users)
    ]

    # Popular books
    popular_books = merged["Book-Title"].value_counts()
    popular_books = popular_books[popular_books >= 50].index

    merged = merged[
        merged["Book-Title"].isin(popular_books)
    ]

    user_book_matrix = merged.pivot_table(
        index="Book-Title",
        columns="User-ID",
        values="Book-Rating"
    )

    return user_book_matrix

# COSINE FUNCTION:
def calculate_similarity(user_book_matrix):
    """
    Calculate cosine similarity between books.
    """

    similarity = cosine_similarity(
        user_book_matrix.fillna(0)
    )

    return similarity


# SAVE FUNCTION: 
def save_model(user_book_matrix, similarity):
    """
    Save matrix and similarity model.
    """

    with open(MATRIX_PATH, "wb") as file:
        pickle.dump(user_book_matrix, file)

    with open(SIMILARITY_PATH, "wb") as file:
        pickle.dump(similarity, file)

    print("✅ Models saved successfully!")


# MAIN FUNCTION:
if __name__ == "__main__":

    matrix = create_user_book_matrix()

    similarity = calculate_similarity(matrix)

    save_model(matrix, similarity)