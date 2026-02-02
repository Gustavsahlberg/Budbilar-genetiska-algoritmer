from flask import Flask
from blueprints.budbil.budbildisplay import budbil_bp


app = Flask(__name__)


app.register_blueprint(budbil_bp)

if __name__ == "__main__":
    app.run(debug=True)