
# Vision Spark Internship - Week 1
# Main testing dataset

TEST_CASES = [
    # Academic messages
    {
        "id": 1,
        "message": "When will the semester examination results be announced?",
        "expected_category": "Academic"
    },
    {
        "id": 2,
        "message": "I want to know the procedure for applying for a revaluation.",
        "expected_category": "Academic"
    },
    {
        "id": 3,
        "message": "My attendance percentage is incorrect. Please help me.",
        "expected_category": "Academic"
    },

    # Technical messages
    {
        "id": 4,
        "message": "I cannot log in to the college student portal.",
        "expected_category": "Technical"
    },
    {
        "id": 5,
        "message": "The college Wi-Fi is not connecting on my laptop.",
        "expected_category": "Technical"
    },
    {
        "id": 6,
        "message": "The online assignment submission page is showing an error.",
        "expected_category": "Technical"
    },

    # Laboratory messages
    {
        "id": 7,
        "message": "The microscope in our biology laboratory is not working.",
        "expected_category": "Laboratory"
    },
    {
        "id": 8,
        "message": "I need permission to use the computer laboratory.",
        "expected_category": "Laboratory"
    },
    {
        "id": 9,
        "message": "Some equipment required for our chemistry experiment is missing.",
        "expected_category": "Laboratory"
    },

    # Administrative messages
    {
        "id": 10,
        "message": "How can I apply for a bonafide certificate?",
        "expected_category": "Administrative"
    },
    {
        "id": 11,
        "message": "I have not received my student identity card.",
        "expected_category": "Administrative"
    },
    {
        "id": 12,
        "message": "I need information about paying my college fees.",
        "expected_category": "Administrative"
    }
]


# Invalid or unclear student messages
INVALID_MESSAGES = [
    "",
    "   ",
    "Tell me about the weather today.",
    "What is the best movie to watch?"
]
