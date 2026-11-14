from flask import Flask, request
import json
from pathlib import Path



app = Flask(__name__)
@app.route('/translate/<word>')
def translate(word):

    file_path = Path(__file__).parent / "sanat.json"

    with open(file_path, "r") as file:
        s = json.load(file)
    sanat = s["sanat"]

    try:
        response = {
            "English" : word,
            "Finnish" : sanat[word]
        }
    except:
        response = {
            "Error" : "Word not found"
        }

    return response

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=3000, use_reloader=True)