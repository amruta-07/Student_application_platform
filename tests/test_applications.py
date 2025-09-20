import unittest
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app import create_app, db
from app.models.application import Application  # assuming you have models.py
from app.models.student import Student 
class ApplicationTestCase(unittest.TestCase):
    def setUp(self):
        """Set up test database and client"""
        self.app = create_app()
        self.app.config['TESTING'] = True
        self.app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'

        self.client = self.app.test_client()

        with self.app.app_context():
            db.create_all()

            # Create test student
            student = Student(name='Test Student', email='test@example.com', phone='123-456-7890')
            db.session.add(student)
            db.session.commit()
            self.student_id = student.id

            # Create test application
            application = Application(
                student_id=self.student_id,
                university_name='Test University',
                program_name='Computer Science',
                intake='Jan 2026',
                status='Building Application'
            )
            db.session.add(application)
            db.session.commit()
            self.application_id = application.id

    def tearDown(self):
        with self.app.app_context():
            db.drop_all()

    def test_get_student_applications(self):
        response = self.client.get(f'/students/{self.student_id}/applications')
        self.assertEqual(response.status_code, 200)
        self.assertIsInstance(response.json, list)

    def test_create_application(self):
        data = {
            'university_name': 'New University',
            'program_name': 'Engineering',
            'intake': 'Feb 2026',
            'status': 'Application Submitted to University'
        }
        response = self.client.post(f'/students/{self.student_id}/applications', json=data)
        self.assertEqual(response.status_code, 201)

if __name__ == '__main__':
    unittest.main()
