
# Vision Spark Internship - Week 1
# Separate held-out testing dataset

HELDOUT_TESTS = [
    # Academic
    {
        "id": 1,
        "message": "I missed an internal examination. Can I request a retest?",
        "expected_category": "Academic"
    },
    {
        "id": 2,
        "message": "Where can I download the syllabus for next semester?",
        "expected_category": "Academic"
    },

    # Technical
    {
        "id": 3,
        "message": "My student account password reset link is not working.",
        "expected_category": "Technical"
    },
    {
        "id": 4,
        "message": "The computer in the library keeps restarting unexpectedly.",
        "expected_category": "Technical"
    },

    # Laboratory
    {
        "id": 5,
        "message": "We need to book a physics lab for our practical session.",
        "expected_category": "Laboratory"
    },
    {
        "id": 6,
        "message": "The power supply in our electronics lab is damaged.",
        "expected_category": "Laboratory"
    },

    # Administrative
    {
        "id": 7,
        "message": "I need to correct my date of birth in the college records.",
        "expected_category": "Administrative"
    },
    {
        "id": 8,
        "message": "How do I get a duplicate fee payment receipt?",
        "expected_category": "Administrative"
    }
]
