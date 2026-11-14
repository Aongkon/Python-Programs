from school import School

import random
class Person:
    def __init__(self, name):
        self.name = name

class Teacher(Person):
    def __init__(self, name):
        super().__init__(name)

    def teach(self):
        pass

    def evaluate_exam(self):
        return random.randint(1, 100)

class Student(Person):
    def __init__(self, name, classroom):
        super().__init__(name)
        self.classroom = classroom
        self.marks = {} # {"english": 67, 'bangla': 89}
        self.subject_grade = {} # {"ict" : "A"}
        self.total_grade = None 

    def calculate_final_grade(self):
        sum = 0
        for grade in self.subject_grade.values():
            point = School.grade_to_value(grade)
            sum += point
            if sum == 0:
                gpa = 0.00
                grade = "F"
            else:
                gpa = sum / len(self.subject_grade)
                self.total_grade = School.value_to_grade(gpa)
                print(f'{self.name} final grade is: {self.total_grade}, with gpa: {gpa}')



    @property
    def id(self):   # getter ekhan theke id return paro
        return self.__id
    
    @id.setter  # eta set kortase
    def id(self, value):
        self.__id = value

