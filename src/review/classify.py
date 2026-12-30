from winprob import add_losses

moves = add_losses()

labels = [(0.02, "EXCELLENT"),(0.05, "GOOD"),(0.10, "INACCURACY"),(0.2, "MISTAKE")]

def add_labels():
    for move in moves:
        if move["move"] == move["best"]:
            move["label"] = "BEST"
        else:
            move["label"] = "BLUNDER"
            for threshold, label in labels:
                if move["loss"] <= threshold:
                    move["label"] = label
                    break
    print(moves)
add_labels()