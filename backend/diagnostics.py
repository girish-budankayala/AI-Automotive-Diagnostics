
import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATABASE_PATH = PROJECT_ROOT / "data" / "diagnostic_codes.json"


def load_database():
    with DATABASE_PATH.open("r", encoding="utf-8") as file:
        return json.load(file)


def diagnose_vehicle(dtc_code, database):
    return database.get(dtc_code.strip().upper())


def display_diagnostic_report(dtc_code, fault):
    print("\n========== DIAGNOSTIC REPORT ==========")
    print("Fault Code:", dtc_code)
    print("Description:", fault["description"])

    print("\nPossible Causes:")
    for cause in fault["causes"]:
        print("-", cause)

    print("\nRecommended Inspection:")
    for step in fault["inspection"]:
        print("-", step)

    print("=======================================")
    print("Note: A DTC does not confirm a failed component.")


def main():
    try:
        database = load_database()
    except (FileNotFoundError, json.JSONDecodeError) as error:
        print("Database loading error:", error)
        return

    while True:
        print("\n==========================================")
        print("       AI AUTOMOTIVE DIAGNOSTICS")
        print("==========================================")
        print("1. Diagnose Vehicle Fault")
        print("2. View Supported DTC Codes")
        print("3. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            code = input("Enter Vehicle DTC Code: ").strip().upper()
            fault = diagnose_vehicle(code, database)

            if fault:
                display_diagnostic_report(code, fault)
            else:
                print("DTC code not found in our database.")

        elif choice == "2":
            print("\nSupported DTC Codes:")
            for code, details in sorted(database.items()):
                print(code, "-", details["description"])

        elif choice == "3":
            print("Exiting Automotive Diagnostics.")
            break

        else:
            print("Invalid choice. Please enter 1, 2, or 3.")


if __name__ == "__main__":
    main()
