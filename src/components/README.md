"""
User Dashboard Project
===================

README file for the user-dashboard project.

"""

__version__ = "1.0.0"
__author__ = "Your Name"

def main():
    from user_dashboard.config import load_config
    from user_dashboard.app import create_app

    config = load_config()
    app = create_app(config)

    return app

if __name__ == "__main__":
    app = main()
    app.run(debug=True)