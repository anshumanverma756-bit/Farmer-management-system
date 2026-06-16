

import random

def crop_mag(crops):
    while True:
        print("\n--- Crop Management ---")
        print("1. Add Crop Details")
        print("2. Crop Records")
        print("3. Crop Status Tracking")
        print("4. Back")

        choice = input("Enter your choice: ")

        if choice == "1":
            crop_id = f"C{random.randint(1000, 9999)}"
            name = input("Enter the crop name: ")
            cost = input("Enter the cost for 1 crop in rupees: ")
            season = input("Enter the season for planting the crop: ")
            sowing = input("Enter the date for sowing the crop: ")
            yeild = input("Enter the date for yielding the crop: ")

            crop = {
                "crop_id": crop_id,
                "name": name,
                "cost": cost,
                "season": season,
                "sowing": sowing,
                "yeild": yeild,
                "status": "planted"
            }
            crops.append(crop)
            print("Crop detail added successfully!")
            print(f"The Crop ID: {crop_id}")

        elif choice == "2":
            if len(crops) == 0:
                print("No crop records found.")
            else:
                for i, crop in enumerate(crops, start=1):
                    print(f"\nCrop {i}")
                    print(f"Crop ID            : {crop['crop_id']}")
                    print(f"Crop Name          : {crop['name']}")
                    print(f"Crop Cost          : {crop['cost']}")
                    print(f"Crop Season        : {crop['season']}")
                    print(f"Crop Sowing Date   : {crop['sowing']}")
                    print(f"Crop Yielding Date : {crop['yeild']}")
                    print(f"Crop Status        : {crop.get('status', 'Not Updated')}")

        elif choice == "3":
            cid = input("Enter Crop ID to update status: ")
            found = False
            for crop in crops:
                if crop["crop_id"] == cid:
                    print("Status options: planted / growing / ready / harvested")
                    crop["status"] = input("Enter new status: ")
                    print(f"Status updated to '{crop['status']}'")
                    found = True
                    break
            if not found:
                print("Crop ID not found.")

        elif choice == "4":
            break

        else:
            print("Invalid choice.")
