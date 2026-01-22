from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/calculate', methods=['POST'])
def calculate():
    data = request.get_json()
    a = float(data.get('a', 0))
    b = float(data.get('b', 0))
    op = data.get('op')
    if op == '+':
        result = a + b
    elif op == '-':
        result = a - b
    elif op == '*':
        result = a * b
    elif op == '/':
        result = a / b if b != 0 else 'Error: Division by zero'
    else:
        result = 'Error: Unknown operation'
    return jsonify({"result": result})

if __name__ == '__main__':
    app.run(debug=True)
