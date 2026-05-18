import os
import qrcode

# Install qrcode package automatically
os.system("pip install qrcode[pil]")

# Data for QR code
data = "Don't forget to subscribe"

# Create QR code
qr = qrcode.QRCode(
    version=1,
    box_size=10,
    border=5
)

qr.add_data(data)
qr.make(fit=True)

# Generate image
img = qr.make_image(fill_color='red', back_color='white')

# Save image
img.save(r'C:\Users\User\Downloads\nqw\myqrcode.png')

print("QR Code Created Successfully!")