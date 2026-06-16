
def reg_farmer(farmers):
    while True:
        print("\n--- Farmer Registration ---")
        print("1. Add Farmer")
        print("2. View Farmers")
        print("3. Search Farmer")
        print("4. Back")

        choice = input("Enter choice: ")

        if choice == "1":
            name = input("Enter Name: ")
            age = input("Enter Age: ")
            mobile = input("Enter Mobile Number: ")
            village = input("Enter Village: ")

            farmer = {
                "name": name,
                "age": age,
                "mobile": mobile,
                "village": village
            }

            farmers.append(farmer)
            print("Farmer added successfully!")

        elif choice == "2":
            if len(farmers) == 0:
                print("No farmers found.")
            else:
                for i, farmer in enumerate(farmers, start=1):
                    print(f"\nFarmer {i}")
                    print("Name:", farmer["name"])
                    print("Age:", farmer["age"])
                    print("Mobile:", farmer["mobile"])
                    print("Village:", farmer["village"])

        elif choice == "3":
            search_name = input("Enter farmer name: ")
            found = False
            for farmer in farmers:
                if farmer["name"].lower() == search_name.lower():
                    print("\nFarmer Found:")
                    print("Name:", farmer["name"])
                    print("Age:", farmer["age"])
                    print("Mobile:", farmer["mobile"])
                    print("Village:", farmer["village"])
                    found = True
                    break
            if not found:
                print("Farmer not found.")

        elif choice == "4":
            break

        else:
            print("Invalid choice.")
