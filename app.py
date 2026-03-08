from flask import Flask
import os

app = Flask(__name__)

@app.route('/')
def hello():
    return "I'm Abdallah Ehab Hello - Connection Successful!"

if __name__ == "__main__":
    # host='0.0.0.0' is critical for Docker networking
    app.run(host='0.0.0.0', port=5000)