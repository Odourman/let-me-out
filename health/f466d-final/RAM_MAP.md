# F466 D: complete 120-byte working RAM map

Derived from exact native listings, final_ram.inc, final_alias.inc, D3 planner, FPrep/stage and Music V4. Every byte $80-$F7 appears once. Alias names do not imply simultaneous liveness. No permanent free-RAM claim.

|Address|Owner / overlays|Lifetime and initialization|
|---|---|---|
|$80|PX|Persistent game state; init/reset and gameplay own updates|
|$81|PY|Persistent game state; init/reset and gameplay own updates|
|$82|Aim|Persistent game state; init/reset and gameplay own updates|
|$83|Pressed|Persistent game state; init/reset and gameplay own updates|
|$84|Shot|Persistent game state; init/reset and gameplay own updates|
|$85|BX|Persistent game state; init/reset and gameplay own updates|
|$86|BY|Persistent game state; init/reset and gameplay own updates|
|$87|Direction|Persistent game state; init/reset and gameplay own updates|
|$88|Hunt|Persistent game state; init/reset and gameplay own updates|
|$89|P0Ptr.lo / MenuDigit0|Phase scratch: gameplay ends before D3 output; video initializes setup/delay/door before read; menu has separate ownership|
|$8A|P0Ptr.hi / MenuDigit1|Phase scratch: gameplay ends before D3 output; video initializes setup/delay/door before read; menu has separate ownership|
|$8B|BLine / MenuDigit2|Phase scratch: gameplay ends before D3 output; video initializes setup/delay/door before read; menu has separate ownership|
|$8C|TX / DelayPtr.lo / MenuDigit3|Phase scratch: gameplay ends before D3 output; video initializes setup/delay/door before read; menu has separate ownership|
|$8D|TY / DelayPtr.hi / MenuDigit4|Phase scratch: gameplay ends before D3 output; video initializes setup/delay/door before read; menu has separate ownership|
|$8E|Tmp / P0Setup / MenuIndex|Phase scratch: gameplay ends before D3 output; video initializes setup/delay/door before read; menu has separate ownership|
|$8F|Tile / DoorMask / MenuStop|Phase scratch: gameplay ends before D3 output; video initializes setup/delay/door before read; menu has separate ownership|
|$90|FrameClock|Persistent frame cadence|
|$91|NX[0]|Actors 0..3 persistent; physical slot4 special, excluded from actor loops|
|$92|NX[1]|Actors 0..3 persistent; physical slot4 special, excluded from actor loops|
|$93|NX[2]|Actors 0..3 persistent; physical slot4 special, excluded from actor loops|
|$94|NX[3]|Actors 0..3 persistent; physical slot4 special, excluded from actor loops|
|$95|NX[4] / LastDrawn / MenuDL1[4]|D3 chosen mask to next-frame miss-priority; reset zero; menu overwrites only before new InitRoom|
|$96|NY[0]|Actors 0..3 persistent; physical slot4 special, excluded from actor loops|
|$97|NY[1]|Actors 0..3 persistent; physical slot4 special, excluded from actor loops|
|$98|NY[2]|Actors 0..3 persistent; physical slot4 special, excluded from actor loops|
|$99|NY[3]|Actors 0..3 persistent; physical slot4 special, excluded from actor loops|
|$9A|NY[4] / moved|Gameplay clears at update entry; gait sets; next D3 pose consumes|
|$9B|NDir[0]|Actors 0..3 persistent; physical slot4 special, excluded from actor loops|
|$9C|NDir[1]|Actors 0..3 persistent; physical slot4 special, excluded from actor loops|
|$9D|NDir[2]|Actors 0..3 persistent; physical slot4 special, excluded from actor loops|
|$9E|NDir[3]|Actors 0..3 persistent; physical slot4 special, excluded from actor loops|
|$9F|NDir[4] / staged shot cache|Clear each F466PreShot and InitRoom; read F466UsePath after wall check; never a fifth actor|
|$A0|Life[0]|Actors 0..3 persistent; physical slot4 special, excluded from actor loops|
|$A1|Life[1]|Actors 0..3 persistent; physical slot4 special, excluded from actor loops|
|$A2|Life[2]|Actors 0..3 persistent; physical slot4 special, excluded from actor loops|
|$A3|Life[3]|Actors 0..3 persistent; physical slot4 special, excluded from actor loops|
|$A4|Life[4]|Permanently zero in valid four-actor mode|
|$A5|Actor / NextSlot / MenuHeight|Actor/renderer scratch except persistent scheduled Quota and tier/menu CapStart; each phase assigns before use|
|$A6|Quota|Actor/renderer scratch except persistent scheduled Quota and tier/menu CapStart; each phase assigns before use|
|$A7|TryDir / NextSetup|Actor/renderer scratch except persistent scheduled Quota and tier/menu CapStart; each phase assigns before use|
|$A8|Retry / NextType|Actor/renderer scratch except persistent scheduled Quota and tier/menu CapStart; each phase assigns before use|
|$A9|CapStart|Actor/renderer scratch except persistent scheduled Quota and tier/menu CapStart; each phase assigns before use|
|$AA|Points.lo|Persistent score, life, RNG and room state; InitRoom and ResetGame own transitions|
|$AB|Points.hi|Persistent score, life, RNG and room state; InitRoom and ResetGame own transitions|
|$AC|Lives|Persistent score, life, RNG and room state; InitRoom and ResetGame own transitions|
|$AD|RandomState|Persistent score, life, RNG and room state; InitRoom and ResetGame own transitions|
|$AE|Carrier|Persistent score, life, RNG and room state; InitRoom and ResetGame own transitions|
|$AF|KeyState|Persistent score, life, RNG and room state; InitRoom and ResetGame own transitions|
|$B0|KeyX|Persistent score, life, RNG and room state; InitRoom and ResetGame own transitions|
|$B1|KeyY|Persistent score, life, RNG and room state; InitRoom and ResetGame own transitions|
|$B2|Unlocked|Persistent score, life, RNG and room state; InitRoom and ResetGame own transitions|
|$B3|RoomDone|Persistent score, life, RNG and room state; InitRoom and ResetGame own transitions|
|$B4|QueueY[0]|D3 emits before visible consumption; next plan overwrites; slot tails may be reserved|
|$B5|QueueY[1]|D3 emits before visible consumption; next plan overwrites; slot tails may be reserved|
|$B6|QueueY[2]|D3 emits before visible consumption; next plan overwrites; slot tails may be reserved|
|$B7|QueueY[3]|D3 emits before visible consumption; next plan overwrites; slot tails may be reserved|
|$B8|QueueY[4]|D3 emits before visible consumption; next plan overwrites; slot tails may be reserved|
|$B9|QueueY[5]|D3 emits before visible consumption; next plan overwrites; slot tails may be reserved|
|$BA|RoomNumber (reserved QueueY[6])|Persistent; legal D3 sentinel is at count <=5, never slot6|
|$BB|QueueX[0]|D3 emits before visible consumption; next plan overwrites; slot tails may be reserved|
|$BC|QueueX[1]|D3 emits before visible consumption; next plan overwrites; slot tails may be reserved|
|$BD|QueueX[2]|D3 emits before visible consumption; next plan overwrites; slot tails may be reserved|
|$BE|QueueX[3]|D3 emits before visible consumption; next plan overwrites; slot tails may be reserved|
|$BF|QueueX[4]|D3 emits before visible consumption; next plan overwrites; slot tails may be reserved|
|$C0|QueueX[5]|D3 emits before visible consumption; next plan overwrites; slot tails may be reserved|
|$C1|QueueX[6]|D3 emits before visible consumption; next plan overwrites; slot tails may be reserved|
|$C2|QueueLo[0]|D3 emits before visible consumption; next plan overwrites; slot tails may be reserved|
|$C3|QueueLo[1]|D3 emits before visible consumption; next plan overwrites; slot tails may be reserved|
|$C4|QueueLo[2]|D3 emits before visible consumption; next plan overwrites; slot tails may be reserved|
|$C5|QueueLo[3]|D3 emits before visible consumption; next plan overwrites; slot tails may be reserved|
|$C6|QueueLo[4]|D3 emits before visible consumption; next plan overwrites; slot tails may be reserved|
|$C7|QueueLo[5]|D3 emits before visible consumption; next plan overwrites; slot tails may be reserved|
|$C8|Best0 / QueueLo[6]|Persistent best score BCD; queue must not emit/sentinel slot6|
|$C9|QueueHi[0]|D3 emits before visible consumption; next plan overwrites; slot tails may be reserved|
|$CA|QueueHi[1]|D3 emits before visible consumption; next plan overwrites; slot tails may be reserved|
|$CB|QueueHi[2]|D3 emits before visible consumption; next plan overwrites; slot tails may be reserved|
|$CC|QueueHi[3]|D3 emits before visible consumption; next plan overwrites; slot tails may be reserved|
|$CD|QueueHi[4]|D3 emits before visible consumption; next plan overwrites; slot tails may be reserved|
|$CE|QueueHi[5]|D3 emits before visible consumption; next plan overwrites; slot tails may be reserved|
|$CF|Best1 / QueueHi[6]|Persistent best score BCD; queue must not emit/sentinel slot6|
|$D0|QueueColor[0]|D3 emits before visible consumption; next plan overwrites; slot tails may be reserved|
|$D1|QueueColor[1]|D3 emits before visible consumption; next plan overwrites; slot tails may be reserved|
|$D2|QueueColor[2]|D3 emits before visible consumption; next plan overwrites; slot tails may be reserved|
|$D3|QueueColor[3]|D3 emits before visible consumption; next plan overwrites; slot tails may be reserved|
|$D4|QueueColor[4]|D3 emits before visible consumption; next plan overwrites; slot tails may be reserved|
|$D5|QueueColor[5]|D3 emits before visible consumption; next plan overwrites; slot tails may be reserved|
|$D6|Best2 / QueueColor[6]|Persistent best score BCD; queue must not emit/sentinel slot6|
|$D7|P1Ptr.lo|D3/video pointer, consumed only after installation|
|$D8|P1Ptr.hi|D3/video pointer, consumed only after installation|
|$D9|MapPtr.lo / SortI / EntryX|D9-DE are phase overlays; DF persistent audio event+countdown, not planner scratch|
|$DA|MapPtr.hi / SortJ / AssistID|D9-DE are phase overlays; DF persistent audio event+countdown, not planner scratch|
|$DB|MapSavedY / OrderEnd|D9-DE are phase overlays; DF persistent audio event+countdown, not planner scratch|
|$DC|P0InitialX / Priority|D9-DE are phase overlays; DF persistent audio event+countdown, not planner scratch|
|$DD|P0InitialColor / RoomPFBase / Sound|D9-DE are phase overlays; DF persistent audio event+countdown, not planner scratch|
|$DE|ReserveEnd / AssistTry / staged path flags|D9-DE are phase overlays; DF persistent audio event+countdown, not planner scratch|
|$DF|AudioTicks|D9-DE are phase overlays; DF persistent audio event+countdown, not planner scratch|
|$E0|ScoreBCD0|Persistent arcade state; historical Blocked[5] inactive in this build|
|$E1|ScoreBCD1|Persistent arcade state; historical Blocked[5] inactive in this build|
|$E2|ScoreBCD2|Persistent arcade state; historical Blocked[5] inactive in this build|
|$E3|LifeGate|Persistent arcade state; historical Blocked[5] inactive in this build|
|$E4|RNGHi|Persistent arcade state; historical Blocked[5] inactive in this build|
|$E5|FineQueue[0] / QueueFirst[0]|D3 writes after candidate selection, video consumes; E5 chosen mask/E6 PlanActor die before output; menu E5-E9 only|
|$E6|FineQueue[1] / QueueFirst[1]|D3 writes after candidate selection, video consumes; E5 chosen mask/E6 PlanActor die before output; menu E5-E9 only|
|$E7|FineQueue[2] / QueueFirst[2]|D3 writes after candidate selection, video consumes; E5 chosen mask/E6 PlanActor die before output; menu E5-E9 only|
|$E8|FineQueue[3] / QueueFirst[3]|D3 writes after candidate selection, video consumes; E5 chosen mask/E6 PlanActor die before output; menu E5-E9 only|
|$E9|FineQueue[4] / QueueFirst[4]|D3 writes after candidate selection, video consumes; E5 chosen mask/E6 PlanActor die before output; menu E5-E9 only|
|$EA|FineQueue[5] / QueueFirst[5]|D3 writes after candidate selection, video consumes; E5 chosen mask/E6 PlanActor die before output; menu E5-E9 only|
|$EB|FineQueue[6] / QueueFirst[6]|D3 writes after candidate selection, video consumes; E5 chosen mask/E6 PlanActor die before output; menu E5-E9 only|
|$EC|PlanCount / Rendered|D3 scratch then FPrep scratch then staged path scratch; not retained as renderer output|
|$ED|PlanEnd / AssistId / stageY|D3 scratch then FPrep scratch then staged path scratch; not retained as renderer output|
|$EE|PlanMin / AssistShape / stageDelta|D3 scratch then FPrep scratch then staged path scratch; not retained as renderer output|
|$EF|DelayQueue[0] / Candidates[0]|Candidates EF-F4 initialized before sorting; dead after selection; then delay output. F5 PlanOrigin/AI token survives planning independently of delay entries used; sentinel <=5|
|$F0|DelayQueue[1] / Candidates[1]|Candidates EF-F4 initialized before sorting; dead after selection; then delay output. F5 PlanOrigin/AI token survives planning independently of delay entries used; sentinel <=5|
|$F1|DelayQueue[2] / Candidates[2]|Candidates EF-F4 initialized before sorting; dead after selection; then delay output. F5 PlanOrigin/AI token survives planning independently of delay entries used; sentinel <=5|
|$F2|DelayQueue[3] / Candidates[3]|Candidates EF-F4 initialized before sorting; dead after selection; then delay output. F5 PlanOrigin/AI token survives planning independently of delay entries used; sentinel <=5|
|$F3|DelayQueue[4] / Candidates[4]|Candidates EF-F4 initialized before sorting; dead after selection; then delay output. F5 PlanOrigin/AI token survives planning independently of delay entries used; sentinel <=5|
|$F4|DelayQueue[5] / Candidates[5] / HPairSlot|Sixth physical slot holds candidate key or queue sentinel; no candidate after finalization|
|$F5|PlanOrigin / AI token / historical DelayQueue[6]|FPrep clears then conditionally sets token; consumed by matching scheduled move; sentinel/output <=5 preserves F5|
|$F6|AlarmTicks / musical phase / historical BridgeOld|Live modulo-256 musical phase in Music V4, reset on init/cancel; not stack|
|$F7|EffectId / historical BridgeX|Legacy envelope only reads this byte in unreachable code; not active Music V4 event storage; retain reserved work boundary|
