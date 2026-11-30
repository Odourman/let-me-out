"""Exercise four rooms with normal controller input, and audit bank-3 PF output."""
import argparse
from collections import Counter, deque
from pathlib import Path
from time import monotonic

from aperture_audit import BLACK, TV, native_picture
from build import DOOR_ROWS, HERE, ROOT
from capture import BIN, Session, record
from door_trial import controller, route
from map_bank import MAPS, load_maps
from pixels import WHITE, YELLOW, PLAYER, colored, expected_mask, masks_for_project
from replay import peek

DIRECTIONS = {"RIGHT": (1, 0), "LEFT": (-1, 0), "DOWN": (0, 1), "UP": (0, -1)}
BROWN = (199, 107, 33)
M, _, F, SM, SF = masks_for_project()
SHAPES = (M, F, SM, SF)


def read_state(s):
    x, y = peek(s, [0x80, 0x81])
    nx, ny, life = (peek(s, range(start, start + 5)) for start in (0x91, 0x96, 0xa0))
    carrier, key, kx, ky, unlocked, done = peek(s, range(0xae, 0xb4))
    return (x, y), list(zip(nx, ny, life)), carrier, key, (kx, ky), unlocked, done


def frame(s, counts):
    s.command("STEP FRAME")
    top, bottom, total = map(int, TV.fullmatch(s.command("TV FRAME").decode()).groups())
    counts[total] += 1
    return top, bottom


def walkable(rows, pos):
    x, y = pos
    return 0 <= x <= 152 and 8 <= y <= 159 and all(
        rows[py // 8][px // 4] == "." for py in (y, y + 8) for px in (x, x + 4, x + 7)
    )


def choose_move(rows, origin, goal, avoid):
    queue = deque([(origin, ())])
    visited = {origin}
    while queue:
        (x, y), trail = queue.popleft()
        if goal((x, y)):
            return (x, y), trail
        for label, (dx, dy) in DIRECTIONS.items():
            new = x + dx, y + dy
            if (new not in visited and walkable(rows, new)
                    and not any(abs(new[0] - ax) <= 9 and abs(new[1] - ay) <= 10 for ax, ay in avoid)):
                visited.add(new)
                queue.append((new, (*trail, label)))
    return origin, ()


def aim_for(rows, player, npc):
    x, y = player
    cx, cy, _ = npc
    for label, (dx, dy) in DIRECTIONS.items():
        for distance in range(1, 73):
            bx, by = x + 3 + distance * dx, y + 4 + distance * dy
            if not (0 <= bx < 160 and 0 <= by < 176 and rows[by // 8][bx // 4] == "."):
                break
            if cx + 1 <= bx <= cx + 6 and cy + 1 <= by <= cy + 7:
                if distance >= 13:
                    return label
                break
    return None


def audit(s, out, room, rows, counts, name, edge=None):
    # STEP FRAME displays the raster built before overscan advances RAM.
    forms = [(v >> 2) & 3 for v in peek(s, range(0x9b, 0xa0))]
    state = read_state(s)
    objects = state[1]
    shot,bx,by = peek(s,range(0x84,0x87))
    bounds = frame(s, counts)
    image = out / f"{name}.png"
    s.command(f"SCREENSHOT {image}")
    rgb = native_picture(image, bounds)
    expected = {(x, y+15) for y in range(8, 168) for x in range(160) if rows[y//8][x//4] == "#"}
    brown = {(x, y+15) for y in range(8, 168) for x in range(160)
             if rgb[(y+15)*160+x] == BROWN}
    white = colored(rgb, WHITE)
    sprites = []
    union = set()
    yellow = colored(rgb, YELLOW)
    player = expected_mask(PLAYER,*[state[0][0],state[0][1]+15])
    missile = {(bx,by+15)} if shot else set()
    for form, (x, y, life) in zip(forms, objects):
        if life == 255:
            mask = expected_mask(SHAPES[form], x, y+15)
            sprites.append([len(mask & white), len(mask)])
            union.update(mask)
    border = {}
    if edge is not None:
        start = 0 if edge == "top" else 168
        for y0, label in ((start, "locked_door"), (168-start, "opposite_wall")):
            truth = set()
            observed = set()
            for y in range(y0, y0+8):
                for x in range(160):
                    tile = min(x, 159-x)//4
                    cell = y+15
                    if label == "opposite_wall" or tile < 12 or DOOR_ROWS[y-y0] & (1 << (tile-12)):
                        truth.add((x, cell))
                    if rgb[cell*160+x] == BROWN:
                        observed.add((x, cell))
            border[label] = [len(truth-observed), len(observed-truth)]
    record("room_audit", room=MAPS[room], phase=name, missing_pf=len(expected-brown),
           extra_pf=len(brown-expected), forms=forms, npc_pixels=sprites,
           missing_pf_xy=sorted((x,y-15) for x,y in expected-brown), npc_extra=len(white-union), player_missing=len(player-yellow), shot_active=shot, shot_pixels=len(missile&yellow),
           missing_pf_rows=dict(Counter(y-15 for x, y in expected-brown)), border=border, tv=bounds)


def play_room(s, rows, edge, counts):
    # RAM is sampled for observation and joystick routing. The game alone writes it.
    for _ in range(190):
        player, npcs, carrier, key, (kx, ky), _, done = read_state(s)
        if done:
            return True
        aim = None
        active = [(x, y) for x, y, life in npcs if life == 255]
        if key == 0 and npcs[carrier][2] == 255:
            aim = aim_for(rows, player, npcs[carrier])
            goal = lambda pos: aim_for(rows, pos, npcs[carrier]) is not None
        elif key == 1:
            goal = lambda pos: abs(pos[0] - kx) <= 7 and abs(pos[1] - ky) <= 8
        elif key == 2:
            goal = lambda pos: 64 <= pos[0] <= 88 and pos[1] == (8 if edge == "top" else 159)
        else:
            controller(s, None)
            for _ in range(8):
                frame(s, counts)
            continue
        if aim is not None:
            controller(s, aim)
            s.command("STICK LEFT FIRE")
            frame(s, counts)
            s.command("STICK LEFT NOFIRE")
            controller(s, None)
            for _ in range(75):
                frame(s, counts)
                if not peek(s, [0x84])[0]:
                    break
            continue
        if key == 2 and goal(player):
            controller(s, "UP" if edge == "top" else "DOWN")
            for _ in range(12):
                frame(s, counts)
                if peek(s, [0xb3])[0]:
                    return True
            continue
        _, trail = choose_move(rows, player, goal, active)
        if not trail:
            _, trail = choose_move(rows, player, goal, [])
        if not trail:
            controller(s, None)
            frame(s, counts)
            continue
        label = trail[0]
        count = next((i for i, direction in enumerate(trail) if direction != label), len(trail))
        controller(s, label)
        for _ in range(min(count, 9)):
            frame(s, counts)
    return False


def carry_fixture(s, edge, counts, out=None, room=None):
    # This mode preloads a carried key and the door position only.
    for address, value in ((0x80, 74), (0x81, 8 if edge == "top" else 159), (0xaf, 2)):
        s.command(f"POKE 0x{address:04x} 0x{value:02x}")
    direction = "UP" if edge == "top" else "DOWN"
    controller(s, direction)
    if out is not None:
        frame(s, counts)
        assert peek(s, [0xb2, 0xb3]) == [1, 0]
        controller(s, None)
        frame(s, counts)
        bounds = frame(s, counts)
        picture = out/f"room-{room+1}-open.png"
        s.command(f"SCREENSHOT {picture}")
        pixels = native_picture(picture, bounds)
        y0 = 15 if edge == "top" else 183
        hatch = [pixels[y*160+x] == BLACK for y in range(y0,y0+8) for x in range(64,96)]
        record("open_aperture", room=MAPS[room], black_pixels=sum(hatch), expected=len(hatch))
        controller(s, direction)
    for _ in range(12):
        frame(s, counts)
        if peek(s, [0xb3])[0]:
            return
    raise AssertionError("physical passage was not reached")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("rom", type=Path)
    p.add_argument("out", type=Path)
    p.add_argument("edge", choices=("top", "bottom"))
    p.add_argument("--fixture", action="store_true")
    p.add_argument("--soak", type=int, default=600)
    args = p.parse_args()
    out = args.out.resolve()
    out.mkdir(parents=True, exist_ok=False)
    maps = load_maps(ROOT, HERE)
    with Session([str(BIN), "HEADLESS", str(args.rom.resolve())], args.edge, session_limit=840) as s:
        s.receive(monotonic()+30)
        for _ in range(24):
            s.command("STEP FRAME")
        for room, rows in enumerate(maps.values()):
            counts = Counter()
            controller(s, None)
            audit(s, out, room, rows, counts, f"room-{room+1}", args.edge)
            assert peek(s, [0xba])[0] == room
            for i in range(args.soak if args.fixture else 0):
                if i % 100 == 0:
                    controller(s, ["RIGHT", "DOWN", "LEFT", "UP", "RIGHT", "DOWN"][i//100 % 6])
                frame(s, counts)
            if args.fixture:
                carry_fixture(s, args.edge, counts, out if args.soak == 0 else None, room)
            elif room == 0:
                route(s, out, args.edge, 8, "off")
            else:
                assert play_room(s, rows, args.edge, counts), read_state(s)
            controller(s, None)
            lo, hi, lives = peek(s, [0xaa, 0xab, 0xac])
            record("room_exit", room=MAPS[room], mode="preloaded key" if args.fixture else "joystick",
                   score=lo+hi*256, lives=lives, scanlines=dict(counts), state=read_state(s))
            frame(s, counts)
            expected = min(room+1, 3)
            assert peek(s, [0xba])[0] == expected
            record("room_transition", room=MAPS[expected], scanlines=dict(counts))


if __name__ == "__main__":
    main()
