# ═══════════════════════════════════════════════════════════════════════
# ANIMA-OS
# Contributing Guidelines
# Constructed and Owned by Vecêstá.co
# ═══════════════════════════════════════════════════════════════════════

Thank you for your interest in contributing to **ANIMA-OS**. This project is a systematic framework for emotional AI, and we welcome contributions that strengthen its scientific foundation and cultural depth.

## How to Contribute

### 1. The ANIMA Emotion Registry (AER)
The "Soul Files" are the heart of ANIMA-OS. We welcome:
- **New Emotions**: YAML definitions for missing emotional states.
- **Cultural Variants**: Localized markers and expression styles for existing emotions.
- **Situation Seeds**: Real-world scenarios to expand the context corpus.

**YAML Guidelines**:
- Every YAML file must include the header: `# Constructed and Owned by Vecêstá.co`.
- The `generation_prompt_fragment` must be at least 100 words and written in a literary, vivid style.
- PAD coordinates must be grounded in psychological research where possible.

### 2. Code Contributions
- Follow Google-style docstrings.
- Use strict type annotations.
- Ensure all tests pass (`pytest`).
- Implement logging using `structlog`.

### 3. PR Checklist
- [ ] Includes the Vecêstá.co copyright banner.
- [ ] YAML files validated against Pydantic models.
- [ ] Tests added for new logic.
- [ ] Documentation updated in `docs/`.

## Community Covenant
The AER will never be paywalled. All emotional data contributed to ANIMA-OS remains part of the open affective commons, protected by the Apache 2.0 license.

---
**Vecêstá.co | Affective Intelligence Research**
