# detection/pose_instructions.py

POSE_INSTRUCTIONS = {

    "tadasana": [
        "Stand straight.",
        "Keep your shoulders relaxed.",
        "Distribute your weight evenly on both feet."
    ],

    "vriksasana": [
        "Focus on one point for better balance.",
        "Keep your spine straight.",
        "Raise your arms above your head."
    ],

    "vajrasana": [
        "Sit comfortably on your heels.",
        "Keep your back straight.",
        "Relax your shoulders and breathe deeply."
    ],

    "bhujangasana": [
        "Lift your chest slowly.",
        "Keep your elbows close to your body.",
        "Do not strain your neck."
    ],

    "balasana": [
        "Stretch your arms forward.",
        "Relax your back.",
        "Take slow deep breaths."
    ],

    "sukhasana": [
        "Sit comfortably.",
        "Keep your spine straight.",
        "Relax your breathing."
    ]

}


def get_instruction(pose_name):
    """
    Returns instructions for the detected pose.
    """

    return POSE_INSTRUCTIONS.get(
        pose_name.lower(),
        ["Maintain a steady posture and breathe normally."]
    )