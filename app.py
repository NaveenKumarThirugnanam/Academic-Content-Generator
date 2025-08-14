
from flask import Flask
from config import Config
from routes.main_routes import main

app = Flask(__name__)
app.config.from_object(Config)
app.secret_key = Config.SECRET_KEY

# Register blueprints
app.register_blueprint(main)

if __name__ == '__main__':
    app.run(debug=True, port=5000)