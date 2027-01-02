# Day 9: a QR code that shares your Wi-Fi (packages)

A package is code somebody else already wrote. Every package works in the same three steps: install it, import it, use it.

## Try it

1. Install: `pip install "qrcode[pil]"` (in Google Colab: `!pip install "qrcode[pil]"`)
2. Open `wifi_qr.py` and put in your guest Wi-Fi name and password.
3. Run `python3 wifi_qr.py`. The QR code is saved as `wifi.png`.
4. Print it and stick it on the wall. Phones join when they scan it.

If your name or password has `;` `,` `:` `"` or `\` in it, put a `\` before that character.

## One warning

The password is inside the picture. Use your guest Wi-Fi and never post the picture online.
