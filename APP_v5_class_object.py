class Student(object):
    def __init__(self, name, major, age, gpa, is_on_probation):
        self.name = name
        self.major = major
        self.age = age
        self.gpa = gpa
        self.is_on_probation = is_on_probation

    def is_on_hornor_roll(self):
        if self.gpa > 4.0:
            return True
        else:
            return False