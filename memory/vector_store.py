import chromadb
from datetime import datetime


class MemoryStore:

    def __init__(self):

        self.client = chromadb.PersistentClient(
            path="memory/chroma_db"
        )

        self.collection = self.client.get_or_create_collection(
            name="user_memories"
        )

    def add_memory(
        self,
        memory: str,
        category: str = "general"
    ):

        memory_id = (
            f"memory_{datetime.now().strftime('%Y%m%d%H%M%S%f')}"
        )

        timestamp = datetime.now().isoformat()

        self.collection.add(
            documents=[memory],
            ids=[memory_id],
            metadatas=[
                {
                    "category": category,
                    "created_at": timestamp,
                    "updated_at": timestamp
                }
            ]
        )

        return memory_id

    def search_memories(
        self,
        query: str,
        n_results: int = 3
    ):

        if self.collection.count() == 0:
            return []

        results = self.collection.query(
            query_texts=[query],
            n_results=min(
                n_results,
                self.collection.count()
            )
        )

        return results["documents"][0]

    def get_all_memories(self):

        if self.collection.count() == 0:
            return []

        results = self.collection.get()

        return results["documents"]

    def get_all_memory_records(self):

        if self.collection.count() == 0:
            return {
                "ids": [],
                "documents": [],
                "metadatas": []
            }

        return self.collection.get(
            include=[
                "documents",
                "metadatas"
            ]
        )

    def delete_memory(self, memory: str):

        results = self.collection.get(
            where_document={
                "$contains": memory
            }
        )

        if results["ids"]:

            self.collection.delete(
                ids=results["ids"]
            )

    def delete_memory_by_id(
        self,
        memory_id: str
    ):

        self.collection.delete(
            ids=[memory_id]
        )

    def update_memory(
        self,
        memory_id: str,
        new_memory: str
    ):

        timestamp = datetime.now().isoformat()

        existing = self.collection.get(
            ids=[memory_id]
        )

        category = "general"

        if existing["metadatas"] and existing["metadatas"][0]:
            category = existing["metadatas"][0].get(
                "category",
                "general"
            )

        self.collection.update(
            ids=[memory_id],
            documents=[new_memory],
            metadatas=[
                {
                    "category": category,
                    "updated_at": timestamp
                }
            ]
        )

    def clear_all_memories(self):

        self.client.delete_collection(
            name="user_memories"
        )

        self.collection = self.client.get_or_create_collection(
            name="user_memories"
        )