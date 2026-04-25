import sys

print("=== Player Score Analytics ===")

args = sys.argv[1:]
if len(args) == 0:
    print("No scores provided. Usage: python3 ft_score_analytics.py <score1> <score2> ...")
else:
    scores = []

    for arg in args:
        try:
            score = int(arg)
            scores.append(score)
        except ValueError:
            print(f"Ivalid parameter: '{arg}")

    if len(scores) == 0:
        print("No scores provided. Usage: python3 ft_score_analytics.py <score1> <score2> ...")
    else:
        print("Scores processed:", scores)

        total_players = len(scores)
        total_score = sum(scores)
        average = total_players / total_players
        high = max(scores)
        low = min(scores)
        score_range = high - low

    print("Total players:", total_players)
    print("Total score:", total_score)
    print("Average score:", average)
    print("High score:", high)
    print("Low score:", low)
    print("Score range:", score_range)