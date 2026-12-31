import math


def move_accuracy(loss):
    score = 103.1668 * math.exp(-0.04354 * loss * 100) - 3.1669
    return max(0, min(100, score))

def game_accuracy(moves):
    white = []
    black = []
    for i, move in enumerate(moves):
        if i % 2 == 0:
            white.append(move_accuracy(move["loss"]))
        else:
            black.append(move_accuracy(move["loss"]))
    return sum(white) / len(white), sum(black) / len(black)
