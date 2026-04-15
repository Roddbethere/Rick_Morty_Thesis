from domain.thesis import Thesis
from persistence.api_client import ApiClient
from persistence.repository import CharacterRepository
from services.normalizer import Normalizer
from services.mortality_analyzer import MortalityAnalyzer

def print_banner():
    print("\n" + "=" * 52)
    print("   🛸  Rick and Morty Multi-verse Research Tool  🧪")
    print("=" * 52)

def print_menu():
    print("\n  [1] Fetch and Clean Data")
    print("  [2] Run Thesis Analysis")
    print("  [3] What-If: Exclude 'Citadel of Ricks'")
    print("  [4] Top 5 Deadliest Dimensions (bonus)")
    print("  [5] Show Thesis Statement")
    print("  [0] Exit")
    print()

def main():
    # Initialize all components
    thesis     = Thesis()
    api_client = ApiClient()
    repository = CharacterRepository()
    normalizer = Normalizer()
    analyzer   = MortalityAnalyzer()

    print_banner()

    while True:
        print_menu()
        choice = input("  Enter choice: ").strip()

        # ── Option 1: Fetch and Clean ──────────────────────────────────
        if choice == "1":
            print("\n  Connecting to rickandmortyapi.com...")
            raw_data = api_client.fetch_characters()
            clean_records = normalizer.normalize(raw_data)
            repository.save_all(clean_records)

        # ── Option 2: Standard Thesis Analysis ────────────────────────
        elif choice == "2":
            if repository.is_empty():
                print("\n  ⚠️  No data loaded. Run Option 1 first.")
                continue
            thesis.display()
            result = analyzer.analyze(repository.get_all())
            result.display()

        # ── Option 3: What-If Filter ───────────────────────────────────
        elif choice == "3":
            if repository.is_empty():
                print("\n  ⚠️  No data loaded. Run Option 1 first.")
                continue
            print("\n  Running analysis WITH 'Citadel of Ricks' excluded...")
            result = analyzer.analyze(repository.get_all(), exclude_citadel=True)
            result.display()

        # ── Option 4: Bonus ranking ────────────────────────────────────
        elif choice == "4":
            if repository.is_empty():
                print("\n  ⚠️  No data loaded. Run Option 1 first.")
                continue
            print("\n  Top 5 deadliest dimensions (min 3 characters):\n")
            rankings = analyzer.top_deadliest_dimensions(repository.get_all())
            for i, (origin, rate, total) in enumerate(rankings, 1):
                print(f"  {i}. {origin:<35} {rate:>6}%  ({total} chars)")
            print()

        # ── Option 5: Display thesis ───────────────────────────────────
        elif choice == "5":
            thesis.display()

        # ── Exit ───────────────────────────────────────────────────────
        elif choice == "0":
            print("\n  Goodbye, Morty. *burp*\n")
            break

        else:
            print("\n  Invalid option. Try again.")

if __name__ == "__main__":
    main()