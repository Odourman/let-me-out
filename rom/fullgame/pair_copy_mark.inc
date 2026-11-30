CapGlyph = GlyphBody
PairMark:
 inc QueueColor,x
 lda ObjectBit,y
 ora Rendered
 sta Rendered
 dec Omitted
 rts
