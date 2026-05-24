import json
import os
import numpy as np
from typing import List, Dict, Any, Optional
from app.services.embedding_service import EmbeddingService
from app.utils.logger import logger

class VectorStoreEngine:
    def __init__(self, embedding_service: EmbeddingService):
        self.embedding_service = embedding_service
        self.chunks: List[Dict[str, Any]] = []
        self.embeddings_matrix: Optional[np.ndarray] = None
        self.similarity_threshold = 0.65

    def initialize_store(self, docs_path: str):
        if not os.path.exists(docs_path):
            logger.error(f"Knowledge base document file not found at path: {docs_path}")
            return

        with open(docs_path, "r") as f:
            documents = json.load(f)

        raw_embeddings = []
        chunk_counter = 0

        for doc in documents:
            title = doc.get("title", "Untitled")
            content = doc.get("content", "")
            
            words = content.split()
            chunk_size = 100
            overlap = 20
            
            sub_chunks = []
            if len(words) <= chunk_size:
                sub_chunks.append(content)
            else:
                for i in range(0, len(words), chunk_size - overlap):
                    chunk_text = " ".join(words[i:i + chunk_size])
                    sub_chunks.append(chunk_text)
                    if i + chunk_size >= len(words):
                        break

            for index, chunk_text in enumerate(sub_chunks):
                vector = self.embedding_service.generate_embedding(chunk_text)
                raw_embeddings.append(vector)
                
                self.chunks.append({
                    "chunk_id": f"chk_{chunk_counter}",
                    "document_title": title,
                    "text": chunk_text,
                    "source_document": docs_path
                })
                chunk_counter += 1

        if raw_embeddings:
            self.embeddings_matrix = np.array(raw_embeddings)
            logger.info(f"Vector store initialized with {len(self.chunks)} semantic chunks")

    def query_similarity(self, query_text: str, top_k: int = 3) -> List[Dict[str, Any]]:
        if self.embeddings_matrix is None or len(self.chunks) == 0:
            return []

        query_vector = np.array(self.embedding_service.generate_embedding(query_text))
        
        dot_product = np.dot(self.embeddings_matrix, query_vector)
        matrix_norms = np.linalg.norm(self.embeddings_matrix, axis=1)
        query_norm = np.linalg.norm(query_vector)
        
        similarities = dot_product / (matrix_norms * query_norm)
        
        ranked_indices = np.argsort(similarities)[::-1]
        
        matched_results = []
        for index in ranked_indices:
            score = float(similarities[index])
            logger.info(f"Chunk ID: {self.chunks[index]['chunk_id']} | Computed Similarity Score: {score:.4f}")
            
            if score >= self.similarity_threshold:
                matched_results.append({
                    "chunk": self.chunks[index],
                    "score": score
                })
            if len(matched_results) >= top_k:
                break
                
        return matched_results