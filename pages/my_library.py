from utils.sidebar import sidebar
import streamlit as st
from api.gutenberg_api import get_read_link
from utils.ui import page_header

page_header("❤️ My Library")
sidebar()

if "library" not in st.session_state:
    st.session_state.library = []

st.caption(f"📚 Total Saved Books: {len(st.session_state.library)}")

if st.session_state.library:

    cols = st.columns(4)

    for index, book in enumerate(st.session_state.library):

        with cols[index % 4]:

            # Book Cover
            st.markdown(
                f"""
                <div style="height:320px; overflow:hidden; border-radius:10px;">
                    <img src="{book['Image-URL-L']}"
                        style="
                            width:100%;
                            height:320px;
                            object-fit:cover;
                            border-radius:10px;
                        ">
                </div>
                """,
                unsafe_allow_html=True
            )

            # Title
            title = (
                book["Book-Title"][:35] + "..."
                if len(book["Book-Title"]) > 35
                else book["Book-Title"]
            )

            st.markdown(
                f"""
                <div style="
                    height:70px;
                    display:flex;
                    justify-content:center;
                    align-items:flex-start;
                    text-align:center;
                    font-weight:bold;
                    font-size:18px;
                    line-height:1.3;
                    padding-top:8px;
                ">
                    {title}
                </div>
                """,
                unsafe_allow_html=True
            )

            # Author
            author = book["Book-Author"]

            if len(author) > 25:
                author = author[:25] + "..."

            st.markdown(
                f"""
                <div style="
                    height:55px;
                    display:flex;
                    justify-content:center;
                    align-items:flex-start;
                    text-align:center;
                    color:#BDBDBD;
                    font-size:15px;
                    line-height:1.3;
                    padding-top:5px;
                ">
                    ✍️ {author}
                </div>
                """,
                unsafe_allow_html=True
            )

            # Read Button
            link = get_read_link(book["Book-Title"])

            if link:
                st.link_button(
                    "📖 Read on Gutenberg",
                    link,
                    use_container_width=True
                )

            # Remove Button
            if st.button(
                "🗑 Remove",
                key=f"remove_{index}",
                use_container_width=True
            ):
                st.session_state.library.pop(index)
                st.rerun()

else:
    st.info(
        "📚 Your library is empty.\n\nStart exploring and save your favorite books!"
    )