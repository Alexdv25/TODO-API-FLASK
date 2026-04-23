from werkzeug.exceptions import NotFound, BadRequest, UnprocessableEntity
from flask import Blueprint, jsonify

errors_bp = Blueprint("errors", __name__)

# טיפול בשגיאת 404 (דף/משאב לא נמצא)
@errors_bp.app_errorhandler(NotFound)
def handle_type_error(e):
    return jsonify({
        "error": str(e)
    }), 404

# טיפול בשגיאת 400 (בקשה לא תקינה מהלקוח)
@errors_bp.app_errorhandler(BadRequest)
def handle_type_error(e):
    return jsonify({
        "error": str(e)
    }), 400
    
# טיפול בשגיאת 422 (ישות שלא ניתן לעבד - למשל נתונים לא תקינים)
@errors_bp.app_errorhandler(UnprocessableEntity)
def handle_type_error(e):
    return jsonify({
        "error": str(e)
    }), 422
    
    