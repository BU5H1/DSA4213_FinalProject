"""Evaluation helpers for CoT / SC / L2M experiments."""

from prompts import DIRECT, COT, SC, L2M

def evaluate(model, dataset, strategy):
    """Template evaluation loop. Fill in with actual model calls."""
    correct = 0
    for example in dataset:
        q = example["question"]
        gold = example["answer"]
        # TODO: call your model here
        pred = gold  # placeholder
        if str(pred).strip() == str(gold).strip():
            correct += 1
    return correct / len(dataset)
