import qrcode

qr = qrcode.QRCode(
    version=1,  # QR code version (1 to 40)
    # error_correction=qrcode.constants.ERROR_CORRECT_L,  # Error correction level
    box_size=10,  # Size of each QR code "box" (pixels)
    border=4,  # Size of the border (boxes)
)

# Data you want to encode in the QR code
data = "https://www.google.com"

# Add data to the QR code
qr.add_data(data)
qr.make(fit=True)

# Create an Image object from the QR code instance
img = qr.make_image(fill_color="black", back_color="white")

# Save the QR code to a file
img.save("example_qr_code.png")
