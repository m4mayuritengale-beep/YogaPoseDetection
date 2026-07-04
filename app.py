from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    session,
    flash,
    jsonify,
    Response,
    send_from_directory
)

from database import (
    register_user,
    login_user,
    get_user
)

from detection.detector import (
    generate_frames,
    set_detection_status,
    get_latest_prediction
)

from detection.voice_assistant import (
    enable_voice,
    disable_voice,
    is_voice_enabled
)



# ==================================================
# Flask App
# ==================================================

app = Flask(__name__)
app.secret_key = "yoga_pose_detection_secret_key"


# ==================================================
# Images Route
# ==================================================

@app.route('/images/<path:filename>')
def images(filename):
    return send_from_directory('images', filename)


# ==================================================
# Video Feed
# ==================================================

@app.route("/video_feed")
def video_feed():
    return Response(
        generate_frames(),
        mimetype="multipart/x-mixed-replace; boundary=frame"
    )

@app.route("/pose_data")
def pose_data():
    return jsonify(get_latest_prediction())
# ==================================================
# Home
# ==================================================

@app.route("/")
def home():

    if "user" in session:
        return redirect(url_for("dashboard"))

    return redirect(url_for("login"))


# ==================================================
# Login
# ==================================================

@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        if login_user(username, password):

            session["user"] = username
            return redirect(url_for("dashboard"))

        flash("Invalid Username or Password")

    return render_template("login.html")


# ==================================================
# Register
# ==================================================

@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        fullname = request.form["fullname"]
        username = request.form["username"]
        email = request.form["email"]
        password = request.form["password"]

        if register_user(fullname, username, email, password):

            flash("Registration Successful")
            return redirect(url_for("login"))

        flash("Username or Email already exists")

    return render_template("register.html")


# ==================================================
# Dashboard
# ==================================================

@app.route("/dashboard")
def dashboard():

    if "user" not in session:
        return redirect(url_for("login"))

    fullname, email = get_user(session["user"])

    return render_template(
        "dashboard.html",
        fullname=fullname,
        username=session["user"],
        email=email
    )


# ==================================================
# Detection Page
# ==================================================

@app.route("/detect")
def detect():

    if "user" not in session:
        return redirect(url_for("login"))

    return render_template("detect.html")


# ==================================================
# Start Detection
# ==================================================

@app.route("/start_detection")
def start_detection():

    set_detection_status(True)

    return jsonify({
        "status": "started"
    })


# ==================================================
# Stop Detection
# ==================================================

@app.route("/stop_detection")
def stop_detection():
    from detection.voice_assistant import reset_pose_announcer
    set_detection_status(False)
    reset_pose_announcer()

    return jsonify({
        "status": "stopped"
    })

# ==================================================
# Voice Assistant
# ==================================================

@app.route("/toggle_voice")
def toggle_voice():

    if is_voice_enabled():
        disable_voice()
        state = False
    else:
        enable_voice()
        state = True

    return jsonify({
        "voice": state
    })


@app.route("/voice_status")
def voice_status():

    return jsonify({
        "voice": is_voice_enabled()
    })
# ==================================================
# Logout
# ==================================================

@app.route("/logout")
def logout():

    session.clear()

    return redirect(url_for("login"))


# ==================================================
# Main
# ==================================================

if __name__ == "__main__":

    app.run(
        debug=True,
        host="0.0.0.0",
        port=5000
    )