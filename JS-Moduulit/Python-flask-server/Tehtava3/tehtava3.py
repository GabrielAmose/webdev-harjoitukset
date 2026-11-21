from flask import Flask, request
import json
from pathlib import Path



app = Flask(__name__)
@app.route('/add/<en>/<fi>')
def translate(en, fi):

    file_path = Path(__file__).parent / "directory.json"

    new_word = {str(en) : str(fi)}

    with open(file_path, "r+") as file:
        s = json.load(file)
        s["sanat"].update(new_word)
        file.seek(0)
        json.dump(s, file, indent=4)

    response = "Words " + en + " and " + fi + " is added to the JSON file"

    return response

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=3000, use_reloader=True)