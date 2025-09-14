import streamlit as st
import speech_recognition as sr
from jaraco import clipboard

st.title("Speech-to-Text with Start/Stop Recording")

# Use session state to control recording state and transcript storage
if "recording" not in st.session_state:
    st.session_state.recording = False
if "transcript" not in st.session_state:
    st.session_state.transcript = ""

def record_speech():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        st.info("Recording... Please speak.")
        audio = r.listen(source)
        st.info("Recording complete. Transcribing...")
        try:
            text = r.recognize_google(audio)
            return text
        except Exception as e:
            return f"Error: {e}"

start = st.button("Start Recording")
stop = st.button("Stop Recording")

if start:
    st.session_state.recording = True
    st.session_state.transcript = ""
    st.session_state.transcript = record_speech()
    st.session_state.recording = False

if st.session_state.transcript:
    st.text_area("Transcribed Text", value=st.session_state.transcript, height=150)
    if st.button("Copy to Clipboard"):
        clipboard.copy(st.session_state.transcript)
        st.success("Text copied to clipboard!")
