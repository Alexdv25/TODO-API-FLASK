from flask import Flask, jsonify, request, render_template 
from werkzeug.exceptions import HTTPException, NotFound, BadRequest
from routes import tasks_bp 
from errors import errors_bp
from models import create_task
from db import init_db, get_collection

app = Flask(__name__)

init_db(app)
app.register_blueprint(tasks_bp)
app.register_blueprint(errors_bp)

@app.route('/', methods=["GET"]) # נתיב ראשי המציג את דף הבית
def home():
    # טעינת דף הבסיס. המשימות ייטענו באמצעות JavaScript לאחר טעינת הדף.
    return render_template("index.html")
    
if __name__ == "__main__": # הרצת השרת במצב דיבאג (Debug)
    app.run(debug=True)
    
