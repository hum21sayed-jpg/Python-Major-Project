from password_checker import check_password
from data_scanner import scan_directory
from hashing import generate_hash, verify_password


def main():

    while True:

        print("\n===================================")
        print("       PASSWORD AUDIT TOOLKIT")
        print("===================================")

        print("1. Check Password Strength")
        print("2. Scan Files for Sensitive Data")
        print("3. Generate Password Hash")
        print("4. Verify Password")
        print("5. Exit")

        choice = input("\nEnter your choice (1-5): ")

        # Option 1: Password Strength Checker

        if choice == "1":

            password = input("\nEnter password: ")

            result = check_password(password)

            print("\nPassword Strength:", result)


        # Option 2: Data Leakage Scanner

        elif choice == "2":

            folder_path = input(
                "\nEnter folder path to scan: "
            )

            scan_directory(folder_path)


        # Option 3: Generate Password Hash

        elif choice == "3":

            password = input("\nEnter password: ")

            result = generate_hash(password)

            print("\nGenerated SHA-256 Hash:")
            print(result)


        # Option 4: Verify Password

        elif choice == "4":

            stored_hash = input(
                "\nEnter previously generated hash: "
            )

            password = input(
                "Enter password to verify: "
            )

            if verify_password(password, stored_hash):

                print("\nPassword verification successful!")

            else:

                print("\nIncorrect password!")


        # Option 5: Exit

        elif choice == "5":

            print("\nThank you for using Password Audit Toolkit!")
            break


        else:

            print("\nInvalid choice! Please select 1-5.")


if __name__ == "__main__":
    main()