"""Bowling score calculator."""


def calculate_score(rolls: list[int]) -> int:
    """Calculate the total score for a bowling game.

    Args:
        rolls: List of pin counts for each roll.

    Returns:
        Total score for the game.

    Raises:
        ValueError: If the rolls represent an invalid game.
    """
    score = 0
    roll_index = 0

    for frame in range(10):
        if roll_index >= len(rolls):
            raise ValueError(f"Not enough rolls for frame {frame + 1}")

        if frame == 9:
            # 10th frame: sum up to 3 rolls
            score += sum(rolls[roll_index:roll_index + 3])
        elif _is_strike(rolls, roll_index):
            score += 10 + _strike_bonus(rolls, roll_index)
            roll_index += 1
        elif _is_spare(rolls, roll_index):
            score += 10 + _spare_bonus(rolls, roll_index)
            roll_index += 2
        else:
            score += rolls[roll_index] + rolls[roll_index + 1]
            roll_index += 2

    return score


def _is_strike(rolls: list[int], index: int) -> bool:
    return rolls[index] == 10


def _is_spare(rolls: list[int], index: int) -> bool:
    return rolls[index] + rolls[index + 1] == 10


def _strike_bonus(rolls: list[int], index: int) -> int:
    return rolls[index + 1] + rolls[index + 2]


def _spare_bonus(rolls: list[int], index: int) -> int:
    return rolls[index + 2]


def parse_game(game_str: str) -> list[int]:
    """Parse a game string into a list of rolls.

    Format: Each frame separated by spaces.
    - 'X' = strike
    - '/' = spare (second ball)
    - '-' = miss (0 pins)
    - digit = number of pins

    Example: "X X X X X X X X X XXX" (perfect game)
    Example: "9- 9- 9- 9- 9- 9- 9- 9- 9- 9-" (all nines)
    """
    rolls = []
    frames = game_str.strip().split()

    for i, frame in enumerate(frames):
        frame_rolls = []
        j = 0
        while j < len(frame):
            ch = frame[j]
            if ch == 'X':
                frame_rolls.append(10)
            elif ch == '/':
                prev = frame_rolls[-1] if frame_rolls else rolls[-1]
                frame_rolls.append(10 - prev)
            elif ch == '-':
                frame_rolls.append(0)
            elif ch.isdigit():
                frame_rolls.append(int(ch))
            j += 1
        rolls.extend(frame_rolls)

    return rolls


def format_score_sheet(rolls: list[int]) -> str:
    """Return a formatted score sheet string."""
    lines = []
    roll_index = 0
    frame_scores = []
    running_total = 0

    for frame in range(10):
        if roll_index >= len(rolls):
            break

        if frame == 9:
            frame_rolls = rolls[roll_index:roll_index + 3]
            frame_score = sum(frame_rolls)
            display = _format_10th_frame(frame_rolls)
        elif _is_strike(rolls, roll_index):
            frame_score = 10 + _strike_bonus(rolls, roll_index)
            display = " X"
            roll_index += 1
        elif _is_spare(rolls, roll_index):
            frame_score = 10 + _spare_bonus(rolls, roll_index)
            first = rolls[roll_index]
            display = f"{first if first > 0 else '-'}/"
            roll_index += 2
        else:
            first = rolls[roll_index]
            second = rolls[roll_index + 1]
            frame_score = first + second
            display = (
                f"{first if first > 0 else '-'}"
                f"{second if second > 0 else '-'}"
            )
            roll_index += 2

        running_total += frame_score
        frame_scores.append((display.strip(), running_total))

    header = " ".join(f"{'F' + str(i+1):^6}" for i in range(len(frame_scores)))
    displays = " ".join(f"{d:^6}" for d, _ in frame_scores)
    totals = " ".join(f"{t:^6}" for _, t in frame_scores)

    lines = [
        "Frame : " + header,
        "Rolls : " + displays,
        "Score : " + totals,
    ]
    return "\n".join(lines)


def _format_10th_frame(frame_rolls: list[int]) -> str:
    result = []
    for i, pins in enumerate(frame_rolls):
        if pins == 10:
            result.append('X')
        elif i > 0 and result[i - 1] not in ('X', '/') and frame_rolls[i - 1] + pins == 10:
            result.append('/')
        elif pins == 0:
            result.append('-')
        else:
            result.append(str(pins))
    return "".join(result)


def main():
    examples = [
        ("Perfect game (300)", "X X X X X X X X X XXX"),
        ("All spares (150)",    "5/ 5/ 5/ 5/ 5/ 5/ 5/ 5/ 5/ 5/5"),
        ("All nines (90)",      "9- 9- 9- 9- 9- 9- 9- 9- 9- 9-"),
        ("Gutter game (0)",     "-- -- -- -- -- -- -- -- -- --"),
        ("Mixed game",          "X 7/ 7/ X -- X 23 6/ 7/ 6/3"),
    ]

    for name, game_str in examples:
        rolls = parse_game(game_str)
        score = calculate_score(rolls)
        sheet = format_score_sheet(rolls)
        print(f"\n{'=' * 55}")
        print(f"  {name}")
        print(f"  Input : {game_str}")
        print(sheet)
        print(f"  Total : {score}")

    print(f"\n{'=' * 55}")
    print("\n[Interactive mode] Enter frame results (blank to quit)")
    print("Format: 'X'=strike, '/'=spare, '-'=miss, digit=pins")
    print("Example: X 7/ 7/ X -- X 23 6/ 7/ 6/3\n")

    while True:
        game_str = input("Game> ").strip()
        if not game_str:
            break
        try:
            rolls = parse_game(game_str)
            score = calculate_score(rolls)
            sheet = format_score_sheet(rolls)
            print(sheet)
            print(f"  Total : {score}\n")
        except (ValueError, IndexError) as e:
            print(f"  Error: {e}\n")


if __name__ == "__main__":
    main()
