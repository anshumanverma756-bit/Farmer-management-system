
def irrigation_mag(irrigation):
    while True:
        print("\n--- Irrigation Management ---")
        print("1. Water Schedule Creation")
        print("2. Irrigation Record Tracking and History")
        print("3. Back")

        choice = input("Enter choice: ")

        if choice == "1":
            record = {
                "schedule_id": input("Enter Schedule ID: "),
                "date": input("Enter Irrigation Date: "),
                "time": input("Enter Irrigation Time: "),
                "field": input("Enter Field/Land ID: "),
                "Water Consumption": input("Enter Water Consumption in Liters: ")
            }
            irrigation.append(record)
            print("Water schedule created successfully!")

        elif choice == "2":
            schedule_id = input("Enter Schedule ID: ")
            found = False
            for item in irrigation:
                if item["schedule_id"] == schedule_id:
                    print("\n--- Irrigation Record ---")
                    for key, value in item.items():
                        print(f"{key}: {value}")
                    found = True
                    break
            if not found:
                print("Schedule ID not found.")

        elif choice == "3":
            break

        else:
            print("Invalid choice.")
