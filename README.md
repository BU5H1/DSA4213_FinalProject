# Evaluating Chain-of-Thought Reasoning Techniques on Complex Reasoning Tasks

This repository contains the code, report structure, and slides for my DSA4213 NLP project at the National University of Singapore.

**Author:** Chen Yutian  
**Course:** DSA4213 — Natural Language Processing  

---

## Project Overview

Large Language Models (LLMs) are powerful but often unreliable in complex reasoning tasks.  
This project evaluates four prompting strategies:

1. Direct Answer  
2. Chain-of-Thought (CoT)  
3. Self-Consistency (SC)  
4. Least-to-Most (L2M)  

across three datasets (GSM8K, StrategyQA, Last Letter) and three models (GPT-4o-mini, LLaMA-3–8B, Mistral-7B).

---

## Repository Structure

- `report/` — final PDF report (to be added manually)
- `slides/` — presentation materials
- `figures/` — plots generated from experiments
- `code/` — experiment scripts
- `data/` — notes or preprocessed data (no raw datasets committed)

---

## How to Run (template)

1. Install dependencies:

```bash
pip install -r requirements.txt
```

2. Run experiments:

```bash
python code/run_experiments.py
```

3. Generate evaluation metrics and figures:

```bash
python code/evaluate.py
```

Please see the report for detailed methodology and results.
