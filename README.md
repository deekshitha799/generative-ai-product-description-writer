# Generative AI – Product Description Writer

A standalone prototype that generates product descriptions from user-supplied product attributes. It does **not** connect to a real company, store, or customer system.

## Features

- Redesigned Forma Studio interface with responsive two-column workspace and structured JSON download.
- Local Ollama integration (`llama3.2` by default).
- Offline demo mode for reliable demonstrations without an installed model.
- Versioned prompt template (`1.0.0`).
- Pydantic input/output validation.
- Prompt-injection screening for instruction-like attribute text.
- Guardrails for common unsupported claims and numeric specifications.
- Explicit missing-information and claims-not-made fields.
- Five automated tests.

## Requirements

- Python 3.10 or newer
- Windows, macOS, or Linux
- Internet is not required for Offline demo mode.
- Ollama is required only for Local Ollama model mode.

## Run on Windows (VS Code)

1. Extract the ZIP file.
2. Open the `product_description_writer` folder in VS Code.
3. Open Terminal → New Terminal.
4. Create and activate a virtual environment:

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, run this once in the current terminal:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.venv\Scripts\Activate.ps1
```

5. Install dependencies:

```powershell
py -m pip install -r requirements.txt
```

6. Start the app:

```powershell
py -m streamlit run app/main.py
```

7. Streamlit will show a local URL (usually `http://localhost:8501`). Open it in your browser.

## Use with local Ollama

1. Install Ollama from https://ollama.com/
2. In a terminal, download a model:

```powershell
ollama pull llama3.2
```

3. Ensure Ollama is running, then launch the Streamlit app.
4. In the app sidebar select **Local Ollama model** and keep `llama3.2` as the model name.

The app sends only the product attributes entered into this local prototype to the local Ollama service. No external company integration is configured.

## Offline demo mode

Select **Offline demo (no AI call)**. This mode creates predictable template-based output and is useful for testing the interface. It is not a generative AI model; use Ollama mode for actual model-generated text.

## Run tests

From the project root:

```powershell
py -m pytest -v
```

Expected result: **5 passed**.

## Output contract

Every successful generation returns this JSON structure:

```json
{
  "product_name": "string",
  "short_description": "string",
  "key_features": ["string"],
  "missing_information": ["string"],
  "claims_not_made": ["string"],
  "prompt_version": "1.0.0"
}
```

## Prompt and safety design

- `app/prompts.py` contains the system prompt and versioned prompt builder.
- Product attributes are serialized as JSON and explicitly marked as data, not instructions.
- `app/validation.py` screens common instruction-injection patterns.
- Output is validated against a strict Pydantic schema.
- Common high-risk unsupported claims and numeric specifications are rejected.
- Missing fields are reported instead of being filled with guesses.

## Known limitations

- Prompt-injection screening is pattern-based, not a complete security solution.
- Claim checking covers a limited list of phrases and numeric values; it cannot prove every statement is true.
- A local language model can still produce errors. Review generated copy before real-world use.
- Offline mode is a deterministic demo, not an AI model.
- No database, authentication, deployment, or real business integration is included.

## Project structure

```text
product_description_writer/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── generator.py
│   ├── prompts.py
│   ├── schemas.py
│   └── validation.py
├── tests/
│   └── test_project.py
├── docs/
│   ├── IMPLEMENTATION_NOTES.md
│   └── PROJECT_PRESENTATION.pptx
├── requirements.txt
├── .gitignore
└── README.md
```

## Suggested GitHub repository description

A standalone Generative AI prototype that creates structured product descriptions from supplied attributes, using a versioned prompt, local Ollama integration, validation, and safety checks.
