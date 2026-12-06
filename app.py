
import streamlit as st
from audio_detector import analyze_audio
st.set_page_config(
    page_title="MAVIS",
    page_icon="🛡️",
    layout="wide"
)

st.title("🛡️ MAVIS")
st.subheader("Multi Audio Video Illusion Scanner")

st.write(
    "AI-Based Audio and Video Deepfake Detection System"
)

st.info("Upload an audio or video file for analysis.")

option = st.radio(
    "Choose media type:",
    ["Audio", "Video"]
)

if option == "Audio":
    uploaded_file = st.file_uploader(
        "Upload Audio",
        type=["wav", "mp3", "flac"]
    )

else:
    uploaded_file = st.file_uploader(
        "Upload Video",
        type=["mp4", "avi", "mov"]
    )

if uploaded_file is not None:

    st.success("File uploaded successfully!")

    st.write("File name:", uploaded_file.name)

    if option == "Audio":
        st.audio(uploaded_file)

    else:
        st.video(uploaded_file)

    if st.button("Analyze Media"):
        if option == "Audio":
            with st.spinner("Analyzing audio..."):
                uploaded_file.seek(0)
                result = analyze_audio(uploaded_file)

            if "error" in result:
                st.error(result["error"])
            else:
                st.success("Audio analysis completed!")

                st.subheader("Audio Features")
                st.write("Duration:", result["duration"], "seconds")
                st.write("RMS Energy:", result["rms"])
                st.write("Zero Crossing Rate:", result["zero_crossing"])
                st.write("Spectral Centroid:", result["spectral_centroid"])

        else:
            st.warning("Video analysis module is under development.")
