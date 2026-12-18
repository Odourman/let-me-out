"""Native F6 build for a fair vertical-multiplex renderer; legacy builds unchanged."""
import argparse,subprocess,re,json,hashlib,os
from pathlib import Path
from build import HERE,ROOT,emit,DOOR_ROWS
from map_bank import load_maps
p=argparse.ArgumentParser();p.add_argument('--edge',choices=['top','bottom'],default='top');p.add_argument('--polish',action='store_true');p.add_argument('--dasm',default='/workspace/.g5ar-env01/bin/dasm');p.add_argument('--out',type=Path,required=True);p.add_argument('--late',action='store_true',default=True);p.add_argument("--four-room",action="store_true");p.add_argument("--aggression",type=int,choices=[0,2,3,4,5],default=0);p.add_argument("--new-gait",action="store_true");p.add_argument("--fast-box",action="store_true");p.add_argument("--animation-polish",action="store_true");p.add_argument("--curve-audio",action="store_true");p.add_argument("--music-v4",action="store_true");p.add_argument("--fair-key",action="store_true");p.add_argument("--dual-priority",action="store_true");p.add_argument("--fast-touch",action="store_true");p.add_argument("--event-priority",action="store_true");p.add_argument("--d3-planner",action="store_true");p.add_argument("--f-fair",action="store_true");p.add_argument("--f-ai",action="store_true");p.add_argument("--f-horizontal",action="store_true");p.add_argument("--f-edge",action="store_true");p.add_argument("--f-four",action="store_true");p.add_argument("--f-tail",action="store_true");p.add_argument("--f-throughput",type=int,choices=[0,1,2],default=0);p.add_argument("--f-gate",action="store_true");p.add_argument("--f-yellow",action="store_true");p.add_argument("--f-miss",action="store_true");p.add_argument("--f43",action="store_true");p.add_argument("--f43-ddr",action="store_true");p.add_argument("--f44",type=int,choices=[0,1,2],default=0);p.add_argument('--f45',action='store_true');p.add_argument('--f46',type=int,choices=[0,1,2],default=0);p.add_argument('--f461',action='store_true');p.add_argument('--f462',action='store_true');p.add_argument('--f463',action='store_true');p.add_argument('--f464',action='store_true');p.add_argument('--f465',action='store_true');p.add_argument('--f466',type=int,choices=[0,1,2,3],default=0);p.add_argument("--f47",action="store_true");p.add_argument("--irp",type=int,choices=[0,1,2,3,4,5,6],default=0);p.add_argument("--bz",type=int,choices=[0,1,2,3,4,5],default=0);p.add_argument("--xv",type=int,choices=[0,1,2,3,4,5,6],default=0);a=p.parse_args();assert not a.xv or a.bz==4;assert not a.bz or a.irp==6;assert not a.irp or a.f47;assert not a.f47 or a.f466==3;assert not a.f466 or a.f465;assert not a.f465 or a.f464;assert not a.f464 or (a.f463 and a.f_ai and a.d3_planner and a.f_four);assert not a.f463 or a.f462;assert not a.f462 or a.f461;assert not a.f461 or a.f46==1;assert not a.f46 or a.f45;assert not a.f45 or a.f44==2;assert not a.f44 or a.f43;assert not a.f43 or (a.f_four and a.f_ai and a.f_miss and a.f_tail and a.f_yellow);assert not a.f_tail or a.f_four;assert not a.f_four or (a.d3_planner and a.f_edge and not a.f_fair);assert not (a.f_fair or a.f_ai or a.f_horizontal) or a.d3_planner;assert not a.d3_planner or (a.event_priority and a.fair_key and not a.four_room);assert not a.event_priority or a.fast_touch;assert not a.fast_touch or a.dual_priority;assert not a.dual_priority or a.music_v4;assert not a.fair_key or a.music_v4;assert not a.music_v4 or a.curve_audio;assert not a.curve_audio or a.animation_polish;assert not a.animation_polish or (a.polish and a.new_gait and a.fast_box and a.aggression==5 and not a.four_room);assert not a.fast_box or (a.polish and a.aggression);assert a.polish or not (a.aggression or a.new_gait);a.out=a.out.resolve();a.out.mkdir(parents=True,exist_ok=True)
# Existing dynamic builder generates the exact shared arcade and map data.
subprocess.run(['python3','build.py','--dasm',str(a.dasm),'--edge',a.edge,'--blink','8','--logic-bank2','--progression','--dynamic-arcade'],cwd=HERE,check=True)
# Native layout for the health-optimized simulation. Disable the old unused
# bank-2 rendering planner, but preserve HUD and all simulation routines.
ef=int(os.environ.get("LMO_EMERGENCY","0")); assert ef in (0,1); assert not ef or (a.bz==4 and a.xv==5 and os.environ.get("LMO_B_GEOMETRY")=="1" and os.environ.get("LMO_SCOREFLOOR")=="1")
p15=int(os.environ.get("LMO_P15","0")); assert p15 in (0,1); assert not p15 or (ef and a.bz==4 and a.xv==5 and a.f_four and a.f47 and a.f461 and a.music_v4 and a.curve_audio and a.f_ai and a.f465 and a.f46 and a.aggression==5 and a.polish)
b10=int(os.environ.get("LMO_B10","0")); assert b10 in (0,1); assert not b10 or p15
mode=int(os.environ.get("LMO_MODE_XXIII","0")); assert mode in (0,1); assert not mode or b10
modeflag=f"-DMODE_XXIII={mode}"
flags=[modeflag,f"-DB10={b10}",f"-DP15={p15}",f"-DEMERGENCY={ef}",f'-DSCOREFLOOR={int(os.environ.get("LMO_SCOREFLOOR","0"))}',f'-DAVSOUND={int(os.environ.get("LMO_AVSOUND","0"))}',f'-DXV={a.xv}',f'-DBZ={a.bz}',f'-DF47={int(a.f47)}',f'-DF466={a.f466}',f'-DF465={int(a.f465)}',f'-DF464={int(a.f464)}',f'-DF463={int(a.f463)}',f'-DF462={int(a.f462)}',f'-DF461={int(a.f461)}',f'-DF46={a.f46}',f'-DF45={int(a.f45)}',f'-DF44={a.f44}',f'-DF43={int(a.f43)}',f'-DF43_DDR={int(a.f43_ddr)}',f'-DF_GATE={int(a.f_gate)}',f'-DF_FOUR={int(a.f_four)}',f'-DEVENT_PRIORITY={int(a.event_priority)}',f'-DFAST_TOUCH={int(a.fast_touch)}',f'-DDUAL_PRIORITY={int(a.dual_priority)}',f'-DMUSIC_V4={int(a.music_v4)}',f'-DCURVE_AUDIO={int(a.curve_audio)}',f'-DPLAYER_WALK={int(a.animation_polish)}',f'-DFAST_BOX={int(a.fast_box)}',f'-DAGGRESSION={a.aggression}',f'-DPOLISH={int(a.polish)}','-DHEALTH_FAST_COLLISION=1','-DHEALTH_FAST_CARRIER=1','-DHEALTH_FAST_SPAWN=1','-DFINAL_GAME=1',f'-DFINAL_ARCADE={int(not a.four_room)}']
# Reuse bank 1's actual HUD/init. Its old scheduler is not called by this renderer.
# Reassemble with FINAL_GAME and original pinned spawn address.
boot_labels={parts[0]:parts[1] for l in (HERE/'logic.sym').read_text().splitlines() if len(parts:=l.split())>=2}
# Allocate additional overscan time without changing the historical builds.
if not a.four_room:
 boot_args=[a.dasm,'game.asm',f'-DMUSIC_V4={int(a.music_v4)}','-DLOGIC_BANK2=1','-DPROGRESSION=1','-DROOM_VIDEO=0','-DLOGIC_MAP=0','-DMAP_COLLISION=0','-DR2_EVENT=14','-DBLINK_ON=8',f'-DTOP_DOOR={int(a.edge=="top")}','-DLOGIC=1','-DDOOR_PLAYER_FIRST=0','-DCAP_KERNEL=0','-DBOOT_ONLY=1','-DFIVE=1','-DGENERAL=1','-DEVENTPLAN=0','-DARCADE=1','-DFLEX=1','-DFINAL_OVERSCAN=1',f'-DPOLISH={int(a.polish)}',f'-DBOOT_SPAWN_ORG=${boot_labels["SpawnX"]}','-f3','-ologic.bank','-slogic.sym','-llogic.lst'];subprocess.run(boot_args,cwd=HERE,check=True)
ram=(HERE/'game.asm').read_text();ram=ram[ram.index('VSYNC=$00'):ram.index(' MAC DrawPF')]
# Directly select the same address aliases as the arcade build.
(HERE/'final_ram.inc').write_text(ram)
rows=list(load_maps(ROOT,HERE).values());shapes=json.loads((ROOT/'design/NPC_REFERENCE_8x9_masks.json').read_text())['sprites']
pack=lambda row,lo,hi,order:sum(1<<b for b,c in zip(order,row[lo:hi]) if c=='#')
for group,bank in [(0,'video'),(1,'room-video')]:
 data=[]
 # Independent P0 and P1 reset paths with late HMOVE at c74.
 def pad(c):
  assert c>=0 and c!=1,c
  return ([' bit PX'] if c%2 else [])+[' nop']*((c-3*(c%2))//2)
 delays=[5*q if q<10 else 49 for q in range(11)]
 for channel in (1,0):
  prefix='Delay' if channel==1 else 'Delay0_'
  name='Delay' if channel==1 else 'Delay0'
  labels=[]
  for q,d in enumerate(delays):
   labels.append(f'{prefix}{q}')
   if a.f43:
    # Compact cycle-exact delay paths. Entry c19, RESP completes c22+d,
    # HMOVE completes c74. X/A dead at MotionRow; Y must remain unchanged.
    post=f'{prefix}Post';shared=f'{prefix}Shared';end='MotionRow' if channel==1 else 'MotionRow0'
    if q<=2:
     seq=pad(d)+[f' sta RESP{channel}',f' ldx #{9-q}',f' jmp {post}']
    elif q<=8:
     seq=[f' ldx #{q-2}',f' lda #{9-q}',f' jmp {shared}']
    else:
     loop=f'{prefix}Late{q}';n=8 if q==9 else 9
     seq=[f' ldx #{n}',f'{loop}:',' dex',f' bne {loop}',f' IF >{loop} != >({loop}+3)',' ERR',' ENDIF']+pad(4 if q==9 else 3)+[f' sta RESP{channel}']+pad(49-d)+[' sta HMOVE',f' jmp {end}']
   else:
    seq=pad(d)+[f' sta RESP{channel}']+pad(74-(22+d)-3)+[' sta HMOVE',' jmp MotionRow' if channel==1 else ' jmp MotionRow0']
   data.append(f'{prefix}{q}:\n'+'\n'.join(seq)+'\n')
  if a.f43:
   data.append(f'''{shared}:
 nop
 nop
{prefix}Pre:
 dex
 bne {prefix}Pre
 IF >{prefix}Pre != >({prefix}Pre+3)
 ERR
 ENDIF
 sta RESP{channel}
 tax
 bit PX
{post}:
 dex
 bne {post}
 IF >{post} != >({post}+3)
 ERR
 ENDIF
 sta HMOVE
 jmp {end}
''')
  data.append(f'{name}Lo:\n byte '+','.join('<'+v for v in labels)+f'\n{name}Hi:\n byte '+','.join('>'+v for v in labels)+'\n')
 data.append(emit('DoorRows',DOOR_ROWS))
 data.append('BlankMask:\n ds 176,0\n')
 masks=[('PlayerMask',[0x3c,0x7e,0x18,0x7e,0x1e,0x3c,0x18,0x24,0x42]),*[(f'Mask{i}',[int(x,2) for x in shapes[k]]) for i,k in enumerate(['large_male','large_female','small_male','small_female'])],('DeathMask',[0,0x42,0x24,0x18,0xa5,0x18,0x24,0x42,0]),('KeyMask',[0,0x70,0x50,0x7e,0x24,0x04,0,0,0])]
 if a.polish:
  # Alternate gait only changes the final two leg rows. Base masks preserved.
  gait=[]
  for i,(_,mask) in enumerate(masks[1:5]):
   m=mask.copy();m[-2],m[-1]=m[-1],m[-2]
   if m==mask: m[-1]^=0x18
   gait.append((f'Gait{i}',m))
  if a.new_gait:
   phases=json.loads((HERE/'aggression_gait.json').read_text())['phases']
   if a.animation_polish:
    revised=json.loads((HERE/('animation_polish_v3.json' if a.curve_audio else 'animation_polish_v2.json')).read_text())
    phases[0]=revised['large_male']
    masks[0]=('PlayerMask',revised['player'][0])
   for i,(left,right) in enumerate(phases):
    masks[i+1]=(f'Mask{i}',left)
    gait[i]=(f'Gait{i}',right)
  masks+=gait+[('DeathEarly',[0,0,0x24,0x18,0x3c,0x18,0x24,0,0])]
 if a.f43:
  poses=json.loads((HERE/('f46_player_poses.json' if a.f46 else 'f43_player_poses.json')).read_text())
  pnames=['stand','run0','run1'] if group==0 else ['fire_h','fire_up','fire_down']
  masks=[(label,poses[pname]) for label,pname in zip(['PlayerMask','PlayerRun0','PlayerRun1'],pnames)]+masks[1:]
  masks=[(label,poses['key'] if label=='KeyMask' else mask) for label,mask in masks]
 for label,mask in masks:
  data.extend([emit(label,mask),f' ds {168 if label.startswith("Player") else 160},0\n' if a.polish else ' ds 176,0\n'])
 if a.polish:
  for n,lo,hi,order in [(1,4,12,range(7,-1,-1)),(2,12,20,range(8))]:
   data.append(emit(f'PF{n}Compact',[pack(rows[k if a.f43 else group*2+k][y],lo,hi,order) for k in range(4 if a.f43 else 2) for y in range(22)]))
 else:
  for k in range(2):
   for n,lo,hi,order in [(1,4,12,range(7,-1,-1)),(2,12,20,range(8))]:
    data.append(emit(f'PF{n}Map{k}',[pack(rows[group*2+k][y//8],lo,hi,order) for y in range(176)]))
  for n in (1,2): data.append(f'PF{n}Lo:\n byte <PF{n}Map0,<PF{n}Map1\nPF{n}Hi:\n byte >PF{n}Map0,>PF{n}Map1\n')
 if a.f43: data.append(emit('RoomPFStarts',[1,23,45,67]))
 (HERE/'final_data.inc').write_text(''.join(data))
 subprocess.run([a.dasm,'final_video.asm',modeflag,f'-DEMERGENCY={ef}',f'-DF462={int(a.f462)}',f'-DF46={a.f46}',f'-DF45={int(a.f45)}',f'-DF43={int(a.f43)}',f'-DF43_DDR={int(a.f43_ddr)}',f'-DD3_PLANNER={int(a.d3_planner)}',f'-DF_FOUR={int(a.f_four)}',f'-DF_TAIL={int(a.f_tail)}',f'-DF_YELLOW={int(a.f_yellow)}',f'-DF_EDGE={int(a.f_edge)}',f'-DPLAYER_WALK={int(a.animation_polish)}',f'-DPOLISH={int(a.polish)}','-DLOGIC_BANK2=1','-DROOM_VIDEO=1','-DARCADE=1',f'-DFINAL_LATE={int(a.late)}','-DFIVE=0',f'-DFINAL_ARCADE={int(not a.four_room)}','-DBLINK_ON=8',f'-DTOP_DOOR={int(a.edge=="top")}', '-f3',f'-o{bank}.bank',f'-s{bank}.sym',f'-l{bank}.lst'],cwd=HERE,check=True)
 (a.out/f'{bank}-data.inc').write_bytes((HERE/'final_data.inc').read_bytes())
# Plan table references must agree in both video banks.
if a.bz in (3,4,5):
 for name,old,new in [('boot_spawns.inc','20,40,62,86,111,137,153','20,40,62,86,111,134,153'),('room_pf_offsets.inc','20,40,55,86,112,137,153','20,38,55,86,112,134,153')]:
  q=HERE/name; t=q.read_text(); assert old in t; q.write_text(t.replace(old,new))
syms=lambda n:{p[0]:int(p[1],16) for l in (HERE/f'{n}.sym').read_text().splitlines() if len(p:=l.split())>=2 and re.fullmatch('[0-9a-f]{4}',p[1])}
v0,v3=syms('video'),syms('room-video')
shape_names=['Mask0','Mask1','Mask2','Mask3','DeathMask','KeyMask']
if a.polish: shape_names += ['Gait0','Gait1','Gait2','Gait3','DeathEarly']
assert all(v0[n]==v3[n] for n in shape_names+['PlayerMask']+(['PlayerRun0','PlayerRun1'] if a.f43 else []))
starts=[]
for y in range(176):
 s=y-2
 while s>=9 and (s%8 not in range(1,5 if a.polish else 6)):s-=1
 starts.append(s if s>=9 else 0)
plan_data='PlayerMaskAddress = $%04x\n'%v0['PlayerMask']+emit('PriorityTable',[(4 if (a.f_throughput==1 and i%5==4) or (a.f_throughput==2 and i%5 in (3,4)) else i%(4 if a.f_four else 5))|(128 if a.polish and (i%3!=2 if a.fair_key else i%12<8) else 0) for i in range(60)])+('' if a.polish else emit('BlinkTable',[int(i%12<8) for i in range(60)]))+emit('ShapeLo',[v0[n]&255 for n in shape_names])+emit('ShapeHi',[v0[n]>>8 for n in shape_names])+emit('ShapeEnd',[9,9,9,9,9,7]+([9]*5 if a.polish else []))+emit('ActorBits',[1,2,4,8,16,32])
(HERE/'final_plan_data.inc').write_text(plan_data)
(HERE/'final_setup_table.inc').write_text(' ORG $f800\n'+emit('SetupTable',starts))
def position_byte(x):
 q,r=divmod(x+3,15)
 v=((r-15)^7)&15
 if v>=8:q+=1;v-=1
 if q==10:v-=3
 return (((v^8)&15)<<4)|q
for name,org,lo in [('Low',0xf8b0,0),('High',0xff26,80)]:
 (HERE/('final_pos_'+name.lower()+'.inc')).write_text(f' ORG ${org:04x}\n'+emit('Position'+name,[position_byte(x) for x in range(lo,lo+80)]))
for name,org,lo in [('Low',0xfc6e,0),('Hi',0xfe6d,128)]:
 (HERE/('final_mod_'+('low' if lo==0 else 'high')+'.inc')).write_text(f' ORG ${org:04x}\n'+emit('FinalMod'+name,[(v%7)|((v%5)<<3)|((v%3)<<6) for v in range(lo,lo+128)]))
# Only the final optional bank-2 build uses a compact periodic point mask
# and a union-of-columns box mask. Historical builds retain all 160 bytes.
if a.fast_box:
 collision=(HERE/'collision.inc').read_text()
 if a.bz in (3,4,5): collision=collision.replace('20,40,62,86,111,137,153','20,40,62,86,111,134,153')
 start=collision.index('ColumnMask:');end=collision.index('SpawnX:',start)
 boxmask=[sum(1<<j for j in range(x//4,min(7,(x+7)//4)+1)) for x in range(32)]
 if a.f462:
  # Exact dictionary compression of immutable map rows and full box masks.
  wall=(True,)*40; border=(True,)+(False,)*38+(True,)
  points=[];pairs=[];codes=[]
  for room in rows:
   raw=[tuple(c=='#' for c in row) for row in room]
   union=[tuple(a or b for a,b in zip(raw[y],raw[y+1])) for y in range(21)]
   def code(row,dict_,box):
    if row==wall:return 128
    if box and row==border:return 255
    if row not in dict_:dict_.append(row)
    return dict_.index(row)*5
   codes.append([code(row,pairs,True) for row in union]+[code(row,points,False) for row in raw])
  if a.f466>=3:
   # One common row dictionary: raw and adjacent-row unions share 13
   # nontrivial patterns. Interleave pair/point codes; sentinel 128=solid,
   # 255=outer columns only. No raw grid or door bitmap changes.
   common=[];codes=[]
   def unified(row):
    if row==wall:return 128
    if row==border:return 255
    if row not in common:common.append(row)
    return common.index(row)*5
   for room in rows:
    raw=[tuple(c=='#' for c in row) for row in room]
    union=[tuple(a or b for a,b in zip(raw[y],raw[y+1])) for y in range(21)]
    codes.append([v for j in range(22) for v in (unified(union[j]) if j<21 else 128,unified(raw[j]))])
   points=pairs=common
  assert len(points)<=13 and len(pairs)<=13
  def packed(row,k):
   return [sum(int(any(j>=40 or row[j] for j in range(i,i+k)))<<(i%8) for i in range(c*8,c*8+8)) for c in range(5)]
  dicts=[('F462BoxTwo',[v for row in pairs for v in packed(row,2)]),('F462BoxThree',[v for row in pairs for v in packed(row,3)]),('F462PointDict',[v for row in points for v in packed(row,1)]),('F462MapSpare',[])]
  p=HERE/'progression_collision.inc';source=p.read_text();ix=[0]
  def map_repl(m):
   i=ix[0];ix[0]+=1;label,vals=dicts[i]
   if i==3 and a.f463:return emit(m[1],codes[i])+'F462MapSpare:\n include "f463_target.inc"\n ds $fc6e-*,0\n'
   return emit(m[1],codes[i])+emit(label,vals)+f' ds {110-len(codes[i])-len(vals)},0\n'
  source=re.sub(r'(Collision[A-D]_[A-Z_0-9]+):\n(?: byte [^\n]+\n)+',map_repl,source)
  assert ix[0]==4
  if ef:
   assert len(pairs)==8
   for name,end in [('emergency_gate.inc',0xf96e),('emergency_column.inc',0xfa6e),('emergency_tables.inc',0xfb6e)]:
    source=source.replace(' ds 26,0\n',f' include "{name}"\n ds ${end:04x}-*,0\n',1)
  p.write_text(source)
  tables=emit('RowOffset',[] if a.f466>=2 else [i//8 for i in range(176)])+emit('ColumnByte',[i//8 for i in range(40)])
  collision=collision[:collision.index('RowOffset:')]+tables+collision[start:]
  start=collision.index('ColumnMask:');end=collision.index('SpawnX:',start)
  mask=[1<<(x%8) for x in range(40)];boxmask=[]
 else: mask=[1<<(x//4) for x in range(32)]
 (HERE/'collision.inc').write_text(collision[:start]+emit('ColumnMask',mask)+emit('BoxMask',boxmask)+' include "fast_box.inc"\n'+collision[end:])
subprocess.run([a.dasm,'game.asm','-DLOGIC_BANK2=1','-DLOGIC_MAP=1','-DMAP_COLLISION=0','-DPROGRESSION=1','-DROOM_VIDEO=0','-DLOGIC=1','-DR2_EVENT=0','-DCAP_KERNEL=0','-DUNIFIED=0','-DFIVE=0','-DGENERAL=0','-DEVENTPLAN=0','-DARCADE=1','-DFLEX=0','-DBLINK_ON=8',f'-DTOP_DOOR={int(a.edge=="top")}',*flags,f'-DF_AI={int(a.f_ai)}','-f3','-omap-service.bank','-smap-service.sym','-lmap-service.lst'],cwd=HERE,check=True)
if a.d3_planner:
 # Assemble the D3 boot bank only after the actual video-mask symbols and tables exist.
 (HERE/'d3_setup_data.inc').write_text(' ORG $f100\n'+emit('D3SetupTable',starts))
 (HERE/'d3_position_data.inc').write_text(' ORG $f300\n'+emit('D3PositionTable',[position_byte(x) for x in range(160)]))
 d3_names=('PlayerMaskAddress','PriorityTable','ShapeLo','ShapeHi','ShapeEnd','ActorBits')
 (HERE/'d3_plan_data.inc').write_text((('D3PlayerRun0Address = $%04x\nD3PlayerRun1Address = $%04x\n'%(v0['PlayerRun0'],v0['PlayerRun1'])) if a.f43 else '')+re.sub(r'\b('+ '|'.join(d3_names)+r')\b',lambda m:'D3'+m[0],plan_data))
 subprocess.run(boot_args+[modeflag,f'-DSCOREFLOOR={int(os.environ.get("LMO_SCOREFLOOR","0"))}',f'-DAVHUD={int(os.environ.get("LMO_AVHUD","0"))}',f'-DAVSOUND={int(os.environ.get("LMO_AVSOUND","0"))}','-DD3_PLANNER=1',f'-DXV={a.xv}',f'-DIRP={a.irp}',f'-DF47={int(a.f47)}',f'-DF45={int(a.f45)}',f'-DF43={int(a.f43)}',f'-DF43_DDR={int(a.f43_ddr)}',f'-DF_FAIR={int(a.f_fair)}',f'-DF_HORIZONTAL={int(a.f_horizontal)}',f'-DF_AI={int(a.f_ai)}',f'-DF_FOUR={int(a.f_four)}',f'-DF_TAIL={int(a.f_tail)}',f'-DF_THROUGHPUT={int(bool(a.f_throughput))}',f'-DF_MISS={int(a.f_miss)}'],cwd=HERE,check=True)
banks=[(HERE/f'{name}.bank').read_bytes() for name in ['video','logic','map-service','room-video']]
assert all(len(b)==4096 and b[0xffa:]==bytes.fromhex('80ff80ff80ff') for b in banks)
rom=b''.join(banks);(a.out/'let-me-out.bin').write_bytes(rom)
for name in ['video','logic','map-service','room-video']:
 for ext in ['bank','sym','lst']:(a.out/f'{name}.{ext}').write_bytes((HERE/f'{name}.{ext}').read_bytes())
print('ROM',len(rom),hashlib.sha256(rom).hexdigest())
