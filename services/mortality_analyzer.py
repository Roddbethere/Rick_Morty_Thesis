from domain.character_record import CharacterRecord
from domain.analysis_result import AnalysisResult, GroupStats

class MortalityAnalyzer:
    """
    Service: groups characters by origin dimension and computes mortality rates.

    Data Structure: HashMap (Python dict)
      Key: origin_name string
      Value: dict with 'alive' and 'dead' integer counters
    Big O: O(n) — we iterate through all characters exactly once,
           and each dict lookup/update is O(1).
    """

    TARGET = "Earth (C-137)"

    def analyze(self, records: list[CharacterRecord],
                exclude_citadel: bool = False) -> AnalysisResult:
        """
        Builds a full frequency map by origin, then computes group-level
        mortality rates for Earth (C-137) vs. all other dimensions.
        """

        # ── Step 1: Build the HashMap ─────────────────────────────────────
        # Key: origin_name | Value: {"alive": int, "dead": int}
        frequency_map: dict[str, dict] = {}

        for char in records:
            origin = char.origin_name

            # What-If filter: skip Citadel of Ricks if toggled on
            if exclude_citadel and "citadel of ricks" in origin.lower():
                continue

            # O(1) lookup — if the key isn't there yet, create it
            if origin not in frequency_map:
                frequency_map[origin] = {"alive": 0, "dead": 0}

            # O(1) update — increment the right counter
            if char.is_deceased():
                frequency_map[origin]["dead"] += 1
            else:
                frequency_map[origin]["alive"] += 1

        # ── Step 2: Aggregate into two groups ─────────────────────────────
        # Group A: Earth (C-137)
        c137 = frequency_map.get(self.TARGET, {"alive": 0, "dead": 0})
        group_a = GroupStats(
            name="Earth (C-137)",
            alive=c137["alive"],
            dead=c137["dead"]
        )

        # Group B: Every other origin combined
        other_alive = 0
        other_dead = 0
        for origin, counts in frequency_map.items():
            if origin != self.TARGET:
                other_alive += counts["alive"]
                other_dead  += counts["dead"]

        group_b = GroupStats(
            name="Other Dimensions",
            alive=other_alive,
            dead=other_dead
        )

        # ── Step 3: Test the thesis ────────────────────────────────────────
        is_supported = group_a.mortality_rate() > group_b.mortality_rate()

        total = group_a.total + group_b.total

        return AnalysisResult(
            total_processed=total,
            group_a_stats=group_a,
            group_b_stats=group_b,
            is_supported=is_supported
        )

    def top_deadliest_dimensions(self, records: list[CharacterRecord],
                                  n: int = 5) -> list[tuple]:
        """
        Bonus method: returns the top N dimensions by mortality rate.
        Uses the same HashMap — O(n) build, O(k log k) sort on k unique origins.
        """
        freq: dict[str, dict] = {}
        for char in records:
            origin = char.origin_name
            if origin not in freq:
                freq[origin] = {"alive": 0, "dead": 0}
            if char.is_deceased():
                freq[origin]["dead"] += 1
            else:
                freq[origin]["alive"] += 1

        # Build list of (origin, rate) tuples for sorting
        ranked = []
        for origin, counts in freq.items():
            total = counts["alive"] + counts["dead"]
            if total >= 3:  # filter out origins with too few characters
                rate = round((counts["dead"] / total) * 100, 1)
                ranked.append((origin, rate, total))

        # Sort descending by mortality rate — O(k log k)
        ranked.sort(key=lambda x: x[1], reverse=True)
        return ranked[:n]