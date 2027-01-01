import requests
from cli import game_review
import time
import traceback

def get_games(username="jhon_1711", year=2027, month=1, depth=14):
    start = time.perf_counter()
    games =[]
    URL = f"https://api.chess.com/pub/player/{username}/games/{year}/{month:02d}"
    headers = {
            "User-Agent": f"ChessReview/1.0 (username:{username}; contact:jhonichebi8@gmail.com)"
        }
    fetched = requests.get(URL, headers=headers).json()["games"]
    count = 0
    for game in fetched:
        print(game["url"], game.get("rules"), game.get("accuracies"))
        accuracies = game.get("accuracies")
        # if not accuracies or game.get("rules") != "chess":
        #     continue
        # games.append(game)
    # print(len(games))
        if "191512078038" in game["url"]:
            try:
                game_review(game, depth)
                count+=1
                print(f"Game #{count} completed.")
            except Exception:
                print(game["url"])
                traceback.print_exc()
    end = time.perf_counter()
    print(f"Elapsed time for calculating {count} games at depth {depth}: {end - start:.4f} seconds")
get_games()