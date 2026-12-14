"""QR code generator.

Install:  pip install "qrcode[pil]"

Run:
    python main.py                          # asks you to paste a link
    python main.py https://example.com      # link given directly
    python main.py https://example.com -o my_qr.png --fg "#0b7a6b" --bg "#ffffff" --ec H
"""

import argparse

import qrcode
from qrcode.constants import (
    ERROR_CORRECT_H,
    ERROR_CORRECT_L,
    ERROR_CORRECT_M,
    ERROR_CORRECT_Q,
)

EC_LEVELS = {
    "L": ERROR_CORRECT_L,  # recovers about 7% damage
    "M": ERROR_CORRECT_M,  # recovers about 15% damage
    "Q": ERROR_CORRECT_Q,  # recovers about 25% damage
    "H": ERROR_CORRECT_H,  # recovers about 30% damage
}


def make_qr(data, output="qrcode.png", fg="black", bg="white", ec="M", box_size=10, border=4):
    qr = qrcode.QRCode(
        error_correction=EC_LEVELS[ec],
        box_size=box_size,
        border=border,
    )
    qr.add_data(data)
    qr.make(fit=True)
    img = qr.make_image(fill_color=fg, back_color=bg)
    img.save(output)
    return output


def main():
    parser = argparse.ArgumentParser(description="Generate a QR code from a link or text.")
    parser.add_argument("link", nargs="?", help="link or text to put in the QR code")
    parser.add_argument("-o", "--output", default="qrcode.png", help="output file (default: qrcode.png)")
    parser.add_argument("--fg", default="black", help="code color, e.g. black or #0b7a6b")
    parser.add_argument("--bg", default="white", help="background color")
    parser.add_argument("--ec", default="M", choices=list(EC_LEVELS), help="error correction level")
    parser.add_argument("--box-size", type=int, default=10, help="pixels per module (default: 10)")
    parser.add_argument("--border", type=int, default=4, help="quiet zone in modules (default: 4)")
    args = parser.parse_args()

    link = args.link or input("Paste your link: ").strip()
    if not link:
        print("No link given.")
        return

    path = make_qr(link, args.output, args.fg, args.bg, args.ec, args.box_size, args.border)
    print(f"QR code saved as '{path}'.")


if __name__ == "__main__":
    main()
