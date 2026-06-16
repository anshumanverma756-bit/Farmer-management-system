
def repo(farmers, land, crops, irrigation,
         fertilizer_and_pesticide, harvests, sales):

    farmer_name = input("Enter Farmer Name: ")
    found = False

    print("\n========== FARMER REPORT ==========")

    for farmer in farmers:
        if farmer["name"].lower() == farmer_name.lower():
            found = True
            print("\n--- FARMER DETAILS ---")
            print("Farmer Name  :", farmer["name"])
            print("Age          :", farmer["age"])
            print("Mobile Number:", farmer["mobile"])
            print("Village      :", farmer["village"])
            break

    if not found:
        print("Farmer not found.")
        return

    print("\n--- LAND DETAILS ---")
    if len(land) == 0:
        print("No land records found.")
    else:
        for item in land:
            print("Total Area   :", item["area"])
            print("Soil Type    :", item["soil_type"])
            print("Location     :", item["location"])
            print("Fertility    :", item["fertility"])
            print("Ownership    :", item["ownership"])
            break

    print("\n--- CROP DETAILS ---")
    if len(crops) == 0:
        print("No crop records found.")
    else:
        for crop in crops:
            print("Crop ID      :", crop["crop_id"])
            print("Crop Name    :", crop["name"])
            print("Cost         :", crop["cost"])
            print("Season       :", crop["season"])
            print("Sowing Date  :", crop["sowing"])
            print("Yield Date   :", crop["yeild"])
            print("Status       :", crop.get("status", "Not Updated"))
            print()

    print("\n--- IRRIGATION DETAILS ---")
    if len(irrigation) == 0:
        print("No irrigation records found.")
    else:
        for item in irrigation:
            print("Schedule ID  :", item["schedule_id"])
            print("Date         :", item["date"])
            print("Time         :", item["time"])
            print("Field/Land ID:", item["field"])
            print("Water Usage  :", item["Water Consumption"])
            print()

    print("\n--- FERTILIZER & PESTICIDE DETAILS ---")
    if len(fertilizer_and_pesticide) == 0:
        print("No fertilizer/pesticide records found.")
    else:
        for item in fertilizer_and_pesticide:
            print("Product ID   :", item["Product ID"])
            print("Product Name :", item["Product Name"])
            print("Type         :", item["Type"])
            print("Quantity     :", item["Quantity"])
            print("Cost         :", item["Cost"])
            print()

    print("\n--- HARVEST DETAILS ---")
    harvest_found = False
    for harvest in harvests:
        if harvest["farmer_name"].lower() == farmer_name.lower():
            print("Crop Name    :", harvest["crop_name"])
            print("Quantity     :", harvest["quantity"])
            print("Harvest Date :", harvest["date"])
            print()
            harvest_found = True
    if not harvest_found:
        print("No harvest records found for this farmer.")

    print("\n--- SALES DETAILS ---")
    total_revenue = 0
    sales_found = False
    for sale in sales:
        if sale["farmer_name"].lower() == farmer_name.lower():
            try:
                quantity = float(str(sale["quantity"]).replace("kg", "").strip())
                price = float(str(sale["price_per_unit"]).replace("Rs.", "").replace("₹", "").strip())
                revenue = quantity * price
                total_revenue += revenue
                print("Crop Name    :", sale["crop_name"])
                print("Qty Sold     :", sale["quantity"])
                print("Price/Unit   :", sale["price_per_unit"])
                print("Sale Date    :", sale["date"])
                print("Revenue      : Rs.", revenue)
                print()
                sales_found = True
            except (ValueError, KeyError):
                print("Invalid sales record skipped.")
    if not sales_found:
        print("No sales records found for this farmer.")

    print(f"Total Revenue: Rs. {total_revenue}")
    print("\n========== REPORT GENERATED ==========")
