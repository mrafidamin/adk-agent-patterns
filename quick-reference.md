# Quick Reference

## Model Selection Strategy

1. **Start with Gemini Pro:** Use for prototyping, quality baselines, and complex reasoning.
2. **Optimize with Gemini Flash:** Use for production, high-volume workloads, and cost optimization.
3. **Always perform gap analysis:** Compare model behavior when switching from Gemini Pro to Gemini Flash.

## Temperature Guide

| Temperature | Recommended Use |
| --- | --- |
| `0.0-0.3` | Facts, data extraction, code generation, and consistency |
| `0.4-1.0` | Balanced chat, general assistance, and customer support |
| `1.1-2.0` | Creative writing, divergent brainstorming, and marketing copy |

## Safety Thresholds

| Threshold | Level | Recommended Use |
| --- | --- | --- |
| `BLOCK_LOW_AND_ABOVE` | Strictest | Children and public-facing applications |
| `BLOCK_MEDIUM_AND_ABOVE` | Standard | Business and general use |
| `BLOCK_ONLY_HIGH` | Relaxed | Research and internal tools |
| `BLOCK_NONE` / `OFF` | Fully permissive | Unconstrained raw generation |

## When to Use What

| Feature | Use Case |
| --- | --- |
| `BuiltInPlanner` | Thinking-capable Gemini models, multi-step tasks, and task dependencies |
| `PlanReActPlanner` | Non-Gemini models that require structured planning |
| `output_schema` | Pydantic `BaseModel` for structured JSON output |
| `output_key` | Passing data between agents or extracting simple values |

## Instruction Patterns

- **Identity:** `[Name], [Role], [Expertise]`
- **Mission:** What the agent does
- **Methodology:** How the agent works
- **Boundaries:** `Never` / `Always` lists
- **Few-shot:** Input -> Output examples

## Source

- [Google Skills course bundle](https://www.skills.google/paths/3545/course_templates/1564/html_bundles/686143)