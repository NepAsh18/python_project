import streamlit as st
import requests
from datetime import datetime

BASE_URL = "http://localhost:8000"

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Versioned Notes",
    page_icon="📝",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>
.main {
    background-color: #f8fafc;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

h1, h2, h3 {
    color: #111827;
}

.stButton>button {
    border-radius: 12px;
    padding: 0.6rem 1rem;
    border: none;
    background: #2563eb;
    color: white;
    font-weight: 600;
}

.stButton>button:hover {
    background: #1d4ed8;
}

.note-card {
    background: white;
    padding: 18px;
    border-radius: 16px;
    margin-bottom: 12px;
    box-shadow: 0 2px 10px rgba(0,0,0,0.05);
}

.small-text {
    color: #6b7280;
    font-size: 14px;
}
</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------
st.title("📝 Smart Notes App")
st.caption("Clean • Fast • Version Controlled")

# ---------------- LAYOUT ----------------
col1, col2 = st.columns([1, 1.2])

# ====================================================
# CREATE NOTE
# ====================================================
with col1:
    st.subheader("➕ Create New Note")

    with st.form("note_form", clear_on_submit=True):
        title = st.text_input("Title")
        tag = st.text_input("Tag")
        content = st.text_area("Write note...", height=220)

        submitted = st.form_submit_button("Create Note")

        if submitted:
            if title and content:
                res = requests.post(
                    f"{BASE_URL}/notes/",
                    json={
                        "title": title,
                        "content": content,
                        "tag": tag
                    }
                )

                if res.status_code == 200:
                    st.success("✅ Note created!")
                else:
                    st.error("❌ Failed to create note.")
            else:
                st.warning("Please fill title and content.")

# ====================================================
# ALL NOTES
# ====================================================
with col2:
    st.subheader("📚 Latest Notes")

    res = requests.get(f"{BASE_URL}/notes/")

    if res.status_code == 200:
        notes = res.json()

        if notes:
            for note in notes[::-1]:
                st.markdown(f"""
                <div class="note-card">
                    <h4>{note['title']} <span class="small-text">(v{note['version']})</span></h4>
                    <p><b>Tag:</b> {note['tag'] or 'None'}</p>
                    <p class="small-text">{note['timestamp']}</p>
                    <hr>
                    <p>{note['content'][:180]}</p>
                </div>
                """, unsafe_allow_html=True)
        else:
            st.info("No notes yet.")
    else:
        st.error("Failed to load notes.")

# ====================================================
# SEARCH VERSION HISTORY
# ====================================================
st.divider()
st.subheader("🔍 View Version History")

search_title = st.text_input("Enter note title")

if search_title:
    res = requests.get(f"{BASE_URL}/notes/{search_title}")

    if res.status_code == 200:
        versions = res.json()

        if versions:
            for item in versions[::-1]:
                with st.expander(f"📄 Version {item['version']}"):
                    st.write(f"**Tag:** {item['tag'] or 'None'}")
                    st.caption(item['timestamp'])
                    st.code(item['content'], language="text")
        else:
            st.warning("No versions found.")
    else:
        st.error("Unable to fetch versions.")