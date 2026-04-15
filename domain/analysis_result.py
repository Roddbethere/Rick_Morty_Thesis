class GroupStats:
    """
    Small helper object to hold alive/dead counts for one group.
    Value Object — no methods that change state.
    """
    def __init__(self, name: str, alive: int, dead: int):
        self.name = name
        self.alive = alive
        self.dead = dead
        self.total = alive + dead

    def mortality_rate(self) -> float:
        """Returns the percentage of dead characters in this group."""
        if self.total == 0:
            return 0.0
        return round((self.dead / self.total) * 100, 2)

    def __repr__(self):
        return (f"<GroupStats '{self.name}': alive={self.alive}, "
                f"dead={self.dead}, rate={self.mortality_rate()}%>")


class AnalysisResult:
    """
    Value Object: holds the final computed output of the analysis.
    Created by MortalityAnalyzer; consumed by the UI layer.
    """
    def __init__(self, total_processed: int,
                 group_a_stats: GroupStats,
                 group_b_stats: GroupStats,
                 is_supported: bool):
        self.total_processed = total_processed
        self.group_a_stats = group_a_stats    # Earth (C-137)
        self.group_b_stats = group_b_stats    # Other dimensions
        self.is_supported = is_supported

    def display(self):
        a = self.group_a_stats
        b = self.group_b_stats
        print("\n" + "=" * 52)
        print(f"  ANALYSIS RESULTS  ({self.total_processed} characters processed)")
        print("=" * 52)
        print(f"  {'Group':<24} {'Alive':>6} {'Dead':>6} {'Rate':>8}")
        print(f"  {'-'*44}")
        print(f"  {a.name:<24} {a.alive:>6} {a.dead:>6} {a.mortality_rate():>7}%")
        print(f"  {b.name:<24} {b.alive:>6} {b.dead:>6} {b.mortality_rate():>7}%")
        print("=" * 52)
        conclusion = "✅ THESIS SUPPORTED" if self.is_supported else "❌ THESIS REFUTED"
        print(f"\n  CONCLUSION: {conclusion}")
        diff = round(a.mortality_rate() - b.mortality_rate(), 2)
        direction = "higher" if diff > 0 else "lower"
        print(f"  Earth (C-137) mortality is {abs(diff)}% {direction} "
              f"than other dimensions.\n")