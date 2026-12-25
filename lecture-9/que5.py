# Problem statement:

# Create a class called Student that manages student records.
# Requirements
# 1. Create a class Student.
# 2. Use __init__() to store:
#    - name
#    - marks (list of 3 subject marks)
# 3. Create a method get_average() to calculate average marks.
# 4. Create a method show_details() to display student details.
# 5. Use __gt__() to compare two students based on their average marks.
# 6. Create at least 3 student objects.
# 7. Find and display the student with the highest average.

class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def get_average(self):
        total = sum(self.marks)
        average = total / len(self.marks)
        return average

    def show_details(self):
        print("Name:", self.name)
        print("Marks:", self.marks)
        print("Average:", round(self.get_average(), 2))

    def __gt__(self, other):
        return self.get_average() > other.get_average()


# Creating student objects
s1 = Student("Khushi", [85, 90, 95])
s2 = Student("Rahul", [75, 80, 85])
s3 = Student("Priya", [90, 95, 98])

# Displaying student details
s1.show_details()
print()

s2.show_details()
print()

s3.show_details()
print()

# Finding the student with the highest average
highest = s1

if s2 > highest:
    highest = s2

if s3 > highest:
    highest = s3

print("Student with highest average:")
highest.show_details()