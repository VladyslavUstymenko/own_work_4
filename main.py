from student import Student
from success import Success
from desired_success import DesiredSuccess
from student_data import StudentData
from database import DatabaseManager

student = Student("Устименко Владислав Максимович", "ІСД-32", "2006-10-24")
real_success = Success(["Спеціалізоване програмування", "ОБДЗ"], [85, 90])
desired_success = DesiredSuccess(["Спеціалізоване програмування", "ОБДЗ"], [95, 100])
data = StudentData(student, real_success, desired_success)

data.show_info()

db = DatabaseManager()
db.create_table()
db.insert_student(
    student.get_pib(),
    student.get_group_number(),
    student.get_birth_date(),
    real_success.average_score(),
    desired_success.average_score()
)