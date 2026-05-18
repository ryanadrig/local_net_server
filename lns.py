from flask import Flask, send_from_directory, render_template
import os


app = Flask(__name__)

# Define the directory where your files are stored
# The 'static' folder is traditional, but you can use any
FILE_DIRECTORY = os.path.abspath('static_files')

# Ensure the directory exists
if not os.path.exists(FILE_DIRECTORY):
    os.makedirs(FILE_DIRECTORY)

@app.route("/")
def index():
    return "<p>Hello, World! Head to /files/&lt;filename&gt; to download a file.</p>"

@app.route("/files/<path:filename>")
def download_file(filename):
    # This route will serve files from the FILE_DIRECTORY
    return send_from_directory(FILE_DIRECTORY, filename, as_attachment=True)

if __name__ == "__main__":
    # Run the app with HTTPS (ssl_context='adhoc') and make it accessible 
    # across the local network (host='0.0.0.0')
    app.run(host='0.0.0.0', port=5000, debug=True, ssl_context='adhoc')

