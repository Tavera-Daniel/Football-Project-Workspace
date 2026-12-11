#FootballData Fetcher
#Gets Premier League standings from football-data.org (free tier includes the current season)
#Returns the SAME clean list as Data_Fetcher, so logicCal and main.py don't change

import requests
import config
import json


class FootballData_Fetcher:

    def __init__(self):
        self.api_key = config.FOOTBALL_DATA_KEY
        self.base_url = "https://api.football-data.org/v4"

    def FetchLeagueData(self, competition="PL", cache_file=None, season=None):
        # season=None means "the current season"
        if cache_file is None:
            label = season if season else "current"
            cache_file = f"fd_standings_{competition}_{label}.json"

        try:
            with open(cache_file, "r") as f:
                print(f"Using cached data from {cache_file}...")
                data = json.load(f)

        except FileNotFoundError:
            print(f"No cache found, fetching {competition} standings from football-data.org...")
            headers = {"X-Auth-Token": self.api_key}   # football-data.org's header name
            parameters = {}
            if season:
                parameters["season"] = season

            response = requests.get(f"{self.base_url}/competitions/{competition}/standings",
                                    headers=headers, params=parameters, timeout=15)

            # football-data.org reports how many requests you have left in the response headers
            remaining = response.headers.get("X-Requests-Available-Minute")
            reset = response.headers.get("X-RequestCounter-Reset")
            print(f"Requests left this minute: {remaining} (resets in {reset}s)")

            if response.status_code == 429:   # 429 = too many requests
                raise RuntimeError(f"Rate limit hit. Wait {reset} seconds and try again.")

            if response.status_code != 200:
                # football-data.org puts the reason in "message" (bad key, rate limit, etc.)
                raise RuntimeError(f"football-data.org error {response.status_code}: "
                                   f"{response.json().get('message', response.text)}")

            data = response.json()
            if not data.get("standings"):
                raise RuntimeError("No standings returned.")

            with open(cache_file, "w") as f:
                json.dump(data, f, indent=4)  # only saved once we know it's good

        # football-data.org returns several tables (TOTAL, HOME, AWAY); we want TOTAL
        table = None
        for standing in data["standings"]:
            if standing["type"] == "TOTAL":
                table = standing["table"]
                break

        cleaned_data = []
        for team in table:
            team_info = {
                "rank": team["position"],
                "team_name": team["team"]["shortName"],   # e.g. "Arsenal" instead of "Arsenal FC"
                "points": team["points"],
                "played": team["playedGames"],
            }
            cleaned_data.append(team_info)
        return cleaned_data