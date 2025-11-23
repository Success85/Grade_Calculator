📘 STUDENT GRADE CALCULATOR + CSV ARCHIVER
A Complete Python + Bash Automation Project

This project combines a Python-based Student Grade Calculator with a Bash script for automated CSV archiving.
It allows users to enter assignment scores, compute weighted results, determine letter grades, detect assignments eligible for resubmission, generate GPA, and save all results into a CSV file — which the Bash script then archives safely and neatly.

📑 Table of Contents

Overview
Project Features
How the Grading System Works
Assignment Categories
Weighted Calculations
Pass/Fail Rules
Resubmission Rules
GPA Formula
Letter Grade Table
Project Structure
Installation
Running the Project
Running the Python Program
Running the Archiver Script
Input Instructions
Sample Output
CSV Output Format
Shell Script Details
Error Handling


🧾 Overview

The Student Grade Calculator automates evaluation by:
Accepting assignment details
Validating every input
Calculating weighted grades
Summarizing FA and SA totals
Computing overall grade
Evaluating GPA
Generating A–F letter grades
Detecting if the student passed or failed
Identifying assignments eligible for resubmission
Exporting the full summary into grades.csv
The Bash script enhances organization by:
Detecting all .csv result files
Archiving them with timestamps
Logging the operations into organizer.log
Storing all files safely inside the archive/ directory
This project is ideal for schools, universities, bootcamps, training programs, and students tracking their progress.

⭐ Project Features
🧮 Python Grade Calculator

Full input validation
Weighted FA and SA computation
Total grade generation
GPA calculation (5.0 scale)
A–F grading system
Assignment resubmission detection
Pass/Fail evaluation
Saves everything into a CSV file

🗂️ Bash CSV Archiver

Automatically finds CSV files
Renames them using timestamps
Logs file contents before archiving
Prevents overwriting by versioning
Stores everything in archive/
🎓 How the Grading System Works
1️⃣ Assignment Categories
FA – Formative Assessments
Examples:

Group coding labs
Discussion forums
Continuous quizzes

SA – Summative Assessments
Examples:
Pre-summative tasks
Individual labs
Final assessments

2️⃣ Weighted Grade Formula
Weighted Grade = (Grade / 100) × Weight

Example:
Grade = 45%, Weight = 10
→ Weighted Grade = 4.5

3️⃣ Total Score Calculations
Total FA = Sum of all FA weighted grades
Total SA = Sum of all SA weighted grades
Total Grade = Total FA + Total SA

4️⃣ Pass/Fail Rule

To PASS, the student must score at least 50% of the total weight of each category.
Required_FA = Total_FA_Weight / 2
Required_SA = Total_SA_Weight / 2

If FA < Required_FA → FAIL
If SA < Required_SA → FAIL

5️⃣ Resubmission Rule
A student is eligible for resubmission only if:
The assignment grade is below 50%, and
It has the highest weight among all failed assignments
If multiple failed assignments share the same highest weight → all of them must be resubmitted.
If no assignment fails → None

6️⃣ GPA Calculation (5.0 Scale)
GPA = (Total Grade / 100) × 5

Example:
Total Grade = 72.4 → GPA = 3.62

7️⃣ Letter Grade Mapping
Score Range	Letter
90–100	A
80–89	B
70–79	C
60–69	D
50–59	E
0–49	F


📁 Project Structure
project/
│
├── grade_calculator.py      # Python grading system
├── organizer.sh             # Bash archive automation script
├── organizer.log            # Automatically generated log file
├── archive/                 # Folder for archived CSVs
└── grades.csv               # Generated after running the calculator

🔧 Installation
Requirements

Python 3.x

Bash shell (Linux/MacOS or Git Bash on Windows)

No external dependencies required
▶️ Running the Project
1️⃣ Run the Python Program
python grade_calculator.py

It will guide you step-by-step to enter:
Assignment Name
Category (FA/SA)
Grade (0–100)
Weight (positive number)

2️⃣ Run the Archiver Script
bash organizer.sh

The script will automatically:
Locate all .csv files

Append timestamps
Log operations
Move all CSVs to archive/

⌨️ Input Instructions
Field	Description	Example
Assignment Name	Name of assessment	General Quiz
Category	Only FA or SA allowed	FA
Grade (%)	Between 0 and 100	49
Weight	Must be positive	20

❗ Empty inputs are not allowed
❗ Invalid values are re-prompted

🖥️ Sample Output
=== FINAL RESULTS ===

Total Formative (FA): 44.30
Total Summative (SA): 30.75
---------------
Total Grade: 75.05
GPA: 3.75
Grade notation: C
Status: PASS
Available for resubmission:
- Discussion Forum
- General Quiz

Grades have been successfully saved to grades.csv
📄 CSV Output Format
Assignment,Category,Grade,Weight,Weighted Grade
Group Coding Lab,FA,100,30,30
Discussion Forum,FA,45,10,4.5
General Quiz,FA,49,20,9.8
Pre-Summative,SA,55,15,8.25
Individual Lab,SA,90,25,22.5

Grade notation: C
Status: PASS
Available for resubmission: Discussion Forum, General Quiz

🔨 Shell Script Details
The Bash script (organizer.sh) performs:
✔ Folder Management
Creates archive/ folder if missing
✔ CSV Detection
Scans the directory for all .csv files
✔ Timestamping
Filename pattern:
grades-YYYYMMDD-HHMMSS.csv
✔ Logging
Logs include:
File name
Time of archiving
Original CSV contents
✔ File Movement
Safely moves files into archive/

🛡️ Error Handling
Python handles:
Empty inputs
Invalid categories
Out-of-range grades (0–100)
Negative or missing weights
Wrong data types

Bash handles:
Missing archive folder
No CSV files detected
Logging errors
Safe file renaming