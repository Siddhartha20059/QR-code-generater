import qrcode
url=input("ENTER THE URL:").strip()
file_path="C:\\Users\\siddh\\OneDrive\\Documents\\Desktop\\qrcode.png"
qr=qrcode.QRCode()
qr.add_data(url)
img=qr.make_image()
img.save(file_path)
print("QRCode is Generated!")