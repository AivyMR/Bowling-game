'''
Bowling Game Scoring Module: Calculates the total score for a bowling game for up to 4 players.
'''

def safe_read(rolls, idx):
    '''Helps to safely access the rolls list without IndexError. 
    Returns 0 if index is out of bounds.'''
    return rolls[idx] if idx < len(rolls) else 0

def list_to_sequence(frame):
    '''Flattens a list of values of one frame into a single sequence.'''
    for value in frame:
        if isinstance(value, (list, tuple)):
            yield from list_to_sequence(value)
        else:
            yield value

def parse_rolls(frame):
    '''Parse a frame into a list of integers.'''
    rolls = []
    for value in list_to_sequence(frame):
        if isinstance(value, int):
            rolls.append(value)
            continue
        str_value = str(value).strip()
        if str_value.upper() == 'X':
            rolls.append(10)
        elif str_value == '/':
            if not rolls:
                raise ValueError("'/' cannot be the first roll in a frame")
            rolls.append(10 - rolls[-1])
        elif str_value == '-':
            rolls.append(0)
        else:
            try:
                rolls.append(int(str_value))
            except ValueError as error:
                raise ValueError(f"Invalid roll value: {value}") from error
    return rolls

def score_player(rolls):
    '''Calculates the total score for a single player.'''
    if rolls and any(isinstance(r, (list, tuple)) for r in rolls):
        rolls = parse_rolls(rolls)
    elif rolls and not all(isinstance(r, int) for r in rolls):
        rolls = parse_rolls(rolls)
    total = 0
    roll_index = 0
    frame = 0
    while frame < 10:
        if safe_read(rolls, roll_index) == 10:
            bonus = safe_read(rolls, roll_index + 1) + safe_read(rolls, roll_index + 2)
            total += 10 + bonus
            roll_index += 1
        elif safe_read(rolls, roll_index) + safe_read(rolls, roll_index + 1) == 10:
            bonus = safe_read(rolls, roll_index + 2)
            total += 10 + bonus
            roll_index += 2
        else:
            total += safe_read(rolls, roll_index) + safe_read(rolls, roll_index + 1)
            roll_index += 2
        frame += 1
    return total

def score_game(player1, player2=None, player3=None, player4=None):
    '''Calculates the total scores for up to 4 players.'''
    players_rolls = [player1, player2, player3, player4]
    if not isinstance(players_rolls, list) or len(players_rolls) > 4:
        raise ValueError("Needs to be a list of up to 4 players' rolls")
    for i, player in enumerate(players_rolls, start=1):
        if isinstance(player, list) and any(isinstance(f, (list, tuple)) for f in player):
            if len(player) != 10:
                raise ValueError(f"Player {i} must have exactly 10 frames when using frame-based input")
    return [score_player(player) for player in players_rolls if player is not None]

def format_frame_rolls(frame):
    '''Returns a readable string for a raw frame as defined in the hardcoded player input.'''
    if isinstance(frame, (list, tuple)):
        return " | ".join(str(value).upper() if isinstance(value, str) else str(value) for value in frame)
    return str(frame)

def score_player_partial(raw_frames):
    '''Returns cumulative totals for the frames that can be resolved with current input.'''
    totals = []
    if not raw_frames:
        return totals
    rolls = parse_rolls(raw_frames)
    total = 0
    roll_index = 0
    known_rolls = len(rolls)
    frame = 0
    while frame < len(raw_frames) and frame < 10:
        frame_rolls = list(list_to_sequence(raw_frames[frame]))
        first = safe_read(rolls, roll_index)
        second = safe_read(rolls, roll_index + 1)
        if first == 10:
            if known_rolls <= roll_index + 2:
                totals.append(None)
                break
            bonus = safe_read(rolls, roll_index + 1) + safe_read(rolls, roll_index + 2)
            total += 10 + bonus
            totals.append(total)
            roll_index += 1
        elif first + second == 10:
            if len(frame_rolls) < 2 or known_rolls <= roll_index + 2:
                totals.append(None)
                break
            bonus = safe_read(rolls, roll_index + 2)
            total += 10 + bonus
            totals.append(total)
            roll_index += 2
        else:
            if len(frame_rolls) < 2:
                totals.append(None)
                break
            total += first + second
            totals.append(total)
            roll_index += 2
        frame += 1
    return totals
