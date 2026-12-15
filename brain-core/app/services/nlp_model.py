# -*- coding: utf-8 -*-
import json
import math
import re
import random
import unicodedata
from pathlib import Path
from typing import Dict, List, Tuple

class OptimusNLP:
    """
    Classificador NLP em Python Puro usando TF-IDF e Similaridade de Cosseno.
    Permite classificar intenÃ§Ãµes e buscar respostas a partir de dados de treino locais.
    """
    def __init__(self, dataset_path: str = None):
        if dataset_path is None:
            dataset_path = str(Path(__file__).parent / "dataset.json")
        self.dataset_path = dataset_path
        self.vocabulary: List[str] = []
        self.idf: Dict[str, float] = {}
        # Guarda tuplas: (intencao, lista_de_respostas, vetor_tfidf)
        self.trained_documents: List[Tuple[str, List[str], List[float]]] = []
        self.train()

    def _tokenize(self, text: str) -> List[str]:
        normalized = unicodedata.normalize("NFD", text.casefold())
        normalized = "".join(
            character
            for character in normalized
            if unicodedata.category(character) != "Mn"
        )
        cleaned = re.sub(r'[^\w\s]', '', normalized)
        return [w for w in cleaned.split() if w]

    def train(self):
        try:
            with open(self.dataset_path, "r", encoding="utf-8-sig") as f:
                dataset = json.load(f)
        except Exception as e:
            print(f"âš ï¸ [NLP-ERRO]: Falha ao carregar dataset.json ({e}).")
            dataset = {}

        documents: List[Tuple[str, List[str], List[str]]] = []
        all_tokens = []

        # suportar dois formatos:
        # - formato antigo: intent: { "examples": [...], "responses": [...] }
        # - formato novo: intent: { "file": "strings/intent.json" }
        for intent, data in dataset.items():
            if isinstance(data, dict) and "file" in data:
                file_path = Path(__file__).parent / data["file"]
                try:
                    with open(file_path, "r", encoding="utf-8-sig") as fh:
                        local = json.load(fh)
                    examples = local.get("examples", [])
                    responses = local.get("responses", [])
                except Exception as e:
                    print(f"âš ï¸ [NLP-ERRO]: Falha ao ler {file_path} ({e}).")
                    examples, responses = [], []
            else:
                examples = data.get("examples", []) if isinstance(data, dict) else []
                responses = data.get("responses", []) if isinstance(data, dict) else []

            for ex in examples:
                tokens = self._tokenize(ex)
                if tokens:
                    documents.append((intent, tokens, responses))
                    all_tokens.extend(tokens)

        # Construir vocabulÃ¡rio e IDF
        self.vocabulary = list(sorted(set(all_tokens)))
        N = len(documents)
        self.idf = {}
        if N > 0:
            for word in self.vocabulary:
                df = sum(1 for _, tokens, _ in documents if word in tokens)
                self.idf[word] = math.log((1 + N) / (1 + df)) + 1
        else:
            self.idf = {word: 1.0 for word in self.vocabulary}

        # Vetorizar documentos de treino
        self.trained_documents = []
        for intent, tokens, responses in documents:
            vector = self._vectorize(tokens)
            self.trained_documents.append((intent, responses, vector))

        print(f"ðŸ§  [NLP-LOCAL]: Treinamento concluÃ­do! {len(self.trained_documents)} frases mapeadas em {len(self.vocabulary)} palavras.")
    
    def _vectorize(self, tokens: List[str]) -> List[float]:
        """Calcula o vetor TF-IDF de uma lista de tokens com base no vocabulÃ¡rio."""
        tf_counts = {}
        for token in tokens:
            if token in self.vocabulary:
                tf_counts[token] = tf_counts.get(token, 0) + 1

        vector = []
        for word in self.vocabulary:
            tf = tf_counts.get(word, 0)
            tfidf = tf * self.idf.get(word, 0.0)
            vector.append(tfidf)
        return vector

    def _cosine_similarity(self, vec_a: List[float], vec_b: List[float]) -> float:
        """Mede a semelhanÃ§a entre dois vetores calculando o cosseno do Ã¢ngulo entre eles."""
        dot_product = sum(a * b for a, b in zip(vec_a, vec_b))
        norm_a = math.sqrt(sum(a * a for a in vec_a))
        norm_b = math.sqrt(sum(b * b for b in vec_b))
        if norm_a == 0.0 or norm_b == 0.0:
            return 0.0
        return dot_product / (norm_a * norm_b)

    def predict(self, user_input: str, threshold: float = 0.22) -> Tuple[str, str, float]:
        """Prediz a intenÃ§Ã£o do usuÃ¡rio buscando a frase de treino mais prÃ³xima via Cosseno."""
        tokens = self._tokenize(user_input)
        if not tokens or not self.trained_documents:
            return "contingencia", "Desculpe, nÃ£o entendi o que vocÃª disse.", 0.0

        query_vector = self._vectorize(tokens)
        best_intent = "contingencia"
        best_similarity = 0.0
        responses = ["Desculpe, ainda nÃ£o sei como responder a isso."]

        # Compara a entrada com cada exemplo do dataset de treino
        for intent, resp_list, doc_vector in self.trained_documents:
            similarity = self._cosine_similarity(query_vector, doc_vector)
            if similarity > best_similarity:
                best_similarity = similarity
                best_intent = intent
                responses = resp_list

        # Verifica se o nÃ­vel de confianÃ§a atinge o limite (threshold)
        if best_similarity >= threshold:
            response = random.choice(responses) if responses else "..."
            return best_intent, response, best_similarity

        return "contingencia", "Ainda nÃ£o fui treinado para essa pergunta, mas registrei sua dÃºvida!", best_similarity


# ExpÃµe o modelo treinado pronto para uso
optimus_nlp = OptimusNLP()


