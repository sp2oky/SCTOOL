import requests
import os
import json

logo = """"
 
  █████████    █████████     ███████████    ███████       ███████    █████      
 ███░░░░░███  ███░░░░░███   ░█░░░███░░░█  ███░░░░░███   ███░░░░░███ ░░███       
░███    ░░░  ███     ░░░    ░   ░███  ░  ███     ░░███ ███     ░░███ ░███       
░░█████████ ░███                ░███    ░███      ░███░███      ░███ ░███       
 ░░░░░░░░███░███                ░███    ░███      ░███░███      ░███ ░███       
 ███    ░███░░███     ███       ░███    ░░███     ███ ░░███     ███  ░███      █
░░█████████  ░░█████████        █████    ░░░███████░   ░░░███████░   ███████████
 ░░░░░░░░░    ░░░░░░░░░        ░░░░░       ░░░░░░░       ░░░░░░░    ░░░░░░░░░░░ 

"""

while True:
    os.system("title SCTOOL ")
    os.system("cls")
    print(logo)
    print("[1] Ip Lookup")
    print("[2] Webhook Sender")
    print("[3] Show WHID")
    print("")
    x = input("Option: ")

    if x == "1":
        os.system("cls")
        print("IP LOOKUP\n")
        ip = input("Enter Ip: ")

        r = requests.get(f"http://ip-api.com/json/{ip}")
        data = r.json()
        print("RESULTS\n")
        print(f"Country: {data['country']}")
        print(f"City: {data['city']}")
        print(f"Region: {data['regionName']}")
        print(f"TimeZone: {data['timezone']}")
        print("")
        pause = input("Press enter to return...")

    elif x == "2":
        os.system("cls")
        print("WEBHOOK SENDER\n")
        url = input("Webhook URL: ")
        message = input("Message: ")
        name = input("Name: ")

        data = {
            "content": message,
            "username": name
        }

        try:
            r = requests.post(url, json=data)
            print("Webhook Sent!")
        except Exception as e:
            print("ERROR SENDING WEBHOOK:", e)

        print()
        pause = input("Press enter to return...")

    elif x == "3":
        os.system("cls")
        print("\033[38;2;255;255mHardware ID")
        print("CPU SERIAL")
        os.system("wmic cpu get ProcessorID")

    else:
        print("Invalid option, please try again.")
        pause = input("Press enter to continue...")
