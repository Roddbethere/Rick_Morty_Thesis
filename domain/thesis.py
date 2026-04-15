class Thesis:
    """
    Value Object: describes what claim we are testing.
    Stores the hypothesis and the parameters we will measure.
    """
    def __init__(self):
        self.statement = (
            "Characters from 'Earth (C-137)' have a higher mortality rate "
            "compared to the general population of the Rick and Morty multiverse."
        )
        self.target_dimension = "Earth (C-137)"
        self.comparison_metric = "mortality_rate"

    def display(self):
        print(f"\nTHESIS: {self.statement}")
        print(f"  Target group  : {self.target_dimension}")
        print(f"  Metric        : {self.comparison_metric}")