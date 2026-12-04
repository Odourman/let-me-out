"""Independent expected reduced player masks; no binary-derived candidate expectations."""
import os,json
from pathlib import Path
from animation_oracle import player_mask as old_mask
P=json.loads((Path(__file__).resolve().parent/('f46_player_poses.json' if os.environ.get('LMO_F46')=='1' else 'f43_player_poses.json')).read_text())
def pose(aim,pressed,moved):
 if pressed:return ['fire_h','fire_up','fire_down','fire_h'][aim&3]
 return ('run1' if aim&128 else 'run0') if moved else 'stand'
def player_mask43(aim,pressed,moved):
 if os.environ.get('LMO_F43')!='1':return old_mask(aim)
 rows=P[pose(aim,pressed,moved)]
 return [int(f'{b:08b}'[::-1],2) for b in rows] if aim&4 else rows
