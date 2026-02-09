import streamlit as st

st.set_page_config(
    page_title="For Aswinnn 💖",
    page_icon="💍",
    layout="centered"
)

if "music_started" not in st.session_state:
    st.session_state.music_started = False

st.markdown("""
<style>
.stApp {
    background-color: #fff0f6;
}

.title {
    text-align: center;
    font-size: 42px;
    color: #c9184a;
    font-weight: bold;
    margin-top: 60px;
}

.subtitle {
    text-align: center;
    font-size: 20px;
    color: #444;
    margin-bottom: 30px;
}

.tap {
    text-align: center;
    font-size: 18px;
    color: #800f2f;
    margin-bottom: 40px;
}
</style>
""", unsafe_allow_html=True)

st.markdown(
    "<div class='title'>Aswinnn my chundapii, will you be my personel valentine? 💍</div>",
    unsafe_allow_html=True
)

st.markdown(
    "<div class='subtitle'>I love you for a thousand years…<br>and I’ll love you for a thousand more 💖</div>",
    unsafe_allow_html=True
)

st.markdown(
    "<div class='tap'>💖 Aswinnn, tap a button to begin 💖</div>",
    unsafe_allow_html=True
)

st.write("")

left, center, right = st.columns([1, 2, 1])

with center:
    yes = st.button("Yes 💖", use_container_width=True)
    st.write("")
    forever = st.button("Yes Forever 💍", use_container_width=True)

if yes or forever:
    st.session_state.music_started = True

if yes or forever:
    st.session_state.music_started = True
    st.audio("music.mp3", loop=True)


if yes:
    st.success("You just made my heart the happiest ❤️")

if forever:
    st.balloons()
    st.success("Forever starts now 💍💞")