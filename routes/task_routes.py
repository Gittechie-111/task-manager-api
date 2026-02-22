from flask import Blueprint, request, jsonify
from models.task import Task
from database import get_db  # ← ADD THIS LINE!
#ROUTES Connect requests to the right function
# Create blueprint for task routes (all URLs start with /api/tasks)
#It allows you to group related routes, templates, and static files into reusable components.

# 1. Create blueprint instance
task_bp = Blueprint('tasks', __name__, url_prefix='/api/tasks')
# 2. Define routes (handlers)
@task_bp.route('/', methods=['GET'])
def get_tasks():
    """GET /api/tasks - Return all tasks"""
    tasks = Task.get_all()
    return jsonify(tasks) #turns the list into nice JSON format

@task_bp.route('/<int:task_id>', methods=['GET'])
def get_task(task_id):
    """GET /api/tasks/5 - Return task with ID 5"""
    task = Task.get_by_id(task_id)
    if task:
        return jsonify(task)
    return jsonify({"error": "Task not found"}), 404

@task_bp.route('/', methods=['POST'])
def create_task():
    """POST /api/tasks - Create new task"""
    data = request.get_json()  # Get JSON data from request body(Reads the data sent in the request body)
    task = Task.create( 
        title=data['title'], #Gets the title (required)
        description=data.get('description', '') #Gets description OR uses empty string if not provided
    )
    return jsonify(task), 201 #created successfully

@task_bp.route('/<int:task_id>', methods=['PUT'])
def update_task(task_id):
    """PUT /api/tasks/5 - Update task with ID 5"""
    print("="*50)
    print(f"🔍 ROUTE: update_task called with task_id: {task_id} (type: {type(task_id)})")
    
    data = request.get_json()
    print(f"📦 ROUTE: Data received: {data}")
    
    print(f"🔄 ROUTE: Calling Task.update({task_id}, {data})")
    task = Task.update(task_id, data)
    print(f"✅ ROUTE: Task.update returned: {task}")
    
    if task:
        print(f"✅ ROUTE: Success! Returning task")
        return jsonify(task)
    
    print(f"❌ ROUTE: Task {task_id} not found after update")
    return jsonify({"error": "Task not found"}), 404

@task_bp.route('/<int:task_id>', methods=['DELETE'])
def delete_task(task_id):
    """DELETE /api/tasks/5 - Delete task with ID 5"""
    task = Task.delete(task_id)
    if task:
        return jsonify({"message": "Task deleted"})
    return jsonify({"error": "Task not found"}), 404

@task_bp.route('/debug/<int:task_id>', methods=['GET'])
def debug_task(task_id):
    """Debug endpoint to check task existence"""
    # Try using your model
    task = Task.get_by_id(task_id)
        

    return jsonify ({
        'task_id': task_id,
        'exists': task is not None,
        'task_data': task,
        'message': 'Using model only - no direct connection'
    })
    
# task_bp = Blueprint('tasks', __name__, url_prefix='/api/tasks')

# @task_bp.route('/', methods=['GET'])
# def get_tasks():
#     tasks = Task.get_all()
#     return jsonify(tasks)

# @task_bp.route('/<int:task_id>', methods=['GET'])
# def get_task(task_id):
#     task = Task.get_by_id(task_id)
#     if task:
#         return jsonify(task)
#     return jsonify({"error": "Task not found"}), 404

# @task_bp.route('/', methods=['POST'])
# def create_task():
#     data = request.get_json()
#     task = Task.create(
#         title = data['title'],
#         description = data.get('description', ' ')
#     )
#     return jsonify(task)

# @task_bp.route('/<int:task_id>', methods=['PUT'])
# def update_task(task_id):
#     data = request.get_json()
#     task = Task.update(task_id, data)
#     if task:
#         return jsonify(task)
#     return jsonify({"error": "Task not found"})

# @task_bp.route('/<int:task_id>', methods=['DELETE'])
# def delete_task(task_id):
#     task = Task.delete(task_id)
#     if task:
#         return jsonify(task)
#     return jsonify({"error": "Task not found"})

















