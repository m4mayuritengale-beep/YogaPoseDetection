import cv2
import cvzone
import numpy as np
import tensorflow as tf
from ultralytics import YOLO

from detection.pose_benefits import get_benefits
from detection.voice_assistant import speak, announce_pose
from detection.pose_instructions import get_instruction

from collections import deque

confidence_buffer = deque(maxlen=10)


# ======================================================
# GLOBAL VARIABLES
# ======================================================

detection_running = False

latest_pose = "Waiting..."
latest_confidence = 0.0
latest_benefits = []

# ======================================================
# LOAD YOLO MODEL (LOAD ONLY ONCE)
# ======================================================

yolo_model = YOLO("model/yolov8n.pt")

# ======================================================
# YOGA POSE LIST
# ======================================================

yoga_poses = [
    "adho mukha svanasana",
    "adho mukha vriksasana",
    "agnistambhasana",
    "ananda balasana",
    "anantasana",
    "anjaneyasana",
    "ardha bhekasana",
    "ardha chandrasana",
    "ardha matsyendrasana",
    "ardha pincha mayurasana",
    "ardha uttanasana",
    "ashtanga namaskara",
    "astavakrasana",
    "baddha konasana",
    "bakasana",
    "balasana",
    "bhairavasana",
    "bharadvajasana i",
    "bhekasana",
    "bhujangasana",
    "bhujapidasana",
    "bitilasana",
    "camatkarasana",
    "chakravakasana",
    "chaturanga dandasana",
    "dandasana",
    "dhanurasana",
    "durvasasana",
    "dwi pada viparita dandasana",
    "eka pada koundinyanasana i",
    "eka pada koundinyanasana ii",
    "eka pada rajakapotasana",
    "eka pada rajakapotasana ii",
    "ganda bherundasana",
    "garbha pindasana",
    "garudasana",
    "gomukhasana",
    "halasana",
    "hanumanasana",
    "janu sirsasana",
    "kapotasana",
    "krounchasana",
    "kurmasana",
    "lolasana",
    "makara adho mukha svanasana",
    "makarasana",
    "malasana",
    "marichyasana i",
    "marichyasana iii",
    "marjaryasana",
    "matsyasana",
    "mayurasana",
    "natarajasana",
    "padangusthasana",
    "padmasana",
    "parighasana",
    "paripurna navasana",
    "parivrtta janu sirsasana",
    "parivrtta parsvakonasana",
    "parivrtta trikonasana",
    "parsva bakasana",
    "parsvottanasana",
    "pasasana",
    "paschimottanasana",
    "phalakasana",
    "pincha mayurasana",
    "prasarita padottanasana",
    "purvottanasana",
    "salabhasana",
    "salamba bhujangasana",
    "salamba sarvangasana",
    "salamba sirsasana",
    "savasana",
    "setu bandha sarvangasana",
    "simhasana",
    "sukhasana",
    "supta baddha konasana",
    "supta matsyendrasana",
    "supta padangusthasana",
    "supta virasana",
    "tadasana",
    "tittibhasana",
    "tolasana",
    "tulasana",
    "upavistha konasana",
    "urdhva dhanurasana",
    "urdhva hastasana",
    "urdhva mukha svanasana",
    "urdhva prasarita eka padasana",
    "ustrasana",
    "utkatasana",
    "uttana shishosana",
    "uttanasana",
    "utthita ashwa sanchalanasana",
    "utthita hasta padangustasana",
    "utthita parsvakonasana",
    "utthita trikonasana",
    "vajrasana",
    "vasisthasana",
    "viparita karani",
    "virabhadrasana i",
    "virabhadrasana ii",
    "virabhadrasana iii",
    "virasana",
    "vriksasana",
    "vrischikasana",
    "yoganidrasana"
]

# ======================================================
# COCO CLASS NAMES
# ======================================================

classNames = [
    "person","bicycle","car","motorbike","aeroplane","bus","train","truck","boat",
    "traffic light","fire hydrant","stop sign","parking meter","bench","bird","cat",
    "dog","horse","sheep","cow","elephant","bear","zebra","giraffe","backpack","umbrella",
    "handbag","tie","suitcase","frisbee","skis","snowboard","sports ball","kite",
    "baseball bat","baseball glove","skateboard","surfboard","tennis racket","bottle",
    "wine glass","cup","fork","knife","spoon","bowl","banana","apple","sandwich",
    "orange","broccoli","carrot","hot dog","pizza","donut","cake","chair","sofa",
    "pottedplant","bed","diningtable","toilet","tvmonitor","laptop","mouse","remote",
    "keyboard","mobile phone","microwave","oven","toaster","sink","refrigerator",
    "book","clock","vase","scissors","teddy bear","hair drier","toothbrush"
]

# ======================================================
# LOAD TENSORFLOW MODEL
# ======================================================

yoga_model = tf.keras.Sequential([

    tf.keras.layers.Input(shape=(64,64,3)),

    tf.keras.layers.Conv2D(16,(3,3),activation="relu"),
    tf.keras.layers.BatchNormalization(),
    tf.keras.layers.MaxPool2D(),

    tf.keras.layers.Conv2D(32,(3,3),activation="relu"),
    tf.keras.layers.BatchNormalization(),
    tf.keras.layers.MaxPool2D(),

    tf.keras.layers.Conv2D(32,(3,3),activation="relu"),
    tf.keras.layers.BatchNormalization(),
    tf.keras.layers.MaxPool2D(),

    tf.keras.layers.Flatten(),

    tf.keras.layers.Dense(512,activation="relu"),
    tf.keras.layers.Dropout(0.5),

    tf.keras.layers.Dense(256,activation="relu"),
    tf.keras.layers.Dropout(0.5),

    tf.keras.layers.Dense(107,activation="softmax")
])

yoga_model.load_weights("model/yoga-model.h5")

# ======================================================
# HELPER FUNCTIONS
# ======================================================

def set_detection_status(status):
    global detection_running
    detection_running = status


def predict(test_input):

    prediction = yoga_model.predict(
        test_input,
        verbose=0
    )

    pose_id = np.argmax(prediction)
    confidence = float(np.max(prediction) * 100)

    return pose_id, confidence


def imgProcess(image):

    image = cv2.resize(image,(64,64))
    image = image / 255.0
    image = np.expand_dims(image,axis=0)

    return predict(image)

def generate_frames():

    global latest_pose
    global latest_confidence
    global latest_benefits
    global detection_running

    cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

    if not cap.isOpened():
        print("Camera not opened.")
        return

    while True:

        success, img = cap.read()

        if not success:
            break

        # -------------------------------------------------
        # IF DETECTION IS ENABLED
        # -------------------------------------------------

        if detection_running:

            results = yolo_model(img, stream=True)

            for r in results:

                boxes = r.boxes

                for box in boxes:

                    x1, y1, x2, y2 = box.xyxy[0]
                    x1, y1, x2, y2 = map(int, (x1, y1, x2, y2))

                    class_id = int(box.cls[0])
                    class_name = classNames[class_id]

                    confidence_yolo = float(box.conf[0])

                    if class_name != "person":
                        continue

                    cv2.rectangle(
                        img,
                        (x1, y1),
                        (x2, y2),
                        (0, 255, 0),
                        2
                    )

                    cropped_img = img[y1:y2, x1:x2]

                    if cropped_img.size == 0:
                        continue

                    try:

                        pose_id, pose_confidence = imgProcess(cropped_img)

                        pose_name = yoga_poses[pose_id]

                        confidence_buffer.append(pose_confidence)

                        smooth_confidence = sum(confidence_buffer) / len(confidence_buffer)

                        latest_pose = pose_name
                        latest_confidence = round(smooth_confidence, 1)
                        latest_benefits = get_benefits(pose_name)

# Announce only when pose changes
                        announce_pose(pose_name)

                        

                        cvzone.putTextRect(
    img,
    f"{pose_name} {smooth_confidence:.1f}%",
    (max(10, x1), max(40, y1)),
    scale=1,
    thickness=2
)

                    except Exception as e:
                        print(e)
        
        # -------------------------------------------------
        # CONVERT FRAME TO JPEG
        # -------------------------------------------------

        ret, buffer = cv2.imencode(".jpg", img)

        if not ret:
            continue

        frame = buffer.tobytes()

        yield (
            b'--frame\r\n'
            b'Content-Type: image/jpeg\r\n\r\n'
            + frame +
            b'\r\n'
        )
    
    cap.release()
    # ======================================================
# GET LATEST DETECTION DATA
# ======================================================

def get_latest_prediction():

    return {
        "pose": latest_pose,
        "confidence": latest_confidence,
        "benefits": latest_benefits
    }
    