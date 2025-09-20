from app import db
from sqlalchemy.orm import relationship

class Application(db.Model):
    __tablename__ = 'applications'
    
    STATUS_WEIGHTS = {
        'Building Application': 1,
        'Application Submitted to University': 2,
        'Offer Received': 3,
        'Offer Accepted by Student': 4,
        'Visa Approved': 5,
        'Dropped': 0
    }
    
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('students.id'), nullable=False)
    university_name = db.Column(db.String(200), nullable=False)
    program_name = db.Column(db.String(200), nullable=False)
    intake = db.Column(db.String(20), nullable=False)  # Format: Jan 2026, Feb 2026, etc.
    status = db.Column(db.String(50), nullable=False)
    created_at = db.Column(db.DateTime, default=db.func.current_timestamp())
    updated_at = db.Column(db.DateTime, default=db.func.current_timestamp(), 
                          onupdate=db.func.current_timestamp())
    
    student = relationship('Student', back_populates='applications')
    
    def to_dict(self):
        return {
            'id': self.id,
            'student_id': self.student_id,
            'university_name': self.university_name,
            'program_name': self.program_name,
            'intake': self.intake,
            'status': self.status,
            'status_weight': self.STATUS_WEIGHTS.get(self.status, 0),
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat()
        }
    
    def get_status_weight(self):
        return self.STATUS_WEIGHTS.get(self.status, 0)