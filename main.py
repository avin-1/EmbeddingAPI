from flask import Flask, request, jsonify
from  dotenv import load_dotenv
import os
load_dotenv()
PORT = os.getenv('PORT')
app = Flask(__name__)
from redisScript.cache import cache_search_result


@app.route('/')
def home():
    return{"message":"hello world"}

UPLOAD_DIR = "uploads"
@app.post("/upload/<int:user_id>")
def upload(user_id):
    if "file" not in request.files:
        return jsonify({"error": "no file provided"}), 400

    file = request.files["file"]

    user_dir = os.path.join(UPLOAD_DIR, str(user_id))
    os.makedirs(user_dir, exist_ok=True)

     # save file  uploads/1/output.txt
    dest = os.path.join(user_dir, file.filename)
    if os.path.exists(dest):
        return jsonify({
            "error": "File already exists",
            "path": dest
        }), 409
    
    file.save(dest)

    return jsonify({"status": "ok", "path": dest})


@app.route('/search',methods=['POST'])
def search():
    query = request.form.get('query')
    user = request.form.get('userID')
    cache_search_result(user,query,7)
    return{"message":"Retrieved data stored in redis"}

if __name__=="__main__":
    app.run(port=PORT,debug=True)
