from domain.character_record import CharacterRecord

class CharacterRepository:
    """
    Persistence Layer: in-memory store for CharacterRecord objects.
    Acts as the single source of truth after data is fetched and cleaned.
    Data structure used: Python list (O(1) append, O(n) iteration/filter).
    """

    def __init__(self):
        # This List is our core data structure for sequential storage
        self._records: list[CharacterRecord] = []

    def save_all(self, records: list[CharacterRecord]):
        """Replaces the store with a fresh set of records."""
        self._records = records
        print(f"  Repository loaded with {len(self._records)} clean records.")

    def get_all(self) -> list[CharacterRecord]:
        """Returns all stored records. O(1) — just returns the reference."""
        return self._records

    def count(self) -> int:
        return len(self._records)

    def is_empty(self) -> bool:
        return len(self._records) == 0