# =============================================
# Name: Sandhya Kumari Kushwaha
# Roll No: KRMU2541805
# Date: 11-11-2025
# Assignment No: 02
# Course: Programming for Problem Solving Using Python
# Faculty: Ms. Neha Kaushik
# =============================================


import csv
import json

csv_file = "contacts.csv"
json_file = "contacts.json"

print("Welcome to My Contact Book")

def add_contact():
    name = input("Enter name: ")
    phone = input("Enter phone number: ")
    email = input("Enter email: ")

    try:
        file_empty = False
        try:
            with open(csv_file, "r") as f:
                if f.read().strip() == "":
                    file_empty = True
        except:
            file_empty = True

        with open(csv_file, "a", newline="") as f:
            w = csv.writer(f)
            if file_empty:
                w.writerow(["name", "phone", "email"])
            w.writerow([name, phone, email])
        print("Contact added!")
    except:
        print("Something went wrong while saving.")

def show_contacts():
    try:
        with open(csv_file, "r") as f:
            r = csv.reader(f)
            next(r)
            print("Name	Phone	Email")
            for row in r:
                print(f"{row[0]}	{row[1]}	{row[2]}")
    except:
        print("No contacts found or file missing.")

def save_json():
    try:
        data = []
        with open(csv_file, "r") as f:
            r = csv.DictReader(f)
            for row in r:
                data.append(row)
        with open(json_file, "w") as jf:
            json.dump(data, jf)
        print("Saved to JSON!")
    except:
        print("Error saving JSON.")

def load_json():
    try:
        with open(json_file, "r") as jf:
            data = json.load(jf)
        print("Contacts from JSON:")
        for c in data:
            print(c)
    except:
        print("Error reading JSON file.")

while True:
    print("\n1 Add Contact")
    print("2 Show Contacts")
    print("3 Save to JSON")
    print("4 Load from JSON")
    print("5 Exit")

    ch = input("Choose: ")

    if ch == "1":
        add_contact()
    elif ch == "2":
        show_contacts()
    elif ch == "3":
        save_json()
    elif ch == "4":
        load_json()
    else:
        break
