# Storage of the Students
students = {}

'''
Grade Converter
Funtion to turn letters into numbers for the Calculations
'''
def get_grade_points(grade):
    if grade == "A": return 5
    if grade == "B": return 4
    if grade == "C": return 3
    if grade == "D": return 2
    if grade == "E": return 1
    return 0
# Return 0 here means 'F'

# Adding a Student
def add_student(name, student_id):
    # This is for a specific student
    students[student_id] = {
        "name": name,
        "history": []
        }

# Course Registration
def register_course(student_id, session, level, semester, code, units, grade):
    student = students[student_id]
    
    # Check Once per Session
    for record in student["history"]:
        if record["code"] == code and record["session"] == session:
            print(f"Error: {code} already exists in {session} for this student.")
            return
        
# For New Entry
    new_entry = {
        "session": session,
        "level": level,
        "semester": semester,
        "code": code,
        "units": units,
        "grade": grade.upper(),
        "points": get_grade_points(grade)
    }
    student["history"].append(new_entry)
    
# Calculating and Printing
def show_transcript(student_id):
    student = students[student_id]
    print(f"\n{'='*55}")
    print(f"TRANSCRIPT FOR: {student['name'].upper()} ({student_id})")
    print(f"{'='*55}")
    
    total_points = 0
    total_units = 0
    
    for course in student["history"]:
        print( f"{course['session']} - level 1 {course['level']} - {course['code']} - Units: {course['units']} - Grade: {course['grade']}")
        total_units += course['units']
        total_points += (course['units'] * course['points'])
        
    if total_units > 0:
        cgpa = total_points / total_units
        print(f"{'-'*55}")
        print(f"FINAL CGPA: {round(cgpa, 2)}")
    print(f"{'='*55}")
    
# The Students
add_student("Muhammmad Nasir","UG23SEN1041")
add_student("Aliyu Usman","UG23SEN1099")
add_student("Ahmad Ado","UG23SEN1092")

# Data for Nasir (4 Sessions)
register_course("UG23SEN1041", "2020/21", 100, 1, "MTH101", 3, "A")
register_course("UG23SEN1041", "2021/22", 200, 1, "CSC201", 3, "B")
register_course("UG23SEN1041", "2022/23", 300, 1, "CSC301", 3, "A")
register_course("UG23SEN1041", "2023/24", 400, 1, "ICT402", 6, "A")

# Data for Aliyu (4 Sessions)
register_course("UG23SEN1099", "2020/21", 100, 1, "BIO101", 3, "F")# Fail
register_course("UG23SEN1099", "2021/22", 200, 1, "BIO101", 3, "B")# Spill-over retake
register_course("UG23SEN1099", "2022/23", 300, 1, "BIO301", 3, "C")
register_course("UG23SEN1099", "2023/24", 400, 1, "BIO401", 4, "A")

# Data for Ahmad (4 Sessions)
register_course("UG23SEN1092", "2020/21", 100, 1, "ENG101", 2, "B")
register_course("UG23SEN1092", "2021/22", 200, 1, "ENG201", 2, "B")
register_course("UG23SEN1092", "2022/23", 300, 1, "ENG301", 3, "A")
register_course("UG23SEN1092", "2023/24", 400, 1, "ENG401", 4, "B")

# Printing All Transcripts
show_transcript("UG23SEN1041")
show_transcript("UG23SEN1099")
show_transcript("UG23SEN1092")

'''
The End
'''