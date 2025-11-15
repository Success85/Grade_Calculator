# The pseudo-code for the structure and functions

# get a non empty string (prompt) for the assignment name

# get category (prompt) this category validates FA for Formative Assessment / SA for Summative Assessment

# get float(prompt, min, max) this validates numeric range of the grade. Ranging from 0 to 100

# calculate_weighted(grade, weight), which returns the value of (grade / 100) * weight

# calculate total formative assessment = sum(weighted for the assignment where category == 'FA')

# calculate total summative assessment = sum(weighted for the assignment where category == 'SA')

# calculate final grade = sum(total_fa + total_sa)

# calculate gpa = (final_grade / 100) * 5.0

#CALCULATE FOR THE WEIGHTS FOR EACH CATEGORY TO DETERMINE WHETHER THE STUDENT HAS MET THE REQUIREMENTS TO PASS THE COURSE

# calculate total formative assessment weight sum = sum(weights for FA) and total summative assessment weight sum = sum(weights for SA)

# determine whether the formative assessment PASS requirements are met (50% of expected formative assessment grade(60) )
# fa_required = total_fa_weight_sum * 0.5

# determine whether the summative assessment PASS requirements are met (50% of expected summative assessment grade(40) )
# sa_required = total_sa_weight_sum * 0.5

# print the final results including final grade, gpa, and whether the student has passed or failed based on the criteria in the console 

# write the data generate to grades.csv file

