import json
import requests
from app.prompts import SYSTEM_PROMPT, build_prompt, PROMPT_VERSION
from app.validation import check_input_safety, validate_output

def offline_generate(a: dict) -> dict:
    """Predictable offline mode for demos and tests; it does not call an AI model."""
    details = [a["category"], a["features"]]
    if a.get("material"):
        details.append("Material: " + a["material"])
    if a.get("dimensions"):
        details.append("Dimensions: " + a["dimensions"])
    if a.get("intended_use"):
        details.append("Intended use: " + a["intended_use"])
    description = f"{a['product_name']} is a {a['category'].lower()} product. " + " ".join(details[1:])
    features = [x.strip() for x in a["features"].split(",") if x.strip()]
    missing = []
    for field, label in [
        ("material", "Material details"), ("dimensions", "Dimensions"),
        ("intended_use", "Intended use")
    ]:
        if not a.get(field):
            missing.append(label)
    return {
        "product_name": a["product_name"],
        "short_description": description,
        "key_features": features[:6],
        "missing_information": missing,
        "claims_not_made": ["No unprovided performance, safety, certification, warranty or compatibility claims were added."],
        "prompt_version": PROMPT_VERSION,
    }

def ollama_generate(a: dict, model: str = "llama3.2", base_url: str = "http://localhost:11434") -> dict:
    payload = {
        "model": model,
        "stream": False,
        "format": "json",
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": build_prompt(a)}
        ],
        "options": {"temperature": 0.2}
    }
    response = requests.post(f"{base_url.rstrip('/')}/api/chat", json=payload, timeout=120)
    response.raise_for_status()
    content = response.json()["message"]["content"]
    return json.loads(content)

def generate_description(attributes: dict, provider: str = "offline", model: str = "llama3.2"):
    check_input_safety(attributes)
    if provider == "ollama":
        raw = ollama_generate(attributes, model=model)
    else:
        raw = offline_generate(attributes)
    return validate_output(raw, attributes)
