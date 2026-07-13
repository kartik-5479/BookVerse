import streamlit as st
from api.gutenberg_api import get_read_link
from utils.sidebar import sidebar
sidebar()
st.title("📘 Book Details")

if "selected_book" not in st.session_state:

    st.info("No book selected.")

else:

    book = st.session_state.selected_book

    col1, col2 = st.columns([1, 2])
    with col1:
        st.image(book["Image-URL-L"], use_container_width=True)
    
    with col2:
        st.subheader(book["Book-Title"])

        st.write(f"**Author:** {book['Book-Author']}")
        st.write(f"**Publisher:** {book['Publisher']}")
        st.write(f"**Publication Year:** {book['Year-Of-Publication']}")

        if "Average-Rating" in book:
            st.write(f"⭐ **Rating:** {book['Average-Rating']:.2f}")

        if "Rating-Count" in book:
            st.write(f"👥 **Ratings:** {int(book['Rating-Count']):,}")
        
        link = get_read_link(book["Book-Title"])

        if link:
            st.link_button(
                "📖 Read Online",
                link,
                use_container_width=True
    )
        else:
            st.button(
                "📚 Not Available on Gutenberg",
                disabled=True,
                use_container_width=True
            )



if st.button("🏠 Back to Home"):
    st.switch_page("pages/home.py")