import cv2
import numpy as np
from pdf2image import convert_from_bytes
from PIL import Image
import pytesseract

# ✅ Set tesseract path (Windows users update this if needed)
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# ----------------------------
# Helper functions
# ----------------------------
def pdf_to_images(pdf_bytes, dpi=200):
    """Convert PDF bytes to list of PIL Images at chosen DPI (with Poppler path for Windows)."""
    return convert_from_bytes(
        pdf_bytes,
        dpi=dpi,
        poppler_path=r"C:\tools\poppler-24.08.0\Library\bin"  # 👈 update this to your actual path
    )


def resize_image(pil_img, max_width=1600):
    """Resize image if it's too large to speed up OCR."""
    if pil_img.width > max_width:
        ratio = max_width / pil_img.width
        new_height = int(pil_img.height * ratio)
        pil_img = pil_img.resize((max_width, new_height))
    return pil_img

def preprocess_image(pil_img):
    """Aggressively preprocess image for OCR (contrast + threshold + denoise)."""
    cv_img = cv2.cvtColor(np.array(pil_img), cv2.COLOR_RGB2BGR)
    gray = cv2.cvtColor(cv_img, cv2.COLOR_BGR2GRAY)

    # Boost contrast
    gray = cv2.equalizeHist(gray)

    # Otsu threshold for binarization
    _, binary = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)

    # Denoise (mild)
    denoised = cv2.fastNlMeansDenoising(binary, None, 30, 7, 21)

    return Image.fromarray(denoised)

def ocr_image(pil_img, lang="eng"):
    """Run OCR with multiple configs and merge results."""
    pil_img = resize_image(pil_img)           # Resize if huge
    proc_img = preprocess_image(pil_img)     # Preprocess

    # Try two PSM modes
    text_psm6 = pytesseract.image_to_string(proc_img, lang=lang, config="--oem 1 --psm 6")
    text_psm11 = pytesseract.image_to_string(proc_img, lang=lang, config="--oem 1 --psm 11")

    # Merge results (avoid duplicates)
    combined = text_psm6.strip()
    if text_psm11.strip() not in combined:
        combined += "\n" + text_psm11.strip()

    return combined.strip()

def extract_ocr_from_pdf_images(pdf_bytes, dpi=200, lang="eng"):
    """Extract OCR text from each page of an image-based PDF quickly and robustly."""
    page_images = pdf_to_images(pdf_bytes, dpi=dpi)
    results = {}

    for idx, img in enumerate(page_images, start=1):
        results[idx] = ocr_image(img, lang=lang)

    return results
