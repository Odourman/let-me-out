"""Build the frozen single-room configuration or the four-room F6 candidate."""
import argparse
from collections import deque
import json
from pathlib import Path
import subprocess
from map_bank import load_maps, write_maps

HERE=Path(__file__).resolve().parent
ROOT=HERE.parent.parent
LATER_SPAWNS=((79,20),(84,40),(68,55),(111,86),(88,112),(70,137),(101,153))
SPAWNS=((79,20),(90,40),(71,62),(111,86),(95,111),(70,137),(101,153))


def emit(name,values):
    return name+":\n"+"\n".join(" byte "+",".join(str(a) for a in values[i:i+16]) for i in range(0,len(values),16))+"\n"


DOOR_ROWS=(0x0f,0xef,0x2f,0x2f,0x6f,0x6f,0xef,0x0f)

def generate(edge, extra=False):
    border = range(0,8) if edge=='top' else range(168,176)
    data=json.loads((ROOT/"design/OPEN_ROOMS_V019_40x22_CANDIDATES.json").read_text())
    grid=next(m["grid"] for m in data["maps"] if m["id"]=="A_OPEN_01")
    grid=[row.replace("D","#") for row in grid]
    assert len(grid)==22 and all(len(r)==40 for r in grid)
    assert all(r.replace("D","#")==r.replace("D","#")[::-1] for r in grid)
    bits=[[c!="." for c in row] for row in grid]
    def clear(x,y):
        return (0<=x<=152 and 0<=y<=167 and
                not any(bits[y0//8][x0//4] for y0 in (y,y+8) for x0 in (x,x+4,x+7)))
    reached={(12,82)}
    pending=deque(reached)
    while pending:
        x,y=pending.popleft()
        for nx,ny in ((x-1,y),(x+1,y),(x,y-1),(x,y+1)):
            if (nx,ny) not in reached and clear(nx,ny):
                reached.add((nx,ny))
                pending.append((nx,ny))
    assert all(spawn in reached for spawn in SPAWNS)
    assert all(abs(ax-bx)>=8 or abs(ay-by)>=9 for i,(ax,ay) in enumerate(SPAWNS)
               for bx,by in SPAWNS[i+1:])
    seed=1
    seen=set()
    for _ in range(255):
        assert seed and seed not in seen
        seen.add(seed)
        seed=(seed>>1)^(0xb8 if seed&1 else 0)
    assert seed==1 and all(sum(v%5==k for v in seen)==51 for k in range(5))
    pack=lambda cells,order: sum(1<<b for b,wall in zip(order,cells) if wall)
    video=[]
    for i,(lo,hi,order) in enumerate(((0,4,range(4,8)),(4,12,range(7,-1,-1)),(12,20,range(8)))):
        padding=(" include \"key_bridge.inc\"\n ds PFData0+80-*,0\n" if i==0
                 else " include \"key_bridge_append.inc\"\n include \"key_assist_select.inc\"\n ds PFData1+80-*,0\n" if i==1
                 else " include \"assist_window.inc\"\n include \"key_assist_install.inc\"\n ds PFData2+80-*,0\n")
        if i:
            values=[pack(bits[y//8][lo:hi],order) for y in range(176)]
            if i==2:
                for y in border:
                    values[y]=DOOR_ROWS[y-border.start]
            module=("cap_plan.inc","cap_insert.inc")[i-1]
            # No playfield update reads these rows (asserted below).
            upper=emit(f"MapColumn{i}",values[:9])
            if i==1:
                upper+=(' include "cap_left.inc"\n IF CAP_KERNEL\n'
                        ' include "left_encode.inc"\n ENDIF\n')
                upper+=' IF R2_EVENT>=16 && CAP_KERNEL=0\n include "floor_assist_gate.inc"\n ENDIF\n'
                upper+=' IF CAP_KERNEL=0\n include "read_form.inc"\n ELSE\nGetShapeX = $f665\nGetShapeY = $f667\n ENDIF\n'
                reject=' IF CAP_KERNEL\nRejectNearLeftHere:\n sec\n rts\n ENDIF\n'
            else:
                upper+=' include "cap_late_delay.inc"\n'
                reject=''
            upper+=f" ds PFData{i}+112-*,0\n"+emit(f"MapColumn{i}Middle",values[32:65])
            if extra and i == 1:
                upper = upper[:upper.index("MapColumn1Middle:")]
                upper += ' include "shared_pf1.inc"\n'
                module = None
            if extra and i == 2:
                module = None
            body = f' include "{module}"\n' if module else ''
            if extra and i == 1:
                body = ' IF PF_LATE_HMOVE\n include "late_hmove_setup.inc"\n ENDIF\n IF PF_PAIR_COPY\n include "pair_copy_find.inc"\n ENDIF\n'
            if extra and i == 2:
                body = ' include "first_interior.inc"\n IF PF_LATE_HMOVE\n include "late_hmove_tail.inc"\n ENDIF\n IF PF_PAIR_COPY\n include "pair_copy_install.inc"\n ENDIF\n'
            if extra and i == 1:
                body += ' IF HPAIR\n include "hpair_setup.inc"\n ENDIF\n'
            if extra and i == 2:
                body += ' IF HPAIR\n include "hpair_first.inc"\n ENDIF\n'
            lower_module = (' include "cap_pointer.inc"\n' if i==1 else ' include "wall_x.inc"\n')
            bottom_module = (' include "cap_resp1.inc"\n' if i==1 else ' include "cap_glyph.inc"\n')
            if extra:
                lower_module = (' IF HPAIR\n include "hpair_find.inc"\n ELSE\n' + lower_module + ' ENDIF\n' if i==1 else ' IF HPAIR\n include "hpair_install.inc"\n ELSE\n' + lower_module + ' ENDIF\n')
                bottom_module = (' IF HPAIR\n include "hpair_pointer.inc"\n ELSE\n' + bottom_module + ' ENDIF\n' if i==1 else ' IF HPAIR\n include "hpair_exit.inc"\n ELSE\n' + bottom_module + ' ENDIF\n')
            lower_data = emit(f"MapColumn{i}Lower",values[112:121])
            if extra:
                lower_data = ' IF HPAIR=0\n' + lower_data + ' ENDIF\n'
            end_data = f" ds PFData{i}+248-*,0\n"+emit(f"MapColumn{i}End",values[168:])
            if extra and i==1:
                end_data = ' IF HPAIR=0\n' + end_data + ' ENDIF\n'
            data=(upper+body+reject+f' ds PFData{i}+192-*,0\n'
                  +lower_data
                  +lower_module
                  +f" ds PFData{i}+224-*,0\n"+emit(f"MapColumn{i}Bottom",values[144:145])
                  +bottom_module
                  +end_data)
        else:
            data=emit("MapColumn0",[pack(bits[0][:4],range(4,8))])+' include "prepare_key_assist.inc"\n'
            data += (' include "shared_pf2.inc"\n' if extra
                     else ' include "cap_finish.inc"\n')
            if extra:
                data += ' IF HPAIR\n include "hpair_loop.inc"\n ELSE\n include "bridge_color.inc"\n ENDIF\n'
        video.extend((" ALIGN 256\n",f"PFData{i}:\n",padding,data))
    # Hold the PF registers across identical tiles. Keep the two P1 setup
    # lines and the preceding dispatcher clear of actual PF state changes.
    room_grids = list(load_maps(ROOT, HERE).values())[1:] if extra else [grid]
    transitions = {y for y in range(8, 168 if extra else 176, 8)
                   if any(rows[y//8] != rows[y//8-1] for rows in room_grids)}
    if extra:
        # The 6507 bank-3 wall path needs page-local PF loads.
        assert all(rows[1] == '#' + '.'*38 + '#' for rows in room_grids)
        assert all(row == row[::-1] and row[:4] == '#...' for rows in room_grids for row in rows[1:-1])
        # $90-$9f signals a wall update to the fast dispatcher. Row eight
        # has its own path because it also changes PF0 after the border.
        shared_rows = sorted(transitions - {8})
        transition_slots = {y: 144+i for i, y in enumerate(shared_rows)}
        assert len(shared_rows) <= 16
        table = []
        for i, (lo, hi, order) in enumerate(((4,12,range(7,-1,-1)), (12,20,range(8))), 1):
            values = [pack([cell == '#' for cell in rows[y//8][lo:hi]], order)
                              for rows in room_grids for y in shared_rows]
            table.append(emit(f'SharedPF{i}', values))
        for i, entries in enumerate(table, 1):
            (HERE/f'shared_pf{i}.inc').write_text(entries)
        # 144 + 112 wraps to zero. Each room adds one packed slice.
        offsets = [0] + [112 + i * len(shared_rows) for i in range(3)]
        (HERE/'room_pf_offsets.inc').write_text(emit('RoomPFOffset', offsets))
    else:
        transition_slots = {}
    assert extra or not transitions.intersection(range(9,32))
    assert extra or not transitions.intersection(range(65,112))
    assert extra or not transitions.intersection(range(121,144))
    assert extra or not transitions.intersection(range(145,168))
    split_rows = {69, 106, 129, 138, 156} if extra else {69, 129, 136, 156}
    protected = transitions | ({104, 168, *split_rows} if extra else {104})
    if extra:
        assert not transitions.intersection(y + offset for y in split_rows for offset in range(3))
    recommended=[]
    for y in range(176):
        candidate=y
        while any(candidate+offset in protected for offset in (-1,0,1)):
            candidate-=1
        recommended.append(candidate)
    (HERE/"schedule.inc").write_text(" ALIGN 256\n"+emit("AllowedSetup",recommended))
    video.extend((" ALIGN 256\nRoomFlags:\n include \"key_assist_raster.inc\"\n ds RoomFlags+80-*,0\n",
                  emit("MapFlags",[((2 if edge == "top" else 1) if extra else 128) if y in border
                                   else (3 if extra else 129) if y in split_rows
                                   else 4 if extra and y == 8
                                   else 5 if extra and y == 168
                                   else transition_slots.get(y, pack(bits[y//8][:4],range(4,8))>>1) if y in transitions else 0 for y in range(176)])))
    masks=json.loads((ROOT/"design/NPC_REFERENCE_8x9_masks.json").read_text())["sprites"]
    video.append(' IF R2_EVENT && ROOM_VIDEO=0\nR2EventOrigin:\n include "predecoded_event.inc"\n ds R2EventOrigin+148-*,0\n include "event_switch.inc"\n ds R2EventOrigin+175-*,0\n ELSE\n ds 175,0\n ENDIF\n',)
    for i,key in enumerate(("large_male","large_female","small_male","small_female")):
        video.extend((emit(f"Mask{i}",[int(b,2) for b in masks[key]])," ds 175,0\n"))
    (HERE/"video.inc").write_text("".join(video))
    logic=(emit("Collision",[pack(row[j:j+8],range(8)) for row in bits for j in range(0,40,8)]),
           emit("RowOffset",[y//8*5 for y in range(176)]),
           emit("ColumnByte",[x//32 for x in range(160)]),
           emit("ColumnMask",[1<<(x//4%8) for x in range(160)]),
           emit("SpawnX",[x for x,_ in SPAWNS]), emit("SpawnY",[y for _,y in SPAWNS]),
           emit("SpawnDir",[i%4 for i in range(len(SPAWNS))]))
    if extra:
        assert all(not any(rows[py//8][px//4]=='#' for py in (y,y+8) for px in (x,x+4,x+7))
                   for rows in room_grids for x,y in ((12,82), *LATER_SPAWNS))
        with (HERE/'room_pf_offsets.inc').open('a') as f:
            f.write(emit('LaterSpawnX', [x for x,_ in LATER_SPAWNS]))
            f.write(emit('LaterSpawnY', [y for _,y in LATER_SPAWNS]))
    (HERE/"collision.inc").write_text(" IF ARCADE && LOGIC_MAP\n ELSE\n"+logic[0]+" ENDIF\n"+"".join(logic[1:]))
    (HERE/"boot_spawns.inc").write_text("".join(logic[-3:]))


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--dasm",default="/workspace/.g5ar-env01/bin/dasm")
    parser.add_argument("--edge",choices=("top","bottom"),required=True)
    parser.add_argument("--blink",type=int,choices=(0,6,8),default=0)
    parser.add_argument("--event", type=int, choices=(0, 14), default=14)
    parser.add_argument("--banked-collision", action="store_true")
    parser.add_argument("--logic-bank2", action="store_true")
    parser.add_argument("--progression", action="store_true")
    parser.add_argument("--pf-skip-zero-hmove",action="store_true")
    parser.add_argument("--pf-late-hmove",action="store_true")
    parser.add_argument("--pf-pair-copy",action="store_true")
    parser.add_argument("--horizontal-pair",action="store_true")
    parser.add_argument("--horizontal-retrigger",action="store_true")
    parser.add_argument("--horizontal-key",action="store_true")
    parser.add_argument("--unified-renderer",action="store_true")
    parser.add_argument("--five-renderer",action="store_true")
    parser.add_argument("--general-renderer",action="store_true")
    parser.add_argument("--event-renderer",action="store_true")
    parser.add_argument("--arcade-renderer",action="store_true")
    parser.add_argument("--flex-renderer",action="store_true")
    parser.add_argument("--dynamic-arcade",action="store_true")
    a=parser.parse_args()
    if a.dynamic_arcade:
        a.flex_renderer=True
        a.arcade_renderer=True
    if a.flex_renderer and a.event_renderer:
        parser.error("flex and earliest-end are separate renderer experiments")
    if a.flex_renderer:
        a.general_renderer=True
    if a.event_renderer and a.arcade_renderer:
        parser.error("separate scheduler and arcade experiments")
    if a.event_renderer or a.arcade_renderer:
        a.general_renderer=True
    if a.general_renderer:
        a.five_renderer=True
    if a.five_renderer:
        a.unified_renderer=True
    if a.unified_renderer:
        if a.horizontal_key or a.horizontal_pair or a.horizontal_retrigger:
            parser.error("unified is a separate architecture")
        a.horizontal_key=True
    if a.horizontal_key:
        if a.horizontal_pair or a.horizontal_retrigger:
            parser.error("separate horizontal experiments")
        a.horizontal_pair=True
    if a.horizontal_retrigger:
        if a.horizontal_pair:
            parser.error("separate horizontal experiments")
        a.horizontal_pair=True
    if a.horizontal_pair and (not a.progression or any((a.pf_pair_copy,a.pf_late_hmove,a.pf_skip_zero_hmove))):
        parser.error("horizontal pair is an isolated progression experiment")
    if sum((a.pf_pair_copy,a.pf_late_hmove,a.pf_skip_zero_hmove))>1:
        parser.error("separate experiments")
    if any((a.pf_pair_copy,a.pf_late_hmove,a.pf_skip_zero_hmove)) and not a.progression:
        parser.error("renderer experiments require --progression")
    if a.progression and not a.logic_bank2:
        parser.error("--progression requires --logic-bank2")
    if a.logic_bank2 and a.banked_collision:
        parser.error("select only one collision architecture")
    generate(a.edge)
    write_maps(ROOT,HERE)
    if a.arcade_renderer:
        # Insert code only in measured holes between collision pages.
        path=HERE/"progression_collision.inc"
        data=path.read_text()
        for page,inc in [("fa00","arcade_score.inc"),("fb00","arcade_sound.inc"),("fc00","arcade_penalty.inc")]:
            data=data.replace(f" ORG ${page}\n",f' IF ARCADE\n include "{inc}"\n ENDIF\n ORG ${page}\n')
        path.write_text(data)
    if a.flex_renderer:
        path=HERE/"progression_collision.inc"
        data=path.read_text()
        if a.arcade_renderer:
            data=data.replace(" ORG $fc00\n",' IF FLEX\n include "flex_right_plan.inc"\n ENDIF\n ORG $fc00\n')
            data+=' IF FLEX\n include "flex_plan.inc"\n ENDIF\n'
        else:
            data=data.replace(" ORG $fa00\n",' IF FLEX\n include "flex_plan.inc"\n ENDIF\n ORG $fa00\n').replace(" ORG $fb00\n",' IF FLEX\n include "flex_right_plan.inc"\n ENDIF\n ORG $fb00\n')
        path.write_text(data)
    banks=[]
    mirrors=[]
    for bank,name in enumerate(("video","logic","player-video","cap-video")):
        subprocess.run([a.dasm,"game.asm",f"-DLOGIC_BANK2={int(a.logic_bank2)}",f"-DPROGRESSION={int(a.progression)}","-DROOM_VIDEO=0","-DLOGIC_MAP=0",f"-DMAP_COLLISION={int(a.banked_collision)}",f"-DR2_EVENT={a.event}",f"-DBLINK_ON={a.blink}",f"-DTOP_DOOR={int(a.edge=='top')}",f"-DLOGIC={int(bank==1)}",f"-DGENERAL={int(a.general_renderer)}",f"-DEVENTPLAN={int(a.event_renderer)}",f"-DARCADE={int(a.arcade_renderer and bank!=1)}",f"-DDOOR_PLAYER_FIRST={int(bank>=2)}",f"-DCAP_KERNEL={0}","-f3",f"-o{name}.bank",
                        f"-s{name}.sym",f"-l{name}.lst"],cwd=HERE,check=True)
        data=(HERE/f"{name}.bank").read_bytes()
        assert len(data)==4096
        banks.append(data)
        if bank!=1:
            mirrors.append({fields[0]:fields[1] for line in (HERE/f"{name}.sym").read_text().splitlines()
                            if len(fields:=line.split())>=2})
    shared=("BlankWait","PlayerShape","Mask0","Mask1","Mask2","Mask3",
            "DeathShape","KeyShape","RoomFlags","PFData0","PFData1","PFData2",
            "Reset","GameBank","VideoBank","SelectDoorKernel","NextRoom")
    for label in shared:
        addresses={symbols[label] for symbols in mirrors}
        assert len(addresses)==1, (label,addresses)
    for name in ("video","logic"):
        (HERE/f"{a.edge}-{name}.sym").write_bytes((HERE/f"{name}.sym").read_bytes())
    # The runtime only selects banks 0 and 1. Prove that the legacy
    # destination mirrors were byte-identical before making space reusable.
    assert banks[0] == banks[2] == banks[3], "video mirror differs"
    subprocess.run([a.dasm, "reserve_bank.asm", "-f3", "-oreserve.bank"],
                   cwd=HERE, check=True)
    reserve = (HERE/"reserve.bank").read_bytes()
    assert len(reserve)==4096
    if a.progression:
        generate(a.edge, extra=True)
    if a.logic_bank2:
        subprocess.run([a.dasm,"game.asm","-DLOGIC_BANK2=1","-DLOGIC_MAP=1",f"-DPROGRESSION={int(a.progression)}","-DROOM_VIDEO=0",
                        "-DMAP_COLLISION=0","-DLOGIC=1","-DR2_EVENT=0","-DCAP_KERNEL=0",
                        f"-DBLINK_ON={a.blink}",f"-DTOP_DOOR={int(a.edge=='top')}",
                        "-f3","-omap-service.bank","-smap-service.sym","-lmap-service.lst"],cwd=HERE,check=True)
    else:
        subprocess.run([a.dasm, "map_service.asm", "-f3", "-omap-service.bank"],
                       cwd=HERE, check=True)
    service = (HERE/"map-service.bank").read_bytes()
    assert len(service)==4096
    if a.progression:
        subprocess.run([a.dasm, "game.asm", "-DLOGIC_BANK2=1", "-DLOGIC_MAP=0",
                        "-DPROGRESSION=1", "-DROOM_VIDEO=1", "-DLOGIC=0", f"-DPF_SKIP_ZERO_HMOVE={int(a.pf_skip_zero_hmove)}",f"-DPF_LATE_HMOVE={int(a.pf_late_hmove)}",f"-DPF_PAIR_COPY={int(a.pf_pair_copy)}",f"-DHPAIR={int(a.horizontal_pair)}",f"-DHRETRIG={int(a.horizontal_retrigger)}",f"-DHKEY={int(a.horizontal_key)}",f"-DUNIFIED={int(a.unified_renderer)}",f"-DFIVE={int(a.five_renderer)}",f"-DGENERAL={int(a.general_renderer)}",f"-DEVENTPLAN={int(a.event_renderer)}",f"-DARCADE={int(a.arcade_renderer)}",f"-DFLEX={int(a.flex_renderer)}",
                        f"-DR2_EVENT={a.event}", "-DCAP_KERNEL=0", f"-DBLINK_ON={a.blink}",
                        f"-DTOP_DOOR={int(a.edge=='top')}", "-f3", "-oroom-video.bank",
                        "-sroom-video.sym", "-lroom-video.lst"], cwd=HERE, check=True)
        if a.unified_renderer:
            # Exact bank-3 pointer bases derived from native DASM symbols.
            labels={parts[0]:int(parts[1],16) for line in (HERE/'room-video.sym').read_text().splitlines() if len(parts:=line.split())>=2 and len(parts[1])==4 and all(c in '0123456789abcdef' for c in parts[1])}
            assert labels['PlanHorizontalPair']==0xffa1
            flags=(HERE/'room-video.bank').read_bytes()
            rowflags=flags[labels['RoomFlags']-0xf000:labels['RoomFlags']-0xf000+256]
            # Values represent the largest exclusive end/cleanup Y with PF held.
            safe=[]
            for y in range(256):
                if y<89 or y>=248 or rowflags[y-1] or rowflags[y]:
                    safe.append(0);continue
                end=y
                while end<247 and rowflags[end+1]==0:end+=1
                safe.append(end)
            ptrs=[labels[n]-80 for n in ('Mask0','Mask1','Mask2','Mask3','DeathShape','KeyShape')]
            (HERE/'unified_tables.inc').write_text(' ORG $fd00\n'+emit('UnifiedSafeEnd',safe)+' ORG $fe00\n'+emit('UnifiedXModes',[((2 if 67<=x-3<=67 else 0)|(4 if 43<=x-3<=67 else 0)|(8 if 43<=x-3<=49 else 0)) for x in range(160)])+emit('UnifiedLo',[p&255 for p in ptrs])+emit('UnifiedHi',[p>>8 for p in ptrs])+emit('UnifiedBits',[1,2,4,8,16,32])+(' IF GENERAL\n'+emit('UnifiedBlankPtr',[(labels['PlayerShape']-255)&255,(labels['PlayerShape']-255)>>8])+' ENDIF\n' if a.general_renderer else ''))
            if a.flex_renderer:
                with (HERE/'unified_tables.inc').open('a') as table:
                    table.write(' IF FLEX\n'+''.join(emit(prefix+suffix,[(labels[f'{prefix}{i}'] if i!=1 else 0)>>shift &255 for i in range(9)]) for prefix in ('FlexDelay','FlexLeft') for suffix,shift in (('Lo',0),('Hi',8)))+' ENDIF\n')
            allowed=flags[labels['AllowedSetup']-0xf000:labels['AllowedSetup']-0xf000+176]
            assert all(-8<=allowed[y]+1-y<=7 for y in range(176))
            mask_rows=[flags[labels[n]-0xf000:labels[n]-0xf000+9] for n in ('Mask0','Mask1','Mask2','Mask3','DeathShape','KeyShape')]
            first=[m[r] if 0<=r<len(m) else 0 for m in mask_rows for r in range(-8,8)]
            (HERE/'unified_schedule_data.inc').write_text(' ORG $f400\n'+emit('UnifiedFirstRows',first)+(' IF ARCADE\n include \"arcade_hud_rows34.inc\"\n ENDIF\n' if a.arcade_renderer else '')+' ORG $f500\n'+emit('UnifiedAllowedSetup',allowed)+emit('UnifiedSchedLo',[v&255 for v in ptrs])+emit('UnifiedSchedHi',[v>>8 for v in ptrs])+emit('UnifiedSchedBits',[1,2,4,8,16,32])+emit('UnifiedSchedLeading',[0,0,2,2])+emit('UnifiedSchedLast',[10,10,9,9,9,7]))
            boot_labels={parts[0]:parts[1] for line in (HERE/'logic.sym').read_text().splitlines() if len(parts:=line.split())>=2}
            subprocess.run([a.dasm,'game.asm','-DLOGIC_BANK2=1','-DPROGRESSION=1','-DROOM_VIDEO=0','-DLOGIC_MAP=0','-DMAP_COLLISION=0',f'-DR2_EVENT={a.event}',f'-DBLINK_ON={a.blink}',f'-DTOP_DOOR={int(a.edge=="top")}','-DLOGIC=1','-DDOOR_PLAYER_FIRST=0','-DCAP_KERNEL=0','-DBOOT_ONLY=1',f'-DFIVE={int(a.five_renderer)}',f'-DGENERAL={int(a.general_renderer)}',f'-DEVENTPLAN={int(a.event_renderer)}',f'-DARCADE={int(a.arcade_renderer)}',f'-DFLEX={int(a.flex_renderer)}',f'-DBOOT_SPAWN_ORG=${boot_labels["SpawnX"]}','-f3','-ologic.bank','-slogic.sym','-llogic.lst'],cwd=HERE,check=True)
            banks[1]=(HERE/'logic.bank').read_bytes()
            assert len(banks[1])==4096
            subprocess.run([a.dasm,'game.asm','-DLOGIC_BANK2=1','-DLOGIC_MAP=1','-DPROGRESSION=1','-DROOM_VIDEO=0','-DMAP_COLLISION=0','-DLOGIC=1','-DR2_EVENT=0','-DCAP_KERNEL=0','-DUNIFIED=1',f'-DFIVE={int(a.five_renderer)}',f'-DGENERAL={int(a.general_renderer)}',f'-DEVENTPLAN={int(a.event_renderer)}',f'-DARCADE={int(a.arcade_renderer)}',f'-DFLEX={int(a.flex_renderer)}',f'-DBLINK_ON={a.blink}',f'-DTOP_DOOR={int(a.edge=="top")}','-f3','-omap-service.bank','-smap-service.sym','-lmap-service.lst'],cwd=HERE,check=True)
            service=(HERE/'map-service.bank').read_bytes()
        reserve = (HERE/"room-video.bank").read_bytes()
        assert len(reserve)==4096
        for b in (service, reserve):
            assert b[0xf76:0xf79] == bytes((0x8d, 0xf9, 0xff))
    banks[2:] = [service, reserve]
    for bank in banks:
        assert bank[0xf80:0xf83]==bytes((0x8d, 0xf6, 0xff))
        assert bank[0xffa:]==bytes((0x80, 0xff))*3
    assert banks[0][0xf83:0xf86]==bytes((0x4c, 0x00, 0xf0))
    (HERE/f"let-me-out-v02-brown-door-{a.edge}.bin").write_bytes(b"".join(banks))



if __name__=="__main__":
    main()
