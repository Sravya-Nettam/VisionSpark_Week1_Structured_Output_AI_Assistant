
import json
from jsonschema import validate, ValidationError

# Required JSON structure for the assistant's response
OUTPUT_SCHEMA = {
    "type": "object",
    "properties": {
        "category": {
            "type": "string",
            "enum": [
                "Academic",
                "Technical",
                "Laboratory",
                "Administrative"
            ]
        },
        "priority": {
            "type": "string",
            "enum": ["Low", "Medium", "High"]
        },
        "summary": {"type": "string", "minLength": 1},
        "department": {"type": "string", "minLength": 1},
        "response": {"type": "string", "minLength": 1}
    },
    "required": [
        "category",
        "priority",
        "summary",
        "department",
        "response"
    ],
    "additionalProperties": False
}


def validate_output(output):
    """
    Checks whether an assistant response is valid JSON
    and follows the required output structure.
    """

    # Check for empty output
    if not isinstance(output, str) or not output.strip():
        return False, "Output is empty."

    # Convert JSON text into a Python dictionary
    try:
        data = json.loads(output)
    except json.JSONDecodeError:
        return False, "Malformed JSON."

    # Check the JSON structure
    try:
        validate(instance=data, schema=OUTPUT_SCHEMA)
    except ValidationError as error:
        return False, f"Schema validation failed: {error.message}"

    # Reject fields containing only spaces
    for field in OUTPUT_SCHEMA["required"]:
        if not data[field].strip():
            return False, f"The field '{field}' cannot be empty."

    return True, data
