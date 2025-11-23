import csv

#  Assignment Class
class Assignment:
    """
    Represents a single assignment with its name, category, grade, weight, and weighted grade.

    """
    def __init__(self, assignment_name, assignment_category, grade, weight):
        self.assignment_name = assignment_name
        self.assignment_category = assignment_category.upper()
        self.grade = grade
        self.weight = weight
        self.weighted_grade = (grade / 100) * weight  # Calculate weighted score immediately

# Input Validation 
def get_input_value(prompt_message, data_type=str, valid_score=None, valid_category=None):
    """
    Reads user input and ensures it is valid and the validated and properly typed user input.
    """
    while True:
        user_input = input(prompt_message).strip()

        # Ensure input is not empty
        if user_input == "":
            print("Input cannot be empty. Please type something.")
            continue

        # Validate category choice if provided
        if valid_category and user_input.upper() not in valid_category:
            print(f"Invalid choice. Must be one of: {valid_category}")
            continue

        # Convert to desired type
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

        # Check numeric ranges if needed
        if valid_score and data_type in (int, float):
            min_value, max_value = valid_score
            if min_value is not None and value < min_value:
                print(f"Value cannot be less than {min_value}.")
                continue
            if max_value is not None and value > max_value:
                print(f"Value cannot be greater than {max_value}.")
                continue

        return value

# Grade Calculator Class
class GradeCalculator:
    """
    Handles multiple assignments, calculates totals, GPA, letter grades, 
    determines pass/fail status, and tracks assignments eligible for resubmission.
    """
    def __init__(self):
        # List to store Assignment objects
        self.assignments = []  

    def add_assignment(self, assignment):
        """Adds an assignment to the calculator."""
        self.assignments.append(assignment)

    def calculate_totals(self):
        """Calculates total weighted scores for FA, SA, and overall grade, as well as GPA."""
        self.total_fa = sum(a.weighted_grade for a in self.assignments if a.assignment_category == 'FA')
        self.total_sa = sum(a.weighted_grade for a in self.assignments if a.assignment_category == 'SA')
        self.total_grade = self.total_fa + self.total_sa
        self.gpa = (self.total_grade / 100) * 5  # GPA on a 5-point scale

    def calculate_pass_fail(self):
        """
        Determines PASS/FAIL based on achieving at least 50% of each category's total weight.
        """
        fa_weight = sum(a.weight for a in self.assignments if a.assignment_category == 'FA')
        sa_weight = sum(a.weight for a in self.assignments if a.assignment_category == 'SA')
        self.status = "PASS" if (self.total_fa >= fa_weight / 2 and self.total_sa >= sa_weight / 2) else "FAIL"

    def get_letter_grade(self):
        """Returns the letter grade based on the total score."""
        score = self.total_grade
        if score >= 90: return "A"
        elif score >= 80: return "B"
        elif score >= 70: return "C"
        elif score >= 60: return "D"
        elif score >= 50: return "E"
        else: return "F"

    def get_resubmissions(self):
        """
        Identifies assignments eligible for resubmission.
        Only assignments with grades below 50% are considered.
        If multiple failed assignments exist, only the ones with highest weight are suggested.
        """
        failed = [a for a in self.assignments if a.grade < 50]
        if not failed:
            return None
        max_weight = max(a.weight for a in failed)
        return [a.assignment_name for a in failed if a.weight == max_weight]

# Main Function
def main():
    """
    Main program collects assignments from user, calculates grades,
    displays results, and saves them to a CSV file.
    """
    print("\n=== STUDENT GRADE CALCULATOR ===\n")
    calc = GradeCalculator()

    # Collect assignments from user
    while True:
        name = input("Enter Assignment Name: ").strip().capitalize()
        category = get_input_value("Enter Category (FA/SA): ", str, valid_category=["FA","SA"])
        grade = get_input_value("Enter Grade (0-100): ", float, valid_score=(0,100))
        weight = get_input_value("Enter Weight: ", float, valid_score=(0,None))
        
        calc.add_assignment(Assignment(name, category, grade, weight))

        if input("Add another assignment? (y/n): ").strip().lower() != 'y':
            break

    # Perform calculations
    calc.calculate_totals()
    calc.calculate_pass_fail()
    letter_grade = calc.get_letter_grade()
    resubmit = calc.get_resubmissions()

    # Display results
    print("\n=== FINAL RESULTS ===")
    print(f"Total Formative (FA): {calc.total_fa:.2f}")
    print(f"Total Summative (SA): {calc.total_sa:.2f}")
    print(f"Total Grade: {calc.total_grade:.2f}")
    print(f"GPA: {calc.gpa:.2f}")
    print(f"Grade notation: {letter_grade}")
    print(f"Status: {calc.status}")
    if resubmit:
        print("Available for resubmission: " + ", ".join(resubmit))
    else:
        print("Available for resubmission: None")

    # Save results to CSV
    with open("grades.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Assignment", "Category", "Grade", "Weight", "Weighted Grade"])
        for a in calc.assignments:
            writer.writerow([a.assignment_name, a.assignment_category, a.grade, a.weight, a.weighted_grade])
        file.write("\n")
        file.write(f"Grade notation: {letter_grade}\n")
        file.write(f"Status: {calc.status}\n")
        file.write(f"Available for resubmission: {resubmit}\n")

    print("\nGrades have been successfully saved to grades.csv")

if __name__ == "__main__":
    main()
