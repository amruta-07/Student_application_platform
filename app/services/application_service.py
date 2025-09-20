from app import db
from app.models.application import Application
from app.services.student_service import StudentService

class ApplicationService:
    @staticmethod
    def get_all_applications():
        return Application.query.all()
    
    @staticmethod
    def get_application_by_id(application_id):
        return Application.query.get_or_404(application_id)
    
    @staticmethod
    def get_student_applications(student_id):
        return Application.query.filter_by(student_id=student_id).all()
    
    @staticmethod
    def create_application(student_id, data):
        application = Application(
            student_id=student_id,
            university_name=data['university_name'],
            program_name=data['program_name'],
            intake=data['intake'],
            status=data['status']
        )
        db.session.add(application)
        db.session.commit()
        
        # Update student's highest status and intake
        StudentService.update_student_highest_fields(student_id)
        
        return application
    
    @staticmethod
    def update_application(application_id, data):
        application = Application.query.get_or_404(application_id)
        for key, value in data.items():
            if hasattr(application, key):
                setattr(application, key, value)
        db.session.commit()
        
        # Update student's highest status and intake
        StudentService.update_student_highest_fields(application.student_id)
        
        return application
    
    @staticmethod
    def delete_application(application_id):
        application = Application.query.get_or_404(application_id)
        student_id = application.student_id
        db.session.delete(application)
        db.session.commit()
        
        # Update student's highest status and intake
        StudentService.update_student_highest_fields(student_id)