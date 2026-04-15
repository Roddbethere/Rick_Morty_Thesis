# Rick and Morty Multi-verse Research Tool

## Thesis
> "Characters from 'Earth (C-137)' have a higher mortality rate compared
> to the general population of the Rick and Morty multiverse."

- **Measurable variable**: `status` (Alive / Dead)
- **Groups**: Origin = `Earth (C-137)` vs. all other dimensions

## Data Source
- API: https://rickandmortyapi.com/api/character
- Records fetched: 200+ (paginated, 20 per page)

## How to Run
```bash
python main.py          # launch the CLI
python tests/test_domain.py  # run tests
```
No third-party libraries required — uses Python standard library only.

## Architecture
```
UI (main.py) → Services → Domain
             → Persistence
```
Dependencies flow one direction only. Domain classes know nothing about the API.

## Data Structures Used

### HashMap / Dictionary — `services/mortality_analyzer.py`
```python
frequency_map: dict[str, dict] = {}
# Key: origin_name (str)
# Value: {"alive": int, "dead": int}
```
**Why**: I needed to group 200+ characters by origin name and update counts on the fly. A HashMap gives **O(1)** lookup and update per character, so the entire grouping pass is **O(n)** — one iteration through the dataset. Searching a list for each character would have been O(n²).

### List / Array — `persistence/repository.py`
```python
self._records: list[CharacterRecord] = []
```
**Why**: The 200+ character records are fetched in sequence and stored for repeated analysis. Using `.append()` is **O(1)** amortized. Filtering with a list comprehension (e.g., only C-137 characters) is **O(n)**, which is efficient for this dataset size.

## Findings
====================================================
   🛸  Rick and Morty Multi-verse Research Tool  🧪
====================================================

  [1] Fetch and Clean Data
  [2] Run Thesis Analysis
  [3] What-If: Exclude 'Citadel of Ricks'
  [4] Top 5 Deadliest Dimensions (bonus)
  [5] Show Thesis Statement
  [0] Exit

  Enter choice: 1

  Connecting to rickandmortyapi.com...
  Fetching characters from the API...
  ...fetched 20 characters so far
  ...fetched 40 characters so far
  ...fetched 60 characters so far
  ...fetched 80 characters so far
  ...fetched 100 characters so far
  ...fetched 120 characters so far
  ...fetched 140 characters so far
  ...fetched 160 characters so far
  ...fetched 180 characters so far
  ...fetched 200 characters so far
  Done. Total fetched: 200
  Normalizer: 173 records kept, 27 excluded (unknown status).
  Repository loaded with 173 clean records.

  [1] Fetch and Clean Data
  [2] Run Thesis Analysis
  [3] What-If: Exclude 'Citadel of Ricks'
  [4] Top 5 Deadliest Dimensions (bonus)
  [5] Show Thesis Statement
  [0] Exit

  Enter choice: 2

THESIS: Characters from 'Earth (C-137)' have a higher mortality rate compared to the general population of the Rick and Morty multiverse.
  Target group  : Earth (C-137)
  Metric        : mortality_rate

====================================================
  ANALYSIS RESULTS  (173 characters processed)
====================================================
  Group                     Alive   Dead     Rate
  --------------------------------------------
  Earth (C-137)                11      5   31.25%
  Other Dimensions             86     71   45.22%
====================================================

  CONCLUSION: ❌ THESIS REFUTED
  Earth (C-137) mortality is 13.97% lower than other dimensions.


  [1] Fetch and Clean Data
  [2] Run Thesis Analysis
  [3] What-If: Exclude 'Citadel of Ricks'
  [4] Top 5 Deadliest Dimensions (bonus)
  [5] Show Thesis Statement
  [0] Exit

  Enter choice: 3

  Running analysis WITH 'Citadel of Ricks' excluded...

====================================================
  ANALYSIS RESULTS  (173 characters processed)
====================================================
  Group                     Alive   Dead     Rate
  --------------------------------------------
  Earth (C-137)                11      5   31.25%
  Other Dimensions             86     71   45.22%
====================================================

  CONCLUSION: ❌ THESIS REFUTED
  Earth (C-137) mortality is 13.97% lower than other dimensions.


  [1] Fetch and Clean Data
  [2] Run Thesis Analysis
  [3] What-If: Exclude 'Citadel of Ricks'
  [4] Top 5 Deadliest Dimensions (bonus)
  [5] Show Thesis Statement
  [0] Exit

  Enter choice: 4

  Top 5 deadliest dimensions (min 3 characters):

  1. Nuptia 4                             100.0%  (4 chars)
  2. Anatomy Park                         100.0%  (6 chars)
  3. unknown                               56.4%  (78 chars)
  4. Post-Apocalyptic Earth                42.9%  (7 chars)
  5. Earth (C-137)                         31.2%  (16 chars)


  [1] Fetch and Clean Data
  [2] Run Thesis Analysis
  [3] What-If: Exclude 'Citadel of Ricks'
  [4] Top 5 Deadliest Dimensions (bonus)
  [5] Show Thesis Statement
  [0] Exit

  Enter choice: 5

THESIS: Characters from 'Earth (C-137)' have a higher mortality rate compared to the general population of the Rick and Morty multiverse.
  Target group  : Earth (C-137)
  Metric        : mortality_rate