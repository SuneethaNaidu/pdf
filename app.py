import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="DocuForge",
    layout="wide"
)

# Title (optional)
st.title("DocuForge — Next-Gen Document & Media Platform")

# Load HTML file
with open("index.html", "r", encoding="utf-8") as f:
    html_content = f.read()

# Display HTML inside Streamlit
components.html(html_content, height=900, scrolling=True)
