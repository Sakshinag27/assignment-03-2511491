# Assignment — Part 1: Python Basics & Control Flow
# Task 1 — Data Parsing & Profile Cleaning

raw_students = [
    {"name": "  ayesha SHARMA  ", "roll": "101", "marks_str": "88, 72, 95, 60, 78"},
    {"name": "ROHIT verma",       "roll": "102", "marks_str": "55, 68, 49, 72, 61"},
    {"name": "  Priya Nair  ",    "roll": "103", "marks_str": "91, 85, 88, 94, 79"},
    {"name": "karan MEHTA",       "roll": "104", "marks_str": "40, 55, 38, 62, 50"},
    {"name": " Sneha pillai ",    "roll": "105", "marks_str": "75, 80, 70, 68, 85"},
]

cleaned_students = []

for student in raw_students:
    # 1.1 Removal of white/trailing spaces and converted to Title case
    name = student["name"].strip().title()

    # 1.2 Convert roll to int
    roll = int(student["roll"])

    # 1.3 Convert marks_str to integer and creating a marks list
    marks = list(map(int, student["marks_str"].split(", ")))

    # 2.0 validate name
    is_valid = all(word.isalpha() for word in name.split())

    if is_valid:
        print("✓ Valid name: ", name)
    else:
        print("✗ Invalid name: "), name

    # Store Cleaned Data
    cleaned_students.append({
        "name": name,
        "roll": roll,
        "marks": marks
    })

    # 3.0 Profile Card
    print("=" * 30)
    print(f"Student : {name}")
    print(f"Roll No : {roll}")
    print(f"Marks : {marks}")
    print("=" * 30)

# 4.0 Changes for roll no 103
for student in cleaned_students:
    if student["roll"] == 103:
        print("\nAll Caps + Lower case for roll no 103: ")
        print(student["name"].upper())
        print(student["name"].lower())


# Task 2 — Marks Analysis Using Loops & Conditionals

student_name = "Ayesha Sharma"
subjects     = ["Math", "Physics", "CS", "English", "Chemistry"]
marks        = [88, 72, 95, 60, 78]

# function for getting grades
def grade_received(mark):
    if mark >= 90:
        return "A+"
    elif mark >= 80:
        return "A"
    elif mark >= 70:
        return "B"
    elif mark >= 60:
        return "C"
    else:
        return "F"

print("Student: ", student_name)
print("\nMarks Received: ")

#1.0 Print each subject along side its marks and grade
for i in range(len(subjects)):
    print(subjects[i], " - ", grade_received(marks[i]))

#2.1 Print total marks
print("Total marks received: ", sum(marks))

#2.2 Print Average
print("Average: ", round(sum(marks)/len(marks), 2))

#2.3 Highest Scoring Subject
max_marks = max(marks)
highest_scoring_subject = subjects[marks.index(max_marks)]
print("Highest Scoring Subject: ", highest_scoring_subject, "-", max_marks)

#2.4 Lowest Scoring Subject
min_marks = min(marks)
lowest_scoring_subject = subjects[marks.index(min_marks)]
print("Lowest Scoring Subject: ", lowest_scoring_subject, "-", min_marks)

#3.0 Simulate a marks-entry system that allows adding new subjects
new_count = 0
while True:
    subject = input("\nEnter subject name (or type 'done' to stop): ")

    if subject.lower() == "done":
        break

    try:
        mark = int(input("Enter marks (0-100): "))

        if 0 <= mark <= 100:
            subjects.append(subject)
            marks.append(mark)
            new_count += 1
        else:
            print("Invalid marks! Must be between 0 and 100.")

    except:
        print("Invalid input! Enter numeric value.")

# Updated Average
print("\nNew Subjects Added: ", new_count)
print("Updated Average: ", round(sum(marks)/len(marks), 2))


# Task 3 — Class Performance Summary

class_data = [
    ("Ayesha Sharma",  [88, 72, 95, 60, 78]),
    ("Rohit Verma",    [55, 68, 49, 72, 61]),
    ("Priya Nair",     [91, 85, 88, 94, 79]),
    ("Karan Mehta",    [40, 55, 38, 62, 50]),
    ("Sneha Pillai",   [75, 80, 70, 68, 85]),
]

#1.0 Average and Status for all students
print("Name\t\t","|","Average\t","|","Status\t")
print("=" *45)

passed_student_count = 0
failed_student_count = 0
topper_name = ""
topper_average = 0
averages = []

for student in class_data:
    name = student[0]
    marks = student[1]
    status = ""

    avg = round(sum(marks)/len(marks), 2)
    averages.append(avg)
    if avg >= 60:
        status = "Pass"
        passed_student_count += 1
    else:
        status = "Fail"
        failed_student_count += 1

    # Topper
    if(avg > topper_average):
        topper_average = avg
        topper_name = name
    
    #2.0 Formatted Class Report
    print(name, "\t", "|", avg, "\t", "|", status)

#3.1 Number of students who passed and who failed
print("Number of students who passed: ", passed_student_count)
print("Number of students who failed: ", failed_student_count)

#3.2 Class Topper
print (topper_name, "-", topper_average)

#3.3 Class average
class_average = round(sum(averages)/len(averages), 2)
print("Class Average: ", class_average)

#Task 4 — String Manipulation Utility

essay = "  python is a versatile language. it supports object oriented, functional, and procedural programming. python is widely used in data science and machine learning.  "

#1 Strip leading and trailing whitespace from essay. Store this as clean_essay
clean_essay = essay.strip()

#2 Convert clean_essay to Title Case and print it.
print(clean_essay.title())

#3 Count how many times the word "python" appears in clean_essay
print(clean_essay.count("python"))

#4 Replace every occurrence of "python" in clean_essay with "Python 🐍"
print(clean_essay.replace("python", "Python 🐍"))

#5 Split clean_essay into individual sentences by splitting on ". "
essay_split_sentences = clean_essay.split(". ")
print(essay_split_sentences)

#6 Separate sentences
for i in range(len(essay_split_sentences)):
    sentence = essay_split_sentences[i].strip()

    if sentence:
        if not sentence.endswith("."):
            sentence += "."

        print(f"{i+1}. {sentence}")