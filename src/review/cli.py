from fetch import get_game, parse_link
from engine import analyse_game
from storage import analysis_path, save_analysis, load_analysis
from winprob import add_losses
from classify import add_labels
from accuracy import game_accuracy, game_accuracy_harmonic_mean
from evaluate import save_csv

def game_review(username, link, DEPTH):
    game_id = parse_link(link)
    path = analysis_path(game_id, DEPTH)

    if path.exists():
        data = load_analysis(path)
    else:
        pgn = get_game(username, game_id)
        moves, final_cp = analyse_game(pgn, DEPTH)
        data = {"pgn": pgn, "moves": moves, "final_cp": final_cp}
        save_analysis(data, path)

    moves = add_losses(data["moves"], data["final_cp"])
    moves = add_labels(moves)
    save_csv(game_id, "white", DEPTH, game_accuracy_harmonic_mean(moves)[0], 82.9)
    save_csv(game_id, "black", DEPTH, game_accuracy_harmonic_mean(moves)[1], 97.4)
    # print(game_accuracy(moves))
    print(game_accuracy_harmonic_mean(moves))

    return moves

if __name__ == "__main__":
    # link = "https://www.chess.com/game/live/190746404330?username=jhon_1711"
    link = "https://www.chess.com/analysis/game/live/191231452454/review"
    for move in game_review("jhon_1711", link, 14):
        print(move["move"], move["label"])