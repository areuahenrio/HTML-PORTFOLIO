import logging as log

log.basicConfig(level=log.INFO)
log.info("Student system initialized")

students = {}

def add_students(stud_id, stud_name, course):
    if stud_id in students:
        print("Student exists")
        log.warning(f"Student {stud_id} already exists. Student cannot be added to the system again")
    else:
        students[stud_id] = {"stud_name": stud_name, "course": course}
        print(f"Student {stud_name} was added successfully.")
        log.info(f"Student {stud_id}: {stud_name}, {course}")

def get_student(stud_id):
    if stud_id in students:
        details = students[stud_id]
        print(f"Student: {stud_id}, Name: {details['stud_name']}, Course: {details['course']}")
        log.info(f"Student: {stud_id} found")
    else:
        print("Student does not exist")
        log.warning(f"Could not find student with ID {stud_id}")

def display_students():
    if students:
        print("Registered students:")
        for id, details in students.items():
            print(f"ID: {id}, Name: {details['stud_name']}, Course: {details['course']}")
        log.info("All students registered")
    else:
        print("No registered students")
        log.info("Student records are empty.")

add_students("ST100", "Michael Smith", "Data Science")
add_students("ST101", "Emma Johnson", "Cybersecurity")

print("\nRetrieve a student:")
get_student("ST101")

print("\nDisplay all students:")
display_students()
