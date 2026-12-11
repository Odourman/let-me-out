# LET ME OUT! | VERIFICATION II → MAIN XVIII | 2026-12-11

**VERIFICATION_PASS_WITH_LIMITATIONS** for the measured emulator deltas only. XV5 score change verified in the tests below. XV5 pursuit remains incomplete. B-only map and timing delta accepted for user audition with two new reproducible pursuit regressions. Keep original XV5 rollback. No AI or map iteration before user feedback. No production, release, merge, PAL, mapper, G5, hardware, human balance or aesthetic approval.

## Authority and independence

Order https://github.com/Odourman/let-me-out/issues/31#issuecomment-7635222710 (issued by MAIN XVII, returned to MAIN XVIII), predecessors 7632399169, 7633604513, 7634253553. Live queue at 8f6da3ef0c1bbce9afaa39b5b93657cc14963514 supersedes dated queue in candidate. Prior BZ4 independent report at c6e1723345820957c28282e4323341444b045568. B developer report d12a46b2990688e311b95ea21b5e37dd413795dc. No product edits. Independent executions from GitHub source with shared regression probes, extended cases and separate data reduction. Shared probe logic can share blind spots. Drive archive checks are separate from fresh runs. Original XV 2231/2231 and B 993/993 manifest size and SHA checks, all ZIP CRCs valid. Historical IRP6 used only as archived W011 control.

## Identity

Stock F6, NTSC, 16384 bytes. Two native DASM builds per target identical. Full bank hashes in audit.log.

| Target | Git source | SHA256 |
| --- | --- | --- |
| BZ4 | aa01fe7ca35628b2efedca2daa8ed2aa91c2c28e | 78043efbbcf4675b6d96a33639f30c2b155e0a048a795842ed0aaf1a032af3ff |
| XV5 rollback | 03f305646026399a9de536a0dcb3a637f083670c flag 0, equivalent to b5ca7ee4984e1d185c39c13454aadfdf8d1ba8c7 | 15c8f9e2c067e5d91ab6286e0219a3f1964163cbf2d038713e535a1792f21191 |
| XV5 B-only | 03f305646026399a9de536a0dcb3a637f083670c flag 1 | afbcb864e7a0dcb017cc60d9c3fbb008687666d60134a9d7d0c76e82b3469149 |

BZ4 → XV5 changed [0,4,792,0] bytes. XV5 → B changed [26,0,187,26], all 239 inside allowed data. Only map_bank.py and new grid in product diff. No AI/assembler changes in B delta. Full native source diffs included.

Local Xvfb could not open sockets. Unchanged common V1 kit, X11 helper and IM6 compatibility wrapper passed on Actions https://github.com/Odourman/let-me-out/actions/runs/48881069344 at 064458291a9c0bb1566b832683ae459be7e1e967. Actual SMOKE_PASS. First attempts 48880807068 and 48880944189 failed on workflow checksum path and quoting, corrected. Stock Stella 6.7.1 two controlled predecessor sessions, last scanline counts 262 each, actual sessions in actions.zip. Kit Gopher 0.55.0 smoke separate from stock Gopher 0.57.2 HEADLESS probes, verified release digest, version, mapper, inputs, ROM symbols, TV and RGB. No full Stella replay.

## Score and movement

Fresh XV5 and B each 265 directed events with 190 next-HUD score/life RGB checks. Floor, signed debt retained through pickup, cap 65535, rollback on death, BEST and permanent 500 gates checked at selected values. Entry score 500 after first kill shows 440 in both XV ROMs versus 500 BZ4. Matched delta supplement 18 events and 12 pixel checks per ROM. B cross matrix 24 ID permutations × pickup after kills 1..4 = 96 sequences, 576 events, 480 HUD checks, all four kills end net zero. Additional perms run overlaps, not counted twice. Hits, pickup and exit run native code from prepared RAM, with event positions set separately. No claim these are uninterrupted natural routes. Original fixtures can include synthetic off-path actor positions. B cross uses open corridor starts.

XV5 doubles pre-hunt patrol stride, changes hunt speeds and fallback. Two 360-frame cold families per ROM, 718 regular frames each plus two 35-line startups. BZ4 → XV5 movement sum 526→845, moves toward player 311→252, close exposures 19→62, deaths 1→2, kills 2→0, full masks 1834/1834→1860/1860. B-only same aggregate as XV5 on these short trials. All-map 12 isolated reachable traps, BZ4 and XV5 each 0 contacts by 300, sum best remaining distance 1045→1024. More pressure does not establish better navigation.

## B geometry and pursuit

68 removed, 36 added, zero outer edits. B legal 8×9 origins 16904→19160, all new origins connected. Actual bank spawn decode 7 candidates plus player per room, all legal and pairwise clear. Each ROM checked 3520 point, 7040 box, 352 PF entries. Native brown interior raster equals grid on all maps, B 3584→2560 pixels, A/C/D identical captures. Physical projectile probes across each of 104 toggles correct on both ROMs. 56 old and 74 new probes start in clear preceding cells, others are synthetic adjacent-wall injections. No invisible interior wall discrepancy found. Locked and keyed directed crossings on all four rooms, A/C top and B/D bottom. B locked y159, key unlock then y168 RoomDone=1. Separate 40 shot observations per XV ROM, free travel 3/2, phase-dependent target hits. 137 fresh B audio register frames, no priority differences.

| Stationary goal, injected legal starts | XV5 contact frame | B-only |
| --- | --- | --- |
| 3 | missed | 61 |
| 4 adjusted to (64,112) | missed | 81 |
| 5 | missed | 71 |
| new0 and new1 | 166 each | 166 each |
| new2 | 106 | 111 |
| new3 | 151 | missed |
| new4 | missed | missed |
| new5 | 181 | missed |

Missed means no contact within 300 frames. Original 4 goal (60,107) invalid for paired comparison. Overall 5/9→6/9, held-out 5/6→3/6. No wall, teleport or raster errors in these 18 runs.

Three matched cold controller-only adaptive starts per XV ROM, waits 24/30/32, seeds 1/30/32, nominal limits 1600/900/900. Decision loops can finish a few frames later. Public-equivalent RAM observations, no POKE, no carrier or RNG for decisions. Trajectories and denominators diverge. Room B only, including returns, complete living exposures 1194/1201→2376/2376. Per ID old full/absent 335/1, 352/3, 258/2, 249/1. New 651/0, 456/0, 662/0, 607/0. Near (Chebyshev ≤16) 35/35→155/155 full. All-four-live B frames 132→180. Three actual B exits in candidate (two seed 30, one seed 32), none seed 1 which includes a B death. Across all rooms 7 exits/3 deaths→9/2, some absent masks remain (candidate 6+0+16). No wall violation, extra white or teleport observed. BZ4 adaptive seed 1 had 4 exits/0 deaths vs XV5 3/2. Human difficulty unresolved.

## Timing, graphics and memory

Fresh 757 rows EACH BZ4, XV5 and B. All 262, no sampled wait/overscan/tail expiry. B captured only six times in inherited matrix. Minimum CPU reserve to physical deadline, overscan / tail.

| Group | Rows | BZ4 | XV5 and B |
| --- | ---: | ---: | ---: |
| drop | 240 | 284/22 | 181/22 |
| launch | 150 | 342/24 | 238/22 |
| directed | 72 | 255/22 | 214/22 |
| XI | 39 | 810/22 | 624/22 |
| keyoff | 160 | 1406/22 | 1318/22 |
| continuation | 96 | 284/22 | 181/22 |

BZ4→XV5 two continuation cache changes 4→8, exact IDs in compare.log. XV5→B 0/757 differences. W011 step 2 clock 32 FPrep to WaitBlank 635 IRP6 →1335 BZ4/XV5/B, reproducing +700. 108 profiles per ROM. Additional 96 B stress rows from eight observed event predecessors and eleven clock variants each with score 499, audio state and shot. 24 hits, 24 drops, 24 pickups, 12 deaths, 12 crossings including 11 extra lives. All 262, minimum 537/22. Variants synthetic, no claim of global worst case. WaitBlank actual A=1 loops and A=0 exits. 674 unforced comparator observations A=20..33. Separate forced TIM64T boundary probes on natural-wait and B death predecessor, sampled A=16/17 skip and 18/19 stage. Forced timer tests establish branch behavior only.

577 sampled video WSYNC writes per XV ROM in cold B at most cycle 74 inclusive (TV clock plus 68 divided by three plus STA cost). Not all paths or all writes. Static CFG depth ≤8, SP F7 under listed assumptions. Actual B 905-frame controller replay min instruction SP F9, six bytes. 128 RIOT bytes including stack, F7 preview storage abuts stack limit. No universal alias or WCET proof.

Fresh 2194 graphics frames per XV ROM, all 262. Broad 768, edge 720, death 288, witness 418. Matched 444 RGB differences exclusively B fixtures with brown layer changed. Actor scores and other protected hashes unchanged. Witness 418/418 identical between XV versions. Historical C9 full RGB reference matches 0/58 history frames (360 phase sweeps have no RGB reference). Old states include obsolete RAM semantics. Witness stress 633 absent of 830, up to 11 consecutive. Edge 1120 absent/1440, death 80 partial and 16 absent/288. Synthetic stress negatives retained. Stable timing does not certify complete sprites.

## Reproduction and limitations

Verify SHA256SUMS before replay. See REPLAY.md. Versioned probes, raw logs, sampled PNGs, fixture data and symbols included. No claim of exhaustive hardware correctness, universal collision/cache equivalence, all legal combinations or human approval. Keep the candidate isolated.
