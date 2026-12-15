import os
import threading
import uuid
import numpy as np
from fastembed import TextEmbedding
from flashrank import Ranker
from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams, SparseVectorParams, SparseIndexParams, PointStruct, PointIdsList
from app.core.config import QDRANT_PATH


class RAGStore:
    _lock = threading.Lock()
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self):
        if hasattr(self, '_initialized'):
            return
        os.makedirs(QDRANT_PATH, exist_ok=True)
        os.makedirs("./data/flashrank", exist_ok=True)
        self.qdrant = QdrantClient(path=QDRANT_PATH)
        self._init_collections()
        self._reranker = None
        self._domain_embedder = None
        self._domain_anchors = None
        self._model_lock = threading.Lock()
        self._initialized = True

    def _ensure_embedder(self):
        with self._model_lock:
            if self._domain_embedder is None:
                self._domain_embedder = TextEmbedding("BAAI/bge-small-en-v1.5")
            if self._domain_anchors is None:
                self._domain_anchors = np.array(list(self._domain_embedder.embed([
                    "BBSUTSD university Khairpur Mirs admissions eligibility merit list fee structure prospectus",
                    "Civil Electrical Mechanical Electronics Computer Science AI Robotics English Physics BSRS department faculty",
                    "university transport bus points hostel central library exam timetable registrar office hours",
                ])))
        return self._domain_embedder

    @property
    def domain_embedder(self):
        return self._ensure_embedder()

    @property
    def reranker(self):
        with self._model_lock:
            if self._reranker is None:
                self._reranker = Ranker(
                    model_name="ms-marco-TinyBERT-L-2-v2",
                    cache_dir="./data/flashrank",
                )
        return self._reranker

    def _init_collections(self):
        for name in ("bbsutsd_faq", "bbsutsd_docs"):
            if not self.qdrant.collection_exists(name):
                self.qdrant.create_collection(
                    collection_name=name,
                    vectors_config=VectorParams(size=384, distance=Distance.COSINE),
                    sparse_vectors_config={"bm25": SparseVectorParams(index=SparseIndexParams())},
                )

    def is_in_university_domain(self, query: str, threshold: float = 0.50) -> bool:
        q_vec = np.array(list(self.domain_embedder.embed([query]))[0])
        sims = self._domain_anchors @ q_vec
        return float(np.max(sims)) >= threshold

    def query_faq(self, text: str, limit: int = 1):
        with self._lock:
            if not self.qdrant.collection_exists("bbsutsd_faq"):
                return []
            return self.qdrant.query_points(
                collection_name="bbsutsd_faq",
                query=self._get_embedding(text),
                limit=limit,
                with_payload=True,
            ).points

    def query_docs(self, text: str, limit: int = 10):
        with self._lock:
            if not self.qdrant.collection_exists("bbsutsd_docs"):
                return []
            return self.qdrant.query_points(
                collection_name="bbsutsd_docs",
                query=self._get_embedding(text),
                limit=limit,
                with_payload=True,
            ).points

    def _get_embedding(self, text: str) -> list[float]:
        return [float(v) for v in list(self.domain_embedder.embed([text]))[0]]

    def add_faq(self, question: str, answer: str, department: str = "general"):
        with self._lock:
            vector = self._get_embedding(question)
            point = PointStruct(
                id=str(uuid.uuid4()),
                vector=vector,
                payload={"answer": answer, "department": department, "verified": True, "question": question}
            )
            self.qdrant.upsert(collection_name="bbsutsd_faq", points=[point])

    def _clear_docs(self):
        self._init_collections()
        point_ids = []
        offset = None
        while True:
            points, offset = self.qdrant.scroll(
                collection_name="bbsutsd_docs",
                limit=1000,
                offset=offset,
                with_payload=False,
                with_vectors=False,
            )
            point_ids.extend(p.id for p in points)
            if offset is None:
                break
        if point_ids:
            self.qdrant.delete(
                collection_name="bbsutsd_docs",
                points_selector=PointIdsList(points=point_ids),
            )

    def replace_docs(self, documents: list[str], metadata: list[dict]):
        with self._lock:
            self._clear_docs()
            if documents:
                points = [
                    PointStruct(
                        id=str(uuid.uuid4()),
                        vector=self._get_embedding(doc),
                        payload={**meta, "text": doc}
                    )
                    for doc, meta in zip(documents, metadata)
                ]
                self.qdrant.upsert(collection_name="bbsutsd_docs", points=points)


def get_store() -> RAGStore:
    return RAGStore()
