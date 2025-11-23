import streamlit as st

# Basic page setup
st.set_page_config(
    page_title="Theme Switcher Demo",
    layout="wide"
)

# --- Initialise theme in session_state ---
if "theme" not in st.session_state:
    st.session_state.theme = "Light"

# --- Sidebar: theme selector ---
with st.sidebar:
    st.title("Settings")
    theme_choice = st.radio(
        "Select theme:",
        ["Light", "Dark"],
        index=0 if st.session_state.theme == "Light" else 1,
    )

# Update session_state if user changes theme
st.session_state.theme = theme_choice


# --- Apply custom CSS based on theme ---
def apply_theme(theme: str):
    if theme == "Dark":
        css = """
        <style>
        /* Main app background */
        [data-testid="stAppViewContainer"] {
            background-color: #0e1117;
            color: #ffffff;
        }

        /* Sidebar background */
        [data-testid="stSidebar"] {
            background-color: #111827;
        }

        /* Cards, boxes, etc. */
        .stMarkdown, .stDataFrame, .stColumn, .stSelectbox, .stRadio {
            color: #ffffff;
        }

        /* Headers */
        h1, h2, h3, h4, h5, h6 {
            color: #ffffff;
        }
        </style>
        """
    else:
        # Light theme → reset to a light background
        css = """
        <style>
        [data-testid="stAppViewContainer"] {
            background-color: #ffffff;
            color: #000000;
        }

        [data-testid="stSidebar"] {
            background-color: #f0f2f6;
        }

        h1, h2, h3, h4, h5, h6 {
            color: #000000;
        }
        </style>
        """
    st.markdown(css, unsafe_allow_html=True)


apply_theme(st.session_state.theme)


# --- Main app content ---
st.title("Streamlit Theme Switcher (Light / Dark)")

st.write(f"Current theme: **{st.session_state.theme}**")

st.write(
    """
    Use the sidebar on the left to switch between **Light** and **Dark** theme.
    This example uses simple CSS injection and `st.session_state` to remember your choice.
    """
)

st.subheader("Demo Content")
st.write("You can put any charts, tables, or widgets here and they’ll follow the background theme.")

number = st.slider("Sample slider", 0, 100, 50)
st.write("Slider value:", number)
