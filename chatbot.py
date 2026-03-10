"""
Intelligent Customer Support Chatbot - NLP Intent Matching Module
Uses TF-IDF-like bag-of-words and cosine similarity (pure Python implementation)
"""

import json
import re
import random
import math
from pathlib import Path
from collections import Counter


def tokenize(text: str) -> list:
    """Split text into words, lowercase, remove empty tokens."""
    text = text.lower().strip()
    text = re.sub(r"[^\w\s]", " ", text)
    return [w for w in text.split() if len(w) > 1]


def tfidf_vector(tokens: list, vocab: dict, idf: dict) -> list:
    """Compute TF-IDF vector for tokens given vocabulary and IDF scores."""
    tf = Counter(tokens)
    n = len(tokens)
    vec = [0.0] * len(vocab)
    for word, idx in vocab.items():
        if word in tf:
            tf_val = tf[word] / max(n, 1)
            vec[idx] = tf_val * idf.get(word, 1.0)
    return vec


def cosine_similarity(a: list, b: list) -> float:
    """Compute cosine similarity between two vectors."""
    dot = sum(x * y for x, y in zip(a, b))
    norm_a = math.sqrt(sum(x * x for x in a))
    norm_b = math.sqrt(sum(x * x for x in b))
    if norm_a == 0 or norm_b == 0:
        return 0.0
    return dot / (norm_a * norm_b)


class Chatbot:
    def __init__(self, intents_path: str = "intents.json"):
        self.intents_path = Path(intents_path)
        self.intents_data = None
        self.vocab = {}
        self.idf = {}
        self.training_texts = []
        self.training_tags = []
        self.similarity_threshold = 0.25
        self.fallback_response = (
            "I'm sorry, I don't quite understand that. Could you please rephrase your question? "
            "You can ask about our products, order status, refund policy, or technical support."
        )
        self.load_intents()

    def preprocess(self, text: str) -> str:
        """Preprocess user input: lowercase and remove punctuation."""
        if not text or not isinstance(text, str):
            return ""
        text = text.lower().strip()
        text = re.sub(r"[^\w\s]", " ", text)
        text = re.sub(r"\s+", " ", text)
        return text.strip()

    def load_intents(self) -> None:
        """Load intents from JSON file."""
        try:
            with open(self.intents_path, "r", encoding="utf-8") as f:
                data = json.load(f)
                self.intents_data = data.get("intents", [])
        except FileNotFoundError:
            raise FileNotFoundError(f"Intents file not found: {self.intents_path}")
        except json.JSONDecodeError as e:
            raise ValueError(f"Invalid JSON in intents file: {e}")

        self._build_training_data()
        self._build_vocab_and_idf()

    def _build_training_data(self) -> None:
        """Build training texts and tags from intents."""
        self.training_texts = []
        self.training_tags = []
        for intent in self.intents_data:
            tag = intent.get("tag", "")
            patterns = intent.get("patterns", [])
            for pattern in patterns:
                tokens = tokenize(pattern)
                if tokens:
                    self.training_texts.append(tokens)
                    self.training_tags.append(tag)

    def _build_vocab_and_idf(self) -> None:
        """Build vocabulary and IDF scores from training data."""
        doc_freq = Counter()
        for tokens in self.training_texts:
            for w in set(tokens):
                doc_freq[w] += 1

        self.vocab = {w: i for i, w in enumerate(sorted(doc_freq.keys()))}
        n_docs = len(self.training_texts)
        self.idf = {
            w: math.log((n_docs + 1) / (doc_freq[w] + 1)) + 1
            for w in self.vocab
        }

        self.training_vectors = [
            tfidf_vector(tokens, self.vocab, self.idf)
            for tokens in self.training_texts
        ]

    def _get_response_for_tag(self, tag: str) -> str:
        """Get a random response for the given intent tag."""
        for intent in self.intents_data:
            if intent.get("tag") == tag:
                responses = intent.get("responses", [])
                if responses:
                    return random.choice(responses)
        return self.fallback_response

    def _check_keyword_override(self, text_lower: str) -> str | None:
        """
        Check for strong keyword signals that should override TF-IDF matching.
        Returns intent tag if matched, else None.
        """
        keyword_intents = [
            (["defective", "broken", "faulty", "doesnt work", "does not work", "stopped working", "not working"], "technical_support"),
            (["where is my order", "track order", "order status", "order tracking"], "order_status"),
            (["refund", "return policy", "money back"], "refund_policy"),
        ]
        for keywords, tag in keyword_intents:
            if any(kw in text_lower for kw in keywords):
                return tag
        return None

    def get_response(self, user_input: str) -> str:
        """
        Match user query with intents and return appropriate response.
        """
        if not user_input or not user_input.strip():
            return "Please type a message so I can help you."

        text_lower = user_input.lower()

        # Keyword override for critical support terms (e.g. defective, broken)
        override_tag = self._check_keyword_override(text_lower)
        if override_tag:
            return self._get_response_for_tag(override_tag)

        tokens = tokenize(user_input)
        if not tokens:
            return "Could you please provide more details?"

        query_vec = tfidf_vector(tokens, self.vocab, self.idf)

        best_score = -1.0
        best_idx = -1
        for i, train_vec in enumerate(self.training_vectors):
            score = cosine_similarity(query_vec, train_vec)
            if score > best_score:
                best_score = score
                best_idx = i

        if best_idx >= 0 and best_score >= self.similarity_threshold:
            tag = self.training_tags[best_idx]
            return self._get_response_for_tag(tag)
        return self.fallback_response
