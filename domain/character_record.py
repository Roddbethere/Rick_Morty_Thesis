class CharacterRecord:
    """
    Entity: represents one character from the Rick and Morty API.
    Fields map directly to the JSON keys we care about.
    """
    def __init__(self, id: int, name: str, status: str,
                 species: str, origin_name: str):
        self.id = id
        self.name = name
        self.status = status          # "Alive", "Dead", or "unknown"
        self.species = species
        self.origin_name = origin_name

    def is_deceased(self) -> bool:
        """Returns True only if status is explicitly 'Dead'."""
        return self.status.lower() == "dead"

    def __repr__(self):
        return f"<CharacterRecord id={self.id} name='{self.name}' status='{self.status}'>"