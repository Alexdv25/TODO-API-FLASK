from flask import jsonify, request, Blueprint
from werkzeug.exceptions import NotFound, BadRequest
from models import create_task
from db import get_collection
from bson import ObjectId
from bson.errors import InvalidId

tasks_bp = Blueprint("tasks", __name__)

def serialize(task):
    task["_id"] = str(task["_id"])
    return task


@tasks_bp.route('/tasks', methods=['GET'])
def get_tasks():
    col = get_collection("tasks") # שליפת האוסף של המשימות הפעילות
    data = col.find({"is_completed": False})
    task_list = [serialize(task) for task in data]
    return jsonify(task_list)

@tasks_bp.route('/tasks/completed', methods=['GET'])
def get_completed_tasks():
    # שליפת משימות מהאוסף הכללי שבהן הסטטוס הוא "הושלם"
    col = get_collection("tasks")
    data = col.find({"is_completed": True})
    task_list = [serialize(task) for task in data]
    return jsonify(task_list)

@tasks_bp.route('/tasks/all', methods=['GET'])
def get_all_tasks():
    """
    Retrieves all tasks, both active and completed, from the database.
    """
    # עכשיו כל המשימות נמצאות במקום אחד, פשוט שולפים הכל
    col = get_collection("tasks")
    data = col.find()
    all_tasks = [serialize(task) for task in data]
    return jsonify(all_tasks)

@tasks_bp.route('/tasks/<task_id>', methods=['GET'])
def get_task(task_id):
    col = get_collection("tasks")
    try:
        task = col.find_one({"_id": ObjectId(task_id)})
    except InvalidId:
        raise BadRequest(f"Invalid ID format: {task_id}")
    
    if not task: # חיפוש פשוט באוסף יחיד
        raise NotFound(f"Task with ID {task_id} not found")
    return serialize(task)

@tasks_bp.route('/tasks', methods=['POST'])
def create_task_route():
    if not request.is_json:
        raise BadRequest("Request body must be JSON")

    data = request.get_json()

    if 'title' not in data: # וידוא קיום שדה כותרת
        raise BadRequest("Missing required field: 'title'")
    
    if not data["title"].strip():
        raise BadRequest("title must not be empty")

    # Ensure we use the model to set is_completed to False
    new_task = create_task(data)
    col = get_collection("tasks")
    col.insert_one(new_task) # שמירה במסד הנתונים

    return jsonify(serialize(new_task)), 201

@tasks_bp.route('/tasks/<task_id>', methods=['PUT'])
def update_task(task_id):
    if not request.is_json:
        raise BadRequest("Request body must be JSON")
    
    col = get_collection("tasks")
    data = request.get_json()
    
    data.pop("_id", None) # הסרת ה-ID מהנתונים לעדכון כדי למנוע שגיאת MongoDB
    
    try:
        # עדכון ישיר באוסף היחיד - השדה is_completed יתעדכן כאן במידה ונשלח
        updated_task = col.find_one_and_update(
            {"_id": ObjectId(task_id)},
            {"$set": data},
            return_document=True
        )
    except InvalidId:
        raise BadRequest(f"Invalid ID format: {task_id}")
    
    if not updated_task:
        raise NotFound(f"Cannot update: Task {task_id} not found")

    return jsonify(serialize(updated_task))

@tasks_bp.route('/tasks/<task_id>', methods=['DELETE'])
def delete_task(task_id):
    # מחיקה פשוטה מאוסף יחיד
    col = get_collection("tasks")
    try:
        result = col.delete_one({"_id": ObjectId(task_id)})
    except InvalidId:
        raise BadRequest(f"Invalid ID format: {task_id}")

    if result.deleted_count == 0:
        raise NotFound(f"Cannot delete: Task {task_id} not found")

    return jsonify({"message": "Task deleted successfully"}), 200
