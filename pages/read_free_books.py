import streamlit as st
from utils.ui import page_header
from api.gutenberg_api import search_books
from utils.sidebar import sidebar
sidebar()
page_header()


col1, col2, col3 = st.columns([1, 3, 1])

with col2:

    st.markdown(
        """
        <h3 style="text-align:center;">
            🌐 Read Free Books
        </h3>

        <p style="text-align:center;color:gray;font-size:18px;">
            Search over <b>70,000+</b> free public-domain books from Project Gutenberg.
            <br>
            Search by <b>Title</b>, <b>Author</b>, or <b>Keyword</b>.
        </p>
        """,
        unsafe_allow_html=True
    )

    st.markdown("""
        <style>
        input {
            text-align: center !important;
        }
        input::placeholder {
            text-align: center !important;
        }
        </style>
        """, unsafe_allow_html=True)

    book_name = st.text_input(
    "",
    placeholder="🔍 Search by title, author or keyword...",
    label_visibility="collapsed"
    )

    st.markdown(
    """
    <div style="
        background-color:#1E3A5F;
        color:white;
        padding:14px;
        border-radius:10px;
        text-align:center;
        font-size:17px;
        margin-top:10px;
        margin-bottom:15px;
    ">
        💡 <b>Try searching:</b>
        Dracula, Shakespeare, Science, Jane Austen, or Mystery
    </div>
    """,
    unsafe_allow_html=True
)

    left, center, right = st.columns([1, 1, 1])

    with center:

        search = st.button(
            "🔍 Search Books",
            use_container_width=True
        )

if search:

    results = search_books(book_name)

    if not results:

        st.warning("No books found.")

    else:

        st.divider()

        st.markdown(
            f"""
            <h3 style="text-align:center;">
                📚 Results for "<span style='color:#4CAF50'>{book_name}</span>"
            </h3>
            """,
            unsafe_allow_html=True
        )

        cols = st.columns(4)

        for index, book in enumerate(results[:8]):

            with cols[index % 4]:

                image = book["formats"].get("image/jpeg")

                if image:
                    st.markdown(
                        f"""
                        <div style="height:320px; overflow:hidden; border-radius:10px;">
                            <img src="{image}"
                                style="width:100%; height:320px; object-fit:cover; border-radius:10px;">
                        </div>
                        """,
                        unsafe_allow_html=True
                    )

                title = (
                    book["title"][:35] + "..."
                    if len(book["title"]) > 35
                    else book["title"]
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

                author = (
                     book["authors"][0]["name"]
                     if book["authors"]
                     else "Unknown Author"
                )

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

                read_link = book["formats"].get("text/html")

                if read_link:
                    st.link_button(
                        "📖 Read on Gutenberg",
                        read_link,
                        use_container_width=True
                    )