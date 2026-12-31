import requests

def parse_link(link):
    import re
    match = re.search(r"\d+", link)
    return match.group(0) if match else None

def get_game(username, game_id):    
    URL = f"https://api.chess.com/pub/player/{username}/games/2026/12"
    headers = {
            "User-Agent": f"ChessReview/1.0 (username:{username}; contact:jhonichebi8@gmail.com)"
        }
    for game in requests.get(URL, headers=headers).json()["games"]:
        if game_id in game["url"]:
            return game["pgn"]

