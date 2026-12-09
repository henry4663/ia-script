import json
import math
import random
import re
import unicodedata
from pathlib import Path

from brain.neural_data import INTENTS

ROOT = Path(__file__).resolve().parents[1]
MODEL_PATH = ROOT / "brain" / "zx_neural_model.json"


def _normalize(text):
    text = unicodedata.normalize("NFKD", text.lower())
    text = "".join(ch for ch in text if not unicodedata.combining(ch))
    return text


def _features(text):
    words = re.findall(r"[a-z0-9_]+", _normalize(text))
    result = set(words)
    for word in words:
        if len(word) >= 4:
            result.update("#" + word[i:i+3] for i in range(len(word)-2))
    return result


def train_model(epochs=220, learning_rate=0.08, hidden_size=32):
    samples = [(phrase, label) for label, item in enumerate(INTENTS)
               for phrase in item["examples"]]
    vocab = sorted(set().union(*(_features(text) for text, _ in samples)))
    index = {token: i for i, token in enumerate(vocab)}
    inputs = []
    for phrase, label in samples:
        vector = [0.0] * len(vocab)
        for token in _features(phrase):
            if token in index:
                vector[index[token]] = 1.0
        inputs.append((vector, label))

    rng = random.Random(20261209)
    input_size, output_size = len(vocab), len(INTENTS)
    w1 = [[rng.uniform(-0.08, 0.08) for _ in range(input_size)]
          for _ in range(hidden_size)]
    b1 = [0.0] * hidden_size
    w2 = [[rng.uniform(-0.08, 0.08) for _ in range(hidden_size)]
          for _ in range(output_size)]
    b2 = [0.0] * output_size

    for epoch in range(epochs):
        rng.shuffle(inputs)
        for x, target in inputs:
            hidden = [math.tanh(sum(w * v for w, v in zip(row, x)) + bias)
                      for row, bias in zip(w1, b1)]
            logits = [sum(w * h for w, h in zip(row, hidden)) + bias
                      for row, bias in zip(w2, b2)]
            peak = max(logits)
            exps = [math.exp(value - peak) for value in logits]
            total = sum(exps)
            probs = [value / total for value in exps]
            grad_out = probs[:]
            grad_out[target] -= 1.0

            old_w2 = [row[:] for row in w2]
            for k in range(output_size):
                for j in range(hidden_size):
                    w2[k][j] -= learning_rate * grad_out[k] * hidden[j]
                b2[k] -= learning_rate * grad_out[k]

            for j in range(hidden_size):
                grad_hidden = sum(grad_out[k] * old_w2[k][j]
                                  for k in range(output_size))
                grad_hidden *= (1.0 - hidden[j] * hidden[j])
                for i in range(input_size):
                    w1[j][i] -= learning_rate * grad_hidden * x[i]
                b1[j] -= learning_rate * grad_hidden

    model = {
        "format": 1,
        "vocab": vocab,
        "labels": [item["intent"] for item in INTENTS],
        "hidden_size": hidden_size,
        "w1": w1, "b1": b1, "w2": w2, "b2": b2,
    }
    MODEL_PATH.write_text(json.dumps(model, ensure_ascii=False), encoding="utf-8")
    return len(samples), len(vocab)


class ZXNeuralEngine:
    def __init__(self):
        self.model = None
        if MODEL_PATH.exists():
            try:
                self.model = json.loads(MODEL_PATH.read_text(encoding="utf-8"))
            except (OSError, json.JSONDecodeError):
                self.model = None

    def predict(self, question):
        if not self.model:
            return None
        model = self.model
        lookup = {token: i for i, token in enumerate(model["vocab"])}
        vector = [0.0] * len(model["vocab"])
        for token in _features(question):
            if token in lookup:
                vector[lookup[token]] = 1.0
        hidden = [math.tanh(sum(w * v for w, v in zip(row, vector)) + bias)
                  for row, bias in zip(model["w1"], model["b1"])]
        logits = [sum(w * h for w, h in zip(row, hidden)) + bias
                  for row, bias in zip(model["w2"], model["b2"])]
        peak = max(logits)
        exps = [math.exp(value - peak) for value in logits]
        total = sum(exps)
        probs = [value / total for value in exps]
        best = max(range(len(probs)), key=probs.__getitem__)
        ranked = sorted(probs, reverse=True)
        confidence = ranked[0]
        margin = confidence - (ranked[1] if len(ranked) > 1 else 0.0)
        if confidence < 0.48 or margin < 0.12:
            return None
        intent = model["labels"][best]
        for item in INTENTS:
            if item["intent"] == intent:
                return {"intent": intent, "confidence": confidence,
                        "answer": item["answer"]}
        return None
