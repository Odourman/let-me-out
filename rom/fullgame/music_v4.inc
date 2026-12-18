; V4 audio-only extension in the unused bank-1 FA88-FBFF gap.
; Entry from bank2 FA90: STA $FFF7. Return through FA96 to FA99 RTS.
; No extra stack frame. X preserved. Existing audio RAM only:
; AlarmTicks = modulo-256 musical phase. AudioTicks = event ID high nibble,
; countdown low nibble. EffectId is not used (room/menu scratch may overwrite it).
 ORG $fa93
 jmp MusicDispatch
MusicReturn:
 sta $fff8
 ORG $fa9a
MusicDispatch:
 cmp #$ff
 beq MusicTick
 ; Non-shot cues preempt immediately. A shot cannot interrupt a cue.
 tay
 bne MusicEvent
 IF AVSOUND & 1
 jmp AVCheckShot
 ds 3,$ff
 ELSE
 lda AudioTicks
 and #$f0
 bne MusicReturn
 ENDIF
MusicShot:
 ldy #0
MusicEvent:
 tya
 asl
 asl
 asl
 asl
 cpy #0
 bne MusicDuration
 ora #4
 bne MusicDurationReady
MusicDuration:
 ora #12
MusicDurationReady:
 sta AudioTicks
 lda #12
 sta AUDC0
 tya
 asl
 asl
 tay
 jmp MusicTone
MusicTick:
 lda AudioTicks
 beq MusicBass
 dec AudioTicks
 lda AudioTicks
 and #15
 beq MusicEffectOff
 lda AudioTicks
 and #$f0
 beq MusicShotTail
 lsr
 lsr
 tay
 lda AudioTicks
 and #15
 cmp #8
 beq MusicMiddle
 cmp #4
 bne MusicBass
 iny
MusicMiddle:
 iny
 jsr MusicSetTone
 jmp MusicBass
MusicShotTail:
 lda AudioTicks
 cmp #2
 bne MusicBass
 lda #2
 sta AUDV0
 bne MusicBass
MusicEffectOff:
 lda #0
 sta AudioTicks
 sta AUDV0
MusicBass:
 lda CapStart
 bmi MusicMute
 lda Lives
 beq MusicMute
 lda RoomDone
 bne MusicMute
 ; A slow eighth-note pulse: 1 phase unit per frame; hunt 2, 2.5, 3.
 ldy #1
 lda Hunt
 beq MusicAdvance
 lda Life
 ora Life+1
 ora Life+2
 ora Life+3
 IF F_FOUR=0
 ora Life+4
 ENDIF
 bpl MusicAdvance
 iny
 lda CapStart
 IF MODE_XXIII
 and #15
 ENDIF
 cmp #4
 bcc MusicAdvance
 cmp #8
 bcs MusicFast
 lda FrameClock
 lsr
 bcc MusicAdvance
MusicFast:
 iny
MusicAdvance:
 tya
 clc
 adc AlarmTicks
 sta AlarmTicks
 and #24
 cmp #24
 beq MusicMute
 lda AlarmTicks
 lsr
 lsr
 lsr
 lsr
 lsr
 tay
 lda MusicNotes,y
 sta AUDF1
 lda #12
 sta AUDC1
 lda #1
 sta AUDV1
 jmp MusicReturn
MusicMute:
 lda #0
 sta AUDV1
 jmp MusicReturn
MusicTone:
 lda EffectPitch,y
 sta AUDF0
 lda EffectVolume,y
 sta AUDV0
 jmp MusicReturn
MusicSetTone:
 ; Only kill slot 6 switches to divide-93. Every new event restores AUDC0=12.
 cpy #6
 bne MusicSetTonePitch
 lda #14
 sta AUDC0
MusicSetTonePitch:
 lda EffectPitch,y
 sta AUDF0
 lda EffectVolume,y
 sta AUDV0
 rts
; F3 F3 Ab3 F3 F3 F3 C4 Ab3, clipped gates. AUDC=12 divide-by-six.
MusicNotes:
 byte 29,29,24,29,29,29,19,24
; Event rows: three pitches and one unused pad. F4=14, Ab4=12, C5=9.
EffectPitch:
 byte 14,14,14,0 ; shot: F4
 byte 19,29,3,0 ; V4c destroy: C4, F3, low divide-93 tail (~F2)
 byte 14,12,9,0 ; pickup: F4 Ab4 C5
 byte 19,14,14,0 ; unlock: C4 F4 F4
 byte 12,9,14,0 ; exit: Ab4 C5 F4
 IF AVSOUND & 2
 byte 8,24,29,0 ; experimental distinct high death onset, same tail
 ELSE
 byte 19,24,29,0 ; death: C4 Ab3 F3
 ENDIF
 byte 29,24,19,0 ; extra life: F3 Ab3 C4
EffectVolume:
 byte 5,0,0,0
 byte 8,4,1,0 ; hard attack, fast decay, quiet mechanical tail
 byte 6,7,5,0
 byte 5,4,2,0
 byte 7,7,4,0
 byte 8,6,3,0
 byte 6,7,8,0
 IF * > $fc00
 ERR
 ENDIF
