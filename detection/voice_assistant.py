import pyttsx3
import threading
import queue
import time

engine = pyttsx3.init()

engine.setProperty("rate", 160)
engine.setProperty("volume", 1.0)

speech_queue = queue.Queue()

last_spoken_text = ""
last_time = 0

last_detected_pose = ""

# Voice Assistant State
voice_enabled = False


def enable_voice():
    global voice_enabled
    voice_enabled = True


def disable_voice():
    global voice_enabled
    voice_enabled = False

    # Clear pending speech
    while not speech_queue.empty():
        try:
            speech_queue.get_nowait()
            speech_queue.task_done()
        except:
            break

    engine.stop()


def is_voice_enabled():
    return voice_enabled


def speech_worker():
    while True:
        text = speech_queue.get()

        try:
            if voice_enabled:
                engine.say(text)
                engine.runAndWait()
        except Exception as e:
            print(e)

        speech_queue.task_done()


threading.Thread(target=speech_worker, daemon=True).start()


def speak(text):
    global last_spoken_text, last_time

    if not voice_enabled:
        return

    current = time.time()

    if text == last_spoken_text and current - last_time < 5:
        return

    last_spoken_text = text
    last_time = current

    if speech_queue.empty():
        speech_queue.put(text)

def announce_pose(pose_name):
    global last_detected_pose

    if not voice_enabled:
        return

    if pose_name == last_detected_pose:
        return

    last_detected_pose = pose_name

    speak(f"{pose_name} detected")


def reset_pose_announcer():
    global last_detected_pose
    last_detected_pose = ""