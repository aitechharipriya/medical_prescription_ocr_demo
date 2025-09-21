# Medical Prescription OCR Demo (PDF → text, incl. handwriting)

A small Streamlit app that reads a prescription/form PDF and extracts text from:
- **Embedded digital text** (if the PDF has selectable text), and
- **Images/handwriting** via OCR (Tesseract).

> ⚠️ Tesseract & Poppler are *system dependencies*. Install them once, then the app runs locally.

---
## 1) Install system dependencies

### Windows
1. **Tesseract OCR**
   - Download installer: https://github.com/UB-Mannheim/tesseract/wiki
   - Install (default path is usually `C:\Program Files\Tesseract-OCR`).
   - After install, add to your PATH (if not automatic):
     - Press Start → type "env" → "Edit the system environment variables"
     - "Environment Variables..." → Select "Path" under your User variables → "Edit"
     - Add: `C:\Program Files\Tesseract-OCR`

2. **Poppler**
   - Download a prebuilt binary: https://github.com/oschwartz10612/poppler-windows/releases/
   - Unzip, then add the `bin` folder to your PATH (e.g. `C:\tools\poppler-<version>\Library\bin`).

### macOS
```bash
brew install tesseract poppler
```

### Linux (Debian/Ubuntu)
```bash
sudo apt-get update
sudo apt-get install -y tesseract-ocr poppler-utils
```

---
## 2) Create and activate a virtual environment (recommended)
```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate
```

---
## 3) Install Python dependencies
```bash
pip install -r requirements.txt
```

---
## 4) Run the app
```bash
streamlit run app.py
```
Then open the local URL Streamlit shows (usually http://localhost:8501).

---
## 5) Tips for better OCR on handwriting
- Use clear scans (300 DPI+).
- Try the **"Enhance for OCR"** toggle to apply thresholding/denoise.
- For very cursive notes, performance varies. This demo uses Tesseract, which handles print better than cursive. 
  For production-grade handwriting, consider Vision APIs (Azure/OCR, Google Vision, AWS Textract) or custom models.

---
## 6) Project structure
```text
medical_prescription_ocr_demo/
├── app.py                # Streamlit UI
├── ocr_utils.py          # PDF parsing + OCR helpers
├── requirements.txt
└── README.md
```
Use handwriting-optimized OCR engines (recommended for real prescriptions):

Google Vision OCR (very strong on handwriting).

Microsoft Azure Read API.

AWS Textract.
These are paid cloud services but much better than Tesseract for handwriting.

Train a custom handwriting model (advanced):

Use deep learning (e.g., TensorFlow / PyTorch CRNN models).

Requires a dataset of prescriptions (which is usually sensitive and hard to get).