from flask import Flask,jsonify,request

app = Flask('__name__')
students = {}

#function for grades
def get_grade(marks):
    if marks>90:
        return "A"
    elif marks>80:
        return "B"
    elif marks>70:
        return "C"
    elif marks>60:
        return "D"
    elif marks>34:
        return "E"
    else:
        return "FAIL"

#funtion to send data
@app.route('/students',methods=['POST'])
def add_student():

    data = request.get_json()

    added_count = 0

    if isinstance(data,dict):
        data = [data]

    for student in data:
        name = student.get('name')
        marks = student.get('marks')

        if not name or not marks:
            continue
        
        if name in students:
            continue

        added_count+=1
        students[name] = {
            "marks" : marks,
            "grade" : get_grade(marks)
        }

    return jsonify({"status" : "sucessus",
                    "added" : added_count})

#funtion to get all students data
@app.route('/students',methods=['GET'])
def get_students():
    return jsonify({"Total" : len(students),
                    "data" : students})

#funtion to get single student data
@app.route('/students/<name>',methods=['GET'])
def get_student(name):
    if name not in students:
        return jsonify({"error" : "name not found"})
    return jsonify({name : students[name]})

#funtion to delete student data
@app.route('/students/<name>',methods=['DELETE'])
def delete(name):
    if name not in students:
        return jsonify({"error" : "name not found"})
    
    del students[name]

    return jsonify({"status": "deleted"})

#funtion to updata student marks
@app.route('/students/<name>/<newmarks>',methods=['PUT'])
def update(name,newmarks):
    if name not in students:
        return jsonify({"error" : "name not found"})
    
    newmarks = int(newmarks)
    students[name] = {
            "marks" : newmarks,
            "grade" : get_grade(newmarks)
        }

    return jsonify({"status": "updated"})

app.run(debug=True)