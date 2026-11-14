from school import School
class Subject:
    def __init__(self, name, teacher):
        self.name = name
        self.teacher = teacher
        self.max_marks = 100
        self.pass_marks = 40

    def exam(self, students): # students eta porata ekta list astase
        for student in students:
            mark = self.teacher.evaluate_exam()
            student.marks[self.name] = mark  # student.marks eta student class er ekta dictionary
            student.subject_grade[self.name] = School.calculate_grade(mark)
