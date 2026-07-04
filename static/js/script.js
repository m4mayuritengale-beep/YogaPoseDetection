const video = document.getElementById("videoFeed");

const pose = document.getElementById("poseName");
const confidence = document.getElementById("confidence");
const benefits = document.getElementById("benefits");
const status = document.getElementById("status");

const startBtn = document.getElementById("startBtn");
const stopBtn = document.getElementById("stopBtn");

const voiceBtn = document.getElementById("voiceBtn");
// ----------------------------
// START
// ----------------------------

startBtn.onclick = function () {

    fetch("/start_detection");

    video.src = "/video_feed";

    status.innerHTML = "Detection Running";
};


// ----------------------------
// STOP
// ----------------------------

stopBtn.onclick = function () {

    fetch("/stop_detection");

    video.src = "";

    pose.innerHTML = "Waiting...";
    confidence.innerHTML = "0 %";
    benefits.innerHTML = "Benefits will appear here.";
    status.innerHTML = "Stopped";
};


// ----------------------------
// LIVE DATA UPDATE
// ----------------------------

setInterval(function () {

    fetch("/pose_data")

        .then(response => response.json())

        .then(data => {

            pose.innerHTML = data.pose;

            confidence.innerHTML =
                data.confidence.toFixed(1) + " %";

            if (data.benefits.length > 0) {

                benefits.innerHTML =
                    data.benefits.join("<br>");

            }

        });

}, 1000);


// ----------------------------
// VOICE ASSISTANT
// ----------------------------

voiceBtn.onclick = function () {

    fetch("/toggle_voice")
        .then(response => response.json())
        .then(data => {

            if (data.voice) {

                voiceBtn.innerHTML = "🎤 Voice Assistant ON";

                voiceBtn.classList.remove("btn-secondary");
                voiceBtn.classList.add("btn-success");

            } else {

                voiceBtn.innerHTML = "🔇 Voice Assistant OFF";

                voiceBtn.classList.remove("btn-success");
                voiceBtn.classList.add("btn-secondary");

            }

        });

};


// Load current voice status when page opens

fetch("/voice_status")
    .then(response => response.json())
    .then(data => {

        if (data.voice) {

            voiceBtn.innerHTML = "🎤 Voice Assistant ON";

            voiceBtn.classList.remove("btn-secondary");
            voiceBtn.classList.add("btn-success");

        }

    });