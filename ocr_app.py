import streamlit as st
from PIL import Image
import pytesseract
 
st.title("🧠 OCR Text Extractor")
 
# Upload section
uploaded_image = st.file_uploader("Upload an image to extract text", type=["jpg", "jpeg", "png"])
 
if uploaded_image is not None:
    # Display the image
    image = Image.open(uploaded_image)
    st.image(image, caption="Uploaded Image", use_column_width=True)
 
    # OCR extraction button
    if st.button("Extract Text"):
        with st.spinner("Extracting text..."):
            # Extract text using pytesseract
            extracted_text = pytesseract.image_to_string(image)
 
        st.subheader("📜 Extracted Text:")
        st.text_area("Text Output", extracted_text, height=200)