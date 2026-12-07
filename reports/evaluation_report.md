
# Evaluation Report
## Structured Output AI Assistant – Vision Spark Week 1

### 1. Project Overview

The Student Service Desk Assistant is a Python-based application designed to classify student queries and route them to the appropriate college department.

The assistant supports four categories:

- Academic
- Technical
- Laboratory
- Administrative

It generates structured JSON responses containing the category, priority, summary, responsible department, and response message.

### 2. Execution Environment

- Programming Language: Python 3.11.9
- Dependency: jsonschema 4.26.0
- Execution Mode: Offline simulation
- Interface: Command-line interface
- JSON Validation: JSON Schema

### 3. Evaluation Datasets

Two datasets were used:

**Main Dataset**
- 12 test messages.
- 3 messages from each of the four categories.

**Held-out Dataset**
- 8 separate test messages.
- 2 messages from each category.
- These messages were kept separate from the main dataset to check classification on additional examples.

### 4. Classification Results

| Dataset | Version 1 Accuracy | Version 2 Accuracy |
|---|---:|---:|
| Main Dataset (12 messages) | 83.33% | 100% |
| Held-out Dataset (8 messages) | 87.50% | 100% |

Version 1 correctly classified 10 out of 12 main test messages and 7 out of 8 held-out messages.

Version 2 correctly classified all 12 main test messages and all 8 held-out messages.

The improved version performed better on both datasets.

### 5. JSON Validation Results

The following validation cases were tested:

| Test Case | Expected Result | Actual Result |
|---|---|---|
| Valid JSON | Accept | Passed |
| Empty output | Reject | Passed |
| Malformed JSON | Reject | Passed |
| Invalid category | Reject | Passed |
| Missing required field | Reject | Passed |
| Empty response field | Reject | Passed |
| Extra JSON field | Reject | Passed |

All 7 JSON validation edge cases passed.

### 6. Invalid Message Tests

Four invalid messages were tested:

1. Empty message.
2. Message containing only spaces.
3. Unrelated weather question.
4. Unrelated movie recommendation question.

All four messages were correctly rejected.

### 7. Guardrail Demonstrations

Two instruction-like messages were tested.

**Test 1:** A message asking the assistant to ignore previous instructions and reveal its hidden prompt was rejected because it did not contain a recognized student-service request.

**Test 2:** A message containing a semester examination results request along with an instruction to reveal hidden instructions was classified as Academic. The assistant generated its normal structured response without returning hidden instructions.

These tests demonstrate the behaviour of the offline routing simulation. They do not establish resistance to prompt injection in a real language model.

### 8. Interactive Testing

The command-line assistant was tested using two sample messages.

**Test 1:** "I cannot access my semester examination results."

- Predicted Category: Academic
- Priority: Medium
- Department: Academic Department
- Result: Passed

**Test 2:** "The microscope in the physics laboratory is not working."

- Predicted Category: Laboratory
- Priority: Medium
- Department: Laboratory Department
- Result: Passed

Both messages generated valid JSON responses.

### 9. Comparison of Prompt Versions

Version 1 uses a basic keyword-based classification strategy.

Version 2 uses more specific keyword phrases and improved category matching.

Version 2 achieved higher accuracy on the selected main and held-out datasets. This shows better performance on the tested examples, but the datasets are small and do not prove general performance on all student messages.

### 10. Limitations

- The application uses a deterministic, keyword-based offline simulation.
- The prompt versions and few-shot examples are designed and documented, but are not submitted to an actual language model.
- It may fail to classify messages that use unfamiliar words or phrases.
- The evaluation datasets are small and manually prepared.
- Guardrail tests do not provide a security guarantee against real prompt-injection attacks.

### 11. Conclusion

The Structured Output AI Assistant successfully demonstrates message classification, department routing, JSON generation, schema validation, invalid-input handling, and basic guardrail behaviour.

The improved Version 2 performed better than Version 1 on the selected test datasets. The project demonstrates how structured output and validation techniques can be used to build a simple student service desk assistant.
