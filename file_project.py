def add_record():
    name = input("Enter your full name:")
    age = input("Enter your age: ")
    with open('students.txt', 'a') as file:
        file.write(f"{name}, {age}\n")
        print("Record added successfully!")

def viewrecords():
    try:
        with open('students.txt', 'r') as file:
            records = file.readlines()
            if not records:
                print("No records found.")
                return
            print("\n-- Student Records --")
            for record in records:
                name, age = record.strip().split(', ')
                print(f"Name: {name}, Age: {age}")
            print()
    except FileNotFoundError:
        print("File not found. No records added yet.")
def search_record():
    search_name = input("Enter name to search: ")

    try:
        with open("students.txt", "r") as file:
            records = file.readlines()
            found = False

            for record in records:
                name, age = record.strip().split(", ")

                if name.lower() == search_name.lower():
                    print(f"Found -> Name: {name}, Age: {age}")
                    found = True
                    break

            if not found:
                print("Student not found.\n")

    except FileNotFoundError:
        print("No records file found.\n")

def delete_record():
    delete_name = input("Enter a name to delete: ")
    try:
        with open("students.txt", "r") as file:
            records = file.readlines()

            new_records = []
            found = False

            for record in records:
                name, age = record.strip().split(", ")
                if name.lower() != delete_name.lower():
                    new_records.append(record)
                else:
                    print("Student not found.\n")
                    found = True
            with open("students.txt", "w") as file:
                file.writelines(new_records)
                if found:
                    print("Record deleted successfully.\n")
                else:
                    print("Student not found.\n")
    except FileNotFoundError:
        print("No recorded file found.\n")

def main():
    while True:
        print("1. Add Record")
        print("2. View Records")
        print("3. Exit")
        print("4. Search Record")
        print("5. Delete Record")
        choice = input("Enter your choice: ")
        if choice == '1':
            add_record()
        elif choice == '2':
            viewrecords()
        elif choice == '3':
            print("Exiting the program.")
            break
        elif choice == '4':
            search_record()
        else:
            print("Invalid choice. Please try again.")
main()