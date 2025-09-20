from flask import Blueprint, request, jsonify
from app.services.student_service import StudentService
from app.utils.helpers import validate_required_fields

students_bp = Blueprint('students', __name__)

@students_bp.route('/students', methods=['GET'])
def get_students():
    try:
        students = StudentService.get_all_students()
        return jsonify([student.to_dict() for student in students])
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@students_bp.route('/students/<int:student_id>', methods=['GET'])
def get_student(student_id):
    try:
        student = StudentService.get_student_by_id(student_id)
        return jsonify(student.to_dict())
    except Exception as e:
        return jsonify({'error': str(e)}), 404

@students_bp.route('/students', methods=['POST'])
def create_student():
    try:
        data = request.get_json()
        validate_required_fields(data, ['name', 'email', 'phone'])
        
        student = StudentService.create_student(data)
        return jsonify(student.to_dict()), 201
    except ValueError as e:
        return jsonify({'error': str(e)}), 400
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@students_bp.route('/students/<int:student_id>', methods=['PUT'])
def update_student(student_id):
    try:
        data = request.get_json()
        student = StudentService.update_student(student_id, data)
        return jsonify(student.to_dict())
    except Exception as e:
        return jsonify({'error': str(e)}), 404

@students_bp.route('/students/<int:student_id>', methods=['DELETE'])
def delete_student(student_id):
    try:
        StudentService.delete_student(student_id)
        return jsonify({'message': 'Student deleted successfully'})
    except Exception as e:
        return jsonify({'error': str(e)}), 404

@students_bp.route('/students/<int:student_id>/highest-status', methods=['GET'])
def get_highest_status(student_id):
    try:
        highest_status, highest_intake = StudentService.calculate_highest_status(student_id)
        return jsonify({
            'highest_status': highest_status,
            'highest_intake': highest_intake
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 404