import cv2
from pyzbar import pyzbar
from typing import List, Tuple

def qrcode_reader_image(oath: str) -> List[str]:
    image = cv2.imread(oath)
    if image is None:
        raise FileNotFoundError(f"Imagem nao encontrada no caminho: {oath}")
    decoded = pyzbar.decode(image)
    results = [d.data.decode("utf-8") for d in decoded]
    return results 

def qrcode_reader_frame(frame) -> List[Tuple[str, Tuple[int, int, int, int]]]:
    decoded = pyzbar.decode(frame)
    results = [(d.data.decode("utf-8"), d.rect) for d in decoded]
    return results

def qrcode_reader_webcam(device: int = 0) -> None:
    cap = cv2.VideoCapture(device)
    try: 
        while True:
            ret, frame = cap.read()
            if not ret:
                print("Falha ao capturar o frame da webcam.")
                break
            texts = qrcode_reader_frame(frame)
            for t in texts:
                print(f"QR Code detectado: {t[0]}")
                cv2.imshow("QR Code Reader", frame)
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

    finally:
        cap.release()
        cv2.destroyAllWindows()