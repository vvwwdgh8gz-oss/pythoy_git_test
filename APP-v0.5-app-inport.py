from APP_v5_class_object import Student

student1 = Student("David", "Math", 42, 4.5, False)
print(student1)
print(student1.name)
print(student1.age)

student2 = Student("Jessica", "English", 32, 4.0, True)
print(student2.name)
print(student2.age)
print(student2.is_on_probation)
print(student2.gpa)

print(student1.is_on_hornor_roll())
print(student2.is_on_hornor_roll())