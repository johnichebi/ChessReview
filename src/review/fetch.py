import requests
import json

username = "jhon_1711"
example = "https://www.chess.com/game/live/190746404330?username=jhon_1711"
def parse_link(link):
    import re
    match = re.search(r"\d+", link)
    return match.group(0) if match else None

def get_game(username, link):
    URL = f"https://api.chess.com/pub/player/{username}/games/2026/12"
    headers = {
            "User-Agent": f"ChessReview/1.0 (username:{username}; contact:jhonichebi8@gmail.com)"
        }
    game_id = parse_link(link)
    for game in requests.get(URL, headers=headers).json()["games"]:
        if game_id in game["url"]:
            return game["pgn"]

PGN = get_game(username, example)
