from flask import Flask, request
import csv
import os

app = Flask(__name__)

CSV_FILE = "admissions.csv"

# Ensure CSV exists
if not os.path.exists(CSV_FILE):
    with open(CSV_FILE, mode='w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow([
            "Student Name", "Father Name", "Student Phone", "Parent Phone",
            "School Name", "Address", "Class", "Board"
        ])


@app.route('/', methods=['GET'])
def home():
    return '''
    <html>
    <head>
        <title>সাফল্য বাংলা ভর্তি ফরম</title>
        <style>
            body { font-family: "Times New Roman", serif; background-color: #f9f9f9; padding: 20px; }
            .form-container { 
                background-color: white; 
                max-width: 700px; 
                margin: auto; 
                padding: 30px; 
                border: 2px solid #000; 
                border-radius: 10px;
                position: relative;
            }
            h2 { text-align: center; text-decoration: underline; }
            label { font-weight: bold; display: block; margin-top: 15px; }
            input, select, textarea { 
                width: 100%; 
                padding: 8px; 
                margin-top: 5px; 
                border-radius: 5px; 
                border: 1px solid #000; 
                font-size: 14px;
            }
            button { 
                background-color: #000; 
                color: white; 
                font-weight: bold; 
                padding: 10px; 
                margin-top: 20px; 
                width: 100%; 
                border: none; 
                cursor: pointer; 
                font-size: 16px;
            }
            button:hover { background-color: #444; }
            .section { border: 1px solid #000; padding: 15px; margin-top: 20px; }
            .section h3 { margin-top: 0; text-decoration: underline; }
        </style>
    </head>
    <body>
        <div class="form-container">
            <h2>সাফল্য বাংলা ভর্তি ফরম</h2>
            <marquee><font color="red"> *Admission Form Time Morning 9:00 A.M. To Evening 5:00 P.M.* </font></marquee>

            <form action="/submit" method="POST">

                <div class="section">
                    <h3>Personal Information</h3>
                    <label>Student's Full Name:</label>
                    <input type="text" name="student_name" required>

                    <label>Father's Name:</label>
                    <input type="text" name="father_name" required>

                    <label>Student's Phone Number:</label>
                    <input type="text" name="student_phone" required>

                    <label>Parent's Phone Number:</label>
                    <input type="text" name="parent_phone" required>

                    <label>School Name:</label>
                    <input type="text" name="school_name" required>

                    <label>Address:</label>
                    <textarea name="address" rows="3"></textarea>
                </div>

                <div class="section">
                    <h3>Academic Information</h3>
                    <label>Class:</label>
                    <select name="className">
                        <option value="">Select Class</option>
                        <option value="6">6</option>
                        <option value="7">7</option>
                        <option value="8">8</option>
                        <option value="9">9</option>
                        <option value="10">10</option>
                        <option value="11">11</option>
                        <option value="12">12</option>
                    </select>

                    <label>School Board (eg. CBSE, WBBSE, WBCHE):</label>
                    <input type="text" name="board" required>
                </div>

                <button type="submit">Submit Form</button>
            </form>
        </div>
    </body>
    </html>
    '''


@app.route('/submit', methods=['POST'])
def submit():
    # Capture all fields
    student_name = request.form.get('student_name')
    father_name = request.form.get('father_name')
    student_phone = request.form.get('student_phone')
    parent_phone = request.form.get('parent_phone')
    school_name = request.form.get('school_name')
    address = request.form.get('address')
    student_class = request.form.get('className')
    board = request.form.get('board')

    # Save to CSV
    with open(CSV_FILE, mode='a', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow([
            student_name, father_name, student_phone, parent_phone,
            school_name, address, student_class, board
        ])

    print("New Admission saved to CSV:", student_name, father_name, student_class, board)
    return f"<h3>Form submitted successfully! Thank you, {student_name}.</h3>"


if __name__ == "__main__":
    app.run(debug=True)
