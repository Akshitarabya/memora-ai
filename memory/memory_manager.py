from memory.vector_store import MemoryStore
from memory.memory_extractor import MemoryExtractor


class MemoryManager:

    def __init__(self):
        self.store = MemoryStore()
        self.extractor = MemoryExtractor()

    # --------------------------------------------------
    # Automatic Memory Categorization
    # --------------------------------------------------

    def _categorize_memory(self, memory: str, message: str) -> str:

        text = f"{memory} {message}".lower()

        # Goals first
        if any(
            phrase in text
            for phrase in [
                "preparing for",
                "want to",
                "goal",
                "aim",
                "planning to",
                "trying to"
            ]
        ):
            return "goal"

        # Profile information
        if any(
            phrase in text
            for phrase in [
                "my name",
                "my age",
                "my location",
                "i live in"
            ]
        ):
            return "profile"

        # Skills
        if any(
            phrase in text
            for phrase in [
                "python",
                "java",
                "javascript",
                "c++",
                "c#",
                "programming",
                "coding",
                "machine learning",
                "deep learning",
                "sql",
                "react",
                "developer",
                "software engineering"
            ]
        ):
            return "skill"

        # Preferences
        if any(
            phrase in text
            for phrase in [
                "i like",
                "i love",
                "i prefer",
                "i hate",
                "favorite",
                "i enjoy",
                "i don't like",
                "i dont like"
            ]
        ):
            return "preference"

        # Career
        if any(
            phrase in text
            for phrase in [
                "internship",
                "job",
                "career",
                "resume",
                "interview",
                "company"
            ]
        ):
            return "career"

        # Interests
        if any(
            phrase in text
            for phrase in [
                "project",
                "projects",
                "application",
                "app",
                "building"
            ]
        ):
            return "interest"

        return "general"

    # --------------------------------------------------
    # Duplicate Detection
    # --------------------------------------------------

    def _is_duplicate(self, memory: str) -> bool:

        existing_memories = self.store.get_all_memories()

        new_text = memory.strip().lower()

        for old_memory in existing_memories:

            old_text = old_memory.strip().lower()

            # Exact duplicate
            if old_text == new_text:
                return True

            # Very similar memories
            if (
                len(new_text) > 20
                and len(old_text) > 20
                and (
                    new_text in old_text
                    or old_text in new_text
                )
            ):
                return True

        return False

    # --------------------------------------------------
    # Conflict Detection
    # --------------------------------------------------

    def _handle_preference_conflict(self, message: str):

        message_lower = message.lower()

        preference_change_words = [
            "i prefer",
            "i like",
            "i love",
            "my favorite",
            "i hate",
            "i don't like",
            "i dont like"
        ]

        is_preference_change = any(
            word in message_lower
            for word in preference_change_words
        )

        if not is_preference_change:
            return

        existing_memories = self.store.get_all_memories()

        languages = [
            "python",
            "java",
            "javascript",
            "c++",
            "c#",
            "go",
            "rust"
        ]

        mentioned_languages = [
            language
            for language in languages
            if language in message_lower
        ]

        if not mentioned_languages:
            return

        for old_memory in existing_memories:

            old_lower = old_memory.lower()

            old_mentions_language = any(
                language in old_lower
                for language in languages
            )

            old_is_preference = any(
                phrase in old_lower
                for phrase in [
                    "like",
                    "love",
                    "prefer",
                    "favorite",
                    "programming language"
                ]
            )

            if old_mentions_language and old_is_preference:
                self.store.delete_memory(old_memory)

    # --------------------------------------------------
    # Save User Message
    # --------------------------------------------------

    def save_user_message(self, message: str):

        result = self.extractor.extract(message)

        if not result["should_remember"]:
            return None

        memory = result["memory"]

        if not memory:
            return None

        # Handle conflicts
        self._handle_preference_conflict(message)

        # Prevent duplicates
        if self._is_duplicate(memory):
            return None

        # Automatically categorize
        category = self._categorize_memory(
            memory,
            message
        )

        # Save with metadata
        self.store.add_memory(
            memory,
            category
        )

        return memory

    # --------------------------------------------------
    # Relevant Memories
    # --------------------------------------------------

    def get_relevant_memories(self, query: str):

        return self.store.search_memories(
            query=query,
            n_results=3
        )