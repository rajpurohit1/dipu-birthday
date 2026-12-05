
import streamlit as st
from pathlib import Path
import base64
import re

st.set_page_config(
    page_title="Dipu's Magical Beauty World ❤️",
    page_icon="💗",
    layout="wide",
    initial_sidebar_state="collapsed"
)

BASE_DIR = Path(__file__).parent
STATIC_DIR = BASE_DIR / "static"

# Find a file in either the main folder or static folder
def find_file(filename):
    candidates = [
        STATIC_DIR / filename,
        BASE_DIR / filename
    ]

    for path in candidates:
        if path.is_file():
            return path

    return None


# Convert image/audio file into Base64
def file_to_data_uri(path):
    extension = path.suffix.lower()

    mime_types = {
        ".png": "image/png",
        ".jpg": "image/jpeg",
        ".jpeg": "image/jpeg",
        ".mp3": "audio/mpeg"
    }

    mime = mime_types.get(extension, "application/octet-stream")

    encoded = base64.b64encode(path.read_bytes()).decode("utf-8")

    return f"data:{mime};base64,{encoded}"


# Find HTML
html_file = find_file("a.html")

if html_file is None:
    st.error("a.html file nahi mili!")
    st.code(str(BASE_DIR))
    st.stop()

# Read HTML
html = html_file.read_text(encoding="utf-8")

# Embed all five images directly into HTML
missing_files = []

for name in ["A.png", "B.png", "C.png", "D.png", "E.png"]:
    image_file = find_file(name)

    if image_file is None:
        missing_files.append(name)
        continue

    data_uri = file_to_data_uri(image_file)

    # Replace image references wherever they appear
    html = re.sub(
        r'(?i)(src\s*=\s*["\'])' + re.escape(name) + r'(["\'])',
        lambda match: match.group(1) + data_uri + match.group(2),
        html
    )

# Embed background music
music_candidates = [
    STATIC_DIR / "assets" / "birthday-song.mp3",
    BASE_DIR / "assets" / "birthday-song.mp3",
    STATIC_DIR / "birthday-song.mp3",
    BASE_DIR / "birthday-song.mp3"
]

music_file = next(
    (p for p in music_candidates if p.is_file()),
    None
)

if music_file:
    music_uri = file_to_data_uri(music_file)

    html = html.replace(
        'src="assets/birthday-song.mp3"',
        f'src="{music_uri}"'
    )
else:
    st.warning("birthday-song.mp3 file nahi mili. Music unavailable rahega.")

# Report missing images
if missing_files:
    st.error("Ye image files nahi mili:")
    for name in missing_files:
        st.write(f"- {name}")

    st.write("Images ko app.py ke folder ya static folder mein rakhein.")
    st.stop()

# Display website
st.components.v1.html(
    html,
    height=1000,
    scrolling=True
)
