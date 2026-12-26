
import qrcode
import json
import os
import urllib.parse
from datetime import datetime

FOLDER = "generated_qr"
HISTORY = "history.json"

os.makedirs(FOLDER, exist_ok=True)
if not os.path.exists(HISTORY):
    with open(HISTORY, "w") as file:
        json.dump([], file)

# ==============================
# BASIC FUNCTIONS
# ==============================


def save_qr(data, filename, color="black", bg="white"):
    path = os.path.join(FOLDER, filename + ".png")

    try:
        qr = qrcode.QRCode(
            version=None,
            error_correction=qrcode.constants.ERROR_CORRECT_L,
            box_size=10,
            border=4
        )

        qr.add_data(data)
        qr.make(fit=True)

        img = qr.make_image(
            fill_color=color,
            back_color=bg
        )

        img.save(path)

        print("\nQR Code Saved:", path)

        add_history(filename, data)

    except qrcode.exceptions.DataOverflowError:
        print("\nERROR: Your data is too large!")
        print("Please enter shorter text or use a URL.")


def add_history(filename, data):
    history = []

    if os.path.exists(HISTORY):
        try:
            with open(HISTORY, "r") as f:
                history = json.load(f)
        except:
            history = []

    history.append({
        "name": filename,
        "data": data,
        "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    })

    with open(HISTORY, "w") as f:
        json.dump(history, f, indent=4)


def get_filename():
    return input("Enter file name: ").strip()


def get_multiline():
    print("\nEnter text/code.")
    print("Type END on a new line to finish.")

    lines = []

    while True:
        line = input()

        if line == "END":
            break

        lines.append(line)

    return "\n".join(lines)


# ==============================
# QR GENERATOR FUNCTIONS
# ==============================

def website():
    url = input("Enter Website URL: ")
    save_qr(url, get_filename())


def text_message():
    data = get_multiline()

    if data.strip():
        save_qr(data, get_filename())
    else:
        print("Empty text!")


def contact_card():
    first = input("First Name: ")
    last = input("Last Name: ")
    phone = input("Phone: ")
    email = input("Email: ")

    data = f"""BEGIN:VCARD
VERSION:3.0
N:{last};{first}
FN:{first} {last}
TEL:{phone}
EMAIL:{email}
END:VCARD"""

    save_qr(data, get_filename())


def wifi_qr():
    name = input("WiFi Name: ")
    password = input("WiFi Password: ")

    security = input("Security (WPA/WEP/nopass): ")

    if security.lower() == "nopass":
        data = f"WIFI:T:nopass;S:{name};;"
    else:
        data = f"WIFI:T:{security};S:{name};P:{password};;"

    save_qr(data, get_filename())


def email_qr():
    email = input("Email Address: ")
    subject = input("Subject: ")
    body = input("Message: ")

    data = (
        f"mailto:{email}?"
        + urllib.parse.urlencode({
            "subject": subject,
            "body": body
        })
    )

    save_qr(data, get_filename())


def phone_qr():
    phone = input("Phone Number: ")
    save_qr("tel:" + phone, get_filename())


def sms_qr():
    phone = input("Phone Number: ")
    message = input("SMS Message: ")

    data = "sms:" + phone + "?body=" + urllib.parse.quote(message)

    save_qr(data, get_filename())


def whatsapp_qr():
    phone = input("Phone with country code: ")
    message = input("Message: ")

    data = (
        "https://wa.me/"
        + phone
        + "?text="
        + urllib.parse.quote(message)
    )

    save_qr(data, get_filename())


def location_qr():
    latitude = input("Latitude: ")
    longitude = input("Longitude: ")

    data = f"geo:{latitude},{longitude}"

    save_qr(data, get_filename())


def youtube_qr():
    url = input("YouTube URL: ")
    save_qr(url, get_filename())


def instagram_qr():
    username = input("Instagram Username: ")
    url = "https://instagram.com/" + username.lstrip("@")

    save_qr(url, get_filename())


def facebook_qr():
    url = input("Facebook Profile URL: ")
    save_qr(url, get_filename())


def telegram_qr():
    username = input("Telegram Username: ")
    url = "https://t.me/" + username.lstrip("@")

    save_qr(url, get_filename())


def upi_qr():
    upi = input("UPI ID: ")
    name = input("Receiver Name: ")
    amount = input("Amount: ")

    data = (
        "upi://pay?"
        + urllib.parse.urlencode({
            "pa": upi,
            "pn": name,
            "am": amount,
            "cu": "INR"
        })
    )

    save_qr(data, get_filename())


def calendar_qr():
    title = input("Event Title: ")
    start = input("Start (YYYYMMDDTHHMMSS): ")
    end = input("End (YYYYMMDDTHHMMSS): ")
    location = input("Location: ")

    data = f"""BEGIN:VCALENDAR
VERSION:2.0
BEGIN:VEVENT
SUMMARY:{title}
DTSTART:{start}
DTEND:{end}
LOCATION:{location}
END:VEVENT
END:VCALENDAR"""

    save_qr(data, get_filename())


def pdf_qr():
    url = input("Enter Public PDF URL: ")
    save_qr(url, get_filename())


def app_download_qr():
    url = input("Enter App Download URL: ")
    save_qr(url, get_filename())


# ==============================
# ADVANCED FEATURES
# ==============================

def customize_qr():
    data = get_multiline()

    if not data.strip():
        print("Empty data!")
        return

    filename = get_filename()

    color = input("QR Color (black/red/blue): ")
    bg = input("Background Color (white/yellow): ")

    save_qr(data, filename, color, bg)


def qr_scanner():
    try:
        import cv2

        path = input("Enter QR Image Path: ")

        img = cv2.imread(path)

        if img is None:
            print("Image not found!")
            return

        detector = cv2.QRCodeDetector()
        data, points, _ = detector.detectAndDecode(img)

        if data:
            print("\nQR CONTENT:")
            print(data)
        else:
            print("QR Code not detected!")

    except ImportError:
        print("Install OpenCV to use scanner:")
        print("pip install opencv-python")


def show_history():
    if not os.path.exists(HISTORY):
        print("No history available!")
        return

    with open(HISTORY, "r") as f:
        history = json.load(f)

    print("\n--- QR HISTORY ---")

    for item in history:
        print("\nName:", item["name"])
        print("Date:", item["date"])
        print("Data:", item["data"][:100])


def bulk_generator():
    print("Enter multiple lines.")
    print("Each line will create one QR code.")
    print("Type END to finish.")

    items = []

    while True:
        line = input()

        if line == "END":
            break

        if line.strip():
            items.append(line)

    for index, data in enumerate(items, start=1):
        save_qr(data, f"bulk_{index}")

    print("\nBulk generation completed!")


# ==============================
# MAIN MENU
# ==============================

def main():

    while True:

        print("""
================================
       PYTHON QR GENERATOR
================================

 1. Website URL
 2. Text / Message
 3. Contact Card
 4. WiFi QR
 5. Email QR
 6. Phone Number
 7. SMS QR
 8. WhatsApp QR
 9. Location QR
10. YouTube QR
11. Instagram QR
12. Facebook QR
13. Telegram QR
14. UPI Payment QR
15. Calendar Event QR
16. PDF Link QR
17. App Download QR

================================
       ADVANCED FEATURES
================================

18. Customize QR Code
19. QR Code Scanner
20. QR Code History
21. Bulk QR Generator
22. Exit

================================
""")

        choice = input("Choose Option: ")

        if choice == "1":
            website()

        elif choice == "2":
            text_message()

        elif choice == "3":
            contact_card()

        elif choice == "4":
            wifi_qr()

        elif choice == "5":
            email_qr()

        elif choice == "6":
            phone_qr()

        elif choice == "7":
            sms_qr()

        elif choice == "8":
            whatsapp_qr()

        elif choice == "9":
            location_qr()

        elif choice == "10":
            youtube_qr()

        elif choice == "11":
            instagram_qr()

        elif choice == "12":
            facebook_qr()

        elif choice == "13":
            telegram_qr()

        elif choice == "14":
            upi_qr()

        elif choice == "15":
            calendar_qr()

        elif choice == "16":
            pdf_qr()

        elif choice == "17":
            app_download_qr()

        elif choice == "18":
            customize_qr()

        elif choice == "19":
            qr_scanner()

        elif choice == "20":
            show_history()

        elif choice == "21":
            bulk_generator()

        elif choice == "22":
            print("Thank you for using QR Generator!")
            break

        else:
            print("Invalid Option! Try Again.")


# ==============================
# PROGRAM START
# ==============================

if __name__ == "__main__":
    main()

