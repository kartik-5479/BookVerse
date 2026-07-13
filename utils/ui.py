import streamlit as st

def page_header(title=None):
    col1, col2, col3 = st.columns([1, 2, 1])

    with col2:
        st.markdown(
            "<h1 style='text-align:center;'>📚 BookVerse</h1>",
            unsafe_allow_html=True,
        )
        st.markdown(
        """
        <p style="
            text-align:center;
            color:#B8B8B8;
            font-size:22px;
            font-weight:500;
            letter-spacing:1px;
            margin-top:-8px;
        ">
            Discover • Read • Recommend
        </p>
        """,
        unsafe_allow_html=True,
    )

    st.divider()

    if title:
        st.header(title)