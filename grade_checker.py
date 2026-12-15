def check_grade():
    print("\n--- Grade Checker ---")
    try:
        score = float(input("Enter score (0-100): "))
    except ValueError:
        print("Invalid score. Please enter a number.")
        return

    if score < 0 or score > 100:
        print("Score must be between 0 and 100.")
    elif score >= 75:
        print("Passed")
    else:
        print("Failed")
