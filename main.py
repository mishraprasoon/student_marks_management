import csv
import os
import numpy as np

FILE_NAME = "students_marks.csv"
SUBJECTS = ["AI & Data Science", "Python Programming", "Machine Learning"]


# 1. File Handling: Load student records from CSV
def load_students():
    students = []
    if not os.path.exists(FILE_NAME):
        return students
    try:
        with open(FILE_NAME, mode="r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                students.append({
                    "roll_no": row["roll_no"],
                    "name": row["name"],
                    "marks": [float(row["sub1"]), float(row["sub2"]), float(row["sub3"])]
                })
    except Exception as e:
        print(f"Error reading file: {e}")
    return students


# 2. File Handling: Save student records to CSV
def save_students(students):
    try:
        with open(FILE_NAME, mode="w", newline="", encoding="utf-8") as file:
            fieldnames = ["roll_no", "name", "sub1", "sub2", "sub3"]
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            for s in students:
                writer.writerow({
                    "roll_no": s["roll_no"],
                    "name": s["name"],
                    "sub1": s["marks"][0],
                    "sub2": s["marks"][1],
                    "sub3": s["marks"][2]
                })
    except Exception as e:
        print(f"Error saving file: {e}")


# 3. Exception Handling + Data Structures: Add a new student
def add_student(students):
    try:
        roll_no = input("Enter Roll Number: ").strip()
        if any(s["roll_no"] == roll_no for s in students):
            print("Warning: This Roll Number already exists!")
            return

        name = input("Enter Student Name: ").strip()
        marks = []
        for sub in SUBJECTS:
            score = float(input(f"Enter marks for {sub} (0-100): "))
            if score < 0 or score > 100:
                raise ValueError("Marks must be between 0 and 100.")
            marks.append(score)

        student_record = {"roll_no": roll_no, "name": name, "marks": marks}
        students.append(student_record)
        save_students(students)
        print(f"Record for {name} saved successfully!")
    except ValueError as ve:
        print(f"Invalid input: {ve}")


# 4. Load sample data for quick testing
def load_sample_data(students):
    sample = [
        {"roll_no": "101", "name": "Aarav Sharma", "marks": [88.0, 92.0, 85.0]},
        {"roll_no": "102", "name": "Priya Verma", "marks": [76.0, 81.0, 79.0]},
        {"roll_no": "103", "name": "Rohan Gupta", "marks": [95.0, 89.0, 94.0]},
        {"roll_no": "104", "name": "Sneha Tiwari", "marks": [64.0, 70.0, 68.0]},
        {"roll_no": "105", "name": "Vikram Singh", "marks": [82.0, 77.0, 84.0]}
    ]
    students.clear()
    students.extend(sample)
    save_students(students)
    print("Sample data for 5 students loaded and saved successfully!")


# 5. View all students with average and grade
def view_all_students(students):
    if not students:
        print("No records available.")
        return

    print("\n" + "=" * 72)
    print(f"{'Roll':<8}{'Name':<18}{'AI & DS':<10}{'Python':<10}{'ML':<10}{'Avg %':<10}{'Grade'}")
    print("=" * 72)
    for s in students:
        avg = np.mean(s["marks"])
        grade = "A+" if avg >= 90 else "A" if avg >= 80 else "B" if avg >= 70 else "C" if avg >= 60 else "F"
        print(f"{s['roll_no']:<8}{s['name']:<18}{s['marks'][0]:<10.1f}{s['marks'][1]:<10.1f}{s['marks'][2]:<10.1f}{avg:<10.2f}{grade}")
    print("=" * 72)


# 6. NumPy Statistical Analysis
def analyze_marks(students):
    if not students:
        print("No data available for analysis.")
        return

    marks_matrix = np.array([s["marks"] for s in students])
    student_totals = np.sum(marks_matrix, axis=1)
    student_avgs = np.mean(marks_matrix, axis=1)

    topper_idx = np.argmax(student_totals)
    lowest_idx = np.argmin(student_totals)

    print("\n--- NumPy Statistical Analysis Report ---")
    print(f"Total Students       : {len(students)}")
    print(f"Class Mean Percentage: {np.mean(student_avgs):.2f}%")
    print(f"Highest Total Marks  : {student_totals[topper_idx]:.1f}/300 ({students[topper_idx]['name']})")
    print(f"Lowest Total Marks   : {student_totals[lowest_idx]:.1f}/300 ({students[lowest_idx]['name']})")
    print(f"Standard Deviation   : {np.std(student_avgs):.2f}")

    print("\nSubject-wise Average:")
    subject_means = np.mean(marks_matrix, axis=0)
    for idx, sub in enumerate(SUBJECTS):
        print(f"  - {sub}: {subject_means[idx]:.2f}")


# Main Menu
def main():
    students = load_students()
    while True:
        print("\n===== Student Marks Management & Analysis System =====")
        print("1. Load Sample Data (5 Students)")
        print("2. Add New Student Marks")
        print("3. View All Student Records")
        print("4. Perform NumPy Marks Analysis")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ").strip()
        if choice == "1":
            load_sample_data(students)
        elif choice == "2":
            add_student(students)
        elif choice == "3":
            view_all_students(students)
        elif choice == "4":
            analyze_marks(students)
        elif choice == "5":
            print("Exiting program. Goodbye!")
            break
        else:
            print("Please enter a valid choice between 1 and 5.")


if __name__ == "__main__":
    main()