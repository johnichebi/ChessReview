from fetch import get_game, parse_link
from engine import analyse_game
from storage import analysis_path, save_analysis, load_analysis
from winprob import add_losses
from classify import add_labels
from accuracy import game_accuracy, game_accuracy_harmonic_mean
from evaluate import save_csv

def game_review(game, DEPTH):
    game_id = parse_link(game["url"])
    path = analysis_path(game_id, DEPTH)

    if path.exists():
        data = load_analysis(path)
    else:
        # pgn = get_game(username, game_id)
        pgn = game["pgn"]
        moves, final_cp = analyse_game(pgn, DEPTH)
        data = {"pgn": pgn, "moves": moves, "final_cp": final_cp}
        save_analysis(data, path)
    white_accuracy = game["accuracies"]["white"]
    black_accuracy = game["accuracies"]["black"]

    moves = add_losses(data["moves"], data["final_cp"])
    moves = add_labels(moves)
    save_csv(game_id, "white", DEPTH, game_accuracy(moves)[0], game_accuracy_harmonic_mean(moves)[0], white_accuracy)
    save_csv(game_id, "black", DEPTH, game_accuracy(moves)[1], game_accuracy_harmonic_mean(moves)[1], black_accuracy)

    return moves

if __name__ == "__main__":
    # link = "https://www.chess.com/game/live/190746404330?username=jhon_1711"
    # link = "https://www.chess.com/analysis/game/live/191231452454/review"
    link = "https://www.chess.com/analysis/game/live/191512078038/review?move=104"
    for move in game_review("jhon_1711", link, 14):
        print(move["move"], move["label"])