from recommendation.recommender import recommend_books
import streamlit as st
import pandas as pd
from pathlib import Path
from api.gutenberg_api import get_read_link
from utils.sidebar import sidebar
from utils.ui import page_header

if "library" not in st.session_state:
    st.session_state.library = []


sidebar()


st.markdown("""
<style>

.stButton>button{
    border-radius:10px;
    width:100%;
    font-weight:bold;
}

.stTextInput input{
    border-radius:10px;
}

.stSelectbox div[data-baseweb="select"]{
    border-radius:10px;
}

img{
    border-radius:10px;
}

</style>
""", unsafe_allow_html=True)






BASE_DIR = Path(__file__).resolve().parent.parent

POPULAR_BOOKS_PATH = (
    BASE_DIR / "data" / "cleaned" / "popular_books.csv"
)

popular_books = pd.read_csv(POPULAR_BOOKS_PATH)

page_header()

col1, col2, col3 = st.columns(3)

with col1:
    search = st.text_input(
        "🔍 Search Books",
        placeholder="Enter book title..."
    )

with col2:
    authors = ["All"] + sorted(
        popular_books["Book-Author"].dropna().unique().tolist()
    )

    selected_author = st.selectbox(
        "Filter by Author",
        authors
    )

with col3:
    publishers = ["All"] + sorted(
        popular_books["Publisher"].dropna().unique().tolist()
    )

    selected_publisher = st.selectbox(
        "Filter by Publisher",
        publishers
    )

filtered_books = popular_books.copy()

if search:

    filtered_books = filtered_books[
        filtered_books["Book-Title"]
        .str.contains(search, case=False, na=False)
    ]

if selected_author != "All":

    filtered_books = filtered_books[
        filtered_books["Book-Author"] == selected_author
    ]

if selected_publisher != "All":

    filtered_books = filtered_books[
        filtered_books["Publisher"] == selected_publisher
    ]



st.subheader("🌟 Popular Books")
cols = st.columns(4)



for index, (_, book) in enumerate(filtered_books.head(8).iterrows()):

    with cols[index % 4]:

        st.markdown(
            f"""
            <div style="height:320px; overflow:hidden; border-radius:10px;">
                <img src="{book["Image-URL-M"]}"
                     style="width:100%; height:320px; object-fit:cover; border-radius:10px;">
            </div>
            """,
            unsafe_allow_html=True
        )
        
        title = (
    book["Book-Title"][:35] + "..."
    if len(book["Book-Title"]) > 35
    else book["Book-Title"]
)

        st.markdown(
            f"""
            <div style="
                height:60px;
                display:flex;
                justify-content:center;
                align-items:center;
                text-align:center;
                font-weight:bold;
                font-size:18px;
                line-height:1.3;
            ">
                {title}
            </div>
            """,
            unsafe_allow_html=True
)

        author = book["Book-Author"]
        if len(author) > 25:
            author = author[:25] + "..."

        st.markdown(
            f"""
            <div style="
                height:50px;
                display:flex;
                justify-content:center;
                align-items:center;
                text-align:center;
                color:#BDBDBD;
                font-size:15px;
                line-height:1.3;
                padding:0 5px;
            ">
                ✍️ {author}
            </div>
            """,
            unsafe_allow_html=True
        )

        st.markdown(
            f"""
            <div style="
                height:35px;
                display:flex;
                justify-content:center;
                align-items:center;
                font-size:18px;
                font-weight:600;
            ">
                ⭐ {book['Average-Rating']:.2f}
            </div>
            """,
            unsafe_allow_html=True
        )

        st.markdown(
            f"""
            <div style="
                height:35px;
                display:flex;
                justify-content:center;
                align-items:center;
                color:#BDBDBD;
                font-size:15px;
            ">
                👥 {book['Rating-Count']} Ratings
            </div>
            """,
            unsafe_allow_html=True
        )

        st.button(
            "📖 Read Online",
            key=f"read_{index}",
            use_container_width=True
        )

st.divider()

st.markdown(
    """
    <div style="
        text-align:center;
        color:#9E9E9E;
        font-size:14px;
        padding:10px 0;
    ">
        📚 BookVerse | Built with ❤️ using Python, Streamlit & Gutendex API
    </div>
    """,
    unsafe_allow_html=True
)