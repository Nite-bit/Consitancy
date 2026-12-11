# Import the Student class
from student import Student

# Create two student objects
student1 = Student()
student2 = Student()

# Add attributes to student1
student1.name = "Nitesh"
student1.grade = "A"

# Add attributes to student2
student2.name = "Rahul"
student2.grade = "B"

# Print student information
print(f"{student1.name} has grade {student1.grade} at {Student.school}")
print(f"{student2.name} has grade {student2.grade} at {Student.school}")