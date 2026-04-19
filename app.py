from flask import Flask, jsonify, request
from werkzeug.exceptions import HTTPException, NotFound, BadRequest
from routes import tasks_bp 
from errors import errors_bp
from models import create_task


app = Flask(__name__)

app.register_blueprint(tasks_bp)
app.register_blueprint(errors_bp)

@app.route('/')
def home():
    return jsonify({"status": "success", "message": "Hello Dear User!"})

if __name__ == "__main__":
    app.run(debug=True)
    

