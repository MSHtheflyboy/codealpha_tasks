
import streamlit as st
import requests

st.set_page_config(
    page_title="AI Language Translator",
    page_icon="🌍",
    layout="centered"
)

# Custom CSS
st.markdown("""
<style>
.main {
    background-color: #f5f7fb;
}
.title {
    text-align: center;
    color: #2457a7;
    font-size: 35px;
    font-weight: bold;
}
.subtitle {
    text-align: center;
    color: #666666;
}
.stButton button {
    width: 100%;
    border-radius: 10px;
    height: 45px;
}
</style>
""", unsafe_allow_html=True)

st.markdown(
    '<p class="title">🌍 AI Language Translator</p>',
    unsafe_allow_html=True
)

st.markdown(
    '<p class="subtitle">Break language barriers with smart translation.</p>',
    unsafe_allow_html=True
)

st.divider()

languages = {
    "English": "en",
    "Tamil": "ta",
    "Hindi": "hi",
    "French": "fr",
    "Spanish": "es",
    "German": "de",
    "Japanese": "ja",
    "Chinese": "zh-CN",
    "Arabic": "ar",
    "Telugu": "te",
    "Malayalam": "ml"
}


# Session state
if "source" not in st.session_state:
    st.session_state.source = "English"

if "target" not in st.session_state:
    st.session_state.target = "Tamil"

if "translated" not in st.session_state:
    st.session_state.translated = ""

if "input_text" not in st.session_state:
    st.session_state.input_text = ""

# Swap language function
def swap_languages():
    old_source = st.session_state.source
    old_target = st.session_state.target

    st.session_state.source = old_target
    st.session_state.target = old_source

# Language selection
col1, col2 = st.columns(2)

with col1:
    source = st.selectbox(
        "Source Language",
        list(languages.keys()),
        key="source"
    )

with col2:
    target = st.selectbox(
        "Target Language",
        list(languages.keys()),
        key="target"
    )
    st.button(
    "🔄 Swap Languages",
    on_click=swap_languages
)

# Swap button

def swap_languages():
    old_source = st.session_state.source
    st.session_state.source = st.session_state.target
    st.session_state.target = old_source


st.divider()

# Input
st.subheader("Enter Your Text")

text = st.text_area(
    "Text to translate",
    key="input_text",
    height=150,
    placeholder="Type your text here..."
)

# Translation
if st.button("🌐 Translate Now", type="primary"):

    if not text.strip():
        st.warning("Please enter some text.")

    elif source == target:
        st.warning("Choose two different languages.")

    else:
        try:
            with st.spinner("Translating your text..."):

                url = "https://api.mymemory.translated.net/get"

                params = {
                    "q": text,
                    "langpair": (
                        f"{languages[source]}|{languages[target]}"
                    )
                }

                response = requests.get(
                    url,
                    params=params,
                    timeout=20
                )

                response.raise_for_status()
                data = response.json()

                if data.get("responseStatus") == 200:
                    st.session_state.translated = (
                        data["responseData"]["translatedText"]
                    )
                else:
                    st.error("Translation service unavailable.")

        except requests.exceptions.RequestException:
            st.error("Connection problem. Please try again.")

# Output
if st.session_state.translated:

    st.divider()
    st.subheader("Translation Result")

    st.text_area(
        "Translated Text",
        value=st.session_state.translated,
        height=150
    )

    st.code(st.session_state.translated)

    st.code(st.session_state.translated, language=None)

st.caption("Select the translated text above and press Ctrl + C to copy it.")

# Clear button
def clear_all():
    st.session_state.input_text = ""
    st.session_state.translated = ""

st.button(
    "🗑️ Clear All",
    on_click=clear_all
)

st.divider()

st.caption("AI Language Translation Tool | Internship Project")
