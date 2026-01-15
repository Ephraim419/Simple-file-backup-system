def backup_data():
    data = input("Enter data to backup: ")
    file = open("backup.txt", "w")
    file.write(data)
    file.close()
    print("Data backed up successfully")

def restore_data():
    file = open("backup.txt", "r")
    print("Backup Data:", file.read())
    file.close()

def main():
    while True:
        print("1. Backup Data")
        print("2. Restore Data")
        print("3. Exit")

        choice = input("Choose option: ")

        if choice == "1":
            backup_data()
        elif choice == "2":
            restore_data()
        elif choice == "3":
            break
        else:
            print("Invalid option")

main()
