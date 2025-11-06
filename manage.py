from flask_migrate import MigrateCommand
from flask_script import Manager
from models_db import create_app, db

app = create_app()

# Flask-Script manager
manager = Manager(app)

# Add migration commands
manager.add_command("db", MigrateCommand)

if __name__ == "__main__":
    manager.run()
