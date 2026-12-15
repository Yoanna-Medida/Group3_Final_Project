from calculator import calculator
from grade_checker import check_grade
from temperature_converter import convert_temperature
from number_game import play_game


def main():
    while True:
        print("\n===== STUDENT TOOLKIT =====")
        print("1. Calculator")
        print("2. Grade Checker")
        print("3. Temperature Converter")
        print("4. Number Guessing Game")
        print("5. Exit")
        choice = input("Choose an option: ")

        if choice == "1":
            calculator()
        elif choice == "2":
            check_grade()
        elif choice == "3":
            convert_temperature()
        elif choice == "4":
            play_game()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()