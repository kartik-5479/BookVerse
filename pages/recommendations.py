from recommendation.recommender import recommend_books
from api.gutenberg_api import get_read_link
import streamlit as st
import pandas as pd
from pathlib import Path
from utils.ui import page_header
from utils.sidebar import sidebar

if "library" not in st.session_state:
    st.session_state.library = []

BASE_DIR = Path(__file__).resolve().parent.parent

POPULAR_BOOKS_PATH = (
    BASE_DIR / "data" / "cleaned" / "popular_books.csv"
)

popular_books = pd.read_csv(POPULAR_BOOKS_PATH)
if "recommendations" not in st.session_state:
    st.session_state.recommendations = None

page_header()
sidebar()

col1, col2, col3 = st.columns([1, 3, 1])

with col2:
    st.markdown(
    """
    <h3 style="text-align:center;">
        📚 Find Your Next Favorite Book
    </h3>
    <p style="text-align:center;color:gray;">
        Select a book and discover similar recommendations.
    </p>
    """,
    unsafe_allow_html=True
)

    from recommendation.recommender import user_book_matrix
    book_titles = sorted(user_book_matrix.index.tolist())

    st.markdown(
    "<p style='text-align:center; font-weight:bold;'>Choose a Book</p>",
    unsafe_allow_html=True
    )

    selected_book = st.selectbox(
        "",
        book_titles,
        label_visibility="collapsed"
    )

    left, center, right = st.columns([1, 1, 1])

    with center:
        if st.button("📚 Get Recommendations", use_container_width=True):
            st.session_state.recommendations = recommend_books(selected_book)


if st.session_state.recommendations is not None:
    with col2:

        recommendations = st.session_state.recommendations

        st.markdown(
    "<h2 style='text-align:center;'>📖 Recommended Books</h2>",
    unsafe_allow_html=True
)

        if recommendations.empty:
            st.warning("No recommendations found.")

        else:

            cols = st.columns(3, gap="large")

            for index, (_, book) in enumerate(recommendations.iterrows()):

                with cols[index % len(cols)]:

                    st.markdown(
                        f"""
                        <div style="
                            width:100%;
                            aspect-ratio: 2 / 3;
                            overflow:hidden;
                            border-radius:12px;
                        ">
                            <img src="{book['Image-URL-L']}"
                                style="
                                    width:100%;
                                    height:100%;
                                    object-fit:cover;
                                    border-radius:12px;
                                ">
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

                    st.markdown(
                        f"""
                        <div style="
                            height:55px;
                            display:flex;
                            justify-content:center;
                            align-items:center;
                            text-align:center;
                            color:gray;
                            font-size:15px;
                        ">
                            ✍️ {book['Book-Author']}
                        </div>
                        """,
                        unsafe_allow_html=True
                        )

                        # ---------- Action Buttons ----------
                    btn1, btn2 = st.columns(2)

                    with btn1:
                        details = st.button(
                            "Details",
                            key=f"details_{index}",
                            use_container_width=True
                        )

                    with btn2:
                        save = st.button(
                            "Save",
                            key=f"save_{index}",
                            use_container_width=True
                        )

                    # ---------- Details ----------
                    if details:
                        with st.expander(f"📘 {book['Book-Title']}", expanded=True):
                            st.image(book["Image-URL-L"], width=180)
                            st.write(f"**Author:** {book['Book-Author']}")
                            st.write(f"**Publisher:** {book['Publisher']}")
                            st.write(f"**Publication Year:** {book['Year-Of-Publication']}")

                    # ---------- Save ----------
                    if save:

                        if not any(
                            b["Book-Title"] == book["Book-Title"]
                            for b in st.session_state.library
                        ):
                            st.session_state.library.append(book.to_dict())
                            st.success("Book added to My Library!")

                    # ---------- Read ----------
                    link = get_read_link(book["Book-Title"])

                    if link:

                        st.link_button(
                            "Read Online",
                            link,
                            use_container_width=True
                        )

                    else:

                        st.button(
                            "Read Online",
                            disabled=True,
                            use_container_width=True,
                            key=f"disabled_read_{index}"
                        )

                        st.markdown(
                            """
                            <div style="
                                text-align:center;
                                color:#9E9E9E;
                                font-size:14px;
                                margin-top:8px;
                            ">
                                📚 Not available on Gutenberg
                            </div>
                            """,
                            unsafe_allow_html=True
                        )

                        
                            
                            