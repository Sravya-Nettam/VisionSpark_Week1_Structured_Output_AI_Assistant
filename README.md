
# Structured Output AI Assistant
### Vision Spark Internship – Week 1 Task 01

## 1. Project Description

The Structured Output AI Assistant is a Python-based Student Service Desk application.

It accepts student messages, identifies the type of request, assigns a priority, and routes the request to the appropriate college department.

The assistant supports four categories:

- Academic
- Technical
- Laboratory
- Administrative

It generates structured JSON responses and validates them using JSON Schema.

## 2. Features

- Two routing strategies: Version 1 and Version 2.
- Four student service categories.
- Three few-shot examples.
- Structured JSON output with five required fields.
- JSON Schema validation.
- Invalid message detection.
- Handling of malformed JSON and missing fields.
- Basic instruction-like input demonstrations.
- Separate main and held-out test datasets.
- Evaluation of classification accuracy.

## 3. Technologies Used

- Python 3.11.9
- JSON
- Regular Expressions
- jsonschema 4.26.0
- Command-line interface

## 4. Project Structure

```text
VisionSpark_Week1_Structured_Output_AI_Assistant/
│
├── main.py
├── assistant.py
├── prompts.py
├── validator.py
├── test_cases.py
├── heldout_tests.py
├── evaluation.py
├── requirements.txt
├── README.md
│
└── reports/
    └── evaluation_report.md
```

## 5. Installation and Setup

### Step 1: Install Python

Install Python 3.11 or a compatible version.

### Step 2: Open the project folder

Open a terminal inside the project directory.

### Step 3: Create a virtual environment

```cmd
python -m venv .venv
```

### Step 4: Activate the virtual environment

For Windows Command Prompt:

```cmd
.venv\Scripts\activate
```

### Step 5: Install dependencies

```cmd
pip install -r requirements.txt
```

## 6. Running the Assistant

Run the following command:

```cmd
python main.py
```

Select a routing version:

- Enter 1 for Version 1 – Basic.
- Enter 2 for Version 2 – Improved.

Enter a student message to receive a structured JSON response.

Type `exit` to close the application.

## 7. Running the Evaluation

Execute:

```cmd
python evaluation.py
```

The evaluation program tests:

- Version 1 and Version 2 classification.
- Main test dataset.
- Separate held-out test dataset.
- Invalid student messages.
- JSON validation edge cases.
- Basic guardrail demonstrations.

The evaluation results are displayed in the terminal.

Refer to `reports/evaluation_report.md` for the detailed results.

## 8. Example Output

Input:

```text
I cannot access my semester examination results.
```

Output:

```json
{
    "category": "Academic",
    "priority": "Medium",
    "summary": "I cannot access my semester examination results.",
    "department": "Academic Department",
    "response": "Your request has been routed to the Academic Department. The department will review your request."
}
```

## 9. Execution Mode

This project runs in offline simulation mode.

The prompt templates and few-shot examples are documented in `prompts.py`. The classification is implemented using deterministic keyword-based Python logic. No external AI model or paid API is used.

Therefore, the output demonstrates structured response generation and validation, rather than actual LLM inference.

## 10. Known Limitations

- Classification depends on predefined keywords and phrases.
- Unfamiliar student messages may not be classified correctly.
- The test datasets are small and manually prepared.
- The application does not connect to an actual college service desk.
- The guardrail demonstrations are not a guarantee of real-world prompt-injection protection.

## 11. Evaluation Summary

| Dataset | Version 1 | Version 2 |
|---|---:|---:|
| Main Dataset | 83.33% | 100% |
| Held-out Dataset | 87.50% | 100% |

- Invalid message tests: 4/4 passed.
- JSON validation edge cases: 7/7 passed.
- Interactive tests: 2/2 passed.

## 12. Conclusion

The project demonstrates prompt design, structured JSON response generation, message routing, validation, and error handling through an offline Python simulation.
