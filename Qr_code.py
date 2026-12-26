
import qrcode

while True:
    print("\n--- QR CODE MAKER ---")
    print("1. Link or Text")
    print("2. Contact Card")
    print("3. WiFi")
    print("4. Exit")

    choice = input("Choose: ")

    if choice == "1":
        text = input("Enter link or text: ")
        file = input("File name: ")

        img = qrcode.make(text)
        img.save(file + ".png")

        print("Saved:", file + ".png")

    elif choice == "2":
        first = input("Enter firstname: ")
        last = input("Enter lastname: ")
        phone = input("Enter phone no: ")
        email = input("Enter email: ")

        contact = f"""BEGIN:VCARD
VERSION:3.0
N:{last};{first}
FN:{first} {last}
TEL:{phone}
EMAIL:{email}
END:VCARD"""

        file = input("File name: ")
        img = qrcode.make(contact)
        img.save(file + ".png")

        print("Contact QR saved!")

    elif choice == "3":
        wifi = input("Enter WiFi name: ")
        password = input("Enter WiFi password: ")

        data = f"WIFI:T:WPA;S:{wifi};P:{password};;"

        file = input("File name: ")
        img = qrcode.make(data)
        img.save(file + ".png")

        print("WiFi QR saved!")

    elif choice == "4":
        print("Thank you for using QR Code Maker!")
        break

    else:
        print("Invalid choice! Try again.")
