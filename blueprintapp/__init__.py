from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

db = SQLAlchemy()
migrate = Migrate()

def create_app():

    app = Flask(__name__, template_folder='templates')

    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///medicontrol.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    db.init_app(app)
    migrate.init_app(app, db)

    # blueprints
    from blueprintapp.medicos.routes import bp_medicos
    from blueprintapp.core.routes import bp_core
    from blueprintapp.pacientes.routes import bp_pacientes
    from blueprintapp.citas.routes import bp_citas

    app.register_blueprint(bp_medicos, url_prefix="/medicos")
    app.register_blueprint(bp_core)
    app.register_blueprint(bp_pacientes, url_prefix="/pacientes")
    app.register_blueprint(bp_citas, url_prefix="/citas")

    # modelos para migraciones
    from blueprintapp.medicos.models import Medico
    from blueprintapp.pacientes.models import Paciente
    from blueprintapp.citas.models import Cita

    return app