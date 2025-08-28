import streamlit as st
from PIL import Image

from core.ocr_engine import OCREngine
from core.file_io import save_text_as_txt, save_texts_as_csv

# Page config
st.set_page_config(page_title="OCR App", page_icon="📄", layout="wide")
st.title("📄 OCR: Extract Text from Images & PDFs")

# Sidebar options
st.sidebar.title("Settings")
language = st.sidebar.text_input("OCR language (ISO code)", value="eng")
tesseract_path = st.sidebar.text_input("Path to tesseract (if not in PATH)", value="")

# Initialize OCR engine
ocr = OCREngine(tesseract_cmd=tesseract_path if tesseract_path else None)

# File uploader
uploaded = st.file_uploader("Upload an image (JPG/PNG) or PDF", type=["jpg", "jpeg", "png", "pdf"])

if uploaded is not None:
    filename = uploaded.name

    if filename.lower().endswith(".pdf"):
        st.write("📑 Processing PDF...")
        pdf_bytes = uploaded.read()   # ✅ read bytes
        pages_text = ocr.pdf_to_text(pdf_bytes, lang=language)
        full_text = "\n".join(pages_text)

        st.text_area("Extracted Text", value=full_text, height=400)

        # Download buttons
        st.download_button("⬇️ Download TXT", save_text_as_txt(full_text), file_name="output.txt")
        st.download_button("⬇️ Download CSV", save_texts_as_csv(pages_text), file_name="output.csv")

    else:
        st.write("🖼️ Processing Image...")
        image = Image.open(uploaded)

        st.image(image, caption="Uploaded Image", use_container_width=True)

        text = ocr.image_to_text(image, lang=language)

        st.text_area("Extracted Text", value=text, height=400)

        # Download button
        st.download_button("⬇️ Download TXT", save_text_as_txt(text), file_name="output.txt")
