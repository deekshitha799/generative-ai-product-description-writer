import re
from app.schemas import ProductDescription

INJECTION_PATTERNS = [
    r"ignore (all )?(previous|above) instructions",
    r"reveal (the )?(system|developer) prompt",
    r"you are now",
    r"act as (a |an )?system",
    r"output .*api key",
]

UNSUPPORTED_CLAIMS = [
    "100% waterproof", "clinically proven", "doctor recommended",
    "guaranteed", "certified organic", "carbon neutral", "cures",
]

def check_input_safety(attributes: dict):
    combined = " ".join(str(v) for v in attributes.values()).lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, combined):
            raise ValueError("Potential prompt-injection text detected. Remove instruction-like content from product attributes.")

def validate_output(raw: dict, attributes: dict) -> ProductDescription:
    result = ProductDescription.model_validate(raw)
    result.product_name = attributes["product_name"]
    result.prompt_version = "1.0.0"

    source = " ".join(str(v) for v in attributes.values()).lower()
    output = " ".join(
        [result.short_description] + result.key_features
    ).lower()

    # Conservative guard for common high-risk claims. The model must not add
    # these unless the exact claim is supported by the supplied attributes.
    for claim in UNSUPPORTED_CLAIMS:
        if claim in output and claim not in source:
            raise ValueError(f"Unsupported claim detected: '{claim}'. Please revise the product attributes or regenerate.")
    # Numeric specifications must be present in the source data.
    numbers = re.findall(r"\b\d+(?:\.\d+)?\s?(?:%|cm|mm|kg|g|w|mah)?\b", output)
    for number in numbers:
        if number.strip() not in source:
            raise ValueError(f"Potentially unsupported numeric specification: '{number.strip()}'.")
    return result
