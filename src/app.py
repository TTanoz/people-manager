import json
from pathlib import Path

people = []

DATA_PATH = Path(__file__).resolve().parent / "people.json"

def load_file():
    if Path("people.json").exists():
        with open("people.json", "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def save_file():
    with open("people.json", "w", encoding="utf-8") as f:
        json.dump(people, f, ensure_ascii=False, indent=4)

def get_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Please enter a number.")

def add_person(is_on_leave=False):
    name = input("Enter the person's name: ").strip()
    role = input("Enter the person's role: ").strip()
    if not name or not role:
        print("Name and role cannot be empty.\n")
        return
    person = {"name": name, "role": role, "is_on_leave": is_on_leave}
    people.append(person)
    save_file()
    print("Person added.\n")

def list_people():
    if not people:
        print("No records.\n")
        return
    for i, p in enumerate(people, start=1):
        status = "On leave" if p["is_on_leave"] else "Working"
        print(f"{i}. Name: {p['name']}, Role: {p['role']}, Status: {status}")
    print()

def delete_person():
    if not people:
        print("No records to delete.\n")
        return
    choice = get_int("Enter the number of the person to delete: ") - 1
    if 0 <= choice < len(people):
        removed = people.pop(choice)
        save_file()
        print(f"Deleted: {removed['name']}\n")
    else:
        print("Please select a valid number.\n")

def add_off_day():
    if not people:
        print("No records.\n")
        return
    choice = get_int("Enter the number of the person to set on leave: ") - 1
    if 0 <= choice < len(people):
        people[choice]["is_on_leave"] = True
        save_file()
        print("Leave set.\n")
    else:
        print("Please select a valid number.\n")

def end_off_day():
    if not people:
        print("No records.\n")
        return
    choice = get_int("Enter the number of the person whose leave has ended: ") - 1
    if 0 <= choice < len(people):
        people[choice]["is_on_leave"] = False
        save_file()
        print("Leave ended.\n")
    else:
        print("Please select a valid number.\n")

def check_off_day():
    if not people:
        print("No records.\n")
        return
    choice = get_int("Enter the number of the person to check: ") - 1
    if 0 <= choice < len(people):
        status = "On leave" if people[choice]["is_on_leave"] else "Working"
        print(f"{people[choice]['name']} is currently: {status}\n")
    else:
        print("Please select a valid number.\n")

def menu():
    print("1. Add person")
    print("2. List people and their roles")
    print("3. Delete person")
    print("4. Set leave")
    print("5. End leave")
    print("6. Check if person is on leave")
    print("7. Exit")

# Program start: load from file
people = load_file()

def run_cli() -> None:
    # Load existing data at startup
    global people
    people = load_file()

    while True:
        menu()
        choice = get_int("Enter the number of the operation you want: ")
        if choice == 1:
            add_person()
        elif choice == 2:
            list_people()
        elif choice == 3:
            delete_person()
        elif choice == 4:
            add_off_day()
        elif choice == 5:
            end_off_day()
        elif choice == 6:
            check_off_day()
        elif choice == 7:
            print("Goodbye!")
            break
        else:
            print("Please select a valid number.\n")


if __name__ == "__main__":
    run_cli()
