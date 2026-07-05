from flask import Flask, render_template, request
import os

app = Flask(_name_)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload():
    uploaded_file = request.files['file']
    if uploaded_file.filename != '':
        file_path = os.path.join('uploads', uploaded_file.filename)
        uploaded_file.save(file_path)
        # Call OCR function and form-filling logic here
        # Return the filled form or relevant information
    return render_template('index.html', message='File uploaded successfully!')

if _name_ == '_main_':
    app.run(debug=True)