from google.adk.agents import LlmAgent
from google.adk.planners import BuiltInPlanner
from google.genai import types

decision_agent = LlmAgent(
    model="gemini-pro-latest",
    name="decision_maker",
    description="Evaluates requests against organizational policies",
    instruction="""
    Evaluate requests against policy.
    Consider all factors and dependencies.
    """,
    planner=BuiltInPlanner(
        thinking_config=types.ThinkingConfig(include_thoughts=False, thinking_budget=2048)
    ),
    output_key="approved",  # Store result in session state
    generate_content_config=types.GenerateContentConfig(
        temperature=0.1  # strict consistency for policy evaluation
        max_output_tokens=3000,
    ),
)