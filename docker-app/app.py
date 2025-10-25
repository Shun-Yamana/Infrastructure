from flask import Flask
import os

app = Flask(__name__)

@app.route('/')
def hello():
    # コンテナのホスト名（ID）を取得して表示
    hostname = os.uname()[1]
    return f"Hello, Docker! This is running on container: {hostname}\n"

if __name__ == "__main__":
    app.run(debug=True, host='0.0.0.0', port=8080)
