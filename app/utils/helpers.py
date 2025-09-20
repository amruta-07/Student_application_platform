from datetime import datetime

def parse_intake_date(intake_str):
    """Parse intake string like 'Jan 2026' into datetime object"""
    try:
        return datetime.strptime(intake_str, '%b %Y')
    except ValueError:
        return None

def validate_required_fields(data, required_fields):
    """Validate that all required fields are present"""
    missing_fields = [field for field in required_fields if field not in data]
    if missing_fields:
        raise ValueError(f"Missing required fields: {', '.join(missing_fields)}")