from flask import Flask, jsonify

app = Flask(__name__)


@app.get("/")
def home():
    return jsonify({
        "app": "checkpoint-cicd",
        "message": "Aplicação funcionando!",
        "status": "ok",
    })


@app.get("/health")
def health():
    return jsonify({"status": "healthy"})
    
@app.get("/health")
def health():
    return jsonify({"status": "healthy"})


if __name__ == "__main__":
    app.run(debug=True)

@app.get("/version")
def version():
    return jsonify({"version": "1.0.0"})
