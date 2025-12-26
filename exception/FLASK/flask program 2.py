from flask import Flask
app = Flask(__name__)
@app.route("/")
def hello():
    return "Hello World!"

@app.route("/s35")
def phani():
    return "Am from s35 section"
@app.route("/sno")
def d1():
    return "Am from Y22-s35-section"
if __name__ == "__main__":
      app.run()