from pydantic import BaseModel, Field, ConfigDict
from typing import List

class ProductInput(BaseModel):
    model_config = ConfigDict(extra="forbid")
    product_name: str = Field(min_length=2, max_length=100)
    category: str = Field(min_length=2, max_length=80)
    features: str = Field(min_length=3, max_length=1200)
    material: str = Field(default="", max_length=120)
    dimensions: str = Field(default="", max_length=120)
    intended_use: str = Field(default="", max_length=240)
    tone: str = Field(default="Professional", max_length=40)

class ProductDescription(BaseModel):
    model_config = ConfigDict(extra="forbid")
    product_name: str
    short_description: str
    key_features: List[str]
    missing_information: List[str]
    claims_not_made: List[str]
    prompt_version: str
