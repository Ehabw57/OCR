from paddleocr import PaddleOCR
import cv2

ocr_engine = PaddleOCR(lang='ar', use_angle_cls=True)

def extract_text(image_path: str) -> str:
    img = cv2.imread(image_path)
    result = ocr_engine.ocr(img)

    lines = []
    for block in result:
        for line in block:
            text = line[1][0]
            lines.append(text)

    return "\n".join(lines)
