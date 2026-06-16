from modules.file_handler        import load_data, save_data
from modules.farmer              import reg_farmer
from modules.land                import land_mag
from modules.crop                import crop_mag
from modules.irrigation          import irrigation_mag
from modules.fertilizer_pesticide import fer_pes_mag
from modules.harvest             import harv_mag
from modules.sales               import sale_mag
from modules.report              import repo


def main():
    data = load_data()

    farmers                  = data["farmers"]
    crops                    = data["crops"]
    land                     = data["land"]
    irrigation               = data["irrigation"]
    fertilizer_and_pesticide = data["fertilizer_and_pesticide"]
    harvests                 = data["harvests"]
    sales                    = data["sales"]
    report                   = data["report"]

    while True:
        print("    Farmer Crop Management System")
        print("========================================")
        print("1.  Farmer Registration")
        print("2.  Land Management")
        print("3.  Crop Management")
        print("4.  Irrigation Management")
        print("5.  Fertilizer and Pesticide Management")
        print("6.  Harvest Management")
        print("7.  Sales Management")
        print("8.  Report Generation")
        print("9.  Save Data")
        print("10. Load Data")
        print("11. Exit")
        print("========================================")

        choice = input("Enter your choice: ")

        match choice:
            case '1':
                reg_farmer(farmers)
            case '2':
                land_mag(land)
            case '3':
                crop_mag(crops)
            case '4':
                irrigation_mag(irrigation)
            case '5':
                fer_pes_mag(fertilizer_and_pesticide)
            case '6':
                harv_mag(harvests)
            case '7':
                sale_mag(sales)
            case '8':
                repo(farmers, land, crops, irrigation,
                     fertilizer_and_pesticide, harvests, sales)
            case '9':
                save_data(farmers, crops, irrigation, land,
                          fertilizer_and_pesticide, harvests, sales, report)
            case '10':
                data                     = load_data()
                farmers                  = data["farmers"]
                crops                    = data["crops"]
                land                     = data["land"]
                irrigation               = data["irrigation"]
                fertilizer_and_pesticide = data["fertilizer_and_pesticide"]
                harvests                 = data["harvests"]
                sales                    = data["sales"]
                report                   = data["report"]
                print("Data loaded successfully!")
            case '11':
                save_data(farmers, crops, irrigation, land,
                          fertilizer_and_pesticide, harvests, sales, report)
                print("Data saved. Goodbye!")
                break
            case _:
                print("Invalid choice. Please enter 1-11.")


if __name__ == "__main__":
    main()
