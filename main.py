import subprocess
from flask import Flask, render_template, request

app = Flask(__name__)

class CameraManager:
    def __init__(self):
        self.process = None

    def start(self):
        if self.process is None or self.process.poll() is not None:
            print("Cam starten")
            self.process = subprocess.Popen(
                [
                    "ustreamer",
                    "--format=mjpeg",
                    "--resolution", "1280x720",
                    "--device=/dev/video0",
                    "--host=10.42.0.1",
                    "--port=8080"
                ],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL
            )

    def stop(self):
        if self.process and self.process.poll() is None:
            print("Cam stoppen")
            self.process.terminate()  # Cleaner than kill()
            self.process.wait()  # Prevents zombie processes
        self.process = None

def kill_all():
    print("KILL HIM")
    subprocess.run(["pkill", "-f", "ustreamer"])

cam = CameraManager()
@app.route("/", methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        action = request.form.get('cam1') or request.form.get('all')

        if action == 'start':
            cam.start()
        elif action == 'stop':
            cam.stop()
        elif action == 'KILL HIM':
            kill_all()

    return render_template("index.html")


if __name__ == "__main__":
    app.run(debug=True,port=80,host="10.42.0.1")