import unittest
import sys
import os
from datetime import datetime

# Add the parent directory to the Python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app import create_app, db
from app.models.student import Student


class StudentTestCase(unittest.TestCase):
    def setUp(self):
        """Set up test database and client"""
        self.app = create_app()
        self.app.config['TESTING'] = True
        self.app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
        self.client = self.app.test_client()

        with self.app.app_context():
            db.create_all()

            # Create a test student
            student = Student(
                name='Test Student',
                email='test@example.com',
                phone='123-456-7890'
            )
            db.session.add(student)
            db.session.commit()
            self.student_id = student.id

    def tearDown(self):
        """Clean up after tests"""
        with self.app.app_context():
            db.drop_all()

    def test_get_all_students(self):
        """Test getting all students"""
        response = self.client.get('/students')
        self.assertEqual(response.status_code, 200)
        self.assertIsInstance(response.json, list)
        self.assertGreater(len(response.json), 0)

    def test_get_student(self):
        """Test getting a specific student"""
        response = self.client.get(f'/students/{self.student_id}')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json['name'], 'Test Student')
        self.assertIn('created_at', response.json)
        self.assertIn('updated_at', response.json)

    def test_create_student(self):
        """Test creating a new student"""
        data = {
            'name': 'New Student',
            'email': 'new@example.com',
            'phone': '987-654-3210'
        }
        response = self.client.post('/students', json=data)
        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.json['name'], 'New Student')
        self.assertEqual(response.json['email'], 'new@example.com')
        self.assertEqual(response.json['phone'], '987-654-3210')
        self.assertIsNone(response.json['highest_status'])
        self.assertIsNone(response.json['highest_intake'])

    def test_update_student(self):
        """Test updating a student"""
        data = {
            'name': 'Updated Student',
            'email': 'updated@example.com',
            'phone': '555-555-5555'
        }
        response = self.client.put(f'/students/{self.student_id}', json=data)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json['name'], 'Updated Student')
        self.assertEqual(response.json['email'], 'updated@example.com')
        self.assertEqual(response.json['phone'], '555-555-5555')

    def test_delete_student(self):
        """Test deleting a student"""
        response = self.client.delete(f'/students/{self.student_id}')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json['message'], "Student deleted successfully")

        # Verify student is deleted
        response = self.client.get(f'/students/{self.student_id}')
        self.assertEqual(response.status_code, 404)

    def test_get_highest_status(self):
        """Test getting highest status for a student"""
        response = self.client.get(f'/students/{self.student_id}/highest-status')
        self.assertEqual(response.status_code, 200)
        self.assertIn('highest_status', response.json)
        self.assertIn('highest_intake', response.json)


if __name__ == '__main__':
    unittest.main()
