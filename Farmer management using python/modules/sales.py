
def sale_mag(sales):
    while True:
        print("\n--- Sales Management ---")
        print("1. Record Sale")
        print("2. View Sales")
        print("3. Calculate Revenue")
        print("4. Back")

        choice = input("Enter choice: ")

        if choice == "1":
            record_sale = {
                "farmer_name": input("Enter farmer name: "),
                "crop_name": input("Enter crop name: "),
                "quantity": input("Enter quantity sold: "),
                "price_per_unit": input("Enter price per unit: "),
                "date": input("Enter sale date (YYYY-MM-DD): ")
            }
            sales.append(record_sale)
            print("Sale recorded successfully!")

        elif choice == "2":
            if len(sales) == 0:
                print("No sales records found.")
            else:
                for i, sale in enumerate(sales, start=1):
                    print(f"\nSale {i}")
                    print("Farmer Name:", sale["farmer_name"])
                    print("Crop Name:", sale["crop_name"])
                    print("Quantity:", sale["quantity"])
                    print("Price per Unit:", sale["price_per_unit"])
                    print("Date:", sale["date"])

        elif choice == "3":
            if len(sales) == 0:
                print("No sales records found.")
            else:
                total_revenue = 0
                for sale in sales:
                    try:
                        quantity = float(sale["quantity"])
                        price = float(sale["price_per_unit"])
                        total_revenue += quantity * price
                    except (ValueError, KeyError):
                        print("Invalid sale record skipped.")
                print(f"\nTotal Revenue: Rs. {total_revenue}")

        elif choice == "4":
            break

        else:
            print("Invalid choice.")
