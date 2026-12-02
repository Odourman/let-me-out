"""Versioned exact masks. Explicit candidate environment flag; historical tests unchanged."""
import json,os
from pathlib import Path
from pixels import PLAYER
HERE=Path(__file__).resolve().parent
ENABLED=os.environ.get("LMO_ANIMATION_POLISH")=="1"
REV=json.loads((HERE/("animation_polish_v3.json" if os.environ.get("LMO_CURVE_AUDIO")=="1" else "animation_polish_v2.json")).read_text())
def npc_phases():
    phases=json.loads((HERE/"aggression_gait.json").read_text())["phases"]
    if ENABLED: phases[0]=REV["large_male"]
    return phases
def player_mask(aim):
    return REV["player"][int(bool(aim&128))] if ENABLED else PLAYER
