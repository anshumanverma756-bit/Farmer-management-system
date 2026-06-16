
def harv_mag(harvests):
    while True:
        print("\n--- Harvest Management ---")
        print("1. Record Harvest")
        print("2. View Harvest")
        print("3. Calculate Production")
        print("4. Back")

        choice = input("Enter choice: ")

        if choice == "1":
            record_harvest = {
                "farmer_name": input("Enter farmer name: "),
                "crop_name": input("Enter crop name: "),
                "quantity": input("Enter quantity harvested: "),
                "date": input("Enter harvest date (YYYY-MM-DD): ")
            }
            harvests.append(record_harvest)
            print("Harvest recorded successfully!")

        elif choice == "2":
            if len(harvests) == 0:
                print("No harvest records found.")
            else:
                for i, harvest in enumerate(harvests, start=1):
                    print(f"\nHarvest {i}")
                    print("Farmer Name:", harvest["farmer_name"])
                    print("Crop Name:", harvest["crop_name"])
                    print("Quantity:", harvest["quantity"])
                    print("Date:", harvest["date"])

        elif choice == "3":
            if len(harvests) == 0:
                print("No harvest records found.")
            else:
                crop_production = {}
                for harvest in harvests:
                    crop_name = harvest["crop_name"]
                    quantity = harvest["quantity"]
                    if crop_name in crop_production:
                        crop_production[crop_name] += quantity
                    else:
                        crop_production[crop_name] = quantity

                print("\n--- Total Production ---")
                for crop, total_quantity in crop_production.items():
                    print(f"{crop}: {total_quantity} units")

        elif choice == "4":
            break

        else:
            print("Invalid choice.")
