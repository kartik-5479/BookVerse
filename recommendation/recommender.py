import pickle
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

BOOKS_PATH = BASE_DIR / "data" / "cleaned" / "books_clean.csv"
MATRIX_PATH = BASE_DIR / "recommendation" / "user_book_matrix.pkl"
SIMILARITY_PATH = BASE_DIR / "recommendation" / "similarity.pkl"

books = pd.read_csv(BOOKS_PATH)

with open(MATRIX_PATH, "rb") as file:
    user_book_matrix = pickle.load(file)

with open(SIMILARITY_PATH, "rb") as file:
    similarity = pickle.load(file)


#find the selected book in the similarity matrix and return the 5 most similar books:
def recommend_books(book_name):

    if book_name not in user_book_matrix.index:
        return pd.DataFrame()

    index = user_book_matrix.index.get_loc(book_name)

    distances = similarity[index]

    similar_books = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )[1:6]

    recommended = []

    for i in similar_books:

        title = user_book_matrix.index[i[0]]

        book = books[
            books["Book-Title"] == title
        ].drop_duplicates("Book-Title")

        recommended.append(book)

    if recommended:
        return pd.concat(recommended)

    return pd.DataFrame()