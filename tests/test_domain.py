import sys, os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from domain.character_record import CharacterRecord
from domain.analysis_result import GroupStats, AnalysisResult
from services.normalizer import Normalizer
from services.mortality_analyzer import MortalityAnalyzer

def test_is_deceased():
    dead_char = CharacterRecord(1, "Morty", "Dead", "Human", "Earth (C-137)")
    alive_char = CharacterRecord(2, "Rick", "Alive", "Human", "Earth (C-137)")
    assert dead_char.is_deceased() == True
    assert alive_char.is_deceased() == False
    print("✅ test_is_deceased passed")

def test_mortality_rate():
    stats = GroupStats("Test", alive=60, dead=40)
    assert stats.mortality_rate() == 40.0
    print("✅ test_mortality_rate passed")

def test_normalizer_excludes_unknown():
    raw = [
        {"id": 1, "name": "Rick", "status": "Alive",
         "species": "Human", "origin": {"name": "Earth (C-137)"}},
        {"id": 2, "name": "Unknown Guy", "status": "unknown",
         "species": "Alien", "origin": {"name": "Dimension X"}},
        {"id": 3, "name": "Dead Morty", "status": "Dead",
         "species": "Human", "origin": {"name": "Earth (C-137)"}},
    ]
    norm = Normalizer()
    result = norm.normalize(raw)
    assert len(result) == 2, f"Expected 2, got {len(result)}"
    print("✅ test_normalizer_excludes_unknown passed")

def test_analyzer_thesis_logic():
    records = [
        CharacterRecord(1, "A", "Dead",  "Human", "Earth (C-137)"),
        CharacterRecord(2, "B", "Dead",  "Human", "Earth (C-137)"),
        CharacterRecord(3, "C", "Alive", "Human", "Earth (C-137)"),
        CharacterRecord(4, "D", "Alive", "Human", "Dimension X"),
        CharacterRecord(5, "E", "Alive", "Human", "Dimension Y"),
    ]
    analyzer = MortalityAnalyzer()
    result = analyzer.analyze(records)
    # C-137: 2 dead / 3 total = 66.7%
    # Others: 0 dead / 2 total = 0%
    assert result.is_supported == True
    print("✅ test_analyzer_thesis_logic passed")

if __name__ == "__main__":
    test_is_deceased()
    test_mortality_rate()
    test_normalizer_excludes_unknown()
    test_analyzer_thesis_logic()
    print("\nAll tests passed.")