import urllib.request
import json

class ApiClient:
    BASE_URL = "https://rickandmortyapi.com/api/character"
    TARGET_COUNT = 200

    def fetch_characters(self) -> list[dict]:
        all_characters = []
        url = self.BASE_URL

        print(f"  Fetching characters from the API...")

        while url and len(all_characters) < self.TARGET_COUNT:
            # Add a User-Agent header so the API doesn't block us
            req = urllib.request.Request(
                url,
                headers={"User-Agent": "Mozilla/5.0"}
            )

            with urllib.request.urlopen(req) as response:
                raw = response.read().decode("utf-8")

            data = json.loads(raw)
            all_characters.extend(data["results"])
            url = data["info"]["next"]

            print(f"  ...fetched {len(all_characters)} characters so far")

        print(f"  Done. Total fetched: {len(all_characters)}")
        return all_characters