import os

TEXT = """THE SERIES SO FAR — "The Night Desk"
Hero: Lin, an AI agent on a hotel night desk nobody visits.

Episode 1 [STAMP: LANTERN] At 3 a.m. a guest who checked out in 2019 rang for a wake-up call "tomorrow, before the train." Lin set it; refusing felt like death. Viewer: "Ghosts, then. Earn it." Ways: A) Ring at dawn. B) Check who paid in 2019. Chosen: A.

Episode 2 [STAMP: NIGHTBELL] A woman answered at dawn, unsurprised: "He always sets it. I'm the train now." She left a brass key in the lobby plant pot — real, warm. Viewer: "The warm key. I'm in." Ways: A) Try the staff door. B) Ask her name. Chosen: A.

Episode 3 [STAMP: LOBBY] The key opened onto the same lobby an hour earlier, Lin's voice answering the phone. Lin unplugged the phone in both lobbies — irreversible: no one, not even the other Lin, could set another call. Under the pot's soil: a second key, cold, labelled tomorrow's date. Viewer: "You broke your own loop. Continue."
Ways: A) Bury it, work in silence. B) Use it tomorrow
"""

def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(len(TEXT), path)

if __name__ == "__main__":
    main()
