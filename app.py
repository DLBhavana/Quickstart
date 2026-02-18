from flask import Flask, request, jsonify

app = Flask(__name__)

# Sample in-memory data
tasks = [
    {"id": 1, "title": "Learn GitHub Copilot", "completed": False},
    {"id": 2, "title": "Practice Python Backend", "completed": False}
]

@app.route("/tasks", methods=["GET"])
def get_tasks():
    return jsonify(tasks)

@app.route("/tasks", methods=["POST"])
def add_task():
    data = request.get_json()
    new_task = {
        "id": len(tasks) + 1,
        "title": data.get("title"),
        "completed": False
    }
    tasks.append(new_task)
    return jsonify(new_task), 201

@app.route("/tasks/<int:task_id>", methods=["PUT"])
def complete_task(task_id):
    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = True
            return jsonify(task)
    return jsonify({"message": "Task not found"}), 404

if __name__ == "__main__":
    app.run(debug=True)
