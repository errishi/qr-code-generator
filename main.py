import qrcode

url = input("Enter you url : ")
filename = input("Enter filename you want to save it as :")

if not(filename.endswith(".png")):
    filename = filename + ".png"

img = qrcode.make(url)
img.save(filename)