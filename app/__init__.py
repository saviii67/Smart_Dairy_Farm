from flask import Flask
from .extensions import db, migrate, login_manager


def create_app(config_object='config.Config'):
    """Application factory for the Flask app.

    Minimal foundation: config loading and extension initialization.
    Blueprints and business modules are registered later, module-by-module.
    """
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_object(config_object)
    # Allow instance/config overrides from instance/config.py
    app.config.from_pyfile('config.py', silent=True)

    # Initialize extensions
    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)

    # Register blueprints
    from .blueprints.auth import bp as auth_bp
    from .blueprints.farm_herd import bp as farm_herd_bp
    from .blueprints.user_management import bp as user_management_bp
    from .blueprints.sensor_integration import bp as sensor_integration_bp
    from .blueprints.integrations import bp as integrations_bp
    from .blueprints.health import bp as health_bp
    from .blueprints.inventory import bp as inventory_bp
    from .blueprints.milking import bp as milking_bp
    from .blueprints.nutrition import bp as nutrition_bp
    from .blueprints.reporting import bp as reporting_bp
    from .blueprints.analytics import bp as analytics_bp
    from .blueprints.scheduling import bp as scheduling_bp
    from .blueprints.admin import bp as admin_bp
    from .blueprints.telemetry import bp as telemetry_bp
    from .blueprints.devops import bp as devops_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(farm_herd_bp)
    app.register_blueprint(user_management_bp)
    app.register_blueprint(sensor_integration_bp)
    app.register_blueprint(integrations_bp)
    app.register_blueprint(health_bp)
    app.register_blueprint(inventory_bp)
    app.register_blueprint(milking_bp)
    app.register_blueprint(nutrition_bp)
    app.register_blueprint(reporting_bp)
    app.register_blueprint(analytics_bp)
    app.register_blueprint(scheduling_bp)
    app.register_blueprint(admin_bp)
    app.register_blueprint(telemetry_bp)
    app.register_blueprint(devops_bp)

    return app
