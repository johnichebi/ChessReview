from fetch import PGN
import chess
import chess.engine
import chess.pgn
import io

pgn = io.StringIO(PGN)
path = r"C:\Users\JOHN\Desktop\stockfish\stockfish-windows-x86-64-universal.exe"
engine = chess.engine.SimpleEngine.popen_uci(path)

game = chess.pgn.read_game(pgn)
board = game.board()
# print(chess.pgn.NAG_BRILLIANT_MOVE==3)
for move in game.mainline_moves():
    result = engine.play(board, chess.engine.Limit(time=1))
    print(f"Best Move : {result.move} ---- Human Move : {move}")
    board.push(move)
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                
engine.quit()