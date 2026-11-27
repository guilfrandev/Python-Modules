import random
import typing

PLAYERS = ("bob", "alice", "dylan", "charlie")
ACTIONS = ("run", "sleep", "grab", "move", "climb", "swim", "eat", "release")


def gen_event() -> typing.Generator[tuple[str, str], None, None]:
    while True:
        name = random.choice(PLAYERS)
        action = random.choice(ACTIONS)
        yield (name, action)


def consume_event(
    events: list[tuple[str, str]],
) -> typing.Generator[tuple[str, str], None, None]:
    while len(events) > 0:
        selected = random.choice(events)
        events.remove(selected)
        yield selected


if __name__ == "__main__":
    print("=== Game Data Stream Processor ===")
    event = gen_event()
    for i in range(0, 1000):
        gen = next(event)
        print(f"Event {i}: Player {gen[0]} did action {gen[1]}")
    ten_events = [next(event) for _ in range(0, 10)]
    print(f"Built list of 10 events: {ten_events}")
    for j in consume_event(ten_events):
        print(f"Got event from list: {j}")
        print(f"Remains in list: {ten_events}")
