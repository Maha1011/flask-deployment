from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "Maharishi Bhatt - Registration Number: 23001104"

if __name__ == '__main__':
    app.run()