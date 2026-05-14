# ==================================================
# STUDENT GRADE CALCULATOR
# Week 2 Project - Control Flow & Data Structures
# ==================================================

# Function to calculate grade
def calculate_grade(average):

    if average >= 90:
        return 'A', 'Excellent! Keep up the great work!'

    elif average >= 80:
        return 'B', 'Very Good! You are doing well.'

    elif average >= 70:
        return 'C', 'Good. Room for improvement.'

    elif average >= 60:
        return 'D', 'Needs Improvement. Please study more.'

    else:
        return 'F', 'Failed. Please seek help from teacher.'


# Function to validate marks input
def get_valid_marks(subject):

    while True:

        try:
            marks = float(input(f"Enter {subject} marks (0-100): "))

            if 0 <= marks <= 100:
                return marks

            else:
                print("Marks must be between 0 and 100!")

        except ValueError:
            print("Invalid input! Please enter numbers only.")


# Main Program
def main():

    print("=" * 55)
    print("          STUDENT GRADE CALCULATOR")
    print("=" * 55)

    # ==========================================
    # Get number of students
    # ==========================================

    while True:

        try:
            num_students = int(input("Enter number of students: "))

            if num_students > 0:
                break

            else:
                print("Please enter a positive number!")

        except ValueError:
            print("Invalid input! Enter whole number only.")

    # ==========================================
    # Lists to store data
    # ==========================================

    student_names = []
    student_marks = []
    student_results = []

    # ==========================================
    # Input student data
    # ==========================================

    for i in range(num_students):

        print(f"\n========== STUDENT {i + 1} ==========")

        # Student Name
        while True:

            name = input("Enter student name: ")

            if name.strip() != "":
                break

            else:
                print("Name cannot be empty!")

        # Get subject marks
        math = get_valid_marks("Math")
        science = get_valid_marks("Science")
        english = get_valid_marks("English")

        # Store marks
        student_names.append(name)

        student_marks.append([math, science, english])

        # Calculate average
        average = (math + science + english) / 3

        # Calculate grade
        grade, comment = calculate_grade(average)

        # Store results
        student_results.append({
            "average": average,
            "grade": grade,
            "comment": comment
        })

    # ==========================================
    # Display Results
    # ==========================================

    print("\n")
    print("=" * 75)
    print("                         RESULTS SUMMARY")
    print("=" * 75)

    print(f"{'Name':<20} {'Average':<10} {'Grade':<10} {'Comment'}")

    print("-" * 75)

    for i in range(num_students):

        name = student_names[i]

        average = student_results[i]["average"]

        grade = student_results[i]["grade"]

        comment = student_results[i]["comment"]

        print(f"{name:<20} {average:<10.1f} {grade:<10} {comment}")

    # ==========================================
    # Calculate Statistics
    # ==========================================

    averages = []

    for result in student_results:
        averages.append(result["average"])

    class_average = sum(averages) / len(averages)

    highest_average = max(averages)

    lowest_average = min(averages)

    highest_index = averages.index(highest_average)

    lowest_index = averages.index(lowest_average)

    # ==========================================
    # Display Statistics
    # ==========================================

    print("\n")
    print("=" * 55)
    print("              CLASS STATISTICS")
    print("=" * 55)

    print(f"Total Students : {num_students}")

    print(f"Class Average  : {class_average:.1f}")

    print(f"Highest Average: {highest_average:.1f} ({student_names[highest_index]})")

    print(f"Lowest Average : {lowest_average:.1f} ({student_names[lowest_index]})")

    # ==========================================
    # Search Student Feature
    # ==========================================

    print("\n")
    search_name = input("Enter student name to search: ")

    if search_name in student_names:

        index = student_names.index(search_name)

        print("\nStudent Found!")

        print(f"Name    : {student_names[index]}")

        print(f"Average : {student_results[index]['average']:.1f}")

        print(f"Grade   : {student_results[index]['grade']}")

        print(f"Comment : {student_results[index]['comment']}")

    else:
        print("Student not found!")

    # ==========================================
    # Save Results to File
    # ==========================================

    file = open("results_sample.txt", "w")

    file.write("STUDENT RESULTS\n")
    file.write("=" * 50 + "\n")

    for i in range(num_students):

        file.write(
            f"Name: {student_names[i]}\n"
            f"Average: {student_results[i]['average']:.1f}\n"
            f"Grade: {student_results[i]['grade']}\n"
            f"Comment: {student_results[i]['comment']}\n"
            f"{'-' * 50}\n"
        )

    file.close()

    print("\nResults saved successfully in results_sample.txt")

    print("\n")
    print("=" * 55)
    print(" Thank You For Using Grade Calculator ")
    print("=" * 55)


# ==========================================
# Run Program
# ==========================================

if __name__ == "__main__":
    main()