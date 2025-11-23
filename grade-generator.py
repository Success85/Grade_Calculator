import csv
                                                           
class Assignment:
    """Stores information about each assignment: name, category, grade, weight, and weight."""

    def __init__(self, assignment_name, assignment_category, grade, weight):
        self.assignment_name = assignment_name
        self.assignment_category = assignment_category.upper()
        self.grade = grade
        self.weight = weight
        self.weighted_grade = (grade / 100) * weight

#Input validation function
def get_input_value(prompt_message, data_type=str, valid_score=None, valid_category=None):
    """
    Reads and validates user input.
    Users must type something; empty input is not allowed.
    """
    while True:
        user_input = input(prompt_message).strip()

        # Makes the input required(users must type something in the prompt)
        if user_input == "":
            print("Input cannot be empty, please type something.")
            continue

        # Category validation(FA/SA)
        if valid_category:
            if user_input.upper() not in valid_category:
                print(f"Invalid choice must be one of: {valid_category}")
                continue

        # Convert to correct data type
        try:
            if data_type == float:
                value = float(user_input)
            elif data_type == int:
                value = int(user_input)
            else:
                value = user_input.upper()
        except ValueError:
            print(f"Error: Please enter a number.")
            continue

        # Validate the score range
        if valid_score and data_type in (int, float):
            min_value, max_value = valid_score

            if min_value is not None and value < min_value:
                print(f"Value cannot be less than {min_value}.")
                continue

            if max_value is not None and value > max_value:
                print(f"Value cannot be greater than {max_value}.")
                continue

        return value

def get_letter_grade(score):
    """Prints the A-F letter grade."""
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


def main():
    """
    Main program to collect assignments, calculate grades, and save results."""
    print("\n=== STUDENT GRADE CALCULATOR ===\n")

    assignments = []

    # Collect assignment details
    while True:
        assign_name = input("Enter Assignment Name: ").strip().capitalize()

        category = get_input_value("Enter Category (FA/SA): ", data_type=str, valid_category=["FA", "SA"])
        grade = get_input_value("Enter Grade (0-100): ", data_type=float, valid_score=(0, 100))
        weight = get_input_value("Enter Weight: ", data_type=float, valid_score=(0, None))

        # Store the assignment
        assignments.append(Assignment(assign_name, category, grade, weight))

        cont = input("Add another assignment? (y/n): ").strip().lower()
        if cont != 'y':
            break

    # GRADE CALCULATIONS
    total_fa = 0
    total_sa = 0
    total_grade = 0

    for assignment in assignments:
        if assignment.assignment_category == 'FA':
            total_fa += assignment.weighted_grade
        elif assignment.assignment_category == 'SA':
            total_sa += assignment.weighted_grade

    total_grade = total_fa + total_sa

    # Calculation of the GPA on a 5.0 scale
    gpa = (total_grade / 100) * 5.0

    # Pass/Fail criteria: 50% of each category's total weight
    total_fa_weight = 0
    total_sa_weight = 0

    # Loop through all assignments to calculate total weights
    for assignment in assignments:
        if assignment.assignment_category == 'FA':
            total_fa_weight += assignment.weight
        elif assignment.assignment_category == 'SA':
            total_sa_weight += assignment.weight

    # Minimum required weight to pass each category (50% of total)
    fa_required = total_fa_weight / 2
    sa_required = total_sa_weight / 2

    # Determine pass or fail based on minimum required scores
    if total_fa >= fa_required and total_sa >= sa_required:
        status = "PASS"
    else:
        status = "FAIL"

    # Determine letter grade
    letter_grade = get_letter_grade(total_grade)

    # Resubmission availability for failed assignments 
    failed_assignments = [assign for assign in assignments if assign.grade < 50]

    if failed_assignments:
        # Find the highest weight among the failed assignments
        highest_weight_failed = max(assign.weight for assign in failed_assignments)

        #  Assignments that share that highest weight
        top_failed = [
            assign.assignment_name
            for assign in failed_assignments
            if assign.weight == highest_weight_failed
        ]

        resubmit = top_failed  # this will be a list (1 or many)
    else:
        resubmit = None

    # DISPLAY RESULTS
    print("\n=== FINAL RESULTS ===\n")
    print(f"Total Formative (FA): {total_fa:.2f}")
    print(f"Total Summative (SA): {total_sa:.2f}")
    print("--------------- ")
    print(f"Total Grade: {total_grade:.2f}")
    print(f"GPA: {gpa:.2f}")
    print(f"Grade notation: {letter_grade}")
    print(f"Status: {status}")
    if resubmit:
        print("Available for resubmission: " + ", ".join(resubmit))
    else:
        print("Available for resubmission: None")

    # SAVE RESULTS TO CSV
    with open("grades.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Assignment", "Category", "Grade", "Weight", "Weighted Grade"])

        for assignment in assignments:
            writer.writerow([
                assignment.assignment_name,
                assignment.assignment_category,
                assignment.grade,
                assignment.weight,
                assignment.weighted_grade
            ])

        file.write("\n")
        file.write(f"Grade notation: {letter_grade}\n")
        file.write(f"Status: {status}\n")
        file.write(f"Available for resubmission: {resubmit}\n")

    print("\nGrades have been successfully saved to grades.csv")

# Run the program
main()
