from pypdf import PdfReader
import pytesseract
from PIL import Image
import os

pytesseract.pytesseract.tesseract_cmd = r"C:\Users\Diya\AppData\Local\Programs\Tesseract-OCR\tesseract.exe"
def extract_text_from_pdf(file_path):
    text = ""
    reader = PdfReader(file_path)

    for page in reader.pages:
        text += page.extract_text() or ""

    return text


def extract_text_from_image(file_path):
    try:
        image = Image.open(file_path)

        text = pytesseract.image_to_string(image)

        return text

    except Exception as e:
        print("OCR Error:", e)
        return ""


def extract_text_from_txt(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        return f.read()


def extract_text(file_path):
    ext = os.path.splitext(file_path)[1].lower()

    if ext == ".pdf":
        return extract_text_from_pdf(file_path)

    elif ext in [".png", ".jpg", ".jpeg"]:
        return extract_text_from_image(file_path)

    elif ext == ".txt":
        return extract_text_from_txt(file_path)

    else:
        return ""