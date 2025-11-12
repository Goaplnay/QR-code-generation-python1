import qrcode

# Data to encode
data = "https://www.youtube.com/watch?v=F_oBY5v_ahQ&list=RDF_oBY5v_ahQ&start_radio=1"

# Create QR code object
qr = qrcode.QRCode(
    version=1,  # controls the size of the QR Code
    error_correction=qrcode.constants.ERROR_CORRECT_L,  # error correction
    box_size=10,  # size of each box in pixels
    border=4,     # thickness of the border
)

qr.add_data(data)
qr.make(fit=True)

# Create an image
img = qr.make_image(fill_color="black", back_color="white")

# Save the QR code image
img.save("my_qrcode.png")

print("QR code generated successfully!")
