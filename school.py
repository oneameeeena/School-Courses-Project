from datetime import datetime

# -------------------------
# 1. Course Categories
# -------------------------
course_categories = ["Mathematics", "Science", "Languages", "History"]

# -------------------------
# 2. Courses
# -------------------------
courses = []

# Function to add a course
def add_course(course_id, title, duration, category):
    if category not in course_categories:
        print(f"Error: Invalid category. Choose from {course_categories}")
        return
    course = {
        "id": course_id,
        "title": title,
        "duration": duration,
        "category": category
    }
    courses.append(course)
    print(f"Course '{title}' added successfully!")

# Function to remove a course
def remove_course(course_id):
    global courses
    courses = [c for c in courses if c["id"] != course_id]
    print(f"Course ID {course_id} removed successfully!")

# Function to display a course
def show_course(course_id):
    for c in courses:
        if c["id"] == course_id:
            print(c)
            return
    print("Course not found!")

# Function to show all courses
def display_courses():
    if not courses:
        print("No courses added yet.")
    for c in courses:
        print(c)

# Function to search by exact title
def search_course_by_title(title):
    for c in courses:
        if c["title"].lower() == title.lower():
            return c
    print("Course not found!")
    return None

# Function to search by substring of the title
def search_course_by_substring(substring):
    results = [c for c in courses if substring.lower() in c["title"].lower()]
    if not results:
        print("No matching courses found.")
    return results

# -------------------------
# 3. Enrollments
# -------------------------
enrollments = []

# Function to add a new enrollment
def add_enrollment(enrollment_id, date_str, student_id, course_ids):
    date_obj = datetime.strptime(date_str, "%Y-%m-%d")
    enrollment_courses = []
    for cid in course_ids:
        course = search_course_by_id(cid)
        if course:
            enrollment_courses.append(course)
    enrollment = {
        "id": enrollment_id,
        "date": date_obj.strftime("%Y-%m-%d"),
        "student_id": student_id,
        "courses": enrollment_courses
    }
    enrollments.append(enrollment)
    print(f"Enrollment ID {enrollment_id} added for student ID {student_id}.")

# Helper function to find course by ID
def search_course_by_id(course_id):
    for c in courses:
        if c["id"] == course_id:
            return c
    return None

# Function to remove a course from a student's enrollment
def remove_course_from_enrollment(enrollment_id, course_id):
    enrollment = search_enrollment_by_id(enrollment_id)
    if enrollment:
        enrollment["courses"] = [c for c in enrollment["courses"] if c["id"] != course_id]
        print(f"Course ID {course_id} removed from enrollment ID {enrollment_id}.")
    else:
        print("Enrollment not found.")

# Function to display a student's enrollment
def show_enrollment(enrollment_id):
    enrollment = search_enrollment_by_id(enrollment_id)
    if enrollment:
        print(f"Enrollment ID: {enrollment['id']}")
        print(f"Student ID: {enrollment['student_id']}")
        print(f"Date: {enrollment['date']}")
        print("Courses:")
        for c in enrollment["courses"]:
            print(f"- {c['title']} ({c['category']}, {c['duration']} hours)")
        print(f"Total Courses: {len(enrollment['courses'])}")
    else:
        print("Enrollment not found.")

# Function to calculate total number of courses a student is enrolled in
def total_courses_for_student(student_id):
    total = 0
    for e in enrollments:
        if e["student_id"] == student_id:
            total += len(e["courses"])
    print(f"Student ID {student_id} is enrolled in {total} course(s).")
    return total

# Function to remove an enrollment
def remove_enrollment(enrollment_id):
    global enrollments
    enrollments = [e for e in enrollments if e["id"] != enrollment_id]
    print(f"Enrollment ID {enrollment_id} removed.")

# Function to display all enrollments
def display_all_enrollments():
    if not enrollments:
        print("No enrollments yet.")
    for e in enrollments:
        show_enrollment(e["id"])
        print("-" * 40)

# Function to return total number of students enrolled in courses
def total_students_enrolled():
    students = set(e["student_id"] for e in enrollments)
    print(f"Total students enrolled: {len(students)}")
    return len(students)

# Helper to search enrollment by ID
def search_enrollment_by_id(enrollment_id):
    for e in enrollments:
        if e["id"] == enrollment_id:
            return e
    return None

# -------------------------
# 4. Menu
# -------------------------
def menu():
    while True:
        print("\n--- School Courses & Enrollments Management ---")
        print("1. Add Course")
        print("2. Remove Course")
        print("3. Show Course")
        print("4. Display All Courses")
        print("5. Search Course by Title")
        print("6. Search Course by Substring")
        print("7. Add Enrollment")
        print("8. Remove Enrollment")
        print("9. Remove Course from Enrollment")
        print("10. Show Enrollment")
        print("11. Total Courses for Student")
        print("12. Display All Enrollments")
        print("13. Total Students Enrolled")
        print("0. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            cid = input("Course ID: ")
            title = input("Title: ")
            duration = float(input("Duration (hours): "))
            category = input(f"Category {course_categories}: ")
            add_course(cid, title, duration, category)
        elif choice == "2":
            cid = input("Course ID to remove: ")
            remove_course(cid)
        elif choice == "3":
            cid = input("Course ID to show: ")
            show_course(cid)
        elif choice == "4":
            display_courses()
        elif choice == "5":
            title = input("Title to search: ")
            c = search_course_by_title(title)
            if c: print(c)
        elif choice == "6":
            substr = input("Substring to search: ")
            results = search_course_by_substring(substr)
            for c in results:
                print(c)
        elif choice == "7":
            eid = input("Enrollment ID: ")
            date = input("Date (YYYY-MM-DD): ")
            student_id = input("Student ID: ")
            course_ids = input("Course IDs (comma-separated): ").split(",")
            add_enrollment(eid, date, student_id, [c.strip() for c in course_ids])
        elif choice == "8":
            eid = input("Enrollment ID to remove: ")
            remove_enrollment(eid)
        elif choice == "9":
            eid = input("Enrollment ID: ")
            cid = input("Course ID to remove: ")
            remove_course_from_enrollment(eid, cid)
        elif choice == "10":
            eid = input("Enrollment ID to show: ")
            show_enrollment(eid)
        elif choice == "11":
            student_id = input("Student ID: ")
            total_courses_for_student(student_id)
        elif choice == "12":
            display_all_enrollments()
        elif choice == "13":
            total_students_enrolled()
        elif choice == "0":
            print("Exiting...")
            break
        else:
            print("Invalid choice. Try again.")

# Run menu
if __name__ == "__main__":
    menu()
