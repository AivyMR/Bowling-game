'''
Main menu for the bowling game.
'''

import re
from bowling_game import score_player_partial, score_game, score_player, format_frame_rolls

def make_row(values, column_widths):
    '''Formats a row of values with given column widths.'''
    return "| " + " | ".join(value.ljust(width) for value, width in \
                             zip(values, column_widths)) + " |"

def print_score_table(player_raw_frames, player_scores, player_number):
    '''Prints a player's frame-by-frame rolls and cumulative score in a formatted table.'''
    headers = [f"Turn {frame}" for frame in range(1, 11)] + ["Final"]
    roll_cells = [format_frame_rolls(frame) for frame in player_raw_frames]
    roll_cells += ["-"] * (10 - len(player_raw_frames))
    roll_cells.append("")
    score_cells = [str(total) if total is not None else "-" for total in player_scores]
    score_cells += ["-"] * (10 - len(player_scores))
    final_total = "-"
    try:
        if len(player_raw_frames) == 10:
            full_total = score_player(player_raw_frames)
            final_total = str(full_total)
        elif player_scores and len(player_scores) >= 10 and player_scores[9] is not None:
            final_total = str(player_scores[9])
    except (ValueError, IndexError, TypeError):
        final_total = "-"

    score_cells.append(final_total)
    column_widths = [
        max(len(header), len(roll), len(score), 5)
        for header, roll, score in zip(headers, roll_cells, score_cells)
    ]
    separator = "|" + "|".join("-" * (width + 2) for width in column_widths) + "|"
    print(f"Player {player_number}")
    print(make_row(headers, column_widths))
    print(separator)
    print(make_row(roll_cells, column_widths))
    print(separator)
    print(make_row(score_cells, column_widths))
    print()

def print_score_table_test(player_raw_frames, final_score, player_number):
    '''Prints a player's frame-by-frame rolls and cumulative score for test cases.'''
    headers = [f"Turn {frame}" for frame in range(1, 11)] + ["Final"]
    roll_cells = [format_frame_rolls(frame) for frame in player_raw_frames]
    roll_cells += ["-"] * (10 - len(player_raw_frames))
    roll_cells.append("")
    score_totals = score_player_partial(player_raw_frames)
    score_cells = [str(total) if total is not None else "-" for total in score_totals]
    score_cells += ["-"] * (10 - len(score_totals))
    final_total = str(final_score) if final_score is not None else "-"
    score_cells.append(final_total)
    column_widths = [
        max(len(header), len(roll), len(score), 5)
        for header, roll, score in zip(headers, roll_cells, score_cells)
    ]
    separator = "|" + "|".join("-" * (width + 2) for width in column_widths) + "|"
    print(f"Player {player_number}")
    print(make_row(headers, column_widths))
    print(separator)
    print(make_row(roll_cells, column_widths))
    print(separator)
    print(make_row(score_cells, column_widths))
    print()

def parse_frame_input(input_text):
    '''Parse user input for a single frame turn.'''
    user_input = re.findall(r'X|/|-|\d+', input_text.upper())
    if not user_input:
        raise ValueError("Empty input.")
    frame = []
    for roll in user_input:
        if roll in {"X", "/", "-"}:
            frame.append(roll)
        else:
            frame.append(int(roll))
    return frame

def validate_frame_input(frame, frame_number):
    '''Validates the entered frame structure for normal and 10th frame.'''
    if frame_number < 10:
        if frame == ["X"]:
            return
        if len(frame) != 2:
            raise ValueError("The roll has an invalid format.")
    else:
        if not len(frame) == 3:
            raise ValueError("The 10th frame must have exactly 3 values.")

def ask_int(prompt):
    '''Asks the user for an integer input within a specified range.'''
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)
        except ValueError:
            print("Please enter an integer between 1 and 4.")
            continue
        if value < 1 or value > 4:
            print("Please enter an integer between 1 and 4.")
            continue
        return value

def test_score_game():
    '''Suggested test Cases & Examples'''
    player1 = [[1,4], [4,5], [6, '/'], [5, '/'], ['X'], [0, 1], [7, '/'], [6, '/'], ["X"], [2, '/', 6]]
    player2 = [['X'], ['X'], ['X'], ['X'], ['X'], ['X'], ['X'], ['X'], ['X'], ['X', 'X', 'X']]
    player3 = [[1,'/'], [1,'/'], [1,'/'], [1,'/'], [1,'/'], [1,'/'], [1,'/'], [1,'/'], [1,'/'], [1,'/', 'X']]

    scores = score_game(player1, player2, player3)

    for i, final_score in enumerate(scores, start=1):
        raw_frames = player1 if i == 1 else player2 if i == 2 else player3 if i == 3 else []
        print_score_table_test(raw_frames, final_score, i)

def main():
    '''Main function to run the interactive bowling game.'''
    print("=== Bowling Game ===")
    game_type = ask_int("Type 1 for interactive game or 2 for suggested test cases: ")
    if game_type == 2:
        test_score_game()
        return
    num_players = ask_int("How many players? (1-4): ")
    players_frames = [[] for _ in range(num_players)]
    for frame_number in range(1, 11):
        for player_index in range(num_players):
            while True:
                prompt = f"Player {player_index + 1}, frame {frame_number}" + \
                    "(e.g., X or 7, / or X or 7,- or 1,4): "
                raw_input = input(prompt).strip()
                try:
                    frame = parse_frame_input(raw_input)
                    validate_frame_input(frame, frame_number)
                    players_frames[player_index].append(frame)
                    break
                except ValueError as error:
                    print(f"  Error: {error}")

            print("\nCurrent Status:")
            for i, raw_frames in enumerate(players_frames, start=1):
                totals = score_player_partial(raw_frames)
                print_score_table(raw_frames, totals, i)

    print("Game finished. Final results:")
    for i, raw_frames in enumerate(players_frames, start=1):
        totals = score_player_partial(raw_frames)
        print_score_table(raw_frames, totals, i)

if __name__ == "__main__":
    main()
