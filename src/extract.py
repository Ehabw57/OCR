import sys
from ocr import extract_text

image_path = sys.argv[1]

text = extract_text(image_path)

print("\n===== OCR OUTPUT =====\n")
print(text)
