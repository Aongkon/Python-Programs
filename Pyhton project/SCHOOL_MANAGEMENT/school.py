

class School:
    def __init__(self, name, address):
        self.name = name
        self.address = address
        self.teachers = {} # {"bangla": "roton bisshas"}
        self.classrooms = {} # {"eigHt": "jamil"}
    def add_classroom(self, classroom):  
        self.classrooms[classroom.name] = classroom  # classroom eta ekta object and etar moddhe std or sub ache

    def add_teachers(self, subject, teacher):
        self.teachers[subject] = teacher

    def student_admission(self, student):
        classname = student.classroom # classroom ta ashole student class er attribute 
        # abar ey classroom tai moloto ekta class jar moddhe students, subjects egolo ache
        classname.add_student(student)

    @staticmethod
    def calculate_grade(marks):
        if marks >= 80 and marks <= 100:
            return "A+"
        elif marks >= 70 and marks <= 79:
            return "A"
        elif marks >= 60 and marks <= 69:
            return "A-"
        elif marks >= 50 and marks <= 59:
            return "B"
        elif marks >= 50 and marks <= 59:
            return "C"
        elif marks >= 40 and marks <= 49:
            return "D"
        else:
            return "F"
        
    @staticmethod
    def grade_to_value(grade):
        grade_map = {
            "A+" : 5.00,
            "A" : 4.00,
            "A-" : 3.50,
            "B" : 3.00,
            "C" : 2.50,
            "D" : 2.00,
            "F" : 0.00
        }
        return grade_map[grade]
    
    @staticmethod
    def value_to_grade(value):
        if value >= 5.00:
            return "A+"
        elif value >= 4.00 and value < 5.00:
            return "A"
        elif value >= 3.50 and value < 4.00:
            return "A-"
        elif value >= 3.00 and value < 3.50:
            return "B"
        elif value >= 2.50 and value < 3.00:
            return "C"
        elif value >= 2.00 and value < 2.50:
            return "D"
        else:
            return "F"
        
    def __repr__(self):
        # All class room
        for key in self.classrooms.keys():
            print(key)
        # All student
        print("All Student")
        result = ' '
        for key, value in self.classrooms.items():
            result += f"---------{key.upper()} Classroom Students\n"
            for student in value.students:
                result += f"{student.name}\n"
        print(result)

        # All Subjects
        subject = ' '
        for key, value in self.classrooms.items():
            subject += f'-------{key.upper()} Classroom Subject\n'
            for sub in value.subjects:
                subject += f'{sub.name}\n'
        print(subject)

        # All Student Results
        for value in self.classrooms.values():
            for student in value.students:
                for sub_name, mark in student.marks.items():
                    print(f"{student.name} => {sub_name} => {mark} => {student.subject_grad[sub_name]}")
                print(student.calculate_final_grad())
            return " "
            




