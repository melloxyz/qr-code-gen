from io import BytesIO
from PIL import Image
import qrcode
from qrcode.constants import ERROR_CORRECT_H

def qrcode_generator(
    data: str ,
    box_size: int = 10,
    border: int = 4,
    fill_color: str = "black",
    back_color: str = "white",
    logo_path: str | None = None,
    logo_size_ratio: float = 0.2
) -> Image.Image:
    
    qr = qrcode.QRCode(
        error_correction=ERROR_CORRECT_H,
        box_size=box_size,
        border=border,
    )
    qr.add_data(data)
    qr.make(fit=True)
    img = qr.make_image(fill_color=fill_color, back_color=back_color).convert("RGBA")

    if logo_path:
        logo = Image.open(logo_path).convert("RGBA")
        qr_width, qr_height = img.size
        logo_max = int(min(qr_width, qr_height) * logo_size_ratio)
        logo.thumbnail((logo_max, logo_max), Image.LANCZOS)
        xl = (qr_width - logo.size[0]) // 2
        yt = (qr_height - logo.size[1]) // 2
        img.paste(logo, (xl, yt), mask=logo)

    return img

def save_qr_image(img: Image.Image, path: str, format: str = "PNG") -> None:
    img.save(path, format=format)