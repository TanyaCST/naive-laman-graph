from pathlib import Path
import streamlit as st

def read_markdown_file(file):
    """ Convert a markdown file to readable "text" for streamlit built-in function
    """
    return Path(file).read_text()

st.markdown(read_markdown_file("pages/exploration.md"))