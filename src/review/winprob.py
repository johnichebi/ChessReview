from engine import centipawn_loss
import math

moves, cp_last = centipawn_loss()
scores_list = []

def cp_conversion(score):
    return 1/(1 + math.e ** (score * -0.00368))

def add_losses():
    for move in moves:
        score = cp_conversion(move["cp"])
        scores_list.append(score)
        
    scores_list.append(cp_conversion(cp_last))

    for i in range(len(scores_list)-1):
        before = scores_list[i]
        after = scores_list[i + 1]
        if i % 2 == 0:
            loss = before - after
        else:
            loss = after - before
        if loss < 0:
            loss = 0.0
        moves[i]["loss"] = loss
    return moves

