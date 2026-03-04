import os

while True:
    print("\n===== SIGN LANGUAGE TRANSLATOR =====")
    print("1. Collect Data")
    print("2. Train Model")
    print("3. Live Translation")
    print("4. Exit")

    choice = input("Choose option: ")

    if choice == "1":
        os.system("python collect_data.py")

    elif choice == "2":
        os.system("python train.py")

    elif choice == "3":
        os.system("python live_translation.py")

    elif choice == "4":
        break

    else:
        print("Invalid choice. Exiting program.")
        break