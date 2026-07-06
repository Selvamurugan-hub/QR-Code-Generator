import os
import qrcode
from PIL import Image
from datetime import datetime


def generate_qr_with_logo(data, logo_path="assets/logo.png"):
    # Create output folder if it doesn't exist
    os.makedirs("output", exist_ok=True)

    # Create QR Code
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=10,
        border=4
    )

    qr.add_data(data)
    qr.make(fit=True)

    qr_img = qr.make_image(
        fill_color="black",
        back_color="white"
    ).convert("RGB")

    # Add logo if available
    if os.path.exists(logo_path):
        try:
            logo = Image.open(logo_path)

            qr_w, qr_h = qr_img.size
            logo_size = qr_w // 5

            logo = logo.resize((logo_size, logo_size), Image.LANCZOS)

            # If logo has transparency, use it as mask
            if logo.mode != "RGBA":
                logo = logo.convert("RGBA")

            pos = (
                (qr_w - logo_size) // 2,
                (qr_h - logo_size) // 2
            )

            qr_img.paste(logo, pos, mask=logo)

        except Exception as e:
            print("Logo error:", e)
            print("Generating QR without logo...")

    filename = f"output/qr_logo_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
    qr_img.save(filename)

    return filename


if __name__ == "__main__":
    data = input("Enter text or URL for QR: ").strip()

    if data:
        output = generate_qr_with_logo(data)
        print(f"✅ QR with Logo Generated: {output}")
    else:
        print("❌ No data entered!")