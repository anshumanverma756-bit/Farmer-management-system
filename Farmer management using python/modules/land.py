
def land_mag(land):
    while True:
        print("\n--- Land Management ---")
        print("1. Add Land")
        print("2. Update Land")
        print("3. View Land")
        print("4. Back")

        choice = input("Enter choice: ")

        if choice == "1":
            land_record = {
                "land_id": input("Enter Land ID: "),
                "area": input("Enter Total Area: "),
                "soil_type": input("Enter Soil Type: "),
                "location": input("Enter Location: "),
                "fertility": input("Enter Fertility Level: "),
                "ownership": input("Enter Ownership Type: ")
            }
            land.append(land_record)
            print("Land added successfully!")

        elif choice == "2":
            land_id = input("Enter Land ID to update: ")
            found = False
            for item in land:
                if item["land_id"] == land_id:
                    item["area"] = input("Enter new land area: ")
                    item["location"] = input("Enter new location: ")
                    item["ownership"] = input("Enter new ownership type: ")
                    print("Land updated successfully!")
                    found = True
                    break
            if not found:
                print("Land ID not found.")

        elif choice == "3":
            if len(land) == 0:
                print("No land records found.")
            else:
                for item in land:
                    print("\n----------------")
                    for key, value in item.items():
                        print(f"{key}: {value}")

        elif choice == "4":
            break

        else:
            print("Invalid choice.")
