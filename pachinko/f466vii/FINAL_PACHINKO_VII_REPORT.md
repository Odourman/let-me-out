# LET ME OUT! — PACHINKO VII → MAIN XV
## Final staged-path and full-frame qualification — 2026-12-06

**PACHINKO_STRESS_PASS_WITH_LIMITATIONS.** No new product-blocking timing or collision defect reproduced on frozen F4.6.6 D. Fresh million-frame campaign and five-minute native-TIA progression completed. Not independent product Verification, universal WCET, hardware qualification or release authorization. G5_FORMAL_OPEN; PRODUCT_APPROVAL_BLOCKED; INDEPENDENT_VERIFICATION=NOT_RUN; PHYSICAL_HARDWARE_UNVERIFIED.

### Authority and identity
Binding MAIN XV order https://github.com/Odourman/let-me-out/issues/31#issuecomment-7457373701. Exact production 80dcab4d0767a4c648dee20998db0fd9e0290d3c, native SOURCE_COMMIT 8d36cd4ecfaba3066f1e1d92be0ec021758bb6ce, F6 NTSC16384 SHA256 c0e7e27c2ed8aacceac49d2e88a695027afb6ee0483f5e64ea76f31cfdf6a3b9. Two own native DASM builds rehashed exact. Shared V1 toolchain approved archive, official X11 helper and actual SMOKE_PASS. Developer local1674/1674 and readback224/224 manifest checks. Stock Gopher0.57.2 pin 801c51571271362159558dec09d689172ff829443b2a32893dac3fd5760eb1da. Direct observer uses release source, no modified emulation core/no RAM writes in natural campaign; two successive qualification runs 2000 and 3000 actual frames with matching stock raster, inputs, and selected public RAM. Numeric SWCHA/INPT4 before step and at Gameplay for active natural frames. Separate Stella6.7.1/7.0 observer qualified against B W012/W013 263, D exact and neutral262; exact initial RAM and public comparison pass, SWCHA175 and released fire bit. Not all emulator-private state identity. Production-to-diagnostic compare before final docs 17 commits, all changed paths test/workflow only. BALANCE LAB I excluded.

### First gate
|Corpus|Actual D frames|Min physical Overscan entry|Min WaitBlank to zero|
|---|---:|---:|---:|
|All named/hot and directed controls, including old +74/+80/+96|54|165|287|
|200 new phase pairs, D side|200|109|129|
|Fresh neighbors|731|112|205|
|Stage path selection|45|313|135|
|Game-generated launch suffixes after one initial injection|234|369|363|
|Total|1264|109|129|

All262 regular, tail>=22, 1264/1264 targeted pins equal before/at Gameplay. R466-17-3 +109 entry/+26 tail, R466-05-4 B263/D262; W012/13 B263/D262. New P7-near-399 +112 entry. Classification preserved per actual row: historical matched injection19, constructive26, neutral7, impossible2 in directed; phase135 inactive geometry/65 constructive; fresh731 constructive geometry with mutated actors; stage25 impossible/17 constructive/3 unestablished; suffix234 actual game-generated following injection. Complete natural reachability of synthetic states not proved. Generated1600 neighbors; only731 actually completed before local execution limit; remaining869 not counted as passed. Separate 45 traces are repeated instrumentation, not extra distinct exposures.

Local cache oracle recomputed from actual1264 rows: inactive224, cold37, full838, remaining1 128, remaining2 16, remaining3 21; zero mismatches. Guards F5CD/FDF6 INTIM18/16 with one cycle left in interval, all trace262. Observed maximum after pre-stage until WaitBlank785 cycles. Conditional static start1031/1088, continue952/960 (57/8 cycles), position envelope796 only under in-screen assumptions; not global proof. Cache $9F best low5, remaining high3; zero invalid. Source clears on each pre-stage and InitRoom; living actors stable through DeathTicks and no NPC move before shot. 101 real emulator staged-vs-cleared-cache pairs at post-Gameplay, 36 wall cases, matching projectile outcome; altered scratch/temporary state and deliberate clear not counted as timing/natural proof. Permitted optional step choices considered. 524288 compiled map/point/72-pixel box comparisons, 1M new compiled path models over five stage splits (1058733 wall-clear points), no mismatch. Cold modeled max506/full114; individual increase196 cycles. Models separate from emulator exposure. No complete arbitrary-state lifetime or WCET proof.

### Fresh natural campaign
60 unique full input hashes AND 60 unique active input hashes; 15 distinct profiles x4 seeds46671101–104, 26000 steps each. 1560000 total, 60 expected startup35, 1559940 ordinary262, 1497127 active after exclusions and dedup. Historical streams and prior developer seed families excluded, not exhaustive canonical cross-hash of every historical run. Actual raw records audited in archive CI; no repeat of the million campaign at finalization. 351 exit-commit events (Done=1), score oracle45 per survivor on commit; 1007 recorded deaths,100419 launch-like active-shot audit events (not accepted fire-button-press count). Max score360. All four rooms and 12 tiers, tier11 4471 active. Exposure not human balance evidence.

|Profile|Active|Exit commits|Deaths|
|---|---:|---:|---:|
|aggressive|103534|0|7|
|blind|100583|2|110|
|cautious|100813|75|65|
|close|103253|0|3|
|corner|102625|4|39|
|deaths/reset|90570|0|0|
|diagonal|102301|5|48|
|keyhunt|99840|179|83|
|panic|102134|0|55|
|pixel|96191|0|260|
|progression|101849|83|44|
|rapid|103203|0|19|
|score|103657|2|2|
|survival|90876|0|0|
|wall|95698|1|272|

Death-focused policy includes resets and recorded no deaths itself; score policy low progression; pixel no exits. Other profiles and longplay supply deaths and progression. Natural cache: inactive982499, cold39754, fully staged473404, remaining1 1104, remaining2 357, remaining3 9. 615047 projectile-related Gameplay frames checked against wall-first raw-map and actor hit oracle at actual post-Gameplay. Three-step144467 (23.49% of projectile-related frames), two-step388637, one-step81923, wall-at-muzzle20; continuing clear 374392 two and140739 three. Original optional gate unchanged; no fixed velocity or timing-perturbation equality claim. Room indices0/1/2/3:300145/263738/458484/474760 active.

|Natural minimum|Profile/seed/frame|Cycles|Notes|
|---|---|---:|---|
|WaitBlank to timer zero|blind/46671101/21414|59|stage denied INTIM13, active down shot, entry787/tail29|
|Physical Overscan entry|corner/46671102/19602|182|new UP+RIGHT+FIRE, four living, room3, INTIM3/rem16, tail27|
|Physical frame tail|aggressive/46671101/72|22|cold active shot three steps, entry879|

Exact worst input, pins, 120-byte before/after, timer and stage records in aggregate.json. Natural INTIM18 start1827, INTIM16 continuation9777. Prior +109 directed still tighter. All margins positive; no universal guarantee. Worst natural three not separately replayed in both Stellas in finalization. Historical12 exact streams14881 steps/14869 regular/13711 active, numeric pre-step pins zero bad, excluded from new campaign.

### Protected regressions
Fresh bounded CI29/29: 320 door RGB frames zero extra/missing,64 score,160 kills,64 pickups,32 AI/880 opportunities,648 death frames,158 events,256 combined/512 points WaitBlank211/Overscan257 timer-zero no expiry;1776 native raster frames (768+288+720), no reported player/shot/wall/white/red/gold/key extra/missing. Lower edge both video banks96 fixtures including one startup35 and26 natural no reported extra/missing. PF2 c3 and GRP0 c6 retained; video/HUD banks unchanged from predecessor. Stack trace1634 frames minF9 (6 bytes), RIOT128 incl stack, no universal proof. Aim64 launches/64 neutral/32 wall-first/32 first-target,75 two/53 three; behavior256 moves,64 neutral,48 walls,4 resets,8 fire/auto-repeat/immediate release. Flicker not zero: edge fixture absence maxima [8,11,11,3], broad [2,2,2,4]. Inherited event5 earlier by56 cycles, no sample-identical timing or exhaustive musical phase comparison. Human playability/fairness not asserted.

### Fresh AV and final readback
Actual CI47655552315, seed46671201 menu wait137 key-blind controller-only, read-only public position policy. 18040 observed steps,18039 regular262,17378 active,53 physical exits (A17/B11/C13/D12),12 deaths,4 gameovers/restarts, final90/3 lives. All18040 numeric joystick observations independently reread, no discrepancies. 300.373s H264 640x480/AAC, full both-stream FFmpeg -xerror decode passes. Same-execution TIA PCM9452436 samples31469Hz,524 samples per regular frame, exact71 startup samples trimmed, native PCM SHA23f6a3e7e6fe38c976c92bcbb295c6e6be0570010787b0d255637d28061121e7 matches raw. Raw range0..7561, 0 clipping, 2 all-silent one-second windows, zeros54.97%. Resampled decoded AAC waveform correlation0.999257 against original at zero offset, zero clips. 18004 encoded video frames at60000/1001 vs18039 actual emulator regular frames due media frame-rate conversion; not one-to-one media/frame evidence. Coarse machine color sweep every encoded frame: 0 fully dark, brown-wall signature17683, yellow17423, white13319. Visual inspection60 evenly spaced samples: four layouts, stable wall/HUD composition, visible player/actors, door progress; no conspicuous persistent raster corruption. Coarse classifier includes menus/deaths, cannot detect every missing sprite/short flash; maximum identical scaled frames105 not verdict. No complete human listening or manual frame-by-frame motion review available. Subjective AV quality remains unverified. MP4 SHA db5997b2ac6ed39bd4b8434814d90e1af2b654e4baa80ded959884bada513d39.

### Evidence and publication
Five test/aggregation runs and 94/94 actual successful jobs: [bounded29](https://github.com/Odourman/let-me-out/actions/runs/47653107564), [observer1](https://github.com/Odourman/let-me-out/actions/runs/47654637001), [campaign61](https://github.com/Odourman/let-me-out/actions/runs/47655509191), [AV1](https://github.com/Odourman/let-me-out/actions/runs/47655552315), [archive2](https://github.com/Odourman/let-me-out/actions/runs/47656662140). Expected negative B reproduction is diagnostic success, not B PASS. Branch contains runner.go.txt, audit.py, qualify.py, aggregate.py and workflows. All raw archives retained; final actual452/452 local manifest,60/60 natural nested archive SHA/CRC and independently matched aggregate RAW-SHA256SUMS,31/31 bounded nested manifest+CRC, all outer CRC incl137-entry AV. All eight published archive SHA/parent readback matches.

|Drive archive|SHA256|Link|
|---|---|---|
|Local|44eadb02dca143338a8ebed893cb43504b50aaeba51f7143a2e8028db1bdf581|https://drive.google.com/file/d/1cNqvzNp-YKQIGLAVECCOVxxzpjc-XUvI/view|
|Aggregate|fb6b9bf6b21fdbd0b4c520dfc88308eeb4731bebb803b88404918ebfeda3541d|https://drive.google.com/file/d/1uyPk8kNO5ZPH1ApadjUiiB_gJLSa69M1/view|
|Bounded|9bab0e359abb4b3d7dc39681f268603f7cb9a97e34cf90cf7f2a58160684a426|https://drive.google.com/file/d/1RR_5kl9SPRb2YmsRhV4f0qsIAtHF1erf/view|
|Seed1|6cae01232d005c484ad15816b1973ea57abe6d486cd92735920217423e490ed8|https://drive.google.com/file/d/1quIirW227W9EOj38nm3_n9SiZvoe02j6/view|
|Seed2|2b2bbe12ba465193e140143ddb617b8fdb81c430901577479935fc210d258fb1|https://drive.google.com/file/d/1XMBFXk18-R1vwq32iZpG2BhPhaPrLbxG/view|
|Seed3|2d4c4e0d56d8dbc4d2c2411275c40ae90e0878edee75f72db95e7326a91ddf27|https://drive.google.com/file/d/1yQH4d84HNArqEDbXado1aPkXdar0E5ng/view|
|Seed4|9c5babdc6478451b2fa091a2ec6bd91cc4ba63d2a7e7dee3789fc15c014c5a4d|https://drive.google.com/file/d/1J9U-4J40HjOZtquWv-pLuP8pAOHMP3Ov/view|
|Original AV|09c13e4ccdd993431419a18819bb806d3cf49fd123c26b787cb04d06dfe6501d|https://drive.google.com/file/d/1v4ttcYXOyki_nasE38L6l1eRrarv8Ymf/view|

### Recommendation
Receive exact frozen D as passing bounded adversarial campaign WITH LIMITATIONS. No new blocker requiring ROM DEVELOPMENT repair found. Preserve +109/+112/+182 physical entry, natural WaitBlank59, tail22, conditional eight-cycle reserve, rare nine natural remaining3, earlier B negatives. Separate HEALTH/independent Verification decision belongs to MAIN XV; prioritize these specific paths, physical hardware and human audiovisual/playability assessment rather than repeating million campaign. No production modification, merge/release/PAL, balance integration or independent verification here.
