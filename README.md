# Lumen: A Socratic Introspection Tool

Lumen is a Socratic introspection tool designed to help users illuminate their story through thoughtful questioning. Rather than providing validation or immediate answers, Lumen guides users toward deeper self-understanding through carefully crafted questions that encourage meaningful introspection.

## What Is Lumen?

Lumen applies the Socratic method to personal introspection, asking questions that help users delve deeper into and challenge their beliefs about their own emotions and life conditions. Unlike mainstream LLM platforms that prioritize validation and positive reinforcement, Lumen focuses on helping users identify the root causes of their problems and develop actionable insights.

The philosophy behind Lumen is simple: the most important problems in life are solved not through validation, but through meaningful thought. Lumen acts as a friend who helps you identify your path to escape an emotional hole, rather than simply telling you everything will be okay.

## Technology Stack

- **Marimo Notebook**: Used for easy distribution and lowering the barrier to entry for non-coders
- **Modal**: GPU acceleration on PyTorch
- **Language Model**: Qwen2.5-7B-Instruct / Qwen2.5-14B (after testing multiple models including Phi-3, Mistral, and Llama variants)
- **Frontend**: Custom HTML/CSS with Crimson Pro typeface and CSS keyframe animations

## Key Features

- Socratic questioning approach that pushes beyond surface-level responses
- Conversational memory that draws connections across multiple exchanges
- Thoughtful pacing that gives users space to think and write
- Focus on helping users trace emotions back to their source

## Influences

This project draws inspiration from:
- **Alan Turing's "Computing Machinery and Intelligence"**: Using AI as a modular extension to cognitive capabilities rather than a replacement
- **Jesse Zhang's "Ghost Writing"**: Using AI to help users write their own story through guided reflection
- **ELIZA (1966)**: Extended with better memory and deeper questioning to move beyond surface-level interactions

## Current Status & Future Development

Lumen is currently a prototype. Future improvements include:
- Implementing a more efficient memory system for longer, more coherent conversations
- Optimizing memory to allow smaller models to generate more insightful responses
- Addressing occasional language switching issues in the current model

## Development

Built with assistance from Claude (Anthropic) for development, debugging, and research.

---

*"The unexamined life is not worth living." - Socrates*
