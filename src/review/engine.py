import chess
import chess.engine
import chess.pgn
import io

path = r"C:\Users\JOHN\Desktop\stockfish\stockfish-windows-x86-64-universal.exe"

def analyse_game(pgn, depth):
    game = chess.pgn.read_game(io.StringIO(pgn))
    board = game.board()
    with chess.engine.SimpleEngine.popen_uci(path) as engine:
        engine.configure({"Threads": 2})
        moves_list= []
        for move in game.mainline_moves():
            info = engine.analyse(board, chess.engine.Limit(depth=depth))
            cp_raw = info["score"].white().score(mate_score=2000)
            # print(f"Best Move : {info["pv"][0]} ---- Human Move : {move}")
            moves_list.append({"move" : move.uci(), "best" : info["pv"][0].uci(), "cp" : cp_raw})
            # if info["score"].white().is_mate():
            #     print(f"M{info["score"].white().mate()}")
            # else:
            #     print(f"Score: {cp:+.2f}")
            board.push(move)
        info = engine.analyse(board, chess.engine.Limit(depth=depth))
        cp_raw = info["score"].white().score(mate_score=2000)
    return moves_list, cp_raw
