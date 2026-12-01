from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "Flask Application Updated Automatically by ArgoCD!"

app.run(host='0.0.0.0', port=5000)
