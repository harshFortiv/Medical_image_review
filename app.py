import os
import tempfile
from pathlib import Path

import streamlit as st
from agno.agent import Agent
from agno.media import Image as AgnoImage
from agno.models.google import Gemini
from dotenv import load_dotenv
from PIL import Image, ImageOps, UnidentifiedImageError


load_dotenv()

MODEL_ID = os.getenv("GEMINI_MODEL", "gemini-3.8-flash")
api_key = os.getenv("GOOGLE_API_KEY", "").strip()
MAX_UPLOAD_BYTES = 20 * 1024 * 1024
ANALYSIS_PROMPT = """
Review the supplied medical image as an educational visual aid, not as a clinician.
Do not diagnose, prescribe, estimate certainty, or recommend treatment. Do not infer
patient details that are not visible. Clearly distinguish direct visual observations
from possibilities, and say when an image is too limited to assess.

Use these sections:
1. Image type and visible anatomical region (or state what cannot be identified)
2. Image quality and limitations
3. Objective visual observations, without claiming a diagnosis
4. Questions the patient may wish to discuss with their healthcare professional
5. Plain-language summary

Do not claim to have reviewed the full study, other views, clinical history, or
medical literature. Mention that a qualified healthcare professional must interpret
the complete study in clinical context.
"""

st.set_page_config(page_title="Medical Image Review", page_icon="🩻", layout="centered")
st.title("Medical Image Review")
st.write(
    "An educational AI tool for describing visible features in an uploaded image. "
    "It does not provide a diagnosis."
)

with st.sidebar:
    st.header("Configuration")
    if api_key:
        st.success("Google API key is configured.")
    else:
        st.warning("Set GOOGLE_API_KEY in your .env file to enable image review.")
    st.caption(f"Model: `{MODEL_ID}`")
    st.warning(
        "Do not upload images containing names, birth dates, record numbers, or other "
        "identifying information. Uploaded images are sent to Google's Gemini API "
        "for processing."
    )
    st.info(
        "This tool is not for emergency use and is not a substitute for care from a "
        "qualified healthcare professional. Do not make medical decisions based on "
        "its output."
    )

uploaded_file = st.file_uploader(
    "Upload an image",
    type=["png", "jpg", "jpeg", "webp"],
    help="Accepted formats: PNG, JPEG, and WebP. Maximum file size: 20 MB.",
)

if uploaded_file is not None:
    if uploaded_file.size > MAX_UPLOAD_BYTES:
        st.error("This file exceeds the 20 MB upload limit.")
        st.stop()

    try:
        with Image.open(uploaded_file) as source_image:
            source_image.verify()
        uploaded_file.seek(0)
        with Image.open(uploaded_file) as source_image:
            image = ImageOps.exif_transpose(source_image).convert("RGB")
    except (UnidentifiedImageError, OSError, Image.DecompressionBombError) as error:
        st.error(f"Could not read this image: {error}")
        st.stop()

    st.image(image, caption="Uploaded image", use_container_width=True)
    if st.button("Review image", type="primary", disabled=not api_key):
        agent = Agent(
            model=Gemini(id=MODEL_ID, api_key=api_key),
            markdown=True,
        )
        with st.spinner("Generating an image description..."):
            with tempfile.TemporaryDirectory() as temp_dir:
                image_path = Path(temp_dir) / "uploaded-image.png"
                image.save(image_path, format="PNG")
                response = agent.run(
                    ANALYSIS_PROMPT,
                    images=[AgnoImage(filepath=str(image_path))],
                )

        st.subheader("Image review")
        st.markdown(response.content)
        st.caption(
            "AI-generated and may be inaccurate. Have the complete study reviewed "
            "by a qualified healthcare professional."
        )
elif not api_key:
    st.info("Enter a Google AI API key in the sidebar to enable image review.")
else:
    st.info("Upload a supported image to get started.")
