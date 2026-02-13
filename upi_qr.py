import qrcode

upi_id = input("Enter your UPI ID: ")

# Proper UPI payment link
upi_url = f"upi://pay?pa={upi_id}&pn=Recipient%20Name&cu=INR"

# Generate QR
qr = qrcode.make(upi_url)

# Save file
qr.save("upi_qr.png")

# Show QR image
qr.show()

print("QR Code Generated Successfully ✅")
