from flask import Blueprint, request, jsonify
from app.services.application_service import ApplicationService
from app.utils.helpers import validate_required_fields

applications_bp = Blueprint('applications', __name__)

@applications_bp.route('/applications', methods=['GET'])
def get_applications():
    try:
        applications = ApplicationService.get_all_applications()
        return jsonify([app.to_dict() for app in applications])
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@applications_bp.route('/applications/<int:application_id>', methods=['GET'])
def get_application(application_id):
    try:
        application = ApplicationService.get_application_by_id(application_id)
        return jsonify(application.to_dict())
    except Exception as e:
        return jsonify({'error': str(e)}), 404

@applications_bp.route('/students/<int:student_id>/applications', methods=['GET'])
def get_student_applications(student_id):
    try:
        applications = ApplicationService.get_student_applications(student_id)
        return jsonify([app.to_dict() for app in applications])
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@applications_bp.route('/students/<int:student_id>/applications', methods=['POST'])
def create_application(student_id):
    try:
        data = request.get_json()
        validate_required_fields(data, ['university_name', 'program_name', 'intake', 'status'])
        
        application = ApplicationService.create_application(student_id, data)
        return jsonify(application.to_dict()), 201
    except ValueError as e:
        return jsonify({'error': str(e)}), 400
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@applications_bp.route('/applications/<int:application_id>', methods=['PUT'])
def update_application(application_id):
    try:
        data = request.get_json()
        application = ApplicationService.update_application(application_id, data)
        return jsonify(application.to_dict())
    except Exception as e:
        return jsonify({'error': str(e)}), 404

@applications_bp.route('/applications/<int:application_id>', methods=['DELETE'])
def delete_application(application_id):
    try:
        ApplicationService.delete_application(application_id)
        return jsonify({'message': 'Application deleted successfully'})
    except Exception as e:
        return jsonify({'error': str(e)}), 404