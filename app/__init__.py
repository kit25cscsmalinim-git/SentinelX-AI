
from flask import Flask
from app.models import malware_history
from config import Config

from app.extensions import (
    db,
    bcrypt,
    login_manager,
    csrf
)


def create_app():

    app = Flask(__name__)

    app.config.from_object(Config)

    # Initialize extensions
    db.init_app(app)
    bcrypt.init_app(app)
    login_manager.init_app(app)
    csrf.init_app(app)

    login_manager.login_view = "auth.login"

    from app.models.user import User
    from app.models.scan_history import ScanHistory

    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))

    # Import blueprints
    from app.routes.main import main
    from app.routes.auth import auth
    from app.routes.dashboard import dashboard
    from app.routes.scanner import scanner
    from app.routes.history import history
    from app.routes.report import report
    from app.routes.pdf import pdf
    from app.routes.ssl import ssl_bp
    from app.routes.whois import whois_bp
    from app.routes.dns import dns
    from app.routes.port import port_bp
    from app.routes.cve import cve_bp
    from app.routes.deep_scan import deep_scan
    from app.models.malware_history import MalwareHistory
    from app.routes.malware import malware
    from app.routes.password import password
    from app.routes.headers import headers
    from app.routes.email_security import email_security
    from app.routes.waf import waf
    from app.routes.assistant import assistant
    from app.routes.admin import admin
    from app.routes.api import api
    
    # Register blueprints
    app.register_blueprint(main)
    app.register_blueprint(auth)
    app.register_blueprint(dashboard)
    app.register_blueprint(scanner)
    app.register_blueprint(history)
    app.register_blueprint(report)
    app.register_blueprint(pdf)
    app.register_blueprint(ssl_bp)
    app.register_blueprint(whois_bp)
    app.register_blueprint(dns)
    app.register_blueprint(port_bp)
    app.register_blueprint(cve_bp)
    app.register_blueprint(deep_scan)
    app.register_blueprint(malware)
    app.register_blueprint(password)
    app.register_blueprint(headers)
    app.register_blueprint(email_security)
    app.register_blueprint(waf)
    app.register_blueprint(assistant)
    app.register_blueprint(admin)
    app.register_blueprint(api)
    
    # Create database tables
    with app.app_context():
        db.create_all()

    return app

