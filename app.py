from flask import Flask
from blueprints.budbil.budbildisplay import budbil_bp


app = Flask(__name__)

# Registrera Blueprint
app.register_blueprint(budbil_bp)

@app.route("/hej")
def index():
    return "Hej från huvudappen!"

if __name__ == "__main__":
    app.run(debug=True)