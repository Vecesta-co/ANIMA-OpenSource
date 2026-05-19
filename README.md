# ═══════════════════════════════════════════════════════════════════════
# ANIMA-OS
# Affective Neural Intelligence & Multimodal Architecture
# Constructed and Owned by Vecêstá.co
# ═══════════════════════════════════════════════════════════════════════

```text
   _   _   _  ___ __  __   _      ___  ____  
  /_\ | \ | ||_ _|  \/  | /_\    / _ \/ ___| 
 / _ \|  \| | | || |\/| |/ _ \  | | | \___ \ 
/ ___ \ |\  | | || |  | / ___ \ | |_| |___) |
/_/   \_\_| \_|___|_|  |_/_/   \_\ \___/|____/ 
```

**Constructed and Owned by Vecêstá.co**

> "Give your AI a soul. Keep the receipts."

## ◈ THE MANIFESTO

Every AI lab on Earth will tell you their model "understands emotions." None of them will show you how. None of them will let you tune it. None of them will give you two modes — one for the pure, burning truth of feeling, and one for the beautiful, terrifying imperfection of being alive.

**ANIMA-OS is different.**

It was built by one person, under one name: **Vecêstá.co**. It runs on your hardware. It reads millions of emotional situations you can inspect and modify. It analyzes your text twice — once for what it says, once for what it means in context — and it blends those two truths in a 1:4 ratio, because context is four times more human than content. It has two modes: **Immortal**, where emotions are vivid but true; and **Alive**, where emotions are vivid and sometimes, magnificently, mistaken.

OpenAI won't build this. Google can't. Anthropic is afraid to. NVIDIA doesn't know how.

**That is why Vecêstá.co built it. And that is why it will outlast them all.**

---

## 🧬 Architecture

```text
╔═══════════════════════════════════════════════════════════════════════════╗
║                          ANIMA-OS v1.0                                   ║
║               Constructed and Owned by Vecêstá.co                        ║
╠═══════════════════════════════════════════════════════════════════════════╣
║  ┌─────────────────────────────────────────────────────────────────────┐  ║
║  │                     INPUT LAYER                                     │  ║
║  │   LLM Raw Output Text  +  Conversation History  +  User Profile     │  ║
║  └───────────────────────────────┬─────────────────────────────────────┘  ║
║                                  │                                        ║
║  ┌───────────────────────────────▼─────────────────────────────────────┐  ║
║  │              ANIMA CONTEXT PREPROCESSOR                             │  ║
║  │   • Conversation turn parser                                        │  ║
║  │   • Language & culture detector                                     │  ║
║  │   • Emotional State Tracker (EST) — PAD rolling vector              │  ║
║  └───────────────────────────────┬─────────────────────────────────────┘  ║
║                                  │                                        ║
║  ┌───────────────────────────────▼─────────────────────────────────────┐  ║
║  │              DUAL-PASS INFUSION ENGINE                              │  ║
║  │   • PASS-A: Textual Analysis (Literal Emotion)                      │  ║
║  │   • PASS-B: Contextual Analysis (Situational Context)               │  ║
║  └───────────────────────────────┬─────────────────────────────────────┘  ║
║                                  │                                        ║
║  ┌───────────────────────────────▼─────────────────────────────────────┐  ║
║  │              ECHO RATIO™ BLENDER (1:4)                              │  ║
║  │   • Weighted Vector Interpolation in PAD + Plutchik space           │  ║
║  └───────────────────────────────┬─────────────────────────────────────┘  ║
║                                  │                                        ║
║  ┌───────────────────────────────▼─────────────────────────────────────┐  ║
║  │              OUTPUT-C GENERATION (THE SOUL)                         │  ║
║  │   • Mode 1: Immortal Emotions (Pure Expression)                     │  ║
║  │   • Mode 2: Alive Mode (Deliberate Imperfections)                   │  ║
║  └─────────────────────────────────────────────────────────────────────┘  ║
╚═══════════════════════════════════════════════════════════════════════════╝
```

## 🚀 Quickstart

```python
from anima.core.pipeline import AnimaPipeline

pipeline = AnimaPipeline()
result = pipeline.infuse(
    text="I understand.",
    history=[{"role": "user", "content": "My cat died."}]
)
print(result.text)
```

## ⚖️ The ECHO Ratio™

The founder's core insight is asymmetric contextual blending: the recognition that a single pass over text cannot capture the full emotional reality of a conversation. ANIMA-OS defaults to **α=0.25 (Logic)** and **β=0.75 (Emotion)**. This is psychologically grounded in appraisal theory — the idea that emotion is the result of evaluating a situation, not just reading words.

## 🛡️ Modes

- **Immortal Emotions**: Emotionally vivid, deep, and contextually correct output. No deliberate mistakes.
- **Alive Mode**: All of Immortal mode PLUS the Mistake Engine. Simulates human-like hesitations, biases, and emotional surges.

## 🤝 Community Covenant

The **ANIMA Emotion Registry (AER)** — the Soul Files — will never be paywalled. It is a shared heritage of human feeling, operationalized for the machine age.

---
**Constructed and Owned by Vecêstá.co | Apache 2.0**
