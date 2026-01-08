"""Entry point for running experiments.

This is a scaffold; plug in your own model and dataset loading code.
"""

from prompts import DIRECT, COT, SC, L2M
from evaluate import evaluate

TASKS = ["gsm8k", "strategyqa", "last_letter"]
METHODS = [DIRECT, COT, SC, L2M]

def main():
    for task in TASKS:
        # TODO: load dataset for this task
        dataset = []  # replace with real data
        for method in METHODS:
            acc = evaluate(model=None, dataset=dataset, strategy=method)
            print(f"Task={task} | Method={method.name} | Acc={acc:.3f}")

if __name__ == "__main__":
    main()
