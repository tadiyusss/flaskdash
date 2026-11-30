from core.route import system
from flask import g, send_file, abort
from pathlib import Path
from core.defaults import MEDIA_FOLDER

@system.route('/favicon.ico')
def show_favicon():
    
    filename = g.settings['favicon_icon']

    if filename == "" or filename is None:
        abort(404)

    file_path = MEDIA_FOLDER / filename
    if not file_path.exists():
        abort(404)

    return send_file(str(file_path), mimetype='image/x-icon')