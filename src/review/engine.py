from fetch import PGN
import chess
import chess.engine
import chess.pgn
import io

pgn = io.StringIO(PGN)
path = r"C:\Users\JOHN\Desktop\stockfish\stockfish-windows-x86-64-universal.exe"

def centipawn_loss():
    game = chess.pgn.read_game(pgn)
    board = game.board()
    with chess.engine.SimpleEngine.popen_uci(path) as engine:
        engine.configure({"Threads": 2})
        moves_list= []
        for move in game.mainline_moves():
            info = engine.analyse(board, chess.engine.Limit(depth=22))
            cp_raw = info["score"].white().score(mate_score=2000)
            cp = cp_raw/100
            # print(f"Best Move : {info["pv"][0]} ---- Human Move : {move}")
            moves_list.append({"move" : move, "best" : info["pv"][0], "cp" : cp_raw})
            # if info["score"].white().is_mate():
            #     print(f"M{info["score"].white().mate()}")
            # else:
            #     print(f"Score: {cp:+.2f}")
            board.push(move)
        info = engine.analyse(board, chess.engine.Limit(depth=22))
        cp_raw = info["score"].white().score(mate_score=2000)
    return moves_list, cp_raw

# moves, final_score = centipwan_loss()
# print(moves)