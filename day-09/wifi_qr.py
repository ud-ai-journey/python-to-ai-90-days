import qrcode

# put your GUEST network here: the password is readable by anyone who scans the picture
name = "My Guest WiFi"
password = "change-this-password"

wifi = f"WIFI:T:WPA;S:{name};P:{password};;"

img = qrcode.make(wifi)
img.save("wifi.png")
