
import streamlit as st
import random
import pandas as pd
from pathlib import Path

def sidebar():

    if "library" not in st.session_state:
        st.session_state.library = []


    st.sidebar.markdown(
        """
        <div style="
            text-align:center;
            color:#BDBDBD;
            font-size:16px;
            font-style:italic;
            margin-bottom:10px;
        ">
            📖 Discover • Read • Recommend
        </div>
        """,
        unsafe_allow_html=True
    )

    st.sidebar.divider()

    st.sidebar.success(f"📚 Saved Books: **{len(st.session_state.library)}**")

    if len(st.session_state.library) == 0:
        st.sidebar.info("📖 No books saved yet.")
    else:
        st.sidebar.success(f"📖 {len(st.session_state.library)} book(s) in your library.")


    st.sidebar.divider()
    st.sidebar.markdown("### ⚡ Quick Actions")


    if st.sidebar.button("🎲 Random Book", use_container_width=True):

        BASE_DIR = Path(__file__).resolve().parent.parent
        books = pd.read_csv(BASE_DIR / "data" / "cleaned" / "popular_books.csv")

        random_book = books.sample(1).iloc[0]

        st.session_state.selected_book = random_book.to_dict()

        st.switch_page("pages/book_details.py")

    st.sidebar.divider()

    st.sidebar.caption("📚 BookVerse v1.0")

    st.sidebar.caption(
    "Built with ❤️ using Python, Streamlit & Gutendex API"
)

    

    
