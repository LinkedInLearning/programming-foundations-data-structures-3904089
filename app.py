from flask import Flask, jsonify, request, render_template

app = Flask(__name__)

# TODO: Replace None with a data structure
tasks = []
counter=0
@app.route('/')
def index():
    return render_template('index.html')

# API Endpoint to get all tasks
@app.route('/tasks', methods=['GET'])
def get_tasks():
    if tasks is None:
        return jsonify({'message':'No tasks currently added'})
    else:
        return jsonify(tasks)

# API Endpoint to add a new task
@app.route('/tasks', methods=['POST'])
def add_task():
    task_data = request.json
    global counter
    counter+=1
    if 'task' in task_data:
        # TODO: Create Task from task_data
        # Name of Task lives at task_data['task']
        try:
            new_task={
                'id':counter,
                'name': task_data['task'],
                'completed':False
            }
            tasks.append(new_task)
            
        except Exception as e:
            print(f"Some error occured:{e}")

        # TODO: Add Task to Tasks Data Structure
        
        return jsonify({'message': 'Task added successfully'}), 201
    else:
        return jsonify({'message': 'Task content is required'}), 400

# API Endpoint to delete a task
@app.route('/tasks/<int:task_id>', methods=['DELETE'])
def delete_task(task_id):
    # TODO: Delete task using ID
    task_to_remove=next((task for task in tasks if task['id']==task_id), None)
    if task_to_remove is not None:
        tasks.remove(task_to_remove)
        return jsonify({'message': 'Task deleted successfully'})
    else:
        return jsonify({'message':'Task Not found'}),404

# API Endpoint to toggle task completion
@app.route('/tasks/<int:task_id>', methods=['PUT'])
def toggle_task(task_id):
    task=next((task for task in tasks if task["id"]==task_id),None)
    # TODO: Find Task to Toggle
    if task:
        # TODO: Toggle Whether Task is Completed
        task['completed'] = not task['completed']
        return jsonify({'message': 'Task status updated successfully'})
    else:
        return jsonify({'message': 'Task not found'}), 404

if __name__ == '__main__':
    app.run(debug=True)