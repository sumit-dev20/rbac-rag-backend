"""
Ingestion pipeline: PDF -> text extraction -> chunking -> embedding -> ChromaDB.
"""

import uuid
import hashlib
import logging
from pathlib import Path
from typing import List, Dict, Any, Tuple
from dataclasses import dataclass
import fitz
import chromadb
from chromadb.config import Settings
from sentence_transformers import SentenceTransformer
from rbac import DataCategory, CATEGORY_LABELS, CATEGORY_ALLOWED_ROLES
from langchain_text_splitters import RecursiveCharacterTextSplitter

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

CHROMA_PATH = "./chroma_db"
COLLECTION_NAME = "company_docs"
EMBED_MODEL = "all-MiniLM-L6-v2"
CHUNK_SIZE = 500
CHUNK_OVERLAP = 50
AVG_CHARS_PER_TOKEN = 4


@dataclass
class Chunk:
    text: str
    metadata: Dict[str, Any]
    chunk_id: str = ""

    def __post_init__(self):
        if not self.chunk_id:
            self.chunk_id = str(uuid.uuid4())


class DocumentIngester:
    """
    Handles the full ingestion pipeline:
    PDF bytes -> parsed text -> chunks -> embeddings -> ChromaDB with RBAC metadata.
    """

    def __init__(self, chroma_path: str = CHROMA_PATH):
        self.chroma_path = chroma_path
        self._client = None
        self._collection = None
        self._embed_model = None

    # ------Lazy initialization----------------------------------------------
    @property
    def client(self):
        if self._client is None:
            Path(self.chroma_path).mkdir(parents=True, exist_ok=True)
            self._client = chromadb.PersistentClient(path=self.chroma_path)
        return self._client

    @property
    def collection(self):
        if self._collection is None:
            self._collection = self.client.get_or_create_collection(
                name=COLLECTION_NAME, metadata={"hnsw:space": "cosine"}
            )
        return self._collection

    @property
    def embed_model(self) -> SentenceTransformer:
        if self._embed_model is None:
            logger.info(f"Loading embedding model: {EMBED_MODEL}")
            self._embed_model = SentenceTransformer(EMBED_MODEL)
        return self._embed_model

    # --------PDF parsing--------------------------------------------------------
    def extract_text_from_pdf(self, pdf_bytes: bytes) -> List[Dict[str, Any]]:
        """
        Extract text page-by-page from a PDF.
        Returns a list of {"page": int, "text": str} dicts.
        """
        doc = fitz.open(stream=pdf_bytes, filetype="pdf")
        pages = []
        for page_num in range(len(doc)):
            page = doc[page_num]
            text = page.get_text("text")
            if text.strip():
                pages.append({"page": page_num + 1, "text": text.strip()})
        doc.close()
        return pages

    # ------------Chunking-----------------------------------------------------------
    def chunk_text(
        self,
        text: str,
        chunk_size: int = CHUNK_SIZE,
        overlap: int = CHUNK_OVERLAP,
    ) -> List[Dict[str, Any]]:
        """
        Split text into overlapping chunks by using langchain RecursiveCharacterTextSplitter method
        """

        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size, chunk_overlap=overlap
        )

        chunks = text_splitter.split_text(text)

        return chunks

    # ------------Deduplication---------------------------------------------------------
    def _file_hash(self, pdf_bytes: bytes) -> str:
        return hashlib.sha256(pdf_bytes).hexdigest()[:16]

    def file_already_ingested(self, pdf_bytes: bytes, filename: str) -> bool:
        """Check if a file with the same hash has already been ingested."""
        file_hash = self._file_hash(pdf_bytes)
        results = self.collection.get(
            where={"file_hash": file_hash}, limit=1, include=["metadatas"]
        )
        return len(results["ids"]) > 0

    # -------------Delete a document------------------------------------------------------
    def delete_documet(self, source_file: str) -> int:
        """Remove all chunks belonging to a given source file. Returns count deleted."""
        results = self.collection.get(
            where={"source_file": source_file}, include=["metadatas"]
        )
        ids = results["ids"]
        if ids:
            self.collection.delete(ids=ids)
        return len(ids)

    # --------------Main ingest entrypoint--------------------------------------------------
    def ingest_pdf(
        self,
        pdf_bytes: bytes,
        filename: str,
        category: DataCategory,
        uploaded_by: str,
        overwrite: bool = False,
    ) -> Dict[str, Any]:
        """
        Full pipeline: PDF bytes -> ChromaDB.

        Returns a summary dict with counts and status.
        """
        file_hash = self._file_hash(pdf_bytes)

        if not overwrite and self.file_already_ingested(pdf_bytes, filename):
            return {
                "status": "skipped",
                "message": f"'{filename}' is already in the knowledge base.",
                "chunks_added": 0,
            }

        if overwrite:
            deleted = self.delete_documet(filename)
            logger.info(
                f"Overwrite: deleted {deleted} existing chunks for '{filename}'"
            )

        # 1. Parse PDF
        pages = self.extract_text_from_pdf(pdf_bytes)
        if not pages:
            return {
                "status": "error",
                "message": "Could not extract text from PDF.",
                "chunks_added": 0,
            }

        # 2. Chunk each page
        all_chunks: List[Dict] = []
        for page_data in pages:
            page_chunks = self.chunk_text(page_data["text"])
            all_chunks.extend(page_chunks)

        if not all_chunks:
            return {
                "status": "error",
                "message": "No text chunks produced.",
                "chunks_added": 0,
            }

        # 3. Build Chunk objects with RBAC metadata
        allowed_roles = CATEGORY_ALLOWED_ROLES[category]
        chunks: List[Chunk] = []
        for idx, c in enumerate(all_chunks):
            chunk = Chunk(
                text=c["text"],
                metadata={
                    "source_file": filename,
                    "category": category.value,
                    "allowed_roles": ",".join(allowed_roles),
                    "page_number": c["page_number"],
                    "chunk_index": c["chunk_index"],
                    "uploaded_by": uploaded_by,
                    "file_hash": file_hash,
                    "category_label": CATEGORY_LABELS[category],
                },
            )
            chunks.append(chunk)
