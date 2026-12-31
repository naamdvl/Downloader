from controllers.videos_controllers import VideosController
from flask import Blueprint

controller = VideosController()

routes_url = Blueprint("routes_url", __name__)

@routes_url.route("/api/url", METHODS=["POST"])
def url_videos():
    return controller.urls_manage()
