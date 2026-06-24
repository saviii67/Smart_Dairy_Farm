from flask import Flask
from .extensions import db, migrate, login_manager
from app.models.user import User

# Blueprint imports
from app.blueprints.admin import bp as admin_bp
from app.blueprints.analytics import bp as analytics_bp
from app.blueprints.auth import bp as auth_bp
from app.blueprints.devops import bp as devops_bp
from app.blueprints.farm_herd import bp as farm_herd_bp
from app.blueprints.health import bp as health_bp
from app.blueprints.integrations import bp as integrations_bp
from app.blueprints.inventory import bp as inventory_bp
from app.blueprints.milking import bp as milking_bp
from app.blueprints.nutrition import bp as nutrition_bp
from app.blueprints.reporting import bp as reporting_bp
from app.blueprints.scheduling import bp as scheduling_bp
from app.blueprints.sensor_integration import bp as sensor_integration_bp
from app.blueprints.telemetry import bp as telemetry_bp
from app.blueprints.user_management import bp as user_management_bp


def create_app(config_object='config.Config'):
    app = Flask(__name__, instance_relative_config=True)

    app.config.from_object(config_object)
    app.config.from_pyfile('config.py', silent=True)

    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)

    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))


    # Register blueprints
    app.register_blueprint(admin_bp)
    app.register_blueprint(analytics_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(devops_bp)
    app.register_blueprint(farm_herd_bp)
    app.register_blueprint(health_bp)
    app.register_blueprint(integrations_bp)
    app.register_blueprint(inventory_bp)
    app.register_blueprint(milking_bp)
    app.register_blueprint(nutrition_bp)
    app.register_blueprint(reporting_bp)
    app.register_blueprint(scheduling_bp)
    app.register_blueprint(sensor_integration_bp)
    app.register_blueprint(telemetry_bp)
    app.register_blueprint(user_management_bp)

    return app