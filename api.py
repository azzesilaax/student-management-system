from flask import Flask, jsonify, request
from student_management.models import Student


def create_app():
    app = Flask(__name__)
    students = {}

    def serialize(student):
        return {'student_id': student.student_id, 'name': student.name,
                'email': student.email}

    def valid_details(data):
        return isinstance(data, dict) and all(
            isinstance(data.get(key), str) and data[key].strip()
            for key in ('name', 'email'))

    @app.get('/students')
    def list_students():
        return jsonify([serialize(s) for s in students.values()])

    @app.get('/students/<int:student_id>')
    def get_student(student_id):
        if student_id not in students:
            return jsonify(error='Student not found'), 404
        return jsonify(serialize(students[student_id]))

    @app.post('/students')
    def add_student():
        data = request.get_json(silent=True)
        if not valid_details(data) or type(data.get('student_id')) is not int or data['student_id'] <= 0:
            return jsonify(error='Positive integer student_id, name and email are required'), 400
        student_id = data['student_id']
        if student_id in students:
            return jsonify(error='Student ID already exists'), 409
        student = Student(student_id, data['name'], data['email'])
        students[student_id] = student
        return jsonify(serialize(student)), 201, {'Location': f'/students/{student_id}'}

    @app.put('/students/<int:student_id>')
    def update_student(student_id):
        if student_id not in students:
            return jsonify(error='Student not found'), 404
        data = request.get_json(silent=True)
        if not valid_details(data) or ('student_id' in data and data['student_id'] != student_id):
            return jsonify(error='Name and email are required; ID cannot change'), 400
        student = students[student_id]
        student.name, student.email = data['name'], data['email']
        return jsonify(serialize(student))

    @app.delete('/students/<int:student_id>')
    def delete_student(student_id):
        if student_id not in students:
            return jsonify(error='Student not found'), 404
        student = students.pop(student_id)
        for enrollment in list(student.enrollments):
            enrollment.cancel()
        return '', 204

    return app


app = create_app()

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000)
