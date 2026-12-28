from flask import Flask

from routes.videos_routes import routes_url
from routes.home_routes import home_route

import os

main = Flask(__name__, template_folder="../frontend/templates", static_folder="../frontend/static")

main.register_blueprint(routes_url)
main.register_blueprint(home_route)

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    main.run(host="0.0.0.0", port=port, debug=False)