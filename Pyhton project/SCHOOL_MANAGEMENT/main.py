from school import School
from classroom import ClassRoom
from person import Teacher, Student
from subject import Subject

#############

school = School("CHS", "Cawrasta")

# adding classroom
eight = ClassRoom("Eight")
nine = ClassRoom("Nine")
ten = ClassRoom("Ten")


school.add_classroom(eight)
school.add_classroom(nine)
school.add_classroom(ten)

# adding student
robi = Student("Robi", nine)  # classroom er object amara ekhane dhokaia ditasi bro
shomi = Student("Shomi", eight)
hasib = Student("Hasib", ten)
jahid = Student("Jahid", nine)

# student admission
school.student_admission(robi)
school.student_admission(shomi)
school.student_admission(hasib)
school.student_admission(jahid)


# adding teacher 
riajul = Teacher("Riajul")
motiur = Teacher("Motiur")
habib = Teacher("Habib")

# adding subject
english = Subject("English", riajul)
chemistry = Subject("Chemistry", motiur)
biology = Subject("Biology", habib)


eight.add_subject(english)
eight.add_subject(chemistry)
eight.add_subject(biology)

nine.add_subject(english)
nine.add_subject(chemistry)
nine.add_subject(biology)

ten.add_subject(english)
ten.add_subject(chemistry)
ten.add_subject(biology)

eight.take_semester_final()
nine.take_semester_final()
ten.take_semester_final()




# school.add_classroom("Eight")
# school.add_classroom("Nine")
# school.add_classroom("Ten")


# school.add_teachers("English", "Riyajul")
# school.add_teachers("Chemistry", "Motiur")
# school.add_teachers("Biology", "Habib")

# robi.classroom