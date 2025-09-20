from app import db
from app.models.student import Student
from app.models.application import Application
from app.utils.helpers import parse_intake_date

class StudentService:
    @staticmethod
    def get_all_students():
        return Student.query.all()
    
    @staticmethod
    def get_student_by_id(student_id):
        return Student.query.get_or_404(student_id)
    
    @staticmethod
    def create_student(data):
        student = Student(
            name=data['name'],
            email=data['email'],
            phone=data['phone']
        )
        db.session.add(student)
        db.session.commit()
        return student
    
    @staticmethod
    def update_student(student_id, data):
        student = Student.query.get_or_404(student_id)
        for key, value in data.items():
            if hasattr(student, key):
                setattr(student, key, value)
        db.session.commit()
        return student
    
    @staticmethod
    def delete_student(student_id):
        student = Student.query.get_or_404(student_id)
        db.session.delete(student)
        db.session.commit()
    
    @staticmethod
    def calculate_highest_status(student_id):
        student = Student.query.get_or_404(student_id)
        applications = student.applications
        
        if not applications:
            return None, None
        
        # Find application with highest status weight
        highest_app = None
        for app in applications:
            if app.status != 'Dropped':
                if highest_app is None or app.get_status_weight() > highest_app.get_status_weight():
                    highest_app = app
                elif app.get_status_weight() == highest_app.get_status_weight():
                    # If same status, compare intake dates
                    current_intake = parse_intake_date(app.intake)
                    highest_intake = parse_intake_date(highest_app.intake)
                    if current_intake and highest_intake and current_intake < highest_intake:
                        highest_app = app
        
        if highest_app:
            return highest_app.status, highest_app.intake
        return None, None
    
    @staticmethod
    def update_student_highest_fields(student_id):
        highest_status, highest_intake = StudentService.calculate_highest_status(student_id)
        student = Student.query.get_or_404(student_id)
        student.highest_status = highest_status
        student.highest_intake = highest_intake
        db.session.commit()
        return student