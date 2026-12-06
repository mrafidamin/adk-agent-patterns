from google.adk.agents import LlmAgent
from pydantic import BaseModel, Field
from typing import List, Dict, Any
from google.genai import types

class Entity(BaseModel):
    type: str = Field(description="Entity type")
    value: str = Field(description="Entity value")
    confidence: float = Field(description="Confidence score 0-1")

class ExtractionOutput(BaseModel):
    entities: List[Entity] = Field(description="Extracted entities")
    relationships: List[str] = Field(description="Relationships found")
    metadata: Dict[str, Any] = Field(default_factory=dict, description="Extraction metadata")

extractor = LlmAgent(
    model="gemini-flash-latest",
    name="data_extractor",
    description="Extracts structured entities and relationships from raw text",
    instruction="Extract structured data from text",
    output_schema=ExtractionOutput,
    generate_content_config=types.GenerateContentConfig(
        temperature=0.1  # Low for deterministic extraction
        thinking_config=types.ThinkingConfig(
            thinking_budget=0
        ), #  Preserve entire token budget for output
        max_output_tokens=1000,
    ),
)