# ======================================================
# Student Grades Management System
# Prelim Exam - 2nd Year IT
# ======================================================

def get_letter_grade(grade):
    if grade >= 90:
        return 'A'
    elif grade >= 80:
        return 'B'
    elif grade >= 70:
        return 'C'
    elif grade >= 60:
        return 'D'
    else:
        return 'F'
    
def check_pass_or_fail(grade):
    if grade >= 75:
        return "Passed"
    else:
        return "Failed"
    
def save_student_record(first_name, last_name, grade, letter_grade, status):
    with open("H:\\python\\py\\grades.txt", 'a') as file:
        file.write(f"Name: {first_name} {last_name} | Grade: {grade} | Letter: ({letter_grade}) | Status: {status}\n")

while True:
    print("\n--- Student Grades Management ---")

    first_name = input("Enter student's first name: ").strip()
    last_name = input("Enter student's last name: ").strip()

    while True:
        try:
            grade = float(input("Enter student's grade (0-100): "))
            if 0 <= grade <= 100:
                break
            else:
                print("Please enter a valid grade between 0 and 100.")
        except ValueError:
            print("Invalid input. Please enter a numeric grade.")

    letter_grade = get_letter_grade(grade)
    status = check_pass_or_fail(grade)

    print("\nLetter Grade:", letter_grade)
    print("Status:", status)

    save_student_record(first_name, last_name, grade, letter_grade, status)

    print("Record saved successfully!")

    choice = input("\nDo you want to add another student? (yes/no): ").strip().lower()

    if choice != "yes" and choice != "y":
        print("\nAll student records have been saved. Goodbye!")
        break
                        

                    


