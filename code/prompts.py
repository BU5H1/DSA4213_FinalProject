"""Prompt templates for different reasoning strategies."""

class Prompt:
    def __init__(self, name, template, samples=1):
        self.name = name
        self.template = template
        self.samples = samples

DIRECT = Prompt(
    name="direct",
    template="Q: {question}\nA:"
)

COT = Prompt(
    name="cot",
    template="Q: {question}\nA: Let's think step by step."
)

SC = Prompt(
    name="self_consistency",
    template=COT.template,
    samples=10,
)

L2M = Prompt(
    name="least_to_most",
    template=(
        "You are a careful problem solver. Break the problem into smaller " 
        "subproblems and solve them one by one.\n\nQ: {question}\nA:"
    )
)
