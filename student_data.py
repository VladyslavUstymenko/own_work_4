from student import Student
from success import Success
from desired_success import DesiredSuccess

class StudentData:
    def __init__(self, student, real_success, desired_success):
        self.student = student
        self.real_success = real_success
        self.desired_success = desired_success

    def show_info(self):
        print(f"Студент: {self.student.get_pib()}")
        print(f"Група: {self.student.get_group_number()}")
        print(f"Реальний середній бал: {self.real_success.average_score():.2f}")
        print(f"Бажаний середній бал: {self.desired_success.average_score():.2f}")