

def fer_pes_mag(fertilizer_and_pesticide):
    while True:
        print("\n--- Fertilizer and Pesticide Management ---")
        print("1. Add Fertilizer/Pesticide")
        print("2. Update Fertilizer/Pesticide")
        print("3. Track Usage")
        print("4. Calculate Costs")
        print("5. Back")

        choice = input("Enter choice: ")

        if choice == "1":
            record = {
                "Product ID": input("Enter product ID: "),
                "Product Name": input("Enter product name: "),
                "Type": input("Enter type (fertilizer/pesticide): "),
                "Quantity": input("Enter quantity: "),
                "Cost": input("Enter cost: ")
            }
            fertilizer_and_pesticide.append(record)
            print("Fertilizer/Pesticide added successfully!")

        elif choice == "2":
            product_id = input("Enter product ID to update: ")
            found = False
            for record in fertilizer_and_pesticide:
                if record["Product ID"] == product_id:
                    record["Product Name"] = input("Enter new product name: ")
                    record["Type"] = input("Enter new type (fertilizer/pesticide): ")
                    record["Quantity"] = input("Enter new quantity: ")
                    record["Cost"] = input("Enter new cost: ")
                    print("Fertilizer/Pesticide updated successfully!")
                    found = True
                    break
            if not found:
                print("Product ID not found.")

        elif choice == "3":
            if len(fertilizer_and_pesticide) == 0:
                print("No fertilizer/pesticide records found.")
            else:
                for i, record in enumerate(fertilizer_and_pesticide, start=1):
                    print(f"\nRecord {i}")
                    print("Product ID:", record["Product ID"])
                    print("Product Name:", record["Product Name"])
                    print("Type:", record["Type"])
                    print("Quantity:", record["Quantity"])
                    print("Cost:", record["Cost"])

        elif choice == "4":
            if len(fertilizer_and_pesticide) == 0:
                print("No records found.")
            else:
                total_cost = 0
                for record in fertilizer_and_pesticide:
                    try:
                        quantity = float(record["Quantity"])
                        cost = float(record["Cost"])
                        total_cost += quantity * cost
                    except ValueError:
                        print(f"Skipping invalid record: {record['Product Name']}")
                print(f"\nTotal Cost: Rs. {total_cost}")

        elif choice == "5":
            break

        else:
            print("Invalid choice.")
