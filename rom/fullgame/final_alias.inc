NextSlot=$a5
NextSetup=$a7
NextType=$a8
DelayPtr=$8c
P0Setup=$8e
DoorMask=$8f
PF1Ptr=$d9
PF2Ptr=$db
Priority=$dc
ReserveStart=$dd
ReserveEnd=$de
Candidates=$ef
PlanEnd=$ed
PlanCount=$ec
PlanMin=$ee
PlanActor=$e6 ; temporary, before FineQueue is populated
PlanOrigin=$f5
P0InitialX=$dc
P0InitialColor=$dd
ChosenMask=$e5
AssistTry=$de
AssistId=$ed
AssistShape=$ee
FineQueue=QueueFirst
DelayQueue=SetupRows
; Candidate list and delay list share RAM only after schedule is complete.
; During planning use QueueX for raw coordinates, then fill DelayQueue.
