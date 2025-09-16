from flask import Flask, jsonify, request, render_template
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

students = [
    {"id": 1, "name": "Gokul"},
    {"id": 2, "name": "Arun"},
]

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/students', methods=['GET'])
def get_students():
    return jsonify(students)

@app.route('/students/<int:student_id>', methods=['GET'])
def get_student(student_id):
    student = next((s for s in students if s["id"] == student_id), None)
    return jsonify(student) if student else jsonify({"error": "Not found"}), 404

@app.route('/students', methods=['POST'])
def add_student():
    data = request.get_json()
    new_id = max(s["id"] for s in students) + 1
    new_student = {"id": new_id, "name": data["name"]}
    students.append(new_student)
    return jsonify(new_student), 201

if __name__ == '__main__':
    app.run(debug=True)
