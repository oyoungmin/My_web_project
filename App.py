from flask import Flask
app = Flask(__name__)

@app.route('/')
def home():
    return "아이패드 웹개발 시작!"

if __name__ == '__main__':
    app.run(debug=True)
