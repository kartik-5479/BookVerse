import streamlit as st

st.set_page_config(
    page_title="BookVerse",
    page_icon="📚",
    layout="wide"
)

home = st.Page("pages/home.py", title="Home", icon="🏠")
recommendations = st.Page("pages/recommendations.py", title="Recommendations", icon="📚")
read_books = st.Page(
    "pages/read_free_books.py",
    title="Read Free Books",
    icon="🌐"
)
library = st.Page("pages/my_library.py", title="My Library", icon="❤️")

book_details = st.Page(
    "pages/book_details.py",
    title="Book Details",
    icon="📖"
)

pg = st.navigation(
    [home, recommendations, read_books, library, book_details],
    position="sidebar"
)

pg.run()