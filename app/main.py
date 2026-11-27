
import streamlit as st

# Page configuration
st.set_page_config(
    page_title="ClipForge | AI Video Clipper",
    page_icon="🎬",
    layout="wide"
)

# Main heading
st.title("🎬 ClipForge")
st.subheader("Turn long videos into engaging short clips with AI.")

st.write(
    "Upload your video or paste a YouTube link to get started."
)

st.divider()

# Two input options
upload_tab, youtube_tab = st.tabs(
    ["📁 Upload Video", "▶️ YouTube Link"]
)

# Option 1: Local video upload
with upload_tab:
    st.header("Upload your video")

    uploaded_file = st.file_uploader(
        "Choose a video from your device",
        type=["mp4", "mov", "avi", "mkv"]
    )

    if uploaded_file is not None:
        st.success("Video uploaded successfully!")

        st.write("**File name:**", uploaded_file.name)

        st.write(
            f"**File size:** {uploaded_file.size / (1024 * 1024):.2f} MB"
        )

        st.video(uploaded_file)

        st.info("Your video is ready for the next processing stage.")

# Option 2: YouTube link
with youtube_tab:
    st.header("Paste a YouTube link")

    youtube_url = st.text_input(
        "YouTube video URL",
        placeholder="https://www.youtube.com/watch?v=..."
    )

    if st.button("Check YouTube Link"):
        if (
            youtube_url.startswith("https://www.youtube.com/")
            or youtube_url.startswith("https://youtu.be/")
        ):
            st.success("YouTube URL format looks valid!")

            st.info(
                "Link accepted. Actual video processing will require "
                "an authorized source or the original video file."
            )
        else:
            st.error("Please enter a valid YouTube URL.")

st.divider()

st.caption("ClipForge | AI-powered video repurposing platform")
