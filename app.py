import streamlit as st
from ocr_utils import extract_ocr_from_pdf_images, pdf_to_images, preprocess_image, resize_image
import io

st.set_page_config(page_title="Medical Prescription OCR Demo", layout="wide")
st.title("📝 Medical Prescription OCR with Preview")
st.caption("Upload a handwritten prescription PDF. See each page (original vs preprocessed) and OCR results.")

uploaded_file = st.file_uploader("Upload a PDF", type=["pdf"])

if uploaded_file is not None:
    pdf_bytes = uploaded_file.read()
    st.info("🔍 Processing PDF...")

    # Convert PDF to images
    original_pages = pdf_to_images(pdf_bytes, dpi=200)

    st.success("✅ PDF converted to images. Running OCR...")

    results = {}
    for page_num, pil_img in enumerate(original_pages, start=1):
        # Resize & preprocess
        resized = resize_image(pil_img)
        preprocessed = preprocess_image(resized)

        # OCR
        from ocr_utils import ocr_image
        raw_text = ocr_image(resized, lang="eng")
        results[page_num] = raw_text

        # Show images side by side
        st.subheader(f"📄 Page {page_num}")
        col1, col2 = st.columns(2)

        with col1:
            st.markdown("**Original Page**")
            st.image(resized, use_column_width=True)
            #st.image(resized, use_container_width=True)

        with col2:
            st.markdown("**Preprocessed for OCR**")
            st.image(preprocessed, use_column_width=True)

        # Show OCR result
        st.markdown("**📝 OCR Extracted Text:**")
        st.text_area(f"OCR Output (Page {page_num})", raw_text, height=200)

    # Option to download all results
    all_text = "\n\n".join([f"--- Page {p} ---\n{txt}" for p, txt in results.items()])
    st.download_button("⬇️ Download All OCR Results (.txt)", data=all_text.encode("utf-8"),
                       file_name="ocr_results.txt")
