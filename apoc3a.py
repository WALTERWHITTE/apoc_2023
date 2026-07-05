from PIL import Image
import pytesseract

pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

def perform_ocr(file_path):
    image = Image.open(file_path)
    text = pytesseract.image_to_string(image)
    # Implement logic to extract relevant information from 'text'
    # Fill the form using the extracted information
    return filled_form