from flask import Flask, request

app = Flask(__name__)
@app.route('/prime')
def prime():
        
    args = request.args
    num = int(args.get("number"))
    isPrime = True
    if num == 0 or num == 1:
        isPrime = False

    else:
        for x in range(2, num):
            if num % x == 0:
                isPrime = False

    response = {
        "Number" : num, "isPrime" : isPrime
    }

    return str(response)

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=3000, use_reloader=True)