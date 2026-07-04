POSE_BENEFITS = {

    "tadasana": [
        "Improves posture.",
        "Strengthens thighs and knees.",
        "Increases body balance.",
        "Enhances concentration.",
        "Strengthens ankles.",
        "Improves breathing.",
        "Develops body awareness.",
        "Reduces fatigue.",
        "Improves flexibility.",
        "Builds confidence."
    ],

    "vriksasana": [
        "Improves balance.",
        "Strengthens legs.",
        "Strengthens ankles.",
        "Improves concentration.",
        "Enhances coordination.",
        "Improves posture.",
        "Strengthens core muscles.",
        "Relieves stress.",
        "Improves stability.",
        "Builds self-confidence."
    ],

    "vajrasana": [
        "Improves digestion.",
        "Reduces acidity.",
        "Calms the mind.",
        "Improves posture.",
        "Relieves stress.",
        "Strengthens pelvic muscles.",
        "Improves blood circulation.",
        "Helpful after meals.",
        "Enhances meditation.",
        "Relieves back pain."
    ],

    "bhujangasana": [
        "Strengthens spine.",
        "Opens chest.",
        "Improves flexibility.",
        "Relieves stress.",
        "Improves posture.",
        "Strengthens shoulders.",
        "Improves digestion.",
        "Stimulates abdominal organs.",
        "Reduces fatigue.",
        "Improves breathing."
    ],

    "balasana": [
        "Relaxes the body.",
        "Relieves stress.",
        "Stretches hips.",
        "Relieves back pain.",
        "Calms nervous system.",
        "Improves flexibility.",
        "Reduces fatigue.",
        "Improves circulation.",
        "Enhances relaxation.",
        "Improves breathing."
    ],

    "savasana": [
        "Relaxes muscles.",
        "Reduces stress.",
        "Improves concentration.",
        "Calms mind.",
        "Reduces blood pressure.",
        "Improves sleep.",
        "Relieves fatigue.",
        "Refreshes body.",
        "Enhances meditation.",
        "Promotes recovery."
    ],

    "virabhadrasana i": [
        "Strengthens legs.",
        "Improves stamina.",
        "Builds confidence.",
        "Strengthens shoulders.",
        "Improves balance.",
        "Improves posture.",
        "Increases flexibility.",
        "Strengthens core.",
        "Improves focus.",
        "Boosts energy."
    ],

    "virabhadrasana ii": [
        "Strengthens thighs.",
        "Improves endurance.",
        "Improves posture.",
        "Builds stability.",
        "Strengthens shoulders.",
        "Improves concentration.",
        "Relieves stress.",
        "Enhances flexibility.",
        "Strengthens core.",
        "Improves balance."
    ],

    "virabhadrasana iii": [
        "Improves balance.",
        "Strengthens legs.",
        "Strengthens core.",
        "Improves posture.",
        "Builds endurance.",
        "Enhances coordination.",
        "Strengthens back.",
        "Improves flexibility.",
        "Boosts confidence.",
        "Improves focus."
    ],

    "padmasana": [
        "Improves meditation.",
        "Calms the mind.",
        "Improves flexibility.",
        "Improves posture.",
        "Relieves stress.",
        "Improves breathing.",
        "Enhances concentration.",
        "Strengthens spine.",
        "Improves circulation.",
        "Promotes relaxation."
    ]
}


DEFAULT_BENEFITS = [
    "Improves flexibility.",
    "Strengthens muscles.",
    "Enhances balance.",
    "Improves posture.",
    "Relieves stress.",
    "Boosts blood circulation.",
    "Increases concentration.",
    "Enhances body awareness.",
    "Promotes relaxation.",
    "Improves overall fitness."
]


def get_benefits(pose_name):
    pose_name = pose_name.lower().strip()
    return POSE_BENEFITS.get(pose_name, DEFAULT_BENEFITS)