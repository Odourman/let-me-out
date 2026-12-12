"""Extended external v3 profiles. Original three policies remain identical.
All choices use the RGB observations and agent history only. No live RAM access.
"""
from vision_agent import Agent as V3, d, aim, firing_goals, LEGAL, path, retreat
class Agent(V3):
    def __init__(self,style,wait):
        self.profile=style
        super().__init__('expert' if style in ('survivor','destroyer') else style,wait)
    def act(self,obs,f):
        if self.profile not in ('survivor','destroyer'):
            return super().act(obs,f)
        # Survivor: use the expert navigation and key/door logic, prefer retreat in
        # high-risk positions rather than extra kills. Still must acquire the key.
        if self.profile=='survivor':
            action=super().act(obs,f)
            if obs and obs['room'] is not None and obs['player'] is not None and not self.held and not obs['open'] and obs['npcs']:
                p=obs['player'];actors=obs['npcs'];nearest=min(d(p,x) for x in actors)
                if nearest<=16 and not action[1] and self.key is None:
                    r=retreat(obs['room'],p,actors)
                    if r is not None:self.move=r;self.nextplan=0;return r,False
            return action
        # Destroyer: when a visible key exists, attack surviving targets before
        # approaching it; once no live sprites have been observed for a short
        # interval, hand control back to the original progression strategy.
        if obs and obs['room'] is not None and obs['player'] is not None and obs['key'] is not None and obs['npcs'] and not self.held and not obs['open']:
            # Keep genuine key position in memory without supplying it as the
            # immediate goal. Visible NPC coordinates only.
            k=obs['key'];copy=dict(obs,key=None);self.key=None;self.key_age=0
            action=super().act(copy,f);self.key=k;self.key_age=0
            return action
        return super().act(obs,f)
