import csv

class Assignment:
    """Stores information about each assignment: name, category, grade, weight."""

    def __init__(self, assignment_name, assignment_category, grade, weight):
        self.assignment_name = assignment_name
        self.assignment_category = assignment_category.upper()
        self.grade = grade
        self.weight = weight
        self.weighted_grade = (grade / 100) * weight


# ---------------------- INPUT VALIDATION ---------------------- #
def get_input_value(prompt_message, data_type=str, valid_score=None, valid_category=None):
    """
    Reads and validates user input.
    Users must type something; empty input is not allowed.
    """
    while True:
        user_input = input(prompt_message).strip()

        if user_input == "":
            print("Input cannot be empty, please type something.")
            continue

        # Category validation
        if valid_category:
            if user_input.upper() not in valid_category:
                print(f"Invalid choice. Must be one of: {valid_category}")
                continue

        # Convert to correct type
        try:
            if data_type == float:
                value = float(user_input)
            elif data_type == int:
                value = int(user_input)
            else:
                value = user_input.upper()
        except ValueError:
            print("Error: Please enter a valid number.")
            continue

        # Validate numeric score ranges
        if valid_score and data_type in (int, float):
            min_value, max_value = valid_score

            if min_value is not None and value < min_value:
                print(f"Value cannot be less than {min_value}.")
                continue

            if max_value is not None and value > max_value:
                print(f"Value cannot be greater than {max_value}.")
                continue

        return value


# ---------------------- LETTER GRADE FUNCTION ---------------------- #
def get_letter_grade(score):
    """Converts numeric grade to A–F letter grade."""
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    elif score >= 50:
        return "E"
    else:
        return "F"


# ---------------------- MAIN PROGRAM ---------------------- #
def main():
    print("\n=== STUDENT GRADE CALCULATOR ===\n")

    assignments = []

    # Collect assignment details
    while True:
        assign_name = input("Enter Assignment Name: ").strip().capitalize()

        category = get_input_value(
            "Enter Category (FA/SA): ",
            data_type=str,
            valid_category=["FA", "SA"]
        )
        grade = get_input_value(
            "Enter Grade (0–100): ",
            data_type=float,
            valid_score=(0, 100)
        )
        weight = get_input_value(
            "Enter Weight: ",
            data_type=float,
            valid_score=(0, None)
        )

        assignments.append(Assignment(assign_name, category, grade, weight))

        cont = input("Add another assignment? (y/n): ").strip().lower()
        if cont != 'y':
            break

    # ------------- GRADE CALCULATIONS ------------- #
    total_fa = sum(a.weighted_grade for a in assignments if a.assignment_category == "FA")
    total_sa = sum(a.weighted_grade for a in assignments if a.assignment_category == "SA")
    total_grade = total_fa + total_sa

    # GPA (5.0 scale)
    gpa = (total_grade / 100) * 5.0

    # Pass/Fail: 50% of each category's total weight must be achieved
    total_fa_weight = sum(a.weight for a in assignments if a.assignment_category == "FA")
    total_sa_weight = sum(a.weight for a in assignments if a.assignment_category == "SA")

    fa_required = total_fa_weight / 2
    sa_required = total_sa_weight / 2

    status = "PASS" if total_fa >= fa_required and total_sa >= sa_required else "FAIL"

    # Letter Grade A–F
    letter_grade = get_letter_grade(total_grade)

    # ------------- DISPLAY RESULTS ------------- #
    print("\n=== FINAL RESULTS ===\n")
    print(f"Total Formative (FA): {total_fa:.2f}")
    print(f"Total Summative (SA): {total_sa:.2f}")
    print("-----------------------------")
    print(f"Total Grade: {total_grade:.2f}")
    print(f"Letter Grade: {letter_grade}")
    print(f"GPA: {gpa:.2f}")
    print(f"Status: {status}")

    # ------------- SAVE TO CSV ------------- #
    with open("grades.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Assignment", "Category", "Grade", "Weight"])

        for assignment in assignments:
            writer.writerow([
                assignment.assignment_name,
                assignment.assignment_category,
                assignment.grade,
                assignment.weight
            ])

    print("\nGrades have been successfully saved to grades.csv")


if __name__ == "__main__":
    main()
