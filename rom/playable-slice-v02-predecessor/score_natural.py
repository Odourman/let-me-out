"""Score actual joystick frames against original object masks in beam coordinates."""
import argparse
import json
from pathlib import Path
from aperture_audit import native_picture
from pixels import PLAYER, WHITE, YELLOW, colored, expected_mask, masks_for_project
from audit import KEY

p = argparse.ArgumentParser()
p.add_argument("log", type=Path)
p.add_argument("images", type=Path)
a = p.parse_args()
rows = [json.loads(line) for line in a.log.open()]
visits = [row for row in rows if row["event"] == "real_visit"]
shapes = masks_for_project()
for i,row in enumerate(visits):
    img = native_picture(a.images/f"visit-frame-{i:02}.png", row.get("aperture", (29,242)))
    yellow, white = colored(img, YELLOW), colored(img, WHITE)
    player = expected_mask(PLAYER,row["px"],row["py"]+15)
    key = expected_mask(KEY,row["key_x"],row["key_y"]+15)
    masks = [expected_mask(shapes[n],row["nx"][n],row["ny"][n]+15)
             for n in range(5) if row["life"][n]]
    missing = [sorted(mask-white-(player&yellow)) for mask in masks]
    print(json.dumps(dict(i=i,wanted=row["wanted"],event_start=row["event_start"],
          lines=row["scanlines"],key=len(key&yellow),player_missing=sorted(player-yellow),
          missing_npc_after_p0_occlusion=[len(m) for m in missing],
          extra_white=len(white-set.union(*masks)),extra_yellow=len(yellow-player-key))))
