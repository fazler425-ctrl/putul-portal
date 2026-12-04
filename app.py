import streamlit as st
from pathlib import Path

st.set_page_config(page_title="Putul Portal", page_icon="🔴", layout="centered")

# Each visitor gets an independent session and counter.
if "stage" not in st.session_state:
    st.session_state.stage = 1
if "count" not in st.session_state:
    st.session_state.count = 0

st.markdown("""
<style>
    .main .block-container {max-width: 900px; padding-top: 2.5rem;}
    .question {font-size: 1.55rem; font-weight: 750; text-align: center; margin: 2rem 0 1.5rem;}
    .counter {font-size: 1.5rem; font-weight: 750; text-align: center; margin: 1rem 0 1.5rem;}
    div.stButton > button {width: 100%; min-height: 3.2rem; border-radius: 14px; font-weight: 700;}
    .exit-note {text-align:center; font-size:1.2rem; margin:2rem 0;}
</style>
""", unsafe_allow_html=True)


def exit_portal():
    st.markdown('<div class="exit-note">You chose No. You cannot continue into the Putul Portal. 👋</div>', unsafe_allow_html=True)
    st.link_button("Leave this website", "https://www.google.com", use_container_width=True)
    st.stop()


if st.session_state.stage == 1:
    st.markdown('<div class="question">Are you familiar with Putul?</div>', unsafe_allow_html=True)
    yes, no = st.columns(2)
    with yes:
        if st.button("1) Yes", key="q1_yes"):
            st.session_state.stage = 2
            st.rerun()
    with no:
        if st.button("2) No", key="q1_no"):
            exit_portal()

elif st.session_state.stage == 2:
    st.markdown('<div class="question">Did you ever have the urge to press Putul\'s pom-pom buttons (with Putul\'s consent)?</div>', unsafe_allow_html=True)
    yes, no = st.columns(2)
    with yes:
        if st.button("1) Yes", key="q2_yes"):
            st.session_state.stage = 3
            st.rerun()
    with no:
        if st.button("2) No", key="q2_no"):
            exit_portal()

elif st.session_state.stage == 3:
    st.markdown("# Press the buttons to satisfy your needs")
    st.markdown(f'<div class="counter">Number of counts: {st.session_state.count}</div>', unsafe_allow_html=True)

    photo = Path(__file__).parent / "putul.jpg"
    st.image(str(photo), use_container_width=True)

    # The two buttons are placed side by side below the photo.
    left, right = st.columns(2)
    with left:
        if st.button("🔴 PRESS HERE!", key="left_press"):
            st.session_state.count += 1
            st.rerun()
    with right:
        if st.button("🔴 PRESS HERE!", key="right_press"):
            st.session_state.count += 1
            st.rerun()

    if st.button("Start over", key="restart"):
        st.session_state.stage = 1
        st.session_state.count = 0
        st.rerun()
