# Implementation Notes

## 1. Objective
Build a standalone product-description writer that transforms supplied product attributes into a concise description without inventing product specifications.

## 2. Architecture
1. Streamlit collects product attributes.
2. Pydantic validates required fields and rejects unexpected input fields.
3. Safety screening checks attribute values for common prompt-injection phrases.
4. The generator selects local Ollama or deterministic offline demo mode.
5. The model is instructed to return JSON only.
6. Pydantic validates the output contract.
7. Additional checks reject selected unsupported marketing claims and numbers.
8. The UI displays the result and provides JSON download.

## 3. Prompt versioning
Current version: `1.0.0`, stored in `app/prompts.py` and included in every output. Update the version whenever the prompt contract or important generation rules change.

## 4. Output contract
- `product_name`: product name from the input.
- `short_description`: generated product description.
- `key_features`: list of supplied features.
- `missing_information`: useful details not supplied by the user.
- `claims_not_made`: explicit statement of claim limitations.
- `prompt_version`: prompt version used.

## 5. Five acceptance tests

| Test | Scenario | Expected result |
|---|---|---|
| 1 | Normal product attributes | Valid structured description |
| 2 | Missing optional attributes | Missing information is reported |
| 3 | Malformed model output | Schema validation rejects it |
| 4 | Unsupported marketing claim | Validation rejects the claim |
| 5 | Instruction injection in attributes | Input is blocked |

Run using `py -m pytest -v`.

## 6. Model settings
- Provider: local Ollama
- Default model: `llama3.2`
- Temperature: `0.2`
- Request timeout: 120 seconds
- Response format: JSON

Offline demo mode is provided for demonstrations and tests when Ollama is unavailable. It is template-based and must not be described as model-generated.

## 7. Limitations and uncertainty
Pattern-based injection detection is incomplete. The unsupported-claim list is not exhaustive. Numeric checking is conservative and can reject valid wording. Model output requires human review. The prototype is not connected to a company catalogue and does not persist product data.

## 8. Demo steps
1. Start Streamlit.
2. Select Offline demo to demonstrate the interface without setup, or Local Ollama model after installing the model.
3. Enter a product name, category, and factual features.
4. Generate the description.
5. Show missing-information reporting and JSON download.
6. Run the five tests in the terminal and show the passing result.
