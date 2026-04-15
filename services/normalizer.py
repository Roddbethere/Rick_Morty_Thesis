from domain.character_record import CharacterRecord

class Normalizer:
    """
    Service: converts raw API JSON dicts into clean CharacterRecord objects.
    - Strips whitespace from origin names
    - Excludes characters with 'unknown' status from analysis
    - Safely handles missing 'origin' fields
    """

    def normalize(self, raw_characters: list[dict]) -> list[CharacterRecord]:
        """
        Takes a list of raw dicts from the API.
        Returns a list of CharacterRecord objects with only Alive/Dead statuses.
        Unknown-status characters are excluded.
        """
        cleaned = []
        excluded_count = 0

        for char in raw_characters:
            raw_status = char.get("status", "unknown")

            # Exclude unknown — we can't count them in a mortality rate
            if raw_status.lower() == "unknown":
                excluded_count += 1
                continue

            # The 'origin' field is a nested dict: {"name": "...", "url": "..."}
            origin_name = char.get("origin", {}).get("name", "unknown")
            origin_name = origin_name.strip()  # trim whitespace

            record = CharacterRecord(
                id=char["id"],
                name=char.get("name", ""),
                status=raw_status,
                species=char.get("species", ""),
                origin_name=origin_name
            )
            cleaned.append(record)

        print(f"  Normalizer: {len(cleaned)} records kept, "
              f"{excluded_count} excluded (unknown status).")
        return cleaned