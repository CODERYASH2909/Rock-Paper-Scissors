def player(prev_play, opponent_history=[]):

    if prev_play:
        opponent_history.append(prev_play)

    # First few moves
    if len(opponent_history) < 5:
        return "R"

    play_order = {}

    # Track sequences of length 3
    for i in range(len(opponent_history) - 3):
        sequence = "".join(opponent_history[i:i + 3])
        next_move = opponent_history[i + 3]

        if sequence not in play_order:
            play_order[sequence] = {"R": 0, "P": 0, "S": 0}

        play_order[sequence][next_move] += 1

    last_sequence = "".join(opponent_history[-3:])

    if last_sequence in play_order:
        prediction = max(
            play_order[last_sequence],
            key=play_order[last_sequence].get
        )
    else:
        prediction = "R"

    counter = {
        "R": "P",
        "P": "S",
        "S": "R"
    }

    return counter[prediction]