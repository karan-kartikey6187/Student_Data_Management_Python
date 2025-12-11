import json
from Student_Data_Manage.read_write_file import write_json

def update_opration(json_file, data):
    if len(data) > 0:
        while True:
            try:
                print(">>>>>>>>> Update Menu <<<<<<<<<")
                id = input("Please Enter ID: ")
                found = False

                for user in data:
                    if user["id"].lower() == id.lower():
                        print(json.dumps(user, indent=4))
                        found = True

                        print("1. Update Name")
                        print("2. Update Address")
                        print("3. Back")

                        choice = input("Enter Your Choice: ")

                        if not choice.isdigit():
                            print("Enter only numbers, not characters.")
                            return

                        choice = int(choice)

                        if choice == 1:
                            user["name"] = input("Please Enter New Name: ")
                            write_json(json_file, data)
                            print("Name updated successfully.")

                        elif choice == 2:
                            user["address"] = input("Please Enter New Address: ")
                            write_json(json_file, data)
                            print("Address updated successfully.")

                        elif choice == 3:
                            return

                        return

                if not found:
                    print("ID not found.")

            except Exception:
                print("Temporary issue occurred! Please try again later.")  
    else:
        print("\nSorry! No data available for update.")
