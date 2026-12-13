# プログラミング

出典: NESdev Wiki https://www.nesdev.org/wiki/ (MediaWiki API 経由で取得し項目ごとに再構成)。Wiki の免責ページは投稿情報はパブリックドメインとみなす旨を宣言していますが、既定ライセンスの設定はなく、投稿者によっては個別のライセンス表明があります。権利関係はこの一式の LICENSES.md を参照してください。

出典: NESdev Wiki の記事ページ（30 項目）。項目は題名順です。各項目の冒頭に出典ページと項目スラッグを示します。生成日: 2026-12-13。取得日: 2026-12-12。

## 16-bit BCD

<!-- source: NESdev Wiki:16-bit BCD -->
<!-- item: programming__16-bit-bcd -->

**分類:** プログラミング

### 書式

`16-bit BCD`

最終編集: 2022-10-06T03:46:14Z rev 19903。出典: https://www.nesdev.org/wiki/16-bit_BCD

### 説明

The following code for ca65 converts a 16-bit unsigned integer to decimal digits, in roughly 700 cycles, without using the decimal mode that was removed from the 2A03.

To understand how curDigit is used, see [Wikipedia:Ring counter](https://en.wikipedia.org/wiki/Ring_counter).

```
; bcd16.s
; version 20060201
;
; Copyright (C) 2006 Damian Yerrick
;
; Copying and distribution of this file, with or without
; modification, are permitted in any medium without royalty provided
; the copyright notice and this notice are preserved in any source
; code copies.  This file is offered as-is, without any warranty.
;

.p02

.exportzp bcdNum, bcdResult
.export bcdConvert

; bcdConvert
;
; Given a number in bcdNum (16-bit), converts it to 5 decimal digits
; in bcdResult.  Unlike most 6502 binary-to-decimal converters, this
; subroutine doesn't use the decimal mode that was removed from the
; 2A03 variant of the 6502 processor.
;
; For each value of n from 4 to 1, it compares the number to 8*10^n,
; then 4*10^n, then 2*10^n, then 1*10^n, each time subtracting if
; possible. After finishing all the comparisons and subtractions in
; each decimal place value, it writes the digit to the output array
; as a byte value in the range [0, 9].  Finally, it writes the
; remainder to element 0.
;
; Extension to 24-bit and larger numbers is straightforward:
; Add a third bcdTable, increase BCD_BITS, and extend the
; trial subtraction.

; Constants _________________________________________________________
; BCD_BITS
;   The highest possible number of bits in the BCD output. Should
;   roughly equal 4 * log10(2) * x, where x is the width in bits
;   of the largest binary number to be put in bcdNum.
; bcdTableLo[y], bcdTableHi[y]
;   Contains (1 << y) converted from BCD to binary.
BCD_BITS = 19

; Variables _________________________________________________________
; bcdNum (input)
;   Number to be converted to decimal (16-bit little endian).
;   Overwritten.
; bcdResult (output)
;   Decimal digits of result (5-digit little endian).
; X
;   Offset of current digit being worked on.
; Y
;   Offset into bcdTable*.
; curDigit
;   The lower holds the digit being constructed.
;   The upper nibble contains a sentinel value; when a 1 is shifted
;   out, the byte is complete and should be copied to result.
;   (This behavior is called a "ring counter".)
;   Overwritten.
; b
;   Low byte of the result of trial subtraction.
;   Overwritten.
bcdNum = 0
bcdResult = 2
curDigit = 7
b = 2

;
; Completes within 670 cycles.
;

bcdConvert:
  lda #$80 >> ((BCD_BITS - 1) & 3)
  sta curDigit
  ldx #(BCD_BITS - 1) >> 2
  ldy #BCD_BITS - 5

@loop:
  ; Trial subtract this bit to A:b
  sec
  lda bcdNum
  sbc bcdTableLo,y
  sta b
  lda bcdNum+1
  sbc bcdTableHi,y

  ; If A:b > bcdNum then bcdNum = A:b
  bcc @trial_lower
  sta bcdNum+1
  lda b
  sta bcdNum
@trial_lower:

  ; Copy bit from carry into digit and pick up 
  ; end-of-digit sentinel into carry
  rol curDigit
  dey
  bcc @loop

  ; Copy digit into result
  lda curDigit
  sta bcdResult,x
  lda #$10  ; Empty digit; sentinel at 4 bits
  sta curDigit
  ; If there are digits left, do those
  dex
  bne @loop
  lda bcdNum
  sta bcdResult
  rts

bcdTableLo:
  .byt <10, <20, <40, <80
  .byt <100, <200, <400, <800
  .byt <1000, <2000, <4000, <8000
  .byt <10000, <20000, <40000

bcdTableHi:
  .byt >10, >20, >40, >80
  .byt >100, >200, >400, >800
  .byt >1000, >2000, >4000, >8000
  .byt >10000, >20000, >40000
```

#### See also

- [HexToDecimal.8](https://www.nesdev.org/wiki/HexToDecimal.8)
- [Base 100](https://www.nesdev.org/wiki/Base_100)

#### External links

- [Another 16-bit binary to decimal converter written in PIC assembly](http://www.piclist.com/techref/microchip/math/radix/b2bu-16b5d.htm)
- [Even faster converters by Omegamatrix](http://forums.nesdev.org/viewtopic.php?f=2&t=11341)

<!-- /item: programming__16-bit-bcd -->

## 8-bit Divide

<!-- source: NESdev Wiki:8-bit Divide -->
<!-- item: programming__8-bit-divide -->

**分類:** プログラミング

### 書式

`8-bit Divide`

最終編集: 2024-01-21T20:27:51Z rev 21569。出典: https://www.nesdev.org/wiki/8-bit_Divide

### 説明

The following code divide two 8-bit integers (range 0...255) and outputs a 16-bit result in fixed point 8.8 format. It is only using real calculations, no lookup table, thus the size of the code is very small.

```
;8-bit divide
;by Bregalad
;Enter with A = Dividend, Y=Divisor
;Output with YX = (A/Y) << 8, A = remainder
Division
	sta Dvd		;Stores dividend
	sty Dvs		;Stores divisor
	lda #$00	;A must be zero before entering the loop below.
	sta ResHi	;Clear result, setting up a ring counter
        ldy #$01        ;by initializing the result to $0001.
        sty Res         ;When the 1 gets shifted out, we're done
-	asl Dvd
	rol A		;Shift in 1 bit of dividend
        bcs +           ;If carry is set, the dividend is already greater
	cmp Dvs		;Check if fractional dividend is greater than divisor
	bcc ++
+	sbc Dvs 	;Subtract (C is always set)
	sec		;Necessary if we reached here via the `bcs +` above
++	rol Res		;Shift result (1 if subtraction was done, 0 otherwise)
	rol ResHi
	bcc -
	ldx Res
	ldy ResHi
	rts
```

<!-- /item: programming__8-bit-divide -->

## 8-bit Multiply

<!-- source: NESdev Wiki:8-bit Multiply -->
<!-- item: programming__8-bit-multiply -->

**分類:** プログラミング

### 書式

`8-bit Multiply`

最終編集: 2023-03-18T00:35:06Z rev 20797。出典: https://www.nesdev.org/wiki/8-bit_Multiply

### 説明

Since the 6502 CPU has no multiplication instruction, this feature has to be written in software.

See also: [Fast signed multiply](https://www.nesdev.org/wiki/Fast_signed_multiply)

#### tepples

This 8x8 multiply routine from *[Thwaite](https://www.nesdev.org/wiki/User:Tepples/Thwaite)* does binary long multiplication (a.k.a. "the [Russian Peasant method](https://en.wikipedia.org/wiki/Ancient_Egyptian_multiplication#Russian_peasant_multiplication)").

```
;;
; Multiplies two 8-bit factors to produce a 16-bit product
; in about 153 cycles.
; @param A one factor
; @param Y another factor
; @return high 8 bits in A; low 8 bits in $0000
;         Y and $0001 are trashed; X is untouched
.proc mul8
prodlo  = $0000
factor2 = $0001

  ; Factor 1 is stored in the lower bits of prodlo; the low byte of
  ; the product is stored in the upper bits.
  lsr a  ; prime the carry bit for the loop
  sta prodlo
  sty factor2
  lda #0
  ldy #8
loop:
  ; At the start of the loop, one bit of prodlo has already been
  ; shifted out into the carry.
  bcc noadd
  clc
  adc factor2
noadd:
  ror a
  ror prodlo  ; pull another bit out for the next iteration
  dey         ; inc/dec don't modify carry; only shifts and adds do
  bne loop
  rts
.endproc
```

This is a similar technique to Bregalad's method below, but is further optimized to keep part of the running total in the accumulator.

Assuming no page crossings and zero page, this routine takes 137-169 cycles, not counting the JSR to call it. (Each non-zero bit in A adds 4 cycles.)

#### tepples unrolled

The above code can be made to run slightly faster by both unrolling the loop and pre-decrementing factor2 so that CLC isn't required. Note that the low byte is now returned in A, the high byte in Y, and that CA65 syntax is used.

```
; @param A one factor
; @param Y another factor
; @return low 8 bits in A; high 8 bits in Y
mul8_multiply:
    lsr
    sta prodlo
    tya
    beq mul8_early_return
    dey
    sty factor2
    lda #0
.repeat 8, i
    .if i > 0
        ror prodlo
    .endif
    bcc :+
    adc factor2
:
    ror
.endrepeat
    tay
    lda prodlo
    ror
mul8_early_return:
    rts
```

The code takes up 70 bytes and runs in 120 cycles or less.

#### Bregalad

This routine by Bregalad is similar to tepples' method above, but is less optimized.

```
;8-bit multiply
;by Bregalad
;Enter with A,Y, numbers to multiply
;Output with YA = 16-bit result (X is unchanged)
Multiply:
	sty Factor  ;Store input factor
	ldy #$00
	sty Res
	sty Res2    ;Clear result
	ldy #$08    ;Number of shifts needed

-	lsr A       ;Shift right input number
	bcc +       ;Check if bit is set
	pha
	lda Res2
	clc
	adc Factor
	sta Res2    ;If so add number to result
	pla
+	lsr Res2    ;Shift result right
	ror Res
	dey
	bne -
	lda Res
	ldy Res2
	rts
```

An optimization for efficiency is made here; binary long multiplication requires adding one multiplicand to the result at various bit-shifts (i.e. multiply by each power of 2). The naive approach might maintain the value to add as a 16-bit value, left shifting it once each iteration to reach the next power of 2. This one, however, takes advantage of the input being only 8-bits wide, and instead pre-multiplies the result by 256 (8 bits), and each iteration instead right-shifts the result. After 8 iterations the pre-multiply is undone, and the advantage gained is that only the shift is 16-bit; adding the multiplicand remains an efficient 8-bit add.

Assuming no page crossings and zero page, this routine takes 184-320 cycles, not counting the JSR to call it. (Each non-zero bit in A adds 17 cycles.)

#### frantik

This routine by frantik is another binary long multiplication.

```
; Multiply two bytes in memory using Russian peasant algorithm
; by frantik

; Accepts: value1 and value2, labels for bytes in memory
;   value2 should ideally be the lesser of the two input values 
;   for increased efficiency
; Uses: $00, $01, $02 for temporary variables
; Returns: 16 bit value in $00 and $01

.macro multiply value1, value2

ret  = $00              ; return value
temp = $02              ; temp storage

	lda #$00        ; clear temporary variables
	sta ret
	sta ret+1
	sta temp
	lda value2
	bne +end"
	jmp +start:

-loop:
	asl value1      ; double first value
	rol temp        ; using 16bit precision
	lsr value2      ; halve second vale
+start:
	lda value2      ;
	and #01         ; is new 2nd value an odd number?
	beq -loop:      ; 
	clc             ; if so, add new 1st value to running total
	lda ret         ;
	adc value1      ;
	sta ret         ;
	lda ret+1       ;
	adc temp        ;
	sta ret+1       ;
	lda value2      ;
	cmp #01         ; is 2nd value 1?  if so, we're done
	bne -loop:      ; otherwise, loop
+end:
.endm
```

Assuming no page crossings and zero page, this routine takes 17-403 cycles, though it is an in-place macro generating 46 bytes of new code each time it is used.

#### MMC5

The [MMC5](https://www.nesdev.org/wiki/MMC5) contains an 8x8-bit multiplier at $5205-$5206.

#### External links

- [Forum post:](https://forums.nesdev.org/viewtopic.php?f=2&t=16571) Fast multi, ... - Faster multiplication routine using lookup tables, by keldon.
- [Forum post:](https://forums.nesdev.org/viewtopic.php?f=2&t=16616) What's the best (fastest) multiplication/division code?
- [AtariAge forum post:](https://atariage.com/forums/topic/71120-6502-killer-hacks/page-2#entry896028) 6502 Killer hacks

<!-- /item: programming__8-bit-multiply -->

## Base 100

<!-- source: NESdev Wiki:Base 100 -->
<!-- item: programming__base-100 -->

**分類:** プログラミング

### 書式

`Base 100`

最終編集: 2024-10-24T09:31:49Z rev 22141。出典: https://www.nesdev.org/wiki/Base_100

### 説明

Unlike the regular 6502, the [2A03](https://www.nesdev.org/wiki/2A03) does not have decimal mode. One workaround for this is to keep numbers in binary, and use a [BCD conversion routine](https://www.nesdev.org/wiki/16-bit_BCD) to convert to binary-coded decimal as needed. Base 100 is another workaround that simplifies displaying the numbers onscreen.

In base 100, a number consists of a series of bytes that range from 0-99 (or $00-$63 in hexadecimal). Unlike in regular 8-bit math, numbers wrap around at 100 instead of at 256, so $0063 + $0001 is $0100 instead of $0064. Given a base 100 number, you can use a 100-byte table to convert each byte to BCD, which is easy to display.

```
base_100_to_bcd:
  .byte $00, $01, $02, $03, $04, $05, $06, $07, $08, $09, $10, $11, $12, $13, $14, $15, $16, $17, $18, $19
  .byte $20, $21, $22, $23, $24, $25, $26, $27, $28, $29, $30, $31, $32, $33, $34, $35, $36, $37, $38, $39
  .byte $40, $41, $42, $43, $44, $45, $46, $47, $48, $49, $50, $51, $52, $53, $54, $55, $56, $57, $58, $59
  .byte $60, $61, $62, $63, $64, $65, $66, $67, $68, $69, $70, $71, $72, $73, $74, $75, $76, $77, $78, $79
  .byte $80, $81, $82, $83, $84, $85, $86, $87, $88, $89, $90, $91, $92, $93, $94, $95, $96, $97, $98, $99
```

Base 100 is good for numbers that you want to display and do addition and subtraction on, but don't need for more complicated math. It can be good for things like a score, an amount of currency, or a timer or countdown.

#### Code examples

##### BCD conversion

The BCD table above makes it trivial to calculate the decimal digits (div/mod by 10) to be displayed:

```
  ldx base_100_number
  lda base_100_to_bcd,x
  tay ; alternatively, use a zeropage variable
  lsr a
  lsr a
  lsr a
  lsr a
  sta PPUDATA ; tens digit
  tya
  and #%00001111
  sta PPUDATA ; ones digit
```

For even more speed, you can have two tables that separately provide the ones digit and the tens digit of the resulting BCD number:

```
  ldx base_100_number
  lda base_100_tens,x
  sta PPUDATA ; tens digit
  lda base_100_ones,x
  sta PPUDATA ; ones digit
```

Note: These examples write directly to [PPUDATA](https://www.nesdev.org/wiki/PPU_registers) for simplicity. A more robust approach would be to [buffer](https://www.nesdev.org/wiki/The_frame_and_NMIs#Buffer_Formats) the data to be transferred instead.

##### Byte to base 100 encoding

This takes in an unsigned 8-bit value in A and returns its base 100 encoding in X (high byte) and A (low byte):

```
; Parameter: A = byte to encode
; Returns base 100 encoding as: X = high byte, A = low byte
ByteToBase100:
  ldx #0 ; Init high byte of result
  :
  cmp #100 ; 0~99 is valid
  bcc @ret
    inx
    sbc #100 ; Carry already set
    bcs :- ; Carry is guaranteed to be set
@ret:
  rts
```

##### 16-bit increment

This increments a 16-bit base 100 number by 1, while preventing it from going over 9999:

```
AddOneCoin:
  lda #99 ; Check for cap of 9999
  cmp Money+1
  bne :+
  cmp Money+0
  bne :+
    rts ; Exit if cap already reached
  :
  ; Otherwise increment the amount
  inc Money
  lda Money
  cmp #100
  bcc :+
    lda #0 ; Base 100 overflow
    sta Money
    inc Money+1
  :
  rts
```

##### 16-bit decrement

This decrements a 16-bit base 100 number by 1, while preventing it from going under 0:

```
SubOneCoin:
  lda Money ; Check if amount is 0
  ora Money+1
  beq :+
  ; Otherwise decrement the amount
  lda #99
  dec Money
  bpl :+
    sta Money ; Base 100 underflow
    dec Money+1
  :
  rts 
```

##### 16-bit addition

Here's an example that demonstrates base 100 addition, using a pair of 16-bit numbers. The result is clamped to 9999:

```
AddPrizeMoney:
  lda Money
  clc
  adc Prize
  cmp #100
  bcc :+
    ; Carry is set if the code ends up in here
    sbc #100 ; Guaranteed to set carry
  :
  sta Money
  ; Carry will correctly reflect base 100 overflow here
  lda Money+1
  adc Prize+1
  cmp #100
  bcc :+
    lda #99 ; Cap amount at 9999
    sta Money
  :
  ; Write the new amount
  sta Money+1
  rts
```

##### 16-bit subtraction

Here's an example that demonstrates base 100 subtraction, using a pair of 16-bit numbers:

```
PurchaseItem:
  lda Money
  sec
  sbc Price
  bpl :+
    ; Carry is clear if the code ends up in here
    adc #100
    clc
  :
  sta Temp
  ; Carry will correctly reflect base 100 underflow here
  lda Money+1
  sbc Price+1
  bmi NotEnoughFunds
  ; Write the new amount
  sta Money+1
  lda Temp
  sta Money
  rts
```

##### Multiplication/Division by powers of 2

Multiplication and division by powers of 2 are straightforward to do in base 100 through the use of shift and rotate operations.

###### Multiplication by 2

Multiply a 16-bit base 100 value by 2, clamping the result to 9999:

```
Mult2:
  lda Val ; Double low byte
  asl a
  cmp #100
  bcc :+
    ; Carry is set if the code ends up in here
    sbc #100 ; Guaranteed to set carry
:
  ; Carry will correctly reflect base 100 overflow here
  sta Val
  lda Val+1 ; Double high byte while also adding carry
  rol a
  cmp #100
  bcc :+
    lda #99 ; Cap amount at 9999
    sta Val
:
  sta Val+1
  rts
```

###### Division by 2

Divide a 16-bit base 100 value by 2:

```
Div2:
  lsr Val+1 ; Halve high byte
  lda Val
  bcc :+
    ; Carry is set if the code ends up in here
    adc #99 ; Add 100 to low byte so it can be halved to 50
:
  lsr a ; Halve low byte
  sta Val
  rts
```

##### Multiplication/Division by powers of 100

Multiplication and division by powers of 100 are trivial to do in base 100, analogous to powers of 10 in base 10 (BCD) or powers of 2 in binary - shift the number over by one byte and place a zero at the opposite end for each power of 100.

###### Multiplication by 100

Multiply an 8-bit base 100 value by 100, storing the result in 16 bits:

```
Mult100:
  lda #0 ; Put a 0 into the low byte of the result
  sta Res
  lda Value ; Put the input into the high byte of the result to multiply by 100
  sta Res+1
  rts
```

###### Division by 100

Divide a 16-bit base 100 value by 100, storing the result in 16 bits:

```
Div100:
  lda #0 ; Put a 0 into the high byte of the result
  sta Res+1
  lda Value+1 ; Put the input high byte into the low byte of the result to divide by 100
  sta Res
  rts
```

#### Games using base 100

Homebrew games:

- *[Thwaite](https://github.com/pinobatch/thwaite-nes/)*, in [`addScore`](https://github.com/pinobatch/thwaite-nes/blob/00e36745188bc165990f60eed6b093c3ce6ad0e3/src/bg.s#L667-L686)

Hacks:

- *[TetrisNESBugfix](https://github.com/TakuikaNinja/TetrisNESBugfix)*, in the routines used by [`calcAndAddLineClearPoints`](https://github.com/TakuikaNinja/TetrisNESBugfix/blob/02504909b12e04faa5d93633a79c6269f4588e2a/main.asm#L3431) (optimised multiplication logic for line clear points). Base 100 is also used for variables such as the line clear count and level number.

<!-- /item: programming__base-100 -->

## Calculate CRC32

<!-- source: NESdev Wiki:Calculate CRC32 -->
<!-- item: programming__calculate-crc32 -->

**分類:** プログラミング

### 書式

`Calculate CRC32`

最終編集: 2015-04-08T00:44:15Z rev 1468。出典: https://www.nesdev.org/wiki/Calculate_CRC32

### 説明

The following code from Kevin Horton can be used to calculate a [CRC32 checksum](http://en.wikipedia.org/wiki/Cyclic_redundancy_check).

#### Details

- Variable **testcrc** should be in zero page and (obviously) requires 4 bytes of space
- The "magic value" $EDB88320 (bytes $ED, $B8, $83, and $20) are the polynomial

#### Code

```
;usage:
;
;initialize by calling crc32init
;
;feed bytes to crc32
;
;finish by calling crc32end
;
;result is in testcrc0-3
;

crc32init:   ldx #3
             lda #$ff

c3il:        sta testcrc+0,x
             dex
             bpl c3il
             rts

crc32:       ldx #8
             eor testcrc+0
             sta testcrc+0

c32l:        lsr testcrc+3
             ror testcrc+2
             ror testcrc+1
             ror testcrc+0
             bcc dc32
             lda #$ed
             eor testcrc+3
             sta testcrc+3
             lda #$b8
             eor testcrc+2
             sta testcrc+2
             lda #$83
             eor testcrc+1
             sta testcrc+1
             lda #$20
             eor testcrc+0
             sta testcrc+0

dc32:        dex
             bne c32l
             rts

crc32end:    ldx #3

c3el:        lda #$ff
             eor testcrc+0,x
             sta testcrc+0,x
             dex
             bpl c3el
             rts
```

#### References

- <http://mdfs.net/Info/Comp/Comms/CRC32.htm>
- <http://www.6502.org/source/integers/crc.htm>

<!-- /item: programming__calculate-crc32 -->

## Compression

<!-- source: NESdev Wiki:Compression -->
<!-- item: programming__compression -->

**分類:** プログラミング

### 書式

`Compression`

最終編集: 2018-12-04T22:33:44Z rev 1776。出典: https://www.nesdev.org/wiki/Compression

### 説明

**Compression** means representing data with fewer bytes by removing redundancy.

- [Fixed Bit Length Encoding](https://www.nesdev.org/wiki/Fixed_Bit_Length_Encoding)
- [Tile compression](https://www.nesdev.org/wiki/Tile_compression)
- [Text compression](https://www.nesdev.org/wiki/Text_compression)
- [Level compression](https://www.nesdev.org/wiki/Level_compression)

#### External links

- [wikipedia:Byte pair encoding](https://en.wikipedia.org/wiki/Byte_pair_encoding)

<!-- /item: programming__compression -->

## Cycle counting

<!-- source: NESdev Wiki:Cycle counting -->
<!-- item: programming__cycle-counting -->

**分類:** プログラミング

### 書式

`Cycle counting`

最終編集: 2025-10-11T23:33:24Z rev 23112。出典: https://www.nesdev.org/wiki/Cycle_counting

### 説明

It is often useful to delay a specific number of CPU cycles. Timing raster effects or generating PCM audio are some examples that might utilize this. This article outlines a few relevant techniques.

#### Instruction timings

You can use an [instruction reference](https://www.nesdev.org/wiki/Instruction_reference)<sup>[[1]](https://www.nesdev.org/wiki/Cycle_counting#cite_note-1)</sup> for instruction timings, but there are some rules-of-thumb<sup>[[2]](https://www.nesdev.org/wiki/Cycle_counting#cite_note-2)</sup> that can help remember most of them:

- There is a minimum of 2 cycles per instruction.
- Each byte of memory read or written adds 1 more cycle to the instruction. This includes fetching the instruction, and each byte of its operand, then any memory it references.
- Indexed instructions which cross a page take 1 extra cycle to adjust the high byte of the effective address first.
- Read-modify-write instructions perform a dummy write during the "modify" stage and thus take 1 extra cycle.
- Instructions that push data onto the stack take 1 extra cycle.
- Instructions that pop data from the stack take 2 extra cycles, since they also need to pre-increment the stack pointer.
- "Extra" cycles often include an extra read or write that usually does not affect the outcome.

Examples:

| Instructions | Cycles | Bytes | Details |
|---|---|---|---|
| `SEC` | 2 | 1 | opcode, but has to wait for the 2-cycle minimum. |
| `AND #imm` | 2 | 2 | opcode + operand. Only affects registers. |
| `LDA zp` | 3 | 2 | opcode + operand + byte fetched from zp. |
| `STA abs` | 4 | 3 | opcode + 2 byte operand + byte written to abs. |
| `LDA abs,X` | 4 or 5 | 3 | opcode + 2 byte operand + read from abs, but it delays 1 extra cycle if the addition of the X index causes a page crossing. |
| `STA abs,X` | 5 | 3 | Like LDA abs,X, but assumes the worst case of page crossing and always spends 1 extra read cycle. |
| `ASL zp` | 5 | 2 | opcode + operand + read from zp + write to zp, but it takes 1 extra cycle to modify the value. |
| `LDA (indirect),Y` | 5 or 6 | 2 | opcode + operand + two reads from zp + read from indirect address. 1 extra cycle if a page is crossed. |
| `STA (indirect),Y` | 6 | 2 | Like LDA (indirect),Y, but assumes the worst case of page crossing and always spends 1 extra read cycle. |
| `PHA` | 3 | 1 | opcode + stack write, but requires 1 extra cycle to perform the stack operation. |
| `RTS` | 6 | 1 | opcode + two stack reads, but requires 2 extra cycles to perform the stack operations, plus 1 cycle to post-increment the program counter (to compensate for the off-by-1 address pushed by JSR). |

#### Short delays

Here are few ways to create short delays without side effects. As the shortest instruction time is 2 cycles, it is not possible to delay 1 cycle on its own. NOP is essential for 2 cycle delays. 3 cycle delays always take 2 bytes, but usually have some compromise. More options become available as delays become longer.

| Instructions | Cycles | Bytes | Side effects and notes |
|---|---|---|---|
| `NOP` | 2 | 1 |  |
| `JMP *+3` | 3 | 3 |  |
| `Bxx *+2` | 3 | 2 | None, but requires a known flag state (e.g. BCC if carry is known to be clear). |
| `BIT zp` | 3 | 2 | Clobbers NVZ flags. Reads zp. |
| `IGN zp` | 3 | 2 | Reads zp. (Unofficial instruction.) |
| `NOP, NOP` | 4 | 2 |  |
| `NOP, ...` | 5 | 3 | (... = 3 cycle delay of choice) |
| `CLV, BVC *+2` | 5 | 3 | Clears V flag. (Can instead use C flag with CLC, BCC or SEC, BCS.) |
| `NOP, NOP, NOP` | 6 | 3 |  |
| `PHP, PLP` | 7 | 2 | Modifies 1 byte of stack. |
| `NOP, NOP, NOP, NOP` | 8 | 4 |  |
| `PHP, PLP, NOP` | 9 | 3 | Modifies 1 byte of stack. |
| `PHP, CMP zp, PLP` | 10 | 4 | Modifies 1 byte of stack. Reads zp. |
| `PHP, PLP, NOP, NOP` | 11 | 4 | Modifies 1 byte of stack. |
| `JSR, RTS` | 12 | 3 | Modifies 2 bytes of stack. (Takes 3 bytes only if reusing an existing RTS; otherwise 4.) |

#### Clockslide

A **clockslide**<sup>[[3]](https://www.nesdev.org/wiki/Cycle_counting#cite_note-3)</sup> is a sequence of instructions that wastes a small constant amount of cycles plus one cycle per executed byte, no matter whether it's entered on an odd or even address. With official instructions, one can construct a clockslide from CMP instructions: `... C9 C9 C9 C9 C5 EA` Disassemble from the start and you get `CMP #$C9 CMP #$C9 CMP $EA` (6 bytes, 7 cycles). Disassemble one byte in and you get `CMP #$C9 CMP #$C5 NOP` (5 bytes, 6 cycles). The entry point can be controlled with an indirect jump or the [RTS Trick](https://www.nesdev.org/wiki/RTS_Trick) to precisely control raster effect or sample playback timing.

CMP has a side effect of destroying most of the flags, but you can substitute other instructions with the same size and timing that preserve whichever flags/registers you need at the end of the slide. There are [unofficial instructions](https://www.nesdev.org/wiki/CPU_unofficial_opcodes) that can avoid altering any state: replace $C9 (CMP) with $89 or $80, which ignores an immediate operand, and replace $C5 with $04, $44, or $64, which ignore a read from the zero page.

#### Resources

- [Delay code](https://www.nesdev.org/wiki/Delay_code) - various variable-cycle delays
- [Fixed cycle delay](https://www.nesdev.org/wiki/Fixed_cycle_delay) - shortest fixed-cycle delays
- [Fixed-cycle delay code vending machine](https://bisqwit.iki.fi/utils/nesdelay.php) - code for generating shortest-possible delay routines at compile-time.
- [6502 vdelay](https://github.com/bbbradsmith/6502vdelay) - code for delaying a variable number of cycles at run-time.

#### References

1. [↑](https://www.nesdev.org/wiki/Cycle_counting#cite_ref-1) [6502_cpu.txt: cycle-by-cycle instruction behaviour](http://nesdev.org/6502_cpu.txt)
2. [↑](https://www.nesdev.org/wiki/Cycle_counting#cite_ref-2) [Forum: Is there a logic to instruction timings?](https://forums.nesdev.org/viewtopic.php?p=256515)
3. [↑](https://www.nesdev.org/wiki/Cycle_counting#cite_ref-3) [Clockslide: How to waste an exact number of clock cycles on the 6502](http://www.pagetable.com/?p=669)

<!-- /item: programming__cycle-counting -->

## Cycle reference chart

<!-- source: NESdev Wiki:Cycle reference chart -->
<!-- item: programming__cycle-reference-chart -->

**分類:** プログラミング

### 書式

`Cycle reference chart`

最終編集: 2026-10-12T22:49:53Z rev 24433。出典: https://www.nesdev.org/wiki/Cycle_reference_chart

### 説明

#### Clock rates

The **clock rate** of various components in the NES differs between consoles in the USA and Europe due to the different television standards used (NTSC M vs. PAL B). The color encoding method used by the NES (see [NTSC video](https://www.nesdev.org/wiki/NTSC_video)) requires that the master clock frequency be six times that of the color subcarrier, but this frequency is about 24% higher on PAL than on NTSC. In addition, PAL has more scanlines per field and fewer fields per second than NTSC. Furthermore, the PAL CPU's master clock could have been divided by 15 to preserve the ratio between CPU and PPU speeds, but Nintendo chose to keep the [Johnson counter](https://en.wikipedia.org/wiki/Ring_counter) structure, which always has an even period, and divide by 16 instead.

So the main differences between the NTSC and PAL PPUs are depicted in the following table:

| Property | NTSC (2C02) | PAL (2C07) | "Dendy" PAL Famiclone | RGB (2C03/4/5) | Brazil Famiclone | Argentina Famiclone |
|---|---|---|---|---|---|---|
| Master clock speed | 21.477272 MHz ± 40 Hz 236.25 MHz ÷ 11 by definition | 26.601712 MHz ± 50 Hz 26.6017125 MHz by definition | Like PAL | Like NTSC | 21.453671 MHz 3.067875 GHz ÷ 143 by definition | 21.492338 MHz 42.984675 MHz ÷ 2 by definition |
| CPU | Ricoh 2A03 | Ricoh 2A07 | UMC UA6527P | Ricoh 2A03 | UMC UA6527 |  |
| CPU clock speed | 21.47~ MHz ÷ 12 = 1.789773 MHz | 26.60~ MHz ÷ 16 = 1.662607 MHz | 26.60~ MHz ÷ 15 = 1.773448 MHz | Like NTSC | 21.45~ MHz ÷ 12 = 1.787806 MHz | 21.49~ MHz ÷ 12 = 1.791028 MHz |
| [APU Frame Counter](https://www.nesdev.org/wiki/APU_Frame_Counter) rate | 60.00 Hz | 50.00 Hz<sup>[[1]](https://www.nesdev.org/wiki/Cycle_reference_chart#cite_note-1)</sup> | 59.46 Hz<sup>[[2]](https://www.nesdev.org/wiki/Cycle_reference_chart#cite_note-2)</sup> | Like NTSC | 59.94 Hz | 60.04 Hz |
| PPU | Ricoh 2C02 | Ricoh 2C07 | UMC UA6538 | Ricoh 2C03, 2C04, 2C05 | UMC UA6548 | UMC UA6528P |
| Master clocks per PPU dot | 4 | 5 | 5 | 4 | 4 |  |
| PPU dots per CPU cycle | 3 | 3.2 | Like NTSC |  |  |  |
| CPU cycles per scanline | 341 × 4÷12 = 113<sup>2</sup>⁄<sub>3</sub> | 341 × 5÷16 = 106<sup>9</sup>⁄<sub>16</sub> | 341 × 5÷15 = 113<sup>2</sup>⁄<sub>3</sub> | Like NTSC |  |  |
| Height of picture | 240 scanlines | 239 scanlines | Like PAL | Like NTSC | thought to be like NTSC | thought to be like PAL |
| Nominal visible picture height (see [Overscan](https://www.nesdev.org/wiki/Overscan)) | 224 scanlines | 268 scanlines | Like PAL | Like NTSC | Like NTSC | Like PAL |
| "Post-render" blanking lines between end of picture and [NMI](https://www.nesdev.org/wiki/NMI) | 1 scanline | 1 scanline | 51 scanlines | 1 scanline | 1 scanline | 51 scanlines |
| Length of vertical blanking after NMI | 20 scanlines (≈ 2273 CPU cycles) | 70 scanlines (≈ 7459 CPU cycles) | Like NTSC |  |  |  |
| Time during which [OAM](https://www.nesdev.org/wiki/PPU_OAM) can be written | Vertical or forced blanking | Only during first 24 scanlines after NMI (≈2557 CPU cycles) | Like NTSC | Like NTSC |  |  |
| "Pre-render" lines between vertical blanking and next picture | 1 scanline |  |  |  |  |  |
| Total number of dots per frame | 341 × 261 + 340.5 = 89341.5 (pre-render line is one dot shorter in every odd frame) | 341 × 312 = 106392 | Like PAL | 341 × 262 = 89342 | unknown either like NTSC or RGB | Like PAL |
| Total number of CPU cycles per frame | 89341.5 ÷ 3 = 29780.5 | 106392 ÷ 3.2 = 33247.5 | 106392 ÷ 3 = 35464 | 89342 ÷ 3 = 29780<sup>2</sup>⁄<sub>3</sub> | unknown either like NTSC or RGB | Like PAL famiclone |
| Frame rate (vertical scan rate) | 60.0988 Hz | 50.0070 Hz | Like PAL | 60.0985 Hz | 60.03 Hz | 50.5027 Hz |
| Color of top border | Always black ($0E) |  |  |  |  |  |
| [Side and bottom borders](https://www.nesdev.org/wiki/NTSC_video) | [Palette](https://www.nesdev.org/wiki/PPU_palettes) entry at $3F00 | Always black ($0E), [intruding on left and right 2 pixels and top 1 pixel of picture](https://www.nesdev.org/wiki/Overscan#PAL) | Like PAL<sup>[[3]](https://www.nesdev.org/wiki/Cycle_reference_chart#cite_note-3)</sup> | Like NTSC<sup>[[4]](https://www.nesdev.org/wiki/Cycle_reference_chart#cite_note-4)</sup> | Unknown | Unknown, probably like PAL |
| Color emphasis (with correlating bit in [PPUMASK](https://www.nesdev.org/wiki/PPU_registers)) | Blue (D7), green (D6), red (D5) | Blue (D7), red (D6), green (D5) | Like PAL | Blue, green, red (full scale) | Unknown |  |
| Other quirks | Early revisions cannot read back sprite or palette memory |  |  | Many | poorly-researched |  |

Some frequencies in the above table are rounded.

The 2C03, 2C04, and 2C05 PPUs were all found in Nintendo's [Vs. System](https://en.wikipedia.org/wiki/Nintendo_VS._System) and [PlayChoice-10](https://en.wikipedia.org/wiki/PlayChoice-10) (a.k.a. PC10 or PC-10) arcade systems. Famicom Titler, Famicom TVs, and RGB-modded NES consoles would use either the 2C03 or a 2C05 with glue logic to unswap $2000 and $2001. (Later RGB mods used a 2C02 in output mode and faked out all palette logic.)

The color emphasis bits on the PAL NES have their red and green bits in [PPUMASK](https://www.nesdev.org/wiki/PPU_registers) swapped

The authentic NES sold in Brazil is an NTSC NES with an adapter board to turn the NTSC video into [PAL-M video](https://en.wikipedia.org/wiki/PAL-M), a variant of PAL using NTSC frequencies but PAL's color modulation.

Micro Genius is a clone of the Famicom, manufactured by TXC Corporation of Taiwan and sold under various brand names in the 50 Hz market.<sup>[[5]](https://www.nesdev.org/wiki/Cycle_reference_chart#cite_note-5)</sup> Among the best known brands is [Dendy](https://en.wikipedia.org/wiki/Dendy_(console)), distributed in Russia by Steepler, and the attention given by Russian reverse engineers to this clone has led to "Dendy" becoming a common name for all PAL Micro Genius-type famiclones. Its chipset (UA6527P+UA6538) is designed for compatibility with Famicom games, including games with CPU cycle counting mappers (e.g. [VRC4](https://www.nesdev.org/wiki/VRC2_and_VRC4)) and games that use a cycle-timed NMI handler (e.g. *Balloon Fight*). This explains the faster CPU divider and longer post-render period vs. the authentic PAL NES.

To compensate for these differences, you can [detect the TV system](https://www.nesdev.org/wiki/Detect_TV_system) at power-on.

#### CPU cycle counts

To make things easier for those programming on the NES, the below chart provides the number of CPU cycles that a particular PPU-oriented trait takes.

| Property | NTSC | PAL | Dendy |
|---|---|---|---|
| Scanline (341 pixels) | 113<sup>2</sup>⁄<sub>3</sub> | 106<sup>9</sup>⁄<sub>16</sub> | 113<sup>2</sup>⁄<sub>3</sub> |
| HBlank (85 pixels) | 28<sup>1</sup>⁄<sub>3</sub> | 26<sup>9</sup>⁄<sub>16</sub> | 28<sup>1</sup>⁄<sub>3</sub> |
| NMI to start of rendering | 2273<sup>1</sup>⁄<sub>3</sub> | 7459<sup>3</sup>⁄<sub>8</sub> | 2273<sup>1</sup>⁄<sub>3</sub> |
| Frame | 29780.5* | 33247.5 | 35464 |
| PPU dots ÷ CPU cycles | 3 | 3.2 | 3 |
| OAM DMA | 513 (+1 if starting on CPU [get cycles](https://www.nesdev.org/wiki/DMA#Cadence)) |  |  |

* NTSC frame timing is 29780.5 cycles if rendering is enabled during the 20th scanline; 29780<sup>2</sup>⁄<sub>3</sub> otherwise.

#### See also

- [PPU frame timing](https://www.nesdev.org/wiki/PPU_frame_timing)
- [PPU rendering](https://www.nesdev.org/wiki/PPU_rendering)
- [Cycle counting](https://www.nesdev.org/wiki/Cycle_counting)

#### References

1. [↑](https://www.nesdev.org/wiki/Cycle_reference_chart#cite_ref-1) nesdev forum post by thefox: <http://forums.nesdev.org/viewtopic.php?p=160349#p160349>
2. [↑](https://www.nesdev.org/wiki/Cycle_reference_chart#cite_ref-2) nesdev forum post by Eugene.S: <http://forums.nesdev.org/viewtopic.php?p=174970#p174970>
3. [↑](https://www.nesdev.org/wiki/Cycle_reference_chart#cite_ref-3) nesdev forum post by Eugene.S: <https://forums.nesdev.org/viewtopic.php?p=173764#p173764>
4. [↑](https://www.nesdev.org/wiki/Cycle_reference_chart#cite_ref-4) nesdev forum post by lidnariq: <https://forums.nesdev.org/viewtopic.php?p=179705#p179705>
5. [↑](https://www.nesdev.org/wiki/Cycle_reference_chart#cite_ref-5) Post by feos at [TASVideos](http://tasvideos.org/forum/viewtopic.php?p=467169#467169) and [NESdev](https://forums.nesdev.org/viewtopic.php?p=216078#p216078)

<!-- /item: programming__cycle-reference-chart -->

## DMA

<!-- source: NESdev Wiki:DMA -->
<!-- item: programming__dma -->

**分類:** プログラミング

### 書式

`DMA`

最終編集: 2026-01-19T03:49:41Z rev 23450。出典: https://www.nesdev.org/wiki/DMA

### 説明

The 2A03 contains a pair of DMA units, one for copying sprite data to PPU [OAM](https://www.nesdev.org/wiki/PPU_OAM) and the other for copying DPCM sample data to the APU's [DMC](https://www.nesdev.org/wiki/APU_DMC) sample buffer. DMA is required for DPCM playback, and it is difficult to fill OAM without DMA. Unfortunately, DMC DMA can also result in data loss when reading registers with side effects, such as the joypads.

#### Summary

- The CPU alternates between cycles on which DMA can get (read) and cycles on which DMA can put (write). These are the first and second halves of APU cycles, respectively. At power-on, whether the first CPU cycle is get or put is random.
- If DMA tries to get on a put cycle, it waits and tries again next cycle. This wait is called an alignment cycle.
- DMA can only halt on CPU read cycles. On write cycles, the halt fails and the DMA unit tries again next CPU cycle, repeating until successful.
- OAM DMA halts the CPU, performs an optional alignment cycle, and then gets and puts 256 times, taking 513 or 514 cycles. It attempts to halt on the first CPU cycle after the $4014 write.
- DMC DMA halts the CPU, performs a dummy cycle and an optional alignment cycle, and then gets once, taking 3 or 4 cycles.
- The first, "load" DMC DMA after the $4015 write attempts to halt on the get cycle during the 2nd following APU cycle. The other, "reload" DMC DMAs attempt to halt on a put cycle. Failed halts try again on the next CPU cycle, repeating until successful.
- The DMC DMA get takes precedence over OAM DMA get, delaying it, but the DMA cycles otherwise overlap, reducing the total cycle cost. This delay can force OAM DMA to add an alignment cycle.
- DMC DMA has [bugs triggered by stopping the sample at specific times](https://www.nesdev.org/wiki/DMA#Bugs).
- DMC DMA can [corrupt joypad and PPUDATA ($2007) reads and cause extraneous reads of $4015-4017](https://www.nesdev.org/wiki/DMA#Register_conflicts).

#### Cadence

The DMA units cannot just read or write on any cycle as they wish. Instead, they alternate between **get** cycles where they can read and **put** cycles where they can write. If they need to perform an action that is not permitted on the current cycle, they wait.

Get and put cycles are aligned to the first and second halves of the APU clock, respectively (called apu_clk1 and apu_clk2 in Visual2A03). While these cycles are sometimes described as even and odd CPU cycles, this is not accurate because the CPU and APU randomly power into either of 2 alignments relative to each other. Therefore, get and put may occur on different CPU cycle parities across different power cycles.

#### Behavior

During the DMA process, the CPU is halted and the 2A03's address and data lines are used for data transfer. The process involves a combination of no-operation cycles and access cycles. No-operation cycles come in 3 equivalent types: the halt cycle, a DMC-only dummy cycle, and an optional alignment cycle.

When DMA is scheduled, the associated DMA unit attempts to halt the CPU. The CPU only allows this on read cycles. If the CPU is writing, it ignores the halt and the DMA unit waits until the next cycle to try again, repeating until successful. Delays of up to 3 cycles are possible, with read-modify-write instructions having 2 consecutive writes and interrupts having 3. The halting process itself takes 1 CPU cycle, during which no useful work is done.

Once the CPU is halted, the DMA unit may need to perform some amount of non-access setup, taking up to 2 cycles. The exact timing of when DMA is scheduled and what kind of setup it needs depends on the type of DMA.

The CPU is halted using its internal RDY input. When RDY is deasserted, the 6502 core repeats the last read cycle indefinitely, making no forward progress nor handling interrupts. On 2A03 CPUs, these repeated reads are externally visible on any no-operation DMA cycle, causing data loss if reading a register with side effects. On 2A07 CPUs, it is suspected that a different address (perhaps the DMA address) is on the bus, instead, during all no-operation cycles. See [Register conflicts](https://www.nesdev.org/wiki/DMA#Register_conflicts) for more information.

When the DMA process completes, the CPU performs the read it attempted when halted.

Examples - General behavior

- DMA halts normally:

```
(halted) CPU reads from address A  <- DMA halt cycle
(halted) [DMA occurs]
         CPU reads from address A  <- CPU resumes execution
```

- DMA halt is delayed by writes:

```
         CPU writes                <- DMA attempts to halt
         CPU writes                <- DMA attempts to halt
(halted) CPU reads from address A  <- DMA halt cycle
(halted) [DMA occurs]
         CPU reads from address A  <- CPU resumes execution
```

- DMA has a non-access cycle:

```
(halted) CPU reads from address A  <- DMA halt cycle
(halted) CPU reads from address A  <- DMA does not read or write
(halted) DMA accesses address B
         CPU reads from address A  <- CPU resumes execution
```

##### OAM DMA

---

OAM DMA copies 256 bytes from a CPU page to PPU OAM via the [OAMDATA ($2004)](https://www.nesdev.org/wiki/PPU_registers#OAMDATA) register. It is triggered by writing the page number (the high byte of the address) to [OAMDMA ($4014)](https://www.nesdev.org/wiki/PPU_registers#OAMDMA). OAM DMA is scheduled to halt the CPU on the first cycle after the register write. In the common case, it performs a halt cycle, an optional alignment cycle, and 256 get/put pairs.

The 256 get/put pairs copy forward from the start of the page. Because DMA can only read on get cycles, an alignment cycle performing no useful work may be required before being able to read. All together, OAM DMA on its own takes 513 or 514 cycles, depending on whether alignment is needed.

OAM DMA will copy from the page most recently written to $4014. This means that read-modify-write instructions such as INC $4014, which are able to perform a second write before the CPU can be halted, will copy from the second page written, not the first.

OAM DMA has a lower priority than DMC DMA. If a DMC DMA get occurs during OAM DMA, OAM DMA is briefly paused. (See [DMC DMA during OAM DMA](https://www.nesdev.org/wiki/DMA#DMC_DMA_during_OAM_DMA))

Examples - OAM DMA

- Alignment is not needed:

```
         (get) CPU writes to $4014
(halted) (put) CPU reads from address A  <- DMA halt cycle
(halted) (get) DMA reads from $xx00
(halted) (put) DMA writes to $2004
(halted) (get) DMA reads from $xx01
(halted) (put) DMA writes to $2004
             ...
(halted) (get) DMA reads from $xxFF
(halted) (put) DMA writes to $2004       <- DMA completes
         (get) CPU reads from address A  <- CPU resumes execution
```

- Alignment is needed:

```
         (put) CPU writes to $4014
(halted) (get) CPU reads from address A  <- DMA halt cycle
(halted) (put) CPU reads from address A  <- DMA alignment cycle
(halted) (get) DMA reads from $xx00
(halted) (put) DMA writes to $2004
(halted) (get) DMA reads from $xx01
(halted) (put) DMA writes to $2004
             ...
(halted) (get) DMA reads from $xxFF
(halted) (put) DMA writes to $2004       <- DMA completes
         (get) CPU reads from address A  <- CPU resumes execution
```

##### DMC DMA

---

DMC DMA copies a single byte to the DMC unit's sample buffer. This occurs automatically after the DMC enable bit, bit 4, of the [sound channel enable register ($4015)](https://www.nesdev.org/wiki/APU) is set to 1, which starts DPCM sample playback using the current DMC settings in [registers $4010-4013](https://www.nesdev.org/wiki/APU_DMC). DMC DMA is scheduled when all of DPCM playback is enabled, there are bytes left in the sample, and the sample buffer is empty (see [Memory reader](https://www.nesdev.org/wiki/APU_DMC#Memory_reader) and [Output unit](https://www.nesdev.org/wiki/APU_DMC#Output_unit)). In the common cases, DMC DMA performs a halt cycle, a dummy cycle, an optional alignment cycle, and a get.

The exact timing depends on the type of DMC DMA. There are two types: load and reload. Load DMAs occur after $4015 D4 is set, but only if the sample buffer is empty. They are scheduled to halt the CPU on a get cycle during the 2nd APU cycle after the write (that is, the 3rd or 4th CPU cycle). Reload DMAs occur in response to the sample buffer being emptied. Unlike load DMAs, they are scheduled to halt the CPU on a put cycle.

After the halt, DMC DMA always performs a dummy cycle where no work is done. If the next cycle is not a get cycle, then a cycle will be spent on alignment. Then the DMA read is performed.

DMC DMA normally takes 3 or 4 cycles, depending on whether alignment is needed. Because load and reload DMAs schedule on different cycle types, load DMAs take 3 cycles and reload DMAs take 4 unless the halt is delayed by an odd number of cycles. However, bugs can cause additional cycles; see [Bugs](https://www.nesdev.org/wiki/DMA#Bugs) below.

Examples - DMC DMA

- Load DMA:

```
         (get) \ CPU writes to $4015     <- DMC enabled 
         (put) / during this APU cycle   <- DMC enabled
         (get) CPU reads
         (put) CPU reads
(halted) (get) CPU reads from address A  <- DMA halt cycle
(halted) (put) CPU reads from address A  <- DMA dummy cycle
(halted) (get) DMA reads from address B
         (put) CPU reads from address A  <- CPU resumes execution
```

- Load DMA (delayed 1 cycle):

```
         (get) \ CPU writes to $4015     <- DMC enabled 
         (put) / during this APU cycle   <- DMC enabled
         (get) CPU reads
         (put) CPU reads
         (get) CPU writes                <- DMA attempts to halt
(halted) (put) CPU reads from address A  <- DMA halt cycle
(halted) (get) CPU reads from address A  <- DMA dummy cycle
(halted) (put) CPU reads from address A  <- DMA alignment cycle
(halted) (get) DMA reads from address B
         (put) CPU reads from address A  <- CPU resumes execution
```

- Reload DMA:

```
(halted) (put) CPU reads from address A  <- DMA halt cycle
(halted) (get) CPU reads from address A  <- DMA dummy cycle
(halted) (put) CPU reads from address A  <- DMA alignment cycle
(halted) (get) DMA reads from address B 
         (put) CPU reads from address A  <- CPU resumes execution
```

- Reload DMA (delayed 1 cycle):

```
         (put) CPU writes                <- DMA attempts to halt
(halted) (get) CPU reads from address A  <- DMA halt cycle
(halted) (put) CPU reads from address A  <- DMA dummy cycle
(halted) (get) DMA reads from address B
         (put) CPU reads from address A  <- CPU resumes execution
```

- Reload DMA (delayed 2 cycles):

```
         (put) CPU writes                <- DMA attempts to halt
         (get) CPU writes                <- DMA attempts to halt
(halted) (put) CPU reads from address A  <- DMA halt cycle
(halted) (get) CPU reads from address A  <- DMA dummy cycle
(halted) (put) CPU reads from address A  <- DMA alignment cycle
(halted) (get) DMA reads from address B 
         (put) CPU reads from address A  <- CPU resumes execution
```

- Reload DMA (delayed 3 cycles):

```
         (put) CPU writes                <- DMA attempts to halt
         (get) CPU writes                <- DMA attempts to halt
         (put) CPU writes                <- DMA attempts to halt
(halted) (get) CPU reads from address A  <- DMA halt cycle
(halted) (put) CPU reads from address A  <- DMA dummy cycle
(halted) (get) DMA reads from address B
         (put) CPU reads from address A  <- CPU resumes execution
```

###### Bugs

DMC DMA suffers from two bugs<sup>[[1]](https://www.nesdev.org/wiki/DMA#cite_note-1)</sup><sup>[[2]](https://www.nesdev.org/wiki/DMA#cite_note-2)</sup> related to sample playback stopping around the time [a DMC output cycle ends](https://www.nesdev.org/wiki/APU_DMC#Output_unit), which is what empties the sample buffer and triggers a reload DMA. This can happen explicitly, where the sample is stopped by clearing $4015 D4, or implicitly, where a non-looping 1-byte sample is started while the sample buffer is empty shortly before a reload DMA would schedule. Implicit stops require this type of sample because the load DMA for the first byte when the sample buffer is empty is the only way to implicitly end the sample just before a reload DMA; longer samples will instead be ended by the reload DMA itself, as normal.

When sample playback is stopped during the APU cycle before a reload DMA would schedule (that is, on the 2nd or 3rd CPU cycle before the halt attempt), the DMA starts, but is aborted after a single cycle. If the halt is delayed due to a write cycle, the aborted DMA doesn't occur at all. This aborted DMA schedules regardless of how playback was stopped, whether explicitly or implicitly. In the implicit case, the write to begin the sample will normally be the 4th APU cycle before the reload DMA would schedule (8th or 9th CPU cycle before).

On RP2A03H and late RP2A03G CPUs, when playback is stopped implicitly on the same APU cycle that a reload DMA would schedule (that is, the 1st CPU cycle before the halt attempt), an unexpected reload DMA occurs from the same address. This extra byte goes into the sample buffer and is played after the first byte, as with any normal fetch. On RP2A03G CPUs, this bug was introduced sometime in 1990; earlier chips are unaffected.

It is not known whether 2A07 CPUs are affected by these bugs. Some clone hardware is known to be affected, and behavior on affected clones may differ from official CPUs. For example, UA6527P-based clones feature both the aborted DMA and unexpected DMA bugs, but samples take 1 APU cycle longer to end than on official CPUs, so to trigger these bugs with implicit stops, the sample-ending byte must be fetched 1 APU cycle earlier.

Examples - DMC DMA bugs

- Explicit-stop aborted DMA:

```
         (get) \ CPU writes to $4015     <- DMC disabled
         (put) / during this APU cycle   <- DMC disabled
         (get) CPU reads
(halted) (put) CPU reads from address A  <- DMA halt cycle
         (get) CPU reads from address A  <- CPU resumes execution
```

- Implicit-stop aborted DMA:

```
         (get) \ CPU writes to $4015     <- DMC enabled w/ buffer empty
         (put) / during this APU cycle   <- DMC enabled w/ buffer empty
         (get) CPU reads
         (put) CPU reads
(halted) (get) CPU reads from address A  <- DMA halt cycle
(halted) (put) CPU reads from address A  <- DMA dummy cycle
(halted) (get) DMA reads from address B
         (put) CPU reads from address A  <- CPU resumes execution
         (get) CPU reads
(halted) (put) CPU reads from address C  <- DMA halt cycle
         (get) CPU reads from address C  <- CPU resumes execution
```

- Implicit-stop unexpected DMA:

```
         (get) \ CPU writes to $4015     <- DMC enabled w/ buffer empty
         (put) / during this APU cycle   <- DMC enabled w/ buffer empty
         (get) CPU reads
         (put) CPU reads
(halted) (get) CPU reads from address A  <- DMA halt cycle
(halted) (put) CPU reads from address A  <- DMA dummy cycle
(halted) (get) DMA reads from address B
(halted) (put) CPU reads from address A  <- DMA halt cycle
(halted) (get) CPU reads from address A  <- DMA dummy cycle
(halted) (put) CPU reads from address A  <- DMA alignment cycle
(halted) (get) DMA reads from address B
         (put) CPU reads from address A  <- CPU resumes execution
```

The implicit-stop aborted DMA can be prevented with carefully placed write cycles. This can be necessary for synchronized code, where the aborted DMA's odd number of cycles can invert cycle parity. The following code synchronizes to a put cycle and uses precise write cycles to prevent any aborted DMA that may occur:

```
STx $4015  ; Initiate DMC DMA.
STx zp     ; Force load DMA to the 4th cycle.
           ; (If on a UA6527P-based clone, place a NOP here.)
STx zp     ; Override the aborted DMA.
; The first cycle of the next instruction is a put cycle.
```

Examples - aborted DMA workaround

- Implicit-stop aborted DMA bypass (write on get):

```
         (get) CPU writes to $4015       <- DMC enabled w/ buffer empty
         (put) CPU reads
         (get) CPU reads
         (put) CPU writes
(halted) (get) CPU reads from address A  <- DMA halt cycle
(halted) (put) CPU reads from address A  <- DMA dummy cycle
(halted) (get) DMA reads from address B
         (put) CPU reads from address A  <- CPU resumes execution
         (get) CPU reads
         (put) CPU writes                <- DMA attempts to halt
         (get) CPU reads
```

- Implicit-stop aborted DMA bypass (write on put):

```
         (put) CPU writes to $4015       <- DMC enabled w/ buffer empty
         (get) CPU reads
         (put) CPU reads
         (get) CPU writes                <- DMA attempts to halt
(halted) (put) CPU reads from address A  <- DMA halt cycle
(halted) (get) CPU reads from address A  <- DMA halt cycle
(halted) (put) CPU reads from address A  <- DMA dummy cycle
(halted) (get) DMA reads from address B
         (put) CPU reads from address A  <- CPU resumes execution
         (get) CPU reads
         (put) CPU writes                <- DMA attempts to halt
         (get) CPU reads
```

##### DMC DMA during OAM DMA

DMC and OAM use independent DMA units that only interact when both attempt to access memory on the same cycle. When accesses collide, DMC DMA is allowed to run and OAM DMA is paused, trying again on the next cycle. This can cause OAM DMA to have to perform an additional alignment cycle before continuing. No-operation cycles are allowed to overlap with each other and with access cycles, allowing cycles to be saved.

In the common case, DMC DMA occurring during OAM DMA will cost only 2 cycles: 1 cycle for the DMC DMA get and then 1 cycle for OAM DMA to align back to a get. However, if DMC DMA occurs at the end of OAM DMA, it can take 1 or 3 cycles. If it schedules for the second-to-last put, its get will occur on the first cycle after OAM DMA, taking just 1 cycle total. If it schedules for the last put, it will instead extend 3 cycles beyond the end of OAM DMA.

OAM DMA is sometimes used to synchronize code to avoid conflicts with DMC DMA when reading hardware registers, but because DMC DMA takes an odd number of cycles if it lands at the end, synchronization is not guaranteed.

Examples - DMC DMA during OAM DMA

- DMC DMA at the start of OAM DMA (write on get), taking 2 cycles

```
         (get) CPU writes to $4014
(halted) (put) CPU reads from address A      <- DMC and OAM DMA halt cycle
(halted) (get) OAM DMA reads from $xx00      <- DMC DMA dummy cycle
(halted) (put) OAM DMA writes to $2004       <- DMC DMA alignment cycle
(halted) (get) DMC DMA reads from address B
(halted) (put) CPU reads from address A      <- OAM DMA alignment cycle
(halted) (get) DMA reads from $xx01
(halted) (put) DMA writes to $2004
             ...
```

- DMC DMA at the start of OAM DMA (write on put), taking 2 cycles

```
         (put) CPU writes to $4014           <- DMC DMA attempts to halt
(halted) (get) CPU reads from address A      <- DMC and OAM DMA halt cycle
(halted) (put) CPU reads from address A      <- DMC DMA dummy cycle, OAM DMA alignment cycle
(halted) (get) DMC DMA reads from address B
(halted) (put) CPU reads from address A      <- OAM DMA alignment cycle
(halted) (get) OAM DMA reads from $xx00
(halted) (put) OAM DMA writes to $2004
             ...
```

- DMC DMA in the middle of OAM DMA, taking 2 cycles

```
             ...
(halted) (get) OAM DMA reads from address C
(halted) (put) OAM DMA writes to $2004         <- DMC DMA halt cycle
(halted) (get) OAM DMA reads from address C+1  <- DMC DMA dummy cycle
(halted) (put) OAM DMA writes to $2004         <- DMC DMA alignment cycle
(halted) (get) DMC DMA reads from address B
(halted) (put) CPU reads from address A        <- OAM DMA alignment cycle
(halted) (get) OAM DMA reads from address C+2
             ...
```

- DMC DMA on second-to-last OAM DMA put, taking 1 cycle

```
             ...
(halted) (get) OAM DMA reads from $xxFE
(halted) (put) OAM DMA writes to $2004       <- DMC DMA halt cycle
(halted) (get) OAM DMA reads from $xxFF      <- DMC DMA dummy cycle
(halted) (put) OAM DMA writes to $2004       <- DMC DMA alignment cycle
(halted) (get) DMC DMA reads from address B
         (put) CPU reads from address A      <- CPU resumes execution
```

- DMC DMA on last OAM DMA put, taking 3 cycles

```
             ...
(halted) (get) OAM DMA reads from $xxFF
(halted) (put) OAM DMA writes to $2004       <- DMC DMA halt cycle
(halted) (get) CPU reads from address A      <- DMC DMA dummy cycle
(halted) (put) CPU reads from address A      <- DMC DMA alignment cycle
(halted) (get) DMC DMA reads from address B
         (put) CPU reads from address A      <- CPU resumes execution
```

#### Register conflicts

On the 2A03, while the CPU is halted, it repeats the read cycle on which it was halted during every no-operation DMA cycle (that is, when the DMA units are not reading or writing). If the CPU was reading a register with side-effects, this can cause data to be lost. While this isn't realistically a problem with OAM DMA because of its particular timing constraints, it is a very real problem with DMC DMA that must usually be worked around. Example registers include PPUSTATUS ($2002), PPUDATA ($2007), and sound status ($4015). When conflicting with DMC DMA, these will see 2 or more extra reads. (Note that $2007 reads on adjacent cycles may have unexpected behavior.)

Most frequently, these DMC DMA conflicts occur with joypad reads, though the mechanism is slightly different. Joypads are clocked via direct lines from the CPU, called joypad 1 /OE and joypad 2 /OE, rather than going over the address bus. These output enables remain asserted the entire CPU cycle and even across adjacent cycles if they're both reading the same joypad register. Therefore, controllers only see a single read for each contiguous set of reads of a joypad register.

The console type affects joypad extra-read behavior. On the RF Famicom, additional hardware outside the 2A03 only passes joypad 1 /OE and joypad 2 /OE through during one half of the clock cycle, meaning the joypad sees a clock on every single CPU read cycle rather than just every contiguous set<sup>[[3]](https://www.nesdev.org/wiki/DMA#cite_note-3)</sup>. The RF Famicom, Twin Famicom, and Famicom Titler are known to behave this way. The AV Famicom and NES-001 are confirmed to use the per-contiguous-set behavior.<sup>[[4]](https://www.nesdev.org/wiki/DMA#cite_note-4)</sup>

This is further complicated by esoteric behavior regarding how 2A03 registers are activated: instead of checking the full 2A03 address bus, it checks bits 4-0 from the 2A03 address bus and bits 15-5 from the 6502 core. The 6502 core keeps the same address while halted, so if it was reading from $4000-401F, the DMA address can unintentionally activate 2A03 registers. This can lead to bus conflicts and an extra read from the other joypad, and can even prevent an extra read of the current joypad.<sup>[[5]](https://www.nesdev.org/wiki/DMA#cite_note-5)</sup>

The 2A07 fixes these extra read problems, but the mechanism is not yet understood. Experimentally, the CPU still performs a read on the halting cycle; if OAM DMA is done from the $4000 page, the open bus value used by the OAM DMA is the opcode of the instruction following the $4014 write. This means that 6502 core reads still occur when halted, at least on the first cycle. Like on NTSC, this DMA also does not trigger 2A07 registers if the 6502 core is not reading from $4000-401F. Unlike NTSC, reading a joypad register when DMA reads an address that matches the other joypad register in its low 5 bits does not clock the other joypad.

Workarounds exist for this issue. Most commonly, [joypads are read multiple times](https://www.nesdev.org/wiki/Controller_reading_code#DPCM_Safety_using_Repeated_Reads) until the same result is seen twice in row, reducing or eliminating the chance of accepting corrupted data. However, any collisions during this time may corrupt the DPCM data, and this strategy is not suitable for all affected registers. Alternatively, [reads synchronized using OAM DMA](https://www.nesdev.org/wiki/Controller_reading_code#DPCM_Safety_using_OAM_DMA) can ensure a collision never happens, but this enforces strict timing constraints on the code and has numerous caveats, particularly for functions longer than one DMC output cycle (sample byte period).

Examples - Register conflicts

- DMC DMA collides with $2007 read (3 extra reads)

```
(halted) (put) CPU reads from $2007      <- DMA halt cycle
(halted) (get) CPU reads from $2007      <- DMA dummy cycle
(halted) (put) CPU reads from $2007      <- DMA alignment cycle
(halted) (get) DMA reads from address B
         (put) CPU reads from $2007      <- CPU resumes execution
```

- DMC DMA collides with JOYPAD1 ($4016) read (1 or 3 extra reads)

```
(halted) (put) CPU reads from $4016      <- DMA halt cycle
(halted) (get) CPU reads from $4016      <- DMA dummy cycle
(halted) (put) CPU reads from $4016      <- DMA alignment cycle
(halted) (get) DMA reads from $C000
         (put) CPU reads from $4016      <- CPU resumes execution
```

- DMC DMA collides with JOYPAD1 read (0 or 4 extra reads)
  - The combined address from 6502 core bits 15-5 and 2A03 bits 4-0 is $4016.
  - This triggers a bus conflict, corrupting the DMA read.

```
(halted) (put) CPU reads from $4016      <- DMA halt cycle
(halted) (get) CPU reads from $4016      <- DMA dummy cycle
(halted) (put) CPU reads from $4016      <- DMA alignment cycle
(halted) (get) DMA reads from $C016 and $4016
         (put) CPU reads from $4016      <- CPU resumes execution
```

- DMC DMA collides with JOYPAD1 read (1 extra read of JOYPAD2, 1 or 3 extra of JOYPAD1)
  - The combined address from 6502 core bits 15-5 and 2A03 bits 4-0 is $4017.
  - This triggers a bus conflict, corrupting the DMA read.

```
(halted) (put) CPU reads from $4016      <- DMA halt cycle
(halted) (get) CPU reads from $4016      <- DMA dummy cycle
(halted) (put) CPU reads from $4016      <- DMA alignment cycle
(halted) (get) DMA reads from $C017 and $4017
         (put) CPU reads from $4016      <- CPU resumes execution
```

- DMC DMA collides with JOYPAD1 read (1 or 3 extra reads)
  - The combined address from 6502 core bits 15-5 and 2A03 bits 4-0 is $4015.
  - This causes the 2A03 to read $4015 and ignore the DMA value on the external data bus.

```
(halted) (put) CPU reads from $4016      <- DMA halt cycle
(halted) (get) CPU reads from $4016      <- DMA dummy cycle
(halted) (put) CPU reads from $4016      <- DMA alignment cycle
(halted) (get) DMA reads from $C015, 2A03 reads from $4015 internally
         (put) CPU reads from $4016      <- CPU resumes execution
```

#### References

[BreakingNESWiki:](https://github.com/emu-russia/breaks/blob/master/BreakingNESWiki_DeepL/APU/dma.md) DMA circuit analysis [Forum post:](https://forums.nesdev.org/viewtopic.php?t=14120) Disch's OAM/DMC DMA test results [Forum post:](https://forums.nesdev.org/viewtopic.php?p=62690#p62690) Blargg's DMA tests [Forum post:](https://forums.nesdev.org/viewtopic.php?p=231604#p231604) Fiskbit's aligned controller read tests [Forum post:](https://forums.nesdev.org/viewtopic.php?p=95703#95703) cpow's Visual 2A03 DMC vs OAM DMA analysis

1. [↑](https://www.nesdev.org/wiki/DMA#cite_ref-1) [Forum post:](https://forums.nesdev.org/viewtopic.php?p=250170#p250170) Fiskbit's manual DMA test suite
2. [↑](https://www.nesdev.org/wiki/DMA#cite_ref-2) [Forum post:](https://forums.nesdev.org/viewtopic.php?p=275734#p275734) Fiskbit's explicit and implicit stop tests
3. [↑](https://www.nesdev.org/wiki/DMA#cite_ref-3) [Forum post:](https://forums.nesdev.org/viewtopic.php?p=275946#p275946) lidnariq's RF Famicom joypad clocking explanation
4. [↑](https://www.nesdev.org/wiki/DMA#cite_ref-4) [Forum post:](https://forums.nesdev.org/viewtopic.php?p=275468#p275468) Fiskbit's joypad read cycle breakdown
5. [↑](https://www.nesdev.org/wiki/DMA#cite_ref-5) [Forum post:](https://forums.nesdev.org/viewtopic.php?p=275132#p275132) Fiskbit's APU register activation test

| [V](https://www.nesdev.org/wiki/Template:APU_nav) \| [T](https://www.nesdev.org/w/index.php?title=Template_talk:APU_nav&action=edit&redlink=1) [APU](https://www.nesdev.org/wiki/APU) |  |
|---|---|
| **Concepts** | [Registers](https://www.nesdev.org/wiki/APU) \| [Basics](https://www.nesdev.org/wiki/APU_basics) \| [Period table](https://www.nesdev.org/wiki/APU_period_table) |
| **Channels** | [Pulse 1 and Pulse 2](https://www.nesdev.org/wiki/APU_Pulse) \| [Triangle](https://www.nesdev.org/wiki/APU_Triangle) \| [Noise](https://www.nesdev.org/wiki/APU_Noise) \| [DMC](https://www.nesdev.org/wiki/APU_DMC) |
| **Components** | [Envelope](https://www.nesdev.org/wiki/APU_Envelope) \| [Sweep](https://www.nesdev.org/wiki/APU_Pulse) \| [Frame Counter](https://www.nesdev.org/wiki/APU_Frame_Counter) \| [Length Counter](https://www.nesdev.org/wiki/APU_Length_Counter) \| DMA \| [Mixer](https://www.nesdev.org/wiki/APU_Mixer) |
| **Expansion audio** | [2C33 (Disk System)](https://www.nesdev.org/wiki/FDS_audio) \| [MMC5](https://www.nesdev.org/wiki/MMC5_audio) \| [VRC6](https://www.nesdev.org/wiki/VRC6_audio) \| [VRC7](https://www.nesdev.org/wiki/VRC7_audio) \| [Namco 163](https://www.nesdev.org/wiki/Namco_163_audio) \| [Sunsoft 5B](https://www.nesdev.org/wiki/Sunsoft_5B_audio) \| [µPD7756](https://www.nesdev.org/wiki/INES_Mapper_086#Registers) |

<!-- /item: programming__dma -->

## Detect TV system

<!-- source: NESdev Wiki:Detect TV system -->
<!-- item: programming__detect-tv-system -->

**分類:** プログラミング

### 書式

`Detect TV system`

最終編集: 2026-09-29T08:48:32Z rev 24326。出典: https://www.nesdev.org/wiki/Detect_TV_system

### 説明

A program can detect video output timing at runtime. There are three major categories: NTSC (Famicom and NES), PAL NES, and PAL famiclone (such as Dendy).

#### Using NMI

The following code detects the TV system. A game can use it to compensate for differences in [clock rate](https://www.nesdev.org/wiki/Cycle_reference_chart#Clock_rates) among various NES models. It has been tested on NTSC NES and Famicom, PAL NES, and PAL famiclones using the Dendy chipset, as well as emulators in NTSC, PAL, and Dendy modes.

```
;
; NES TV system detection code
; Copyright 2011 Damian Yerrick
;
; Copying and distribution of this file, with or without
; modification, are permitted in any medium without royalty provided
; the copyright notice and this notice are preserved in all source
; code copies.  This file is offered as-is, without any warranty.
;
.export getTVSystem
.importzp nmis

.align 32  ; ensure that branches do not cross a page boundary

;;
; Detects which of NTSC, PAL, or Dendy is in use by counting cycles
; between NMIs.
;
; NTSC NES produces 262 scanlines, with 341/3 CPU cycles per line.
; PAL NES produces 312 scanlines, with 341/3.2 CPU cycles per line.
; Its vblank is longer than NTSC, and its CPU is slower.
; Dendy is a Russian famiclone distributed by Steepler that uses the
; PAL signal with a CPU as fast as the NTSC CPU.  Its vblank is as
; long as PAL's, but its NMI occurs toward the end of vblank (line
; 291 instead of 241) so that cycle offsets from NMI remain the same
; as NTSC, keeping Balloon Fight and any game using a CPU cycle-
; counting mapper (e.g. FDS, Konami VRC) working.
;
; nmis is a variable that the NMI handler modifies every frame.
; Make sure your NMI handler finishes within 1500 or so cycles (not
; taking the whole NMI or waiting for sprite 0) while calling this,
; or the result in A will be wrong.
;
; @return A: TV system (0: NTSC, 1: PAL, 2: Dendy; 3: unknown
;         Y: high byte of iterations used (1 iteration = 11 cycles)
;         X: low byte of iterations used
.proc getTVSystem
    ldx #0
    ldy #0
    lda nmis
nmiwait1:
    cmp nmis
    beq nmiwait1
    lda nmis

nmiwait2:
    ; Each iteration takes 11 cycles.
    ; NTSC NES: 29780 cycles or 2707 = $A93 iterations
    ; PAL NES:  33247 cycles or 3022 = $BCE iterations
    ; Dendy:    35464 cycles or 3224 = $C98 iterations
    ; so we can divide by $100 (rounding down), subtract ten,
    ; and end up with 0=ntsc, 1=pal, 2=dendy, 3=unknown
    inx
    bne :+
    iny
:
    cmp nmis
    beq nmiwait2
    tya
    sec
    sbc #10
    cmp #3
    bcc notAbove3
    lda #3
notAbove3:
    rts
.endproc
```

#### Without using NMI

Region timing can also be detected by polling $2002 rather than using the NMI:

- [Re: Best way to detect NTSC or PAL](http://forums.nesdev.org/viewtopic.php?p=163258#p163258) forum post by lidnariq

#### What to change

- PAL NES needs different period values from NTSC and Dendy to achieve the same music pitch.
- NTSC needs different numbers of frames per beat from PAL NES and Dendy to achieve the same tempo.
- PAL NES needs different wait times from NTSC and Dendy for raster effects.
- NTSC needs different velocity values from PAL and Dendy to achieve the same speed of scrolling and sprite movement.
- [OAM DMA](https://www.nesdev.org/wiki/PPU_registers) timing within the vblank handler can be adjusted:
  - If you want to take advantage of PAL's longer vblank (e.g. to load more tiles into CHR-RAM), then OAM DMA must be done within the first 24 scanlines of vblank (due to [forced OAM refresh](https://www.nesdev.org/wiki/PPU_OAM#Dynamic_RAM_decay)). Dendy needs different detection of the end of rendering in this scenario.
  - NTSC benefits from doing OAM DMA last if [using timed code to work around the DMC DMA glitch](https://www.nesdev.org/wiki/Controller_reading_code#DPCM_Safety_using_OAM_DMA).

<!-- /item: programming__detect-tv-system -->

## Divide by 3

<!-- source: NESdev Wiki:Divide by 3 -->
<!-- item: programming__divide-by-3 -->

**分類:** プログラミング

### 書式

`Divide by 3`

最終編集: 2023-03-31T14:08:46Z rev 20981。出典: https://www.nesdev.org/wiki/Divide_by_3

### 説明

A lot of times, you need to divide something by 3. One way is to multiply by $55.

#### 16-bit dividend, no remainder

```
 ; divide 16 bit number by 3 by multiplying by 1/3
 ; enter with
 ; A containing the hi byte of the number to be divided by 3
 ; Y containing the lo byte of the number to be divided by 3
 ; the hi byte of the partial product is kept in A or saved
 ; on the stack when neccessary
 ; the product (N/3 quotient) is returned hi byte in A,
 ; lo byte in Y

.proc div3_ay

 ; save the number in lo_temp, hi_temp

 sty lo_temp
 sty lo_product
 sta hi_temp

 ldy #$09
 clc
 bcc ENTER

 ; each pass through loop adds the number in
 ; lo_temp, hi_temp to the partial product and
 ; then divides the partial product by 4

LOOP:
 pha
 lda lo_product
 adc lo_temp
 sta lo_product
 pla
 adc hi_temp
ENTER:
 ror
 ror lo_product
 lsr
 ror lo_product
 dey
 bne LOOP
 ldy lo_product
 rts
.endproc
```

#### 8-bit dividend, no remainder

```
 ; enter with number to be divided in A
 ; answer returned in A
.proc div3_a
 sta temp
 lsr
 lsr
 adc temp
 ror
 lsr
 adc temp
 ror
 lsr
 adc temp
 ror
 lsr
 adc temp
 ror
 lsr
 rts
.endproc
```

#### References

- [bogax's post](http://forums.nesdev.org/viewtopic.php?p=74242#p74242)

#### See also

- [Division by a constant integer#Division by a constant](https://www.nesdev.org/wiki/Division_by_a_constant_integer#Division_by_a_constant)

<!-- /item: programming__divide-by-3 -->

## Division by a constant integer

<!-- source: NESdev Wiki:Division by a constant integer -->
<!-- item: programming__division-by-a-constant-integer -->

**分類:** プログラミング

### 書式

`Division by a constant integer`

最終編集: 2024-04-10T21:52:32Z rev 21762。出典: https://www.nesdev.org/wiki/Division_by_a_constant_integer

### 説明

#### Divide by a power of two

In binary arithmetic, division by 2^n is equivalent to shifting right n times. For this reason, it is recommended that each NES project is designed in a way that takes advantage of this fact. The remainder/modulus of the division operation can be easily obtained by ANDing the original value with (2^n)-1.

For signed numbers, it is required that the bit shifting "in" the number at the left is the previous sign bit and not a '0'. This is commonly called an "arithmetic shift right" as opposed to a "logical shift right". Since the 6502 doesn't have any arithmetic shift right instruction, it can be achieved with the following [synthetic instruction](https://www.nesdev.org/wiki/Synthetic_instructions#Arithmetic_shift_right):

```
    cmp #$80
    ror A
```

This will be true for all divisions discussed in this article, which focuses on unsigned numbers.

#### Division by a constant

When doing a division with a constant denominator, it is possible take advantage of this to optimize code (as opposed to use the general purpose [division by 2 variables](https://www.nesdev.org/wiki/8-bit_Divide)).

First thing is to decompose the constant number into sum-of-power-of-two (i.e. write it in binary form). It then needs to be determined how many bits are needed to hold the result. Let's call the number of bits n, and let's call the constant divisor c. For each bit k, compare the variable it to c<<k (= c*2^k) (in the order k = n-1, n-2, ... downto 0 included). If the comparison bit is set, subtract c<<k, and in all cases rotate the result left (note that after the subtraction c will always be set). For example this division code divides the variable in A by 14 and keeps the lower 4 bit of results.

```
;Division by 14
      pha
      lda #$00
      sta Res      ;Init the res variable (needed because we're doing less than 8 shifts)
      pla
      cmp #$70     ;Compare to 14<<3 and set bit
      bcc + 
      sbc #$70 
+     rol Res 
      cmp #$38     ;14<<2
      bcc + 
      sbc #$38 
+     rol Res 
      cmp #$1c     ;14<<1
      bcc + 
      sbc #$1c 
+     rol Res 
      cmp #$0e     ;14<<0
      bcc + 
      sbc #$0e 
+     rol Res      ;A = remainder, Res = quotient
```

Of course the result will only be correct if if fits in 4-bit in the above example (because it does 4 compare/shift operations), if a larger number of bits is expected, the code should be adapted to take that into account.

See also: [Unsigned Integer Division Routines](http://forums.nesdev.org/viewtopic.php?f=2&t=11336) - NESDev forum post with a collection of efficient 8-bit division by constant routines.

#### Chain divide by a variable

If an algorithm does a really great number of divisions by a variable, but that the value of the variable is constant for the whole algorithm, it could be faster to write a code that generate the above code in RAM and execute it that way instead of doing the slower variable / variable code.

#### Resources

- [Unsigned Integer Division Routines](https://forums.nesdev.org/viewtopic.php?t=11336) forum post by Omegamatrix with routines for many constants.

#### See also

- [Divide by 3](https://www.nesdev.org/wiki/Divide_by_3)

<!-- /item: programming__division-by-a-constant-integer -->

## Fast signed multiply

<!-- source: NESdev Wiki:Fast signed multiply -->
<!-- item: programming__fast-signed-multiply -->

**分類:** プログラミング

### 書式

`Fast signed multiply`

最終編集: 2019-03-06T22:25:27Z rev 3005。出典: https://www.nesdev.org/wiki/Fast_signed_multiply

### 説明

The following code multiplies two 8-bit signed integers, of range (-64..+64). The output is a signed 16-bit result, in range (-4096..4096). It uses a 256 byte lookup table, but is quite fast.

```
;Fast table driven signed multiply routine
;It multiplies Y with A, and relies on the mathematical fact (a+b)^2-(a-b)^2 = 4*a*b
;Also both inputs and outputs are SIGNED and are never supposed to be outside of the range (-64; +64)
;Return with YA = 4*A*Y (result can be shifted as necessary)

Multiply
	sty Temp
	pha
	clc
	adc Temp	;Add two multiplicands together
	bpl +
	eor #$ff
	clc
	adc #$01	;If result is negative, force it to be positive
+	asl A
	tax		;The square of a negative number is equal to its pos counterpart anyways

	pla
	sec
	sbc Temp       ;Compute difference of two multiplicands
	bpl +
	eor #$ff       ;Again, force the result to be positive
	clc
	adc #$01
+	asl A
	tay

	lda SquareTbl,X
	sec
	sbc SquareTbl,Y    ;Compute (a+y)^2-(a-y)^2
	pha
	lda SquareTbl+1,X
	sbc SquareTbl+1,Y
	tay
	pla
	rts

;This is a square table for the multiply routine
;Note that this macro is for WLA-DX, but can be adapted
;For most assemblers

SquareTbl
.def i = 0
.rept 128
	.dw i^2			;Create a square table with 128 word entries
	.redef i i+1
.endr
.ends
```

<!-- /item: programming__fast-signed-multiply -->

## HexToDecimal.8

<!-- source: NESdev Wiki:HexToDecimal.8 -->
<!-- item: programming__hextodecimal-8 -->

**分類:** プログラミング

### 書式

`HexToDecimal.8`

最終編集: 2014-09-11T04:13:15Z rev 3545。出典: https://www.nesdev.org/wiki/HexToDecimal.8

### 説明

Celius wrote 8-, 16-, and 24-bit binary to decimal converters. They work by storing the BCD version of 1, 2, 4, 8, 16, ..., 32768, adding them all up digit-wise, and performing the carry through big lookup tables.

```
HexToDecimal.8:
;Given: Hex value in Hex0
;Returns decimal value in DecOnes, DecTens, and DecHundreds.

	lda #$00
	sta DecOnes
	sta DecTens
	sta DecHundreds

	lda Hex0
	and #$0F
	tax
	lda HexDigit00Table,x
	sta DecOnes
	lda HexDigit01Table,x
	sta DecTens

	lda Hex0
	lsr a
	lsr a
	lsr a
	lsr a
	tax
	lda HexDigit10Table,x
	clc
	adc DecOnes
	sta DecOnes
	lda HexDigit11Table,x
	adc DecTens
	sta DecTens
	lda HexDigit12Table,x
	sta DecHundreds

	clc
	ldx DecOnes
	lda DecimalSumsLow,x
	sta DecOnes
	

	lda DecimalSumsHigh,x
	adc DecTens
	tax
	lda DecimalSumsLow,x
	sta DecTens

	lda DecimalSumsHigh,x
	adc DecHundreds
	tax
	lda DecimalSumsLow,x
	sta DecHundreds			;118

	rts

HexToDecimal.16:
;Given: Hex value in Hex0 and Hex1.
;Returns decimal value in DecOnes, DecTens, DecHundreds, DecThousands, DecTenThousands.

	lda #$00
	sta DecOnes
	sta DecTens
	sta DecHundreds
	sta DecThousands
	sta DecTenThousands

	lda Hex0
	and #$0F
	tax
	lda HexDigit00Table,x
	sta DecOnes
	lda HexDigit01Table,x
	sta DecTens

	lda Hex0
	lsr a
	lsr a
	lsr a
	lsr a
	tax
	lda HexDigit10Table,x
	clc
	adc DecOnes
	sta DecOnes
	lda HexDigit11Table,x
	adc DecTens
	sta DecTens
	lda HexDigit12Table,x
	sta DecHundreds

	lda Hex1
	and #$0F
	tax
	lda HexDigit20Table,x
	clc
	adc DecOnes
	sta DecOnes
	lda HexDigit21Table,x
	adc DecTens
	sta DecTens
	lda HexDigit22Table,x
	adc DecHundreds
	sta DecHundreds
	lda HexDigit23Table,x
	sta DecThousands

	lda Hex1
	lsr a
	lsr a
	lsr a
	lsr a
	tax
	clc
	lda HexDigit30Table,x
	adc DecOnes
	sta DecOnes
	lda HexDigit31Table,x
	adc DecTens
	sta DecTens
	lda HexDigit32Table,x
	adc DecHundreds
	sta DecHundreds
	lda HexDigit33Table,x
	adc DecThousands
	sta DecThousands
	lda HexDigit34Table,x
	sta DecTenThousands

	clc
	ldx DecOnes
	lda DecimalSumsLow,x
	sta DecOnes
	

	lda DecimalSumsHigh,x
	adc DecTens
	tax
	lda DecimalSumsLow,x
	sta DecTens

	lda DecimalSumsHigh,x
	adc DecHundreds
	tax
	lda DecimalSumsLow,x
	sta DecHundreds

	lda DecimalSumsHigh,x
	adc DecThousands
	tax
	lda DecimalSumsLow,x
	sta DecThousands

	lda DecimalSumsHigh,x
	adc DecTenThousands
	tax
	lda DecimalSumsLow,x
	sta DecTenThousands			;263

	rts

HexToDecimal.24:
;Given hex value in Hex0, Hex1, and Hex2
;Returns decimal value in DecOnes, DecTens, DecHundreds, DecThousands, DecTenThousands, DecHundredThousands, DecMillions,
;and DecTenMillions.

	lda #$00
	sta DecOnes
	sta DecTens
	sta DecHundreds
	sta DecThousands
	sta DecTenThousands
	sta DecHundredThousands
	sta DecMillions
	sta DecTenMillions
	

	lda Hex0
	and #$0F
	tax
	lda HexDigit00Table,x
	sta DecOnes
	lda HexDigit01Table,x
	sta DecTens

	lda Hex0
	lsr a
	lsr a
	lsr a
	lsr a
	tax
	lda HexDigit10Table,x
	clc
	adc DecOnes
	sta DecOnes
	lda HexDigit11Table,x
	adc DecTens
	sta DecTens
	lda HexDigit12Table,x
	sta DecHundreds

	lda Hex1
	and #$0F
	tax
	lda HexDigit20Table,x
	clc
	adc DecOnes
	sta DecOnes
	lda HexDigit21Table,x
	adc DecTens
	sta DecTens
	lda HexDigit22Table,x
	adc DecHundreds
	sta DecHundreds
	lda HexDigit23Table,x
	sta DecThousands

	lda Hex1
	lsr a
	lsr a
	lsr a
	lsr a
	tax
	clc
	lda HexDigit30Table,x
	adc DecOnes
	sta DecOnes
	lda HexDigit31Table,x
	adc DecTens
	sta DecTens
	lda HexDigit32Table,x
	adc DecHundreds
	sta DecHundreds
	lda HexDigit33Table,x
	adc DecThousands
	sta DecThousands
	lda HexDigit34Table,x
	sta DecTenThousands

	lda Hex2
	and #$0F
	tax
	clc
	lda HexDigit40Table,x
	adc DecOnes
	sta DecOnes
	lda HexDigit41Table,x
	adc DecTens
	sta DecTens
	lda HexDigit42Table,x
	adc DecHundreds
	sta DecHundreds
	lda HexDigit43Table,x
	adc DecThousands
	sta DecThousands
	lda HexDigit44Table,x
	adc DecTenThousands
	sta DecTenThousands
	lda HexDigit45Table,x
	sta DecHundredThousands

	lda Hex2
	lsr a
	lsr a
	lsr a
	lsr a
	tax
	clc
	lda HexDigit50Table,x
	adc DecOnes
	sta DecOnes
	lda HexDigit51Table,x
	adc DecTens
	sta DecTens
	lda HexDigit52Table,x
	adc DecHundreds
	sta DecHundreds
	lda HexDigit53Table,x
	adc DecThousands
	sta DecThousands
	lda HexDigit54Table,x
	adc DecTenThousands
	sta DecTenThousands
	lda HexDigit55Table,x
	adc DecHundredThousands
	sta DecHundredThousands
	lda HexDigit56Table,x
	sta DecMillions
	lda HexDigit57Table,x
	sta DecTenMillions

	clc
	ldx DecOnes
	lda DecimalSumsLow,x
	sta DecOnes
	

	lda DecimalSumsHigh,x
	adc DecTens
	tax
	lda DecimalSumsLow,x
	sta DecTens

	lda DecimalSumsHigh,x
	adc DecHundreds
	tax
	lda DecimalSumsLow,x
	sta DecHundreds

	lda DecimalSumsHigh,x
	adc DecThousands
	tax
	lda DecimalSumsLow,x
	sta DecThousands

	lda DecimalSumsHigh,x
	adc DecTenThousands
	tax
	lda DecimalSumsLow,x
	sta DecTenThousands

	lda DecimalSumsHigh,x
	adc DecHundredThousands
	tax
	lda DecimalSumsLow,x
	sta DecHundredThousands

	lda DecimalSumsHigh,x
	adc DecMillions
	tax
	lda DecimalSumsLow,x
	sta DecMillions

	lda DecimalSumsHigh,x
	adc DecTenMillions
	tax
	lda DecimalSumsLow,x
	sta DecTenMillions

								;475

	rts

;************ Pre-Converted Hex to Decimal Tables *************

;******

;1 byte
HexDigit32Table:
	.db $0

HexDigit00Table:
HexDigit56Table:
DecimalSumsLow:
;55 bytes
	.db $0,$1,$2,$3,$4,$5,$6,$7,$8,$9,$0,$1,$2,$3,$4,$5
	.db $6,$7,$8,$9,$0,$1,$2,$3,$4,$5,$6,$7,$8,$9,$0,$1
	.db $2,$3,$4,$5,$6,$7,$8,$9,$0,$1,$2,$3,$4,$5,$6,$7
	.db $8,$9,$0,$1,$2,$3,$4

HexDigit01Table:
HexDigit57Table:
DecimalSumsHigh:
;55 bytes
	.db $0,$0,$0,$0,$0,$0,$0,$0,$0,$0,$1,$1,$1,$1,$1,$1
	.db $1,$1,$1,$1,$2,$2,$2,$2,$2,$2,$2,$2,$2,$2,$3,$3
	.db $3,$3,$3,$3,$3,$3,$3,$3,$4,$4,$4,$4,$4,$4,$4,$4
	.db $4,$4,$5,$5,$5,$5,$5

;111 bytes
;******
HexDigit50Table:
HexDigit40Table:
HexDigit30Table:
HexDigit20Table:
HexDigit10Table:
	.db $0,$6,$2,$8,$4,$0,$6,$2,$8,$4,$0,$6,$2,$8,$4,$0

HexDigit11Table:
	.db $0,$1,$3,$4,$6,$8,$9,$1,$2,$4,$6,$7,$9,$0,$2,$4

HexDigit12Table:
	.db $0,$0,$0,$0,$0,$0,$0,$1,$1,$1,$1,$1,$1,$2,$2,$2
;******
HexDigit21Table:
	.db $0,$5,$1,$6,$2,$8,$3,$9,$4,$0,$6,$1,$7,$2,$8,$4

HexDigit22Table:
	.db $0,$2,$5,$7,$0,$2,$5,$7,$0,$3,$5,$8,$0,$3,$5,$8

HexDigit23Table:
	.db $0,$0,$0,$0,$1,$1,$1,$1,$2,$2,$2,$2,$3,$3,$3,$3
;******
HexDigit31Table:
	.db $0,$9,$9,$8,$8,$8,$7,$7,$6,$6,$6,$5,$5,$4,$4,$4

HexDigit33Table:
	.db $0,$4,$8,$2,$6,$0,$4,$8,$2,$6,$0,$5,$9,$3,$7,$1

HexDigit34Table:
	.db $0,$0,$0,$1,$1,$2,$2,$2,$3,$3,$4,$4,$4,$5,$5,$6

;******
HexDigit41Table:
	.db $0,$3,$7,$0,$4,$8,$1,$5,$8,$2,$6,$9,$3,$6,$0,$4

HexDigit42Table:
	.db $0,$5,$0,$6,$1,$6,$2,$7,$2,$8,$3,$8,$4,$9,$5,$0

HexDigit43Table:
	.db $0,$5,$1,$6,$2,$7,$3,$8,$4,$9,$5,$0,$6,$1,$7,$3

HexDigit44Table:
	.db $0,$6,$3,$9,$6,$2,$9,$5,$2,$8,$5,$2,$8,$5,$1,$8

HexDigit45Table:
	.db $0,$0,$1,$1,$2,$3,$3,$4,$5,$5,$6,$7,$7,$8,$9,$9
;******
HexDigit51Table:
	.db $0,$7,$5,$2,$0,$8,$5,$3,$0,$8,$6,$3,$1,$8,$6,$4

HexDigit52Table:
	.db $0,$5,$1,$7,$3,$8,$4,$0,$6,$1,$7,$3,$9,$4,$0,$6

HexDigit53Table:
	.db $0,$8,$7,$5,$4,$2,$1,$0,$8,$7,$5,$4,$2,$1,$0,$8

HexDigit54Table:
	.db $0,$4,$9,$4,$9,$4,$9,$4,$8,$3,$8,$3,$8,$3,$8,$2

HexDigit55Table:
	.db $0,$0,$0,$1,$1,$2,$2,$3,$3,$4,$4,$5,$5,$6,$6,$7
```

<!-- /item: programming__hextodecimal-8 -->

## Init code

<!-- source: NESdev Wiki:Init code -->
<!-- item: programming__init-code -->

**分類:** プログラミング

### 書式

`Init code`

最終編集: 2025-10-31T03:13:28Z rev 23208。出典: https://www.nesdev.org/wiki/Init_code

### 説明

When the NES is powered on or reset, the program should do the following within a fixed bank:

- Set IRQ ignore bit (not strictly necessary as the 6502 sets this flag on all interrupts, including RESET, but it allows program code to simulate a reset by `JMP ($FFFC)`)
- Disable decimal mode (not strictly necessary as the 2A03 has no decimal mode, but it maintains compatibility with generic 6502 debuggers)
- Disable [PPU](https://www.nesdev.org/wiki/PPU) NMIs and rendering (in case the program is running on a Famicom or a top-loading NES, where pressing the Reset button does **not** reset the PPU to its [power up state](https://www.nesdev.org/wiki/PPU_power_up_state))
- Disable [IRQs](https://www.nesdev.org/wiki/IRQ) generated by the [APU Frame Counter](https://www.nesdev.org/wiki/APU_Frame_Counter) (**enabled at power-up**) and [APU DMC](https://www.nesdev.org/wiki/APU_DMC) [[1]](http://forums.nesdev.org/viewtopic.php?p=22538#p22538)
- Initialize [stack pointer](https://www.nesdev.org/wiki/Stack) to start at $01ff
- Initialize the mapper (if any)

The init code after this point may be placed either in the fixed bank or in a separate bank using a bankswitch followed by a `JMP`:

- Set all RAM that your program uses to a known state. This often involves clearing internal RAM (@ $0000-$07FF) (and PRG RAM if needed (@ $6000-$7FFF)), except that which is intended to survive a reset (such as high scores). However, you don't need to set up an area of RAM that only one part of a program uses; you can set that in the same part where it's used, and in many cases, you'll need to set it up multiple times as part of the program is run multiple times.
- Wait at least 30,000 cycles (in case the program is running on a front-loading NES - see [PPU power up state](https://www.nesdev.org/wiki/PPU_power_up_state)) before reading or writing registers $2000, $2001, $2005, or $2006. This is commonly done by waiting for the PPU to signal the start of vertical blank twice through $2002.

Some mappers have no fixed bank because they switch all 32 KB of PRG at a time. These include [AxROM](https://www.nesdev.org/wiki/AxROM), [BxROM](https://www.nesdev.org/wiki/INES_Mapper_034), [GxROM](https://www.nesdev.org/wiki/GxROM), and some configurations of [MMC1](https://www.nesdev.org/wiki/MMC1). You'll have to put the interrupt vectors and the code up to the end of the `JMP` in a separate section that is duplicated in each bank. Often, the 256-byte page $FF00-$FFFF contains the vectors, the start of the init code, and a "trampoline" for jumps from code in one bank to code in another.

Sample implementation:

```
reset:
    sei        ; ignore IRQs
    cld        ; disable decimal mode
    ldx #$40
    stx $4017  ; disable APU frame IRQ
    ldx #$ff
    txs        ; set stack pointer to $01ff
    inx        ; now X = 0
    stx $2000  ; disable NMI
    stx $2001  ; disable rendering
    stx $4010  ; disable DMC IRQs

    ; Optional (omitted):
    ; Set up mapper and jmp to further init code here.

    ; The vblank flag is in an unknown state after reset,
    ; so it is cleared here to make sure that @vblankwait1
    ; does not exit immediately.
    bit $2002

    ; First of two waits for vertical blank to make sure that the
    ; PPU has stabilized
@vblankwait1:
    bit $2002
    bpl @vblankwait1

    ; We now have about 30,000 cycles to burn before the PPU stabilizes.
    ; One thing we can do with this time is put RAM in a known state.
    ; Here we fill it with $00, which matches what (say) a C compiler
    ; expects for BSS. Since we haven't modified the X register since
    ; the earlier code above, it's still set to 0, so we can just
    ; transfer it to the Accumulator and save a byte
    txa
@clrmem:
    sta $00,x
    sta $100,x
    sta $200,x
    sta $300,x
    sta $400,x
    sta $500,x
    sta $600,x
    sta $700,x
    inx
    bne @clrmem

    ; Other things you can do between vblank waits are set up audio
    ; or set up other mapper registers.

@vblankwait2:
    bit $2002
    bpl @vblankwait2
```

At this point, the program can fill the [nametables](https://www.nesdev.org/wiki/PPU_nametables), fill the [pattern tables](https://www.nesdev.org/wiki/PPU_pattern_tables) (if the board uses CHR RAM), fill the [palette](https://www.nesdev.org/wiki/PPU_palettes), and start displaying things.

Notes on the **clrmem** loop:

- One of the pages of RAM will normally be reserved for an [OAM buffer](https://www.nesdev.org/wiki/PPU_OAM) (often $200-$2FF), and values of $00 will place all sprites in the top left corner. We may wish to initialize this page separately with $FF or some other suitable value to start with all sprites offscreen.
- If it is desired that some RAM state will persist across reset, we would also need to find some way to prevent clearing the persistent portion here.

#### See also

- [APU basics](https://www.nesdev.org/wiki/APU_basics) covers how to initialize the APU

<!-- /item: programming__init-code -->

## Level compression

<!-- source: NESdev Wiki:Level compression -->
<!-- item: programming__level-compression -->

**分類:** プログラミング

### 書式

`Level compression`

最終編集: 2023-10-09T22:03:03Z rev 21340。出典: https://www.nesdev.org/wiki/Level_compression

### 説明

**Level compression** refers to techniques that allow fitting more level data into a smaller space. Levels may easily reach several kilobytes of space uncompressed, and with the cartridge size constraints of an NES game, this is most likely unacceptable. These are some general techniques for NES-friendly level compression, and it is often possible to use multiple ones in the same game.

#### Object based

Object compression represents levels as a series of commands that represent individual elements of the level. Each "Object" generally consists of an object type, an X and Y position within the level, and a width and a height, where some of these may be implied by the type of object.

##### Two-byte

Mario series games tend to use the object level compression technique. There are many ways to go about storing the information for objects. Super Mario Bros 1 in particular (and the homebrew game [Double Action Blaster Guys](https://www.nesdev.org/w/index.php?title=Double_Action_Blaster_Guys&action=edit&redlink=1)) store a "Length" within the object type, where a given range of values refer to the same object at different sizes. This tends to lead to a format like the following:

```
nttttttt xxxxyyyy
|||||||| ||||++++- Y position within a screen
|||||||| ++++----- X position within a screen
|+++++++---------- Object type
+----------------- Next screen flag, moves to encoding the next screen if 1
```

In this scheme, an object's width or height may be the bottom 3 or 4 bits of the Object Type, and some objects that do not need a size (doors, question mark blocks containing powerups) do not need a length.

##### Three-byte

For later games, widths and heights are usually given their own dedicated bits. A typical Super Mario World object looks like the following:

```
nBByyyyy bbbbxxxx hhhhwwww
|||||||| |||||||| ||||++++- Width
|||||||| |||||||| ++++----- Height
|||||||| ||||++++---------- X position within a screen
|++|||||-++++-------------- Object type
|  +++++------------------- Y position within a screen
+-------------------------- Next screen flag, moves to encoding the next screen if 1
```

Super Mario World dedicates another bit to the level's Y position, as non-vertical levels are two screens tall.

##### Alternatives to next-screen bit

While Mario games typically use "Next screen" bits in their objects, there are ways around it that free up another bit per-object to be used for another purpose, such as the object type.

Each level in [President](https://www.nesdev.org/wiki/User:Tepples/President) contains a list of how many bytes of information each screen contains, with the engine knowing to move to the next screen once the end is reached. This also makes it easier to move backwards through the level data, by allowing the game to easily get to the previous screen's information.

[Nova the Squirrel](https://www.nesdev.org/wiki/User:NovaSquirrel/Nova_the_Squirrel) makes X positions relative, with each object moving forward 0 to 15 metatiles before performing the command.

Games that don't scroll (like single-screen arcade games with multiple levels) also have no use for a next-screen bit.

##### Single-byte Clusters

For objects that only need an X and Y position and no size information (such as coins), a group of them can be stored with only one byte per object, like so:

```
rxxxyyyy
||||++++- Y position (0-15), absolute
|+++----- X position (0-7), relative to the previous object
+-------- Repeat; if 1, this command is followed by another of this type
```

The "repeat" bit could be replaced with another X or Y bit, but that would require a byte to be used up for the length of the group.

##### Meta commands

With the level effectively made up of a series of commands, it is easy to include signals in the level format that do things other than encode level tiles alongside the actual level objects. For example, Super Mario Bros 1 has a set of commands (encoded as objects with high Y positions) that set pointers for pipe destinations and enable various backgrounds.

#### Reducing the grid size

One technique for reducing the amount of space the level takes up is to reduce the width and/or height of the level grid that needs to be stored. This is accomplished by making the chunks that the level is composed of larger, so that one byte encodes more space.

##### Vertical columns

In this scheme, the game stores a list of predefined columns of blocks. Through this method, the level is reduced down to a one dimensional array.

The *Legend of Zelda* is one game that stores its map data as a series of vertical columns. *Super Mario Bros 1* has a library of vertical column "templates" that it can then place other blocks on top of.

##### Metametatiles

Vertical columns may not provide the flexibility needed for games, so another option is to make the level out of chunks that have a width as well as a height. If the level is composed of 32x32 tiles rather than 16x16 ones, the game only needs to store 25% as much information, plus the dictionary to turn larger metatiles into smaller ones.

*Mega Man* games that split their maps into 32x32 metametatiles (megatiles?), composed of four 16x16 metatiles. *Blaster Master* and *Full Quiet* go even further, using 64x64 chunks that are then composed of 32x32 metametatiles, that are then in turn composed of 16x16 metatiles. Several other Sunsoft games have 256x256 as their largest chunk size.) *Sonic the Hedgehog 2* uses 128x128 metatiles composed of 16x16 metatiles. Another benefit of 32x32 metametatiles in games that don't scroll vertically is that this is the same size that an attribute table byte covers, so you can store premade color information that is ready to be copied directly into the attribute table.

##### Symmetry

*Micro Mages* uses [vertical symmetry](https://youtu.be/ZWQ0591PAxM?t=468) as well as metametatiles, reducing the amount of data required for each 256x32 level chunk down to just four bytes. To compensate for the blandness that symmetry could cause, the most significant bit of each metametatile ID encodes an amount to shift the row horizontally.

A horizontally scrolling game could use horizontal symmetry instead, with vertical shifting.

#### Compressed tilemaps

Another option for level compression is to just start with the final, complete map of the level and use compression algorithms such as run-length encoding, or more advanced options like the LZ77 family.

Kirby's Adventure's levels are stored this way. This method allows complete flexibility with placing metatiles completely freely (allowing for things like Kirby's complicated backgrounds), but might not compress as well as other methods.

Another important advantage is that a specialized map editor is not required, and something like [Tiled](https://www.mapeditor.org/) can be used alongside a simple script to convert and compress the output from it.

##### Flipped/Rotated

Some types of compression can benefit from storing the level flipped or rotated, and then fixing it before play. For example, for compression based around horizontal runs, a level with many vertical lines could be stored rotated to change the vertical lines into horizontal ones.

##### Boustrophedon

Having one row go left-to-right, then having the next row go right-to-left, alternating back and forth. Improves compression on areas of the same tile that touch the edge of the map, allowing the data to be encoded with fewer runs.

#### Other techniques

##### Repeating backgrounds

Super Mario Bros has a set of backgrounds that get placed onto each screen before tiles get placed on top of it. With the repeating backgrounds, the game can have a background without needing to specify where each cloud or other element goes.

##### Post-processing

This technique can reduce the amount of effort that goes into level creation alongside just making the level smaller. Modern game development has a concept that's sometimes referred to as *auto-tiling* where a map tile chooses its appearance based on its value as well as the values of the surrounding cells. This means the level designer does not need to manually place down edges, corners, and other details, nor does the map need to spend bytes on encoding them.

A disadvantage is that it takes some control away from the level designer unless a way to override the auto-tiling is provided, and edges might be desired in more places than just the outsides of contiguous shapes. Also, if the entire level is stored in PRG RAM and the post-processing is run over the entire level after decompression, this also results in the player waiting longer before a level starts, so care should be taken to ensure it is fast.

*Nova the Squirrel* is one example game that does this, automatically adding edges/corners to ground tiles, surfaces to water, bottom parts of doors, and other changes.

*Haunted: Halloween '85* and its sequel *The Curse of Possum Hollow* use vertical RLE modified with a Markov chain algorithm, which interprets a "run" as a mapping from each tile to the most common tile below it.

#### External links

[Super Mario World level format](http://smwspeedruns.com/index.php/Level_Data_Format)

[Map Decoding in President](http://pineight.com/mw/index.php?title=Map_decoding_in_President)

<!-- /item: programming__level-compression -->

## Multiplication by a constant integer

<!-- source: NESdev Wiki:Multiplication by a constant integer -->
<!-- item: programming__multiplication-by-a-constant-integer -->

**分類:** プログラミング

### 書式

`Multiplication by a constant integer`

最終編集: 2026-07-13T22:01:29Z rev 24036。出典: https://www.nesdev.org/wiki/Multiplication_by_a_constant_integer

### 説明

#### Multiply by a power of two

In binary arithmetic, multiply by 2^n is equivalent to shifting left n times (technically this is true even if n is negative). For this reason, it is recommended that you design your NES project in a way that takes advantage of this fact.

For signed numbers tough, its required you save the sign first, and restore it at the end, and this will be true for all multiplications discussed in this article, which focuses on unsigned numbers.

#### Muliply by a constant

When you want to multiply 2 numbers, if one of them is constant, it is possible take advantage of this to optimize code (as opposed to use the general purpose [multiplication by 2 variables](https://www.nesdev.org/wiki/8-bit_Multiply)).

First thing is to decompose the constant number into sum-of-power-of-two (i.e. write it in binary form). Take the variable number, shift it and add the content of the original variable after a shift whenever the corresponding constant bit is set. For an example here I'll multiply by 13 = 0b1101

```
;Multiplication by 13
     lda Var      ;'1'
     asl A
     adc Var      ;'1'
     asl A        ;'0'
     asl A
     adc Var      ;'1'
```

Of course the result will only be correct if smaller than 8-bit in the above example (as it relies on the ASL A instruction to clear carry between ads), if you expect a larger number of bits you should use other variables such as in this example of a multiplication by 49 = 0b110001:

```
;Multiplication by 49
     lda #$00
     sta ResH     ;Init high bits of result
     lda Var      ;'1'
     asl A
     rol ResH
     adc Var      ;'1'
     asl A
     rol ResH     ;'0'
     asl A
     rol ResH     ;'0'
     asl A
     rol ResH     ;'0'
     asl A
     rol ResH
     adc Var      ;'1'
     ldy ResH
```

Note that multiplications of 2^n numbers can easily be seen as a particular case of the above.

#### Chain multiply by a variable

If you want to do an algorithm that does a really great number of multiplication by a variable, but that the value of the variable is constant for the whole algorithm, it can be faster to write a code that generate the above code in RAM and execute it that way instead of doing the slower variable x variable code.

<!-- /item: programming__multiplication-by-a-constant-integer -->

## NMI

<!-- source: NESdev Wiki:NMI -->
<!-- item: programming__nmi -->

**分類:** プログラミング

### 書式

`NMI`

最終編集: 2026-01-16T13:47:29Z rev 23420。出典: https://www.nesdev.org/wiki/NMI

### 説明

The [2A03](https://www.nesdev.org/wiki/2A03) and most other 6502 family CPUs are capable of processing a **non-maskable interrupt** (**NMI**). This calls a special NMI handler function after the current instruction ends.

The check for this is edge-sensitive, meaning that if other circuitry on the board pulls the [/NMI pin](https://www.nesdev.org/wiki/CPU_pinout) from high to low voltage, this sets a flip-flop in the CPU. When the CPU checks for interrupts and find that the flip-flop is set, it pushes the current state onto the stack and jumps to the NMI handler address at $FFFA-$FFFB.

"Non-maskable" means that no state inside the CPU can prevent the NMI from being processed as an interrupt. However, most boards that use a 6502 CPU's /NMI line allow the CPU to disable the generation of /NMI signals by writing to a memory-mapped I/O device. In the case of the NES, the /NMI line is connected to the NES PPU and is used to detect vertical blanking.

#### Operation

Two 1-bit registers inside the PPU control the generation of NMI signals. [Frame timing](https://www.nesdev.org/wiki/PPU_frame_timing) and accesses to the PPU's [PPUCTRL](https://www.nesdev.org/wiki/PPU_registers) and [PPUSTATUS](https://www.nesdev.org/wiki/PPU_registers) registers change these registers as follows, regardless of whether rendering is enabled:

1. Start of vertical blanking (scanline 241, dot 1): Set vblank_flag in PPU to true.
2. End of vertical blanking (scanline 261, dot 1): Set vblank_flag to false.
3. Read [PPUSTATUS](https://www.nesdev.org/wiki/PPU_registers): Return old status of vblank_flag in bit 7, then set vblank_flag to false.
4. Write to [PPUCTRL](https://www.nesdev.org/wiki/PPU_registers): Set NMI_output to the state of bit 7.

The PPU pulls /NMI low if and only if both vblank_flag and NMI_output are true. By toggling NMI_output ([PPUCTRL](https://www.nesdev.org/wiki/PPU_registers).7) during vertical blank without reading [PPUSTATUS](https://www.nesdev.org/wiki/PPU_registers), a program can cause /NMI to be pulled low multiple times, causing multiple NMIs to be generated.

When the CPU checks for an NMI and finds that the flip-flop is set, the CPU performs the following actions in order:

1. Push the return address high byte onto the stack.
2. Push the return address low byte onto the stack.
3. Push the processor status register onto the stack. Note that the [B flag](https://www.nesdev.org/wiki/Status_flags#The_B_flag) will be set to 0.
4. Read the NMI handler address from $FFFA-$FFFB.
5. Clear the NMI handler flip-flop.
6. Set the program counter to the address read, jumping to the NMI handler.

Generally, the NMI handler is expected to end with an [RTI](https://www.nesdev.org/wiki/Instruction_reference#RTI). This returns the stack and status flags to their original state, continuing CPU operation as it was before the interrupt.

#### Caveats

##### Old emulators

Some platforms, such as the Game Boy, keep a flag turned on through the whole vertical blanking interval. Some early emulators such as NESticle were developed under the assumption that [PPUSTATUS](https://www.nesdev.org/wiki/PPU_registers).7 worked the same way and thus do *not* turn off vblank_flag in line 3. Thus, some [defective homebrew programs](https://www.nesdev.org/wiki/Program_compatibility) developed in this era will wait for [PPUSTATUS](https://www.nesdev.org/wiki/PPU_registers).7 to become false and expect this to happen at the end of vblank. (The right way to wait for the end of vblank involves triggering a sprite 0 hit and waiting for *that* flag to become 0.) Some newer homebrew programs have been known to display a diagnostic message if an emulator incorrectly returns true on two consecutive reads of [PPUSTATUS](https://www.nesdev.org/wiki/PPU_registers).7.

##### Race condition

If 1 and 3 happen simultaneously, [PPUSTATUS](https://www.nesdev.org/wiki/PPU_registers) bit 7 is read as false, and vblank_flag is set to false anyway. This means that the NMI won't fire, and that the program will be unaware that the hardware is in VBLANK. This means that the following code that waits for vertical blank by spinning on [PPUSTATUS](https://www.nesdev.org/wiki/PPU_registers) bit 7 is likely to miss an occasional frame:

```
wait_status7:
    bit PPUSTATUS
    bpl wait_status7
    rts
```

Code like `wait_status7` is fine while your program is waiting for [the PPU to warm up](https://www.nesdev.org/wiki/PPU_power_up_state). But once the game is running, the most reliable way to wait for a vertical blank is to turn on NMI_output and then wait for the NMI handler to set a variable:

```
wait_nmi:
    lda retraces
@notYet:
    cmp retraces
    beq @notYet
    rts

nmi_handler:
    inc retraces
    rti
```

This handler works for simple cases, and in many cases, it is [the simplest thing that could possibly work](http://c2.com/xp/DoTheSimplestThingThatCouldPossiblyWork.html). But if your game code takes significantly longer than 24,000 cycles, such as if you have too many critters moving on the screen, it may take longer than one frame. Waiting for NMI in this way would miss an NMI that happens while other code is running. In some cases, this could cause a sprite 0-triggered scroll split to flicker (or worse). The next step up involves doing VRAM updates and sprite 0 waiting in a separate [NMI thread](https://www.nesdev.org/wiki/NMI_thread) that is guaranteed to run every frame.

Because Gradius puts its status bar at the bottom, it can't just spin on sprite 0 all the time. Instead, it counts the approximate time that each object handler takes and deliberately delays the remaining calculations to the next frame when it might otherwise come close to missing a sprite 0 hit. Games developed by [Micronics](https://en.wikipedia.org/wiki/Micronics) are likely to reduce a game's overall frame rate far below 60 frames per second to match the worst case of lag.

<!-- /item: programming__nmi -->

## Programming Basics

<!-- source: NESdev Wiki:Programming Basics -->
<!-- item: programming__programming-basics -->

**分類:** プログラミング

### 書式

`Programming Basics`

最終編集: 2026-03-13T17:32:06Z rev 23650。出典: https://www.nesdev.org/wiki/Programming_Basics

### 説明

NES runs on the [6502](https://en.wikipedia.org/wiki/MOS_Technology_6502) microprocessor, an 8-bit microprocessor with a 16-bit address bus. The 6502 has powered systems like Commodore 64, Apple II, Atari 2600 and Nintendo Entertainment System. The 6502 has different mnemonics than what some assembly programmers might be used to and some useful instructions like `mul` (used for multiplication) are not available in the 6502 and hence present the need to program them on our own.

#### Stack

*Main article: [Stack](https://www.nesdev.org/wiki/Stack)*

Stack is a data structure used to store data which is very simple and much faster than a heap-based memory structure. It runs by the principle of **last-in-first-out**, where any new data that is to be entered, is put at the top of the stack (pushing data to the stack) and when removing data from the stack (popping data from the stack), the data that was entered last (the data that is at the top) will be removed first.

#### Instructions and Opcodes

*Main article: [6502 instructions](https://www.nesdev.org/wiki/6502_instructions)*

##### Instructions

Instructions are actions that the processor performs. The 6502 has 56 of such instruction including instructions for operations such as addition, subtraction, AND, OR, ROR, etc. All the instructions are denoted by a 3-letter mnemonic and are then followed by their operands.

There are some instructions which perform operation on a specific register or need a specific register for its operation, such instructions contain the register mnemonic of the specific register in their instruction mnemonic only. For Example - `LDA` loads a byte of memory into the accumulator register denoted by `A`.

##### Opcodes

Opcodes (abbreviated from operation codes) are the part of instruction in machine language which specifies the operation to be performed by the processor. Operands are the data on which the operation is performed. The 6502 processor has a total of 256 possible opcodes, but only 151 were used originally, arranged into 56 instructions which the NES used.

#### Registers

The 6502 processor has six 8-bit registers, with the exception of the Program Counter, which is 16-bit. The registers are as follows:

1. Accumulator(A) - The accumulator can read and write to memory. It is used to store arithmetic and logic results such as addition and subtraction.
2. X Index(X) - The x index is can read and write to memory. It is used primarily as a counter in loops, or for addressing memory, but can also temporarily store data like the accumulator.
3. Y Index(Y) - Much like the x index, however they are not completely interchangeable. Some operations are only available for each register.
4. Flag(P) - The register holds value of 7 different flags which can only have a value of 0 or 1 and hence can be represented in a single register. The bits represent the status of the processor.
5. Stack Pointer(SP) - The stack pointer hold the address to the current location on the [Stack](https://www.nesdev.org/wiki/Stack). The stack is a way to store data by pushing or popping data to and from a section of memory.
6. Program Counter(PC) - This is a 16-bit register unlike other registers which are only 8-bit in length, it indicates where the processor is in the program sequence.

#### Math Operations

The 6502 processor only has instruction for addition and subtraction, it unfortunately doesn't have an instruction for multiplication or division and hence puts the need to implement them on our own.

##### Simple operations

1. Addition: The 6502 processor has the instruction `ADC` for addition. It adds the value of an 8-bit number to the accumulator along with the carry bit.
2. Subtraction: The `SBC` instruction is used to subtract a value to the accumulator together with the `NOT` of the carry bit.

##### Complex operations

###### Multiplication

As multiplication is repeated addition, one can implement a simple loop to add the value of multiplicand (the quantity to be multiplied) to itself times the value of multiplier (the value multiplicand is to be multiplied with). This is a valid approach but a more efficient solution would be to use left shifts and additions which can significantly reduce the number of operations.

The following routine multiplies two unsigned 16-bit numbers, and returns an unsigned 32-bit value.

```
mulplr	= $c0		; ZP location = $c0
partial	= mulplr+2	; ZP location = $c2
mulcnd	= partial+2	; ZP location = $c4

_usmul:
  pha
  tya
  pha

_usmul_1:
  ldy #$10	; Setup for 16-bit multiply
_usmul_2:
  lda mulplr	; Is low order bit set?
  lsr a
  bcc _usmul_4

  clc		; Low order bit set -- add mulcnd to partial product
  lda partial
  adc mulcnd
  sta partial
  lda partial+1
  adc mulcnd+1
  sta partial+1
;
; Shift result into mulplr and get the next bit of the multiplier into the low order bit of mulplr.
;
_usmul_4:
  ror partial+1
  ror partial
  ror mulplr+1
  ror mulplr
  dey
  bne _usmul_2
  pla
  tay
  pla
  rts
```

Here's an example of the above _usmul routine in action, which multiplies 340*268:

```
  lda #<340	; Low byte of 16-bit decimal value 340  (value: $54)
  sta mulplr
  lda #>340	; High byte of 16-bit decimal value 340 (value: $01) (makes $0154)
  sta mulplr+1
  lda #<268	; Low byte of 16-bit decimal value 268  (value: $0C)
  sta mulcnd
  lda #>268	; High byte of 16-bit decimal value 268 (value: $01) (makes $010C)
  sta mulcnd+1
  lda #0		; Must be set to zero (0)!
  sta partial
  sta partial+1
  jsr _usmul	; Perform multiplication
;
; RESULTS
;    mulplr    = Low byte of lower word  (bits 0 through 7)
;    mulplr+1  = High byte of lower word (bits 8 through 15)
;    partial   = Low byte of upper word  (bits 16 through 23)
;    partial+1 = High byte of upper word (bits 24 through 31)
;
```

<!-- /item: programming__programming-basics -->

## Programming MMC1

<!-- source: NESdev Wiki:Programming MMC1 -->
<!-- item: programming__programming-mmc1 -->

**分類:** プログラミング

### 書式

`Programming MMC1`

最終編集: 2025-05-17T04:32:33Z rev 22664。出典: https://www.nesdev.org/wiki/Programming_MMC1

### 説明

[MMC1](https://www.nesdev.org/wiki/MMC1) was Nintendo's first ASIC mapper for the NES.

#### Quick setup for UNROM style

If you are using the [SGROM](https://www.nesdev.org/wiki/MMC1) or [SNROM](https://www.nesdev.org/wiki/MMC1) board to provide an environment similar to [UNROM](https://www.nesdev.org/wiki/Programming_UNROM), with 8 KB of CHR RAM, a fixed PRG ROM bank at $C000, and a 16 KB switchable PRG ROM bank at $8000, do this in your init code after the mapper has been reset:

```
  lda #$0E   ; vertical mirroring, fixed $C000, 8 KB CHR pages
  sta $8000  ; (use $0F instead for horizontal mirroring)
  lsr a
  sta $8000
  lsr a
  sta $8000
  lsr a
  sta $8000
  lsr a
  sta $8000
```

Games that use CHR RAM switch to another PRG bank before they [copy tile data into CHR RAM](https://www.nesdev.org/wiki/CHR_ROM_vs._CHR_RAM#Switching_to_CHR_RAM).

#### PRG banks

Some revisions of the MMC1 IC might power up in a mode other than fixed-$C000, requiring that the vectors and the start of the [init code](https://www.nesdev.org/wiki/Init_code) be placed in all banks, much as in [BxROM](https://www.nesdev.org/wiki/INES_Mapper_034) or [AxROM](https://www.nesdev.org/wiki/AxROM) or [GxROM](https://www.nesdev.org/wiki/GxROM). Other revisions guarantee that the fixed bank is loaded at power on. To make sure your code works on all MMC1 revisions, put the following code in the last 16 bytes of each 16384 byte bank. (*Barbie* uses almost identical code.)

```
reset_stub:
  sei
  ldx #$FF
  txs        ; set the stack pointer
  stx $8000  ; reset the mapper
  jmp reset  ; must be in $C000-$FFED
  .addr nmiHandler, reset_stub, irqHandler
```

Then to switch PRG ROM banks, load the bank number (0-15) into A and call this subroutine:

```
mmc1_load_prg_bank:
  sta $E000
  lsr a
  sta $E000
  lsr a
  sta $E000
  lsr a
  sta $E000
  lsr a
  sta $E000
  rts
```

#### Interrupts

If an NMI or IRQ can interrupt a series of writes, it is not easy to know what state the serial register was in before the interruption.

One technique for coping with this problem involves using a flag variable to indicate that a serial write should be retried<sup>[[1]](https://www.nesdev.org/wiki/Programming_MMC1#cite_note-1)</sup>:

1. The normal serial write routine should have an "interrupted" flag:
  - Clear the flag before beginning the series of writes.
  - When completed, check the flag. If an interrupt is indicated, reset the serial register, clear the interrupted flag and begin the serial writes again.
2. If the NMI or IRQ needs to switch banks, it should reset the serial register and set the "interrupted" flag to indicate that it has done this.

Another technique involves saving the bank number and resetting the mapper before every bankswitch to guarantee the correct bank is switched in after an interrupt. However, this forces the mode to be fixed-$C000<sup>[[2]](https://www.nesdev.org/wiki/Programming_MMC1#cite_note-2)</sup>:

1. The normal serial write routine should save the current bank number and reset the mapper before writing to the shift register.
2. The interrupt handler should do one of the following:
  - A. Save the current bank number on entry. Restore the current bank number, bankswitch, then reset the mapper before exiting.
  - B. If interrupts are guaranteed to never be nested, it can bankswitch without saving the bank number (but still resetting the mapper). Load the current bank number and bankswitch before exiting.

#### See also

- [MMC1](https://www.nesdev.org/wiki/MMC1) technical reference

#### References

1. [↑](https://www.nesdev.org/wiki/Programming_MMC1#cite_ref-1) [forum post](https://forums.nesdev.org/viewtopic.php?p=132577#p132577): thefox describes MMC1 interrupt technique used in STREEMERZ
2. [↑](https://www.nesdev.org/wiki/Programming_MMC1#cite_ref-2) [forum post](https://forums.nesdev.org/viewtopic.php?t=25500): foobles' thread-safe MMC1 bankswap without checks

#### External links

- [SNROM project template](https://github.com/pinobatch/snrom-template) by Damian Yerrick on GitHub

<!-- /item: programming__programming-mmc1 -->

## Programming MMC3

<!-- source: NESdev Wiki:Programming MMC3 -->
<!-- item: programming__programming-mmc3 -->

**分類:** プログラミング

### 書式

`Programming MMC3`

最終編集: 2026-10-26T03:27:22Z rev 24522。出典: https://www.nesdev.org/wiki/Programming_MMC3

### 説明

| ［画像: [File:画像](https://www.nesdev.org/wiki/File:%E7%94%BB%E5%83%8F)] | This is a **work-in-progress** programming guide. |
|---|---|

The **[MMC3](https://www.nesdev.org/wiki/MMC3)** was Nintendo's third ASIC mapper for the NES. It features scanline [IRQs](https://www.nesdev.org/wiki/IRQ), fine-grained PRG/CHR bankswitching, [nametable arrangement](https://www.nesdev.org/wiki/Mirroring#Nametable_Mirroring) switching, and optional PRG-RAM support. The trade-off between its feature set and complexity/cost (especially in comparison to the [MMC5](https://www.nesdev.org/wiki/MMC5)) made it a popular choice for games released late into the commercial era. It is still a popular choice for modern homebrew development due to abundant documentation and after-market reproductions.

#### NES 2.0 header

TODO:

- Example header
- Oversize definition?

#### Init code

Appropriate [init code](https://www.nesdev.org/wiki/Init_code) and [interrupt](https://www.nesdev.org/wiki/CPU_interrupts) vectors/handlers must be located in the MMC3's fixed bank at $E000-$FFFF. The following should be initialized for the MMC3:

- Scanline IRQ disable ($E000 write) and counter state (see section below)
- Nametable arrangement ($A000 write), prior to initialising [nametables](https://www.nesdev.org/wiki/PPU_nametables)
- PRG-ROM bank mode and CHR A12 inversion ($8000 write)
  - This should either be saved to a mirror variable at runtime, or set as a constant at build-time.
- PRG-RAM protection ($A001 write) and PRG-RAM contents ($6000-$7FFF)
  - Some emulators may ignore the protection state due to an [iNES mapper conflation with MMC6](https://www.nesdev.org/wiki/MMC3#iNES_Mapper_004_and_MMC6). Set the [NES 2.0 submapper](https://www.nesdev.org/wiki/NES_2.0_submappers#004:_MMC3) to correctly specify MMC3 behavior.
  - If the PRG-RAM is battery-backed, verifying data integrity before using it is recommended.

Afterwards, the game can initialize the bank registers and proceed with logic located outside of the fixed bank.

##### Scanline counter init

Commercial [MMC3](https://www.nesdev.org/wiki/MMC3) games contain code to manually clock the scanline counter in the reset handler (after [waiting for the PPU to warm up](https://www.nesdev.org/wiki/PPU_power_up_state#Best_practice)) and before exiting forced blanking (rendering disabled during bulk PPU transfers) by toggling PPU A12. This prevents undesirable behaviour caused by reloading the counter on consecutive scanlines.

This snippet is present verbatim in most commercial games:

```
  bit $2002
  lda #$10
  tax
@loop:
  sta $2006
  sta $2006
  eor #$10
  dex
  bne @loop
```

The following snippet does the minimum amount of toggles required, and uses a ring counter to reduce the code size and cycle count. A12 is set to 0, 1, 0, 1, 0.

```
  bit $2002
  lda #%00001010
@loop:
  sta $2006
  sta $2006
  asl a
  bcc @loop
```

This unrolled snippet does the minimum amount of toggles required (similar code appears in *Super Mario Bros. 3*):

```
  bit $2002
  lda #$00
  sta $2006
  sta $2006
  lda #$10
  sta $2006
  sta $2006
  lda #$00
  sta $2006
  sta $2006
  lda #$10
  sta $2006
  sta $2006
```

#### Bankswitch interface

Bankswitching on the MMC3 is accomplished by first specifying the desired destination register (and other mapper configurations) with a write to [$8000](https://www.nesdev.org/wiki/MMC3#Bank_select_($8000-$9FFE,_even)), then writing the desired data to $8001. Because multiple writes are required for each bankswitch operation, thread safety is a concern when [CPU interrupts](https://www.nesdev.org/wiki/CPU_interrupts) such as [IRQ](https://www.nesdev.org/wiki/IRQ) and [NMI](https://www.nesdev.org/wiki/PPU_registers#Vblank_NMI) occur between the two writes. (see similiar register-latch interfaces in [Sunsoft FME-7](https://www.nesdev.org/wiki/Sunsoft_FME-7) and AY-3-8910, or even worse in [MMC1](https://www.nesdev.org/wiki/Programming_MMC1#Interrupts)) If interrupt handlers need to perform bankswitching (mostly for CHR bankswitching, sometimes for audio routines/data), there should be a way to at the very least *restore* the $8000 register selection at the end of interrupts. If the interrupt handler also changes registers/banks used by the main thread, then those also need to be saved/restored like with [UNROM](https://www.nesdev.org/wiki/Programming_UNROM#Bankswitching), though it is often simpler to organize bank usage between threads to guarantee this never occurs.

For far-call interfaces (where a PRG bank is temporarily swapped in to call specific routines), the bankswitch and restore process can be simplified by including the bank number at a known location in each bank (e.g. `.bank` in CA65), pushing it to the stack before performing the far-call, and restoring the bank once it returns. (Effectively simulating the 65C816's `JSL`/`RTL` instructions)

##### Example code

Example bankswitch routine which tracks $8000 in a mirror variable ([shadow registers](https://www.sciencedirect.com/topics/computer-science/shadow-register)) for thread safety:

```
; Build-time constants for PRG & CHR banking modes
PRG_MODE = 1
CHR_A12 = 0

; The mapper is write-only; need to track its state separately
; (add mirror variables for bank numbers and save/restore as needed)
.segment "ZEROPAGE":
current_register: .res 1

.segment "CODE"
; A = bank register, Y = bank number
bankswitch_ay:
  ora #((CHR_A12 << 7) | (PRG_MODE << 6)) ; preserve the current mapper config (a mirror variable can also be used)
  sta current_register                    ; interrupt handlers should restore these values before returning
  sta $8000                               ; set register
  sty $8001                               ; write data
  rts
```

With this setup, switching banks works as follows:

```
  lda #$06 ; set register 6 (PRG)
  ldy #$0B ; to bank 11
  jsr bankswitch_ay
```

If separate subroutines are desired for switching specific registers/windows, constants can be used for the $8000 write:

```
; A = target bank number at $A000
bankswitch_prg1:
  pha
  lda #(7 | ((CHR_A12 << 7) | (PRG_MODE << 6)))
  sta current_register
  sta $8000
  pla
  sta $8001
  rts
```

If you switch banks during interrupt handlers (NMI/IRQ), do not write to `current_register`. Instead, write to $8000/$8001 directly and restore the main thread's banks along with the $8000 value before pulling registers and returning:

```
  lda current_register                    ; restore last written $8000 from main thread
  sta $8000
```

##### Banking modes

The MMC3 has 8 internal banking registers (labelled here as R0 through R7), and the banking modes determine how they map PRG and CHR banks.

###### PRG banking

The PRG ROM bank mode selects between the following:

- 0 = $8000-$9FFF swappable using R6, $C000-$DFFF fixed to second-last bank. Example use case: [UxROM](https://www.nesdev.org/wiki/UxROM)-style bankswitching for $8000-$BFFF.
- 1 = $C000-$DFFF swappable using R6, $8000-$9FFF fixed to second-last bank. Example use case: bankswitching [DPCM](https://www.nesdev.org/wiki/APU_DMC) samples in $C000-$DFFF.

| Banks | PRG Mode 0 | PRG Mode 1 |
|---|---|---|
| $8000-$9FFF | Swappable via R6 | Fixed to the second-last bank |
| $A000-$BFFF | Swappable via R7 |  |
| $C000-$DFFF | Fixed to the second-last bank | Swappable via R6 |
| $E000-$FFFF | Fixed to the last bank |  |

Or in other terms, flipping the PRG ROM bank mode swaps around the banks mapped to $8000-$9FFF and $C000-$DFFF. The $A000-$BFFF area is always swappable using R7.

With two switchable banks, data managament can be much simplified. In the 16 KiB of fixed bank, frequently used functions and global subroutines can be placed, such as subroutines for waiting NMI, bankswitching, [NMI](https://www.nesdev.org/wiki/NMI), [IRQ](https://www.nesdev.org/wiki/IRQ), [reset code](https://www.nesdev.org/wiki/Init_code), main player code or sometimes [DPCM](https://www.nesdev.org/wiki/APU_DMC) samples. One of the switchable banks can be used as "main code" bank, which stores codes like generic enemy AI handler or main music player subroutine, and the other bank can be used as "temporary or data" bank, which gets switched for "main code" to access larger data such as enemy AI data and music sequence data.

###### CHR banking

The CHR A12 inversion bit selects between the following:

- 0 = two 2 KiB banks at $0000-$0FFF controlled by R0..R1, four 1 KiB banks at $1000-$1FFF controlled by R2..R5
- 1 = two 2 KiB banks at $1000-$1FFF controlled by R0..R1, four 1 KiB banks at $0000-$0FFF controlled by R2..R5

| Banks | CHR Mode 0 | CHR Mode 1 |
|---|---|---|
| $0000-$03FF | R0 | R2 |
| $0400-$07FF | R3 |  |
| $0800-$0BFF | R1 | R4 |
| $0C00-$0FFF | R5 |  |
| $1000-$13FF | R2 | R0 |
| $1400-$17FF | R3 |  |
| $1800-$1BFF | R4 | R1 |
| $1C00-$1FFF | R5 |  |

The 2 KiB banks may only select even numbered CHR banks. (The lowest bit is ignored.) R0 and R1 always control the 2 KiB banks, and R2 through R5 always control the 1 KiB banks.

Keeping in mind the pattern table mapping for safe scanline IRQ operation (explained below), this effectively controls whether the sprites or the nametables get 1 KiB CHR banks respectively.

In terms of tile counts, 2 KiB = 128 tiles and 1 KiB = 64 tiles. Thus, the CHR banking mode is a trade-off between fine-grained banking and bulk tile updates:

- Sprites could benefit from fine-grained banking for arbitrary combinations of individual object animations, and nametables could benefit from bulk background animations without updating tiles in an [NMI thread](https://www.nesdev.org/wiki/NMI_thread).
- On the other hand, nametables could benefit from fine-grained banking for arbitrary combinations of stage elements, and sprites could benefit from bulk object animations without updating an [OAMDMA](https://www.nesdev.org/wiki/PPU_registers) buffer.

#### Scanline IRQ

The MMC3's scanline IRQ is primarily used for synchronizing raster effects to PPU rendering, such as placing a static status bar near the bottom of the picture (which would otherwise be very inefficient to handle using traditional [sprite-0 hits](https://www.nesdev.org/wiki/PPU_OAM), and tricky to implement using [DMC IRQ](https://www.nesdev.org/wiki/APU_DMC#Usage_of_DMC_for_syncing_to_video)).

##### Pattern table setup

In order to have the MMC3 count scanlines correctly, the [PPU pattern tables](https://www.nesdev.org/wiki/PPU_pattern_tables) must be used in a specific way by configuring [PPUCTRL](https://www.nesdev.org/wiki/PPU_registers):

- [Nametable](https://www.nesdev.org/wiki/PPU_nametables) tiles must always come from $0000-$0FFF ("left table")
- [Sprite](https://www.nesdev.org/wiki/PPU_OAM) tiles must always come from $1000-$1FFF ("right table"), **even in 8x16 mode!**
  - In 8x16 sprite mode, unused sprites should be placed at a Y coordinate of $F0 or greater (not $EF). This is because the PPU still fetches the pattern data on the [pre-render scanline](https://www.nesdev.org/wiki/PPU_rendering#Pre-render_scanline_(-1_or_261)) for sprites left in secondary OAM from the previous frame, which may cause extra clocks of the scanline counter.

Deviating from this safe pattern table mapping results in inconsistent or unreliable scanline counting. E.g. *Wario's Woods* has a flickering scanline on some PPU alignments.

##### Operation

The broad approach for handling scanline IRQs seen in commercial games is as follows (where N and M are latch values for a given scanline split):

1. Disable IRQ generation beforehand, then CLI. ($E000 write)
2. After performing vblank tasks in the NMI handler, *enable rendering* and set the latch value to N ($C000 write).
3. Request a counter reload ($C001 write), then enable IRQ generation ($E001 write). The IRQ will occur at scanline N+1 of the rendered frame (i.e. excluding vblank).
4. In the IRQ handler, disable IRQ generation ($E000 write) to ack the IRQ. The counter has already automatically reloaded the same latch value of N at this point, so the next IRQ will occur in N+1 scanlines.
5. If further scanline IRQs are desired, re-enable IRQ generation ($E001 write) for the next split (the one that was just reloaded with N) and set the latch value to M ($C000 write) for the split after that.
  - Note the lack of a manual reload in this approach. This means the latch value for a given split must be written 2 splits in advance, with the first latch in vblank being applied twice.
6. Handle the desired raster effect.
7. Repeat from step 4 until all desired IRQs have been completed.

Steps 5-6 are typically implemented using a [jump table](https://www.nesdev.org/wiki/Jump_table) to select new latch values and handle raster effects based on a "mode" value. The NMI handler can also use this value to determine if IRQs should be set up in the first place.

An alternative approach is to always perform the "latch, manual reload, enable IRQ" sequence in step 5, which simplifies the IRQ handler by avoiding the need to schedule latch values 2 splits in advance.

###### Notes

- N = 0 results in version specific behavior (fire once, or fire on every scanline). Even with the [NES 2.0 submapper](https://www.nesdev.org/wiki/NES_2.0_submappers#004:_MMC3) set to denote specific behavior, it should not be relied upon.
  - Thus, the earliest scanline an IRQ can be safely fired on for all revisions is scanline 2 (N = 1), which is also the shortest reliable duration between IRQs. Any raster effects requiring changes on an individual scanline basis should be done by manually [counting cycles](https://www.nesdev.org/wiki/Cycle_counting) after the IRQ.
- Reloading the counter on consecutive scanlines can result in poorly understood "pathological" behavior. The aforementioned scanline counter init code is presumed to be for avoiding this behavior on reset.

#### Software-controlled nametable arrangement

Unlike other simple mappers, MMC3 provides a register at [$A000](https://www.nesdev.org/wiki/MMC3#Nametable_arrangement_($A000-$BFFE,_even)) whose bit 0 can control the [nametable arrangement](https://www.nesdev.org/wiki/Mirroring#Nametable_Mirroring). Writing even values, such as $00, $02 or $FE immediately set the arrangement to [horizontal arrangement](https://www.nesdev.org/wiki/Mirroring#Vertical), odd values such as $01, $05, $FF set it to [vertical arrangement](https://www.nesdev.org/wiki/Mirroring#Horizontal).

**Horizontal arrangement**

| A | B |
|---|---|
| A | B |

**Vetical arrangement**

| A | A |
|---|---|
| B | B |

#### PRG-RAM

MMC3 includes extra PRG-RAM support with rather sophisticated protection logic, which exists to prevent unintended writes to save data that could occur during power-off or a game crash. The PRG-RAM, if available on the board, is mapped at CPU $6000-$7FFF (8 KiB).

Register [$A001](https://www.nesdev.org/wiki/MMC3#PRG_RAM_protect_($A001-$BFFF,_odd)) controls the protection. Setting bit 7 enables the PRG-RAM (otherwise reads return [open bus](https://www.nesdev.org/wiki/Open_bus_behavior) and writes go nowhere), and setting bit 6 enables write protection (where writes are ignored). Typical values are:

- **$80**: allow reads/writes
- **$C0**: read-only
- **$40**: disable reads/writes.

The protection is usually used like this, enabling writes to PRG-RAM during the short period while writing save data, and disabling writes or PRG-RAM access immediately upon completion:

```
; Build-time constants
PRGRAM_ENABLE = $80
PRGRAM_READ_ONLY = $C0
PRGRAM_DISABLE = $40

  ...

  lda #PRGRAM_ENABLE
  sta $A001                               ; protection disabled, PRG RAM access enabled

  lda player_hp_data
  sta $6000                               ; store game save data into PRG RAM
  lda player_progress
  sta $6001

  lda #PRGRAM_DISABLE
  sta $A001                               ; protection enabled, PRG RAM access disabled
```

#### See also

- [MMC3](https://www.nesdev.org/wiki/MMC3) technical reference

<!-- /item: programming__programming-mmc3 -->

## Programming NROM

<!-- source: NESdev Wiki:Programming NROM -->
<!-- item: programming__programming-nrom -->

**分類:** プログラミング

### 書式

`Programming NROM`

最終編集: 2025-10-23T02:06:18Z rev 23174。出典: https://www.nesdev.org/wiki/Programming_NROM

### 説明

[NROM](https://www.nesdev.org/wiki/NROM) and the other boards that make up **mapper 0** are the simplest of all NES cartridge boards. All address decoding and chip enable handling are handled by the NES hardware; the only integrated circuits on the board are the PRG-ROM, CHR-ROM, and (in 72-pin carts) the [CIC](https://www.nesdev.org/wiki/CIC_lockout_chip). This simplicity lends itself well to small-scale, beginner-level tutorials and projects.

#### Configuration

NROM has two major board configurations:

- NROM-256 with 32KiB PRG-ROM and 8KiB CHR-ROM
- NROM-128 with 16KiB PRG-ROM and 8KiB CHR-ROM

Your program is mapped into $8000-$FFFF (NROM-256) or [both](https://www.nesdev.org/wiki/Mirroring) $8000-$BFFF and $C000-$FFFF (NROM-128). Most NROM-128 games actually run in $C000-$FFFF rather than $8000-$BFFF because it makes the program easier to assemble and link. Some kinds of data used by the NES CPU, such as the interrupt vectors and [DPCM samples](https://www.nesdev.org/wiki/APU_DMC), have to be in $C000-$FFFF, and it simplifies the linker script if everything is in the same memory region. There are probably a few games that rely on the mirroring, but experiments with [a multicart engine](https://www.nesdev.org/wiki/Forbidden_Four) show that most can run with garbage in $8000-$BFFF.

#### NES 2.0 header

Below is an example [NES 2.0](https://www.nesdev.org/wiki/NES_2.0) header for NROM boards. It should be backward-compatible with emulators supporting only the older [iNES](https://www.nesdev.org/wiki/INES) header format, but they may emulate [extra RAM at $6000-$7FFF](https://www.nesdev.org/wiki/PRG_RAM_circuit), whereas official boards (except for *Family BASIC*) have [open bus](https://www.nesdev.org/wiki/Open_bus_behavior) instead.

```
.segment "HEADER"
  .byte "NES", $1A
  .byte 2         ; PRG-ROM size: 1 or 2 x 16KiB for NROM-128 or NROM-256 respectively
  .byte 1         ; CHR-ROM size: 1 x 8KiB
  .byte $00       ; Mapper 0; No battery; Vertical arrangement ("Horizontal mirroring")
  .byte $08       ; Mapper 0; NES 2.0 identifier
  .byte $00       ; No submapper
  .byte $00       ; PRG-ROM not 4 MiB or larger
  .byte $00       ; No PRG-RAM
  .byte $00       ; No CHR-RAM
  .byte $00       ; CPU/PPU timing: NTSC
  .byte $00       ; Not a Vs. System or extended console type
  .byte $00       ; No misc. ROMs
  .byte $00       ; Default expansion device: Unspecified
```

To use horizontal arrangement ("vertical [mirroring](https://www.nesdev.org/wiki/Mirroring)") instead of vertical arrangement ("horizontal mirroring"), change the first `.byte $00` after the CHR-ROM size field to `.byte $01`.

#### Common problems

Here are some common problems encountered in NROM (or similar discrete logic mapper) projects and their associated workarounds:

- No on-board [IRQ](https://www.nesdev.org/wiki/IRQ) source for scroll splits or other raster effects - Use [Sprite-0 hit](https://www.nesdev.org/wiki/PPU_OAM). [DMC IRQ](https://www.nesdev.org/wiki/APU_DMC#Usage_of_DMC_for_syncing_to_video), [Sprite overflow](https://www.nesdev.org/wiki/PPU_registers#Sprite_overflow_flag), and/or [cycle-timed code](https://www.nesdev.org/wiki/Cycle_counting) can also work but are trickier to get right.
- No CHR-ROM banking for tile animations - Use [PPUCTRL](https://www.nesdev.org/wiki/PPU_registers) bits 4-3 as a "poor man's [CNROM](https://www.nesdev.org/wiki/CNROM)" by swapping the pattern table access between PPU $0000 and $1000.
- No game save capabilities (outside of *Family BASIC*) - Use a password system.

More advanced requirements, such as fine-grained PRG/CHR bankswitching, nametable arrangement switching at runtime, or IRQ generation, will necessitate a mapper change (sometimes to an ASIC mapper). The project scope and budget should be evaluated beforehand if this is the case, especially if [publishers and boardmakers](https://www.nesdev.org/wiki/Publishers_and_boardmakers) are involved.

#### Example programs

CA65:

- <https://github.com/pinobatch/nrom-template> - Contains linker configurations for both NROM-128 and NROM-256.

<!-- /item: programming__programming-nrom -->

## Programming UNROM

<!-- source: NESdev Wiki:Programming UNROM -->
<!-- item: programming__programming-unrom -->

**分類:** プログラミング

### 書式

`Programming UNROM`

最終編集: 2026-10-14T01:56:47Z rev 24442。出典: https://www.nesdev.org/wiki/Programming_UNROM

### 説明

**UNROM** is the common name for a discrete mapper found on the UNROM board as well as the less common **UOROM** board. UNROM has 64 KB or 128 KB PRG-ROM (divided into 8 16k banks) and CHR-RAM. The UOROM board works the same way and can take PRG-ROM up to 256 KB (16 banks). It is very easy to use once you know how to load CHR RAM.

#### NES 2.0 header

Below is an example [NES 2.0](https://www.nesdev.org/wiki/NES_2.0) header for mapper 2 on the UNROM and UOROM boards. It should be backward-compatible with emulators supporting only the older [iNES](https://www.nesdev.org/wiki/INES) header format, but they may emulate [extra RAM at $6000-$7FFF](https://www.nesdev.org/wiki/PRG_RAM_circuit), whereas official boards have [open bus](https://www.nesdev.org/wiki/Open_bus_behavior) instead.

```
.segment "HEADER"
  .byte "NES", $1A
  .byte 8         ; UNROM has 8 x 16KiB PRG-ROM banks; change this to 4 or 16 as needed
  .byte 0         ; No CHR-ROM
  .byte $20       ; Mapper 2; No battery; Vertical arrangement ("Horizontal mirroring")
  .byte $08       ; Mapper 2; NES 2.0 identifier
  .byte $00       ; No submapper
  .byte $00       ; PRG-ROM not 4 MiB or larger
  .byte $00       ; No PRG-RAM
  .byte $07       ; 8192 (64 * 2^7) bytes CHR-RAM
  .byte $00       ; CPU/PPU timing: NTSC
  .byte $00       ; Not a Vs. System or extended console type
  .byte $00       ; No misc. ROMs
  .byte $00       ; Default expansion device: Unspecified
```

To use horizontal arrangement ("vertical [mirroring](https://www.nesdev.org/wiki/Mirroring)") instead of vertical arrangement ("horizontal mirroring"), change the `.byte $20` to `.byte $21`.

#### Bankswitching

UNROM has four or eight banks 16 KB in size; UOROM has 16 banks. The last of these banks is fixed at $C000-$FFFF. The rest (numbered 0-2, 0-6, or 0-14) are switchable at $8000-$BFFF.

Switching banks requires a write to $8000-$FFFF. In UNROM, bits 0-2 of the byte written to $8000-$FFFF will select the bank; UOROM uses bits 0-3. When writing to $8000-$FFFF, the value you are writing must match the value located at the destination address in ROM (see [Bus conflict](https://www.nesdev.org/wiki/Bus_conflict)). One way to ensure this is to have a bankswitch lookup table. You can read from this table and then immediately write that value back to the table.

```
.segment "RODATA"
banktable:              ; Write to this table to switch banks.
  .byte $00, $01, $02, $03, $04, $05, $06
  .byte $07, $08, $09, $0A, $0B, $0C, $0D, $0E
  ; UNROM needs only the first line of this table (0-6)
  ; but UOROM needs both lines (0-14).

.segment "ZEROPAGE":    ; The mapper is write-only; need to track its state separately
current_bank: .res 1

.segment "CODE"
bankswitch_y:
  sty current_bank      ; save the current bank in RAM so the NMI handler can restore it
bankswitch_nosave:
  tya                   ; transfer the bank value to A
  sta banktable, y      ; and write it to the corresponding entry, switching banks
  rts
```

The lookup table and the bankswitching subroutine are normally located in the fixed bank ($C000-$FFFF).

To save 12 cycles per bankswitch at a cost of 5 bytes of ROM, the `bankswitch_y` subroutine can be made into a macro.

With the lookup table and bankswitching subroutine in place, switching banks is as easy as this:

```
  ldy #$02
  jsr bankswitch_y     ;switch to bank 2
```

If you switch banks in the NMI handler, such as to run a sound engine, do not write to `current_bank`. Instead, do this at the end of the NMI handler just before pulling registers:

```
  ldy current_bank
  jsr bankswitch_nosave
```

#### Variants with non-consecutive bank numbers

Some mappers behave like UNROM except with non-consecutive PRG bank numbers. For example, they might not start the bank number at the least significant bit. For these, a program can arrange its bus conflict prevention table to map consecutive bank numbers to the format needed. This both permits the bus conflict prevention table to be contiguous, as well as to encode any other state needed for correct operation.

This requires a one-line change to the `bankswitch_y` routine.

```
bankswitch_y:
  sty current_bank      ; save the current bank in RAM so the NMI handler can restore it
bankswitch_nosave:
  lda banktable, y      ; remap from the convenient banks numbered 0 through 6 to the value needed by the hardware
  sta banktable, y      ; and write it to the corresponding entry, switching banks
  rts
```

Some applications:

##### [UN1ROM](https://www.nesdev.org/wiki/INES_Mapper_094)

```
.segment "RODATA"
banktable:
  .byte $00, $04, $08, $0C, $10, $14, $18
```

##### [Sunsoft-3R](https://www.nesdev.org/wiki/INES_Mapper_093)

```
.segment "RODATA"
banktable:
  .byte $01, $11, $21, $31, $41, $51, $61
```

Sunsoft-3R requires the $01 or else it will disable its CHR RAM.

##### [Watermarking](https://www.nesdev.org/wiki/Watermarking)

Even on ordinary UNROM, one could shuffle the contents of `banktable` to watermark the program.

#### See also

- [UxROM](https://www.nesdev.org/wiki/UxROM) technical reference
- [How to load CHR RAM](https://www.nesdev.org/wiki/CHR_ROM_vs._CHR_RAM#Switching_to_CHR_RAM)

#### External links

- [SNROM project template](https://github.com/pinobatch/snrom-template) by Damian Yerrick on GitHub: also covers UNROM and UOROM

<!-- /item: programming__programming-unrom -->

## Programming guide

<!-- source: NESdev Wiki:Programming guide -->
<!-- item: programming__programming-guide -->

**分類:** プログラミング

### 書式

`Programming guide`

最終編集: 2026-11-03T10:06:32Z rev 24614。出典: https://www.nesdev.org/wiki/Programming_guide

### 説明

This programming guide is the complement to the [NES reference guide](https://www.nesdev.org/wiki/NES_reference_guide). You will find more in-depth documentation about specific topics, tutorials on the most common problems encountered, a list of existing tools that will assist you during you development phase and more. If you're new to NES development, you should give a look to the "[getting started](https://www.nesdev.org/wiki/Programming_guide#Getting_started)" section first.

##### Getting started

- [Before the basics](https://www.nesdev.org/wiki/Before_the_basics)
- [Commissioning](https://www.nesdev.org/wiki/Commissioning) - suggestions for a non-programmer seeking help
- [Programming Basics](https://www.nesdev.org/wiki/Programming_Basics)
- [Installing CC65](https://www.nesdev.org/wiki/Installing_CC65)

##### General reference

- [Registers](https://www.nesdev.org/wiki/Registers)
- [Waiting for the PPU to power on](https://www.nesdev.org/wiki/PPU_power_up_state#Best_practice)
- [CHR-ROM vs CHR-RAM](https://www.nesdev.org/wiki/CHR_ROM_vs._CHR_RAM) and how to switch an NROM project from the former to the latter
- [Emulation Libraries](https://www.nesdev.org/wiki/Emulation_libraries)
- [Catch-up](https://www.nesdev.org/wiki/Catch-up) technique used by emulators
- [Flash Cartridges](https://www.nesdev.org/wiki/Category:Flash_Cartridge) ([PowerPak](https://www.nesdev.org/wiki/PowerPak) / [Everdrive N8](https://www.nesdev.org/wiki/Everdrive_N8) / [Everdrive N8 Pro](https://www.nesdev.org/wiki/Everdrive_N8_Pro) / [KrzysioCart](https://www.nesdev.org/wiki/KrzysioCart))
- [Music](https://www.nesdev.org/wiki/Music): [Expansion audio](https://www.nesdev.org/wiki/Category:Expansion_audio)
- [Tools](https://www.nesdev.org/wiki/Tools) — includes assemblers, disassemblers, graphics, music/audio, and emulator-related utilities

##### Tutorials

- [CPU basics](https://www.nesdev.org/wiki/CPU)
- [PPU reference](https://www.nesdev.org/wiki/PPU)
- [APU basics](https://www.nesdev.org/wiki/APU_basics)
- [Compression](https://www.nesdev.org/wiki/Compression)
  - [Fixed Bit Length Encoding](https://www.nesdev.org/wiki/Fixed_Bit_Length_Encoding)
- [Programming mappers](https://www.nesdev.org/wiki/Programming_mappers)
  - [NROM](https://www.nesdev.org/wiki/Programming_NROM)
  - [UxROM](https://www.nesdev.org/wiki/Programming_UNROM) and similar
  - [FDS](https://www.nesdev.org/wiki/Programming_the_FDS)
  - [MMC1](https://www.nesdev.org/wiki/Programming_MMC1)
  - [MMC3](https://www.nesdev.org/wiki/Programming_MMC3)
- Programming Techniques
  - [6502 assembly optimisations](https://www.nesdev.org/wiki/6502_assembly_optimisations)
  - [Cycle counting](https://www.nesdev.org/wiki/Cycle_counting)
  - [RTS Trick](https://www.nesdev.org/wiki/RTS_Trick)
  - [Jump Table](https://www.nesdev.org/wiki/Jump_table)
  - [Scanning Tables](https://www.nesdev.org/wiki/Scanning_tables)
  - [Scanning Large Tables](https://www.nesdev.org/wiki/Scanning_large_tables)
  - [Synthetic Instructions](https://www.nesdev.org/wiki/Synthetic_instructions)
  - [Programming with unofficial opcodes](https://www.nesdev.org/wiki/Programming_with_unofficial_opcodes)
  - [Pointer tables](https://www.nesdev.org/wiki/Pointer_table)
  - [Multibyte constant](https://www.nesdev.org/wiki/Multibyte_constant)
- [Limitations](https://www.nesdev.org/wiki/Limitations)
- [Emulation Tutorials](https://www.nesdev.org/wiki/Emulation_tutorials)
- [Sample RAM map](https://www.nesdev.org/wiki/Sample_RAM_map)
- [PPU scrolling](https://www.nesdev.org/wiki/PPU_scrolling)
  - How to scroll an infinite map
  - How to scroll with less artifact
  - How to split the screen for a status bar
  - How to do parallax scrolling with the scroll register
- [Sprite size](https://www.nesdev.org/wiki/Sprite_size)
- [How to make raster effects](http://story.monoroch.net/nes_raster.html) by Bregalad
- [The frame and NMIs](https://www.nesdev.org/wiki/The_frame_and_NMIs) by Disch
  - [NMI thread](https://www.nesdev.org/wiki/NMI_thread): Make your status bar rock-solid
- [Nerdy Nights sound](https://www.nesdev.org/wiki/Nerdy_Nights_sound)
- [Palette change mid frame](https://www.nesdev.org/wiki/Palette_change_mid_frame)
- [Don't hardcode OAM addresses](https://www.nesdev.org/wiki/Don%27t_hardcode_OAM_addresses)
- [Interrupt forwarding](https://www.nesdev.org/wiki/Interrupt_forwarding)
- [Sprite cel streaming](https://www.nesdev.org/wiki/Sprite_cel_streaming)
- [Drawing terrain](https://www.nesdev.org/wiki/Drawing_terrain)
- [Releasing on modern platforms](https://www.nesdev.org/wiki/Releasing_on_modern_platforms)

##### Libraries and samples

###### System

- [Init code](https://www.nesdev.org/wiki/Init_code)

###### Input

- [Controller reading](https://www.nesdev.org/wiki/Controller_reading)
- [Controller reading code](https://www.nesdev.org/wiki/Controller_reading_code)

###### Graphics

- [Detecting video standard](https://www.nesdev.org/wiki/Detect_TV_system)
- [Placeholder graphics](https://www.nesdev.org/wiki/Placeholder_graphics)
- [RLE decompression code for CHR](http://forums.nesdev.org/viewtopic.php?p=142703#p142703) by [koitsu](https://www.nesdev.org/wiki/User:Koitsu)

###### Math

- [Multiplication by a constant integer](https://www.nesdev.org/wiki/Multiplication_by_a_constant_integer)
- [Fast signed multiply](https://www.nesdev.org/wiki/Fast_signed_multiply) - Fast table driven multiplication
- [8-bit Multiply](https://www.nesdev.org/wiki/8-bit_Multiply) - Multiplies two 8-bit integers to a 16-bit result
- [8-bit Divide](https://www.nesdev.org/wiki/8-bit_Divide) - Divide two 8-bit integers to a 16-bit result
- [Division by a constant integer](https://www.nesdev.org/wiki/Division_by_a_constant_integer)
- [Divide by 3](https://www.nesdev.org/wiki/Divide_by_3)
- [16-bit BCD](https://www.nesdev.org/wiki/16-bit_BCD) - An efficient 16-bit binary to decimal converter
- [Base 100](https://www.nesdev.org/wiki/Base_100) - An alternate method of storing numbers, to simplify BCD conversion
- [Random number generator](https://www.nesdev.org/wiki/Random_number_generator)

###### Audio

- [APU period table](https://www.nesdev.org/wiki/APU_period_table)
- [Audio drivers](https://www.nesdev.org/wiki/Audio_drivers)
- [Nerdtracker player in NESASM](https://www.nesdev.org/wiki/Nerdtracker_player_in_NESASM)

###### Misc

- [Skipping the FDS license screen](https://forums.nesdev.org/viewtopic.php?p=194826#p194826)
- [CRC32 checksum calculation](https://www.nesdev.org/wiki/Calculate_CRC32)

###### Examples

- [Projects](https://www.nesdev.org/wiki/Projects) - includes many useful open-source examples.
- [Nerdy Nights Out (aka: Learning 6502)](https://nerdy-nights.nes.science/) by BunnyBoy
- [Programming NES Games in C](https://shiru.untergrund.net/articles/programming_nes_games_in_c.htm) by Shiru
- [How to Program an NES game in C](https://nesdoug.com/) by dougeff
- [Simple game and editing guide (in C)](https://nes-starter-kit.nes.science)
- [Project template](https://pineight.com/nes/#template) by tepples
- [Minimal NES example using ca65](https://forums.nesdev.org/viewtopic.php?t=11151) by rainwarrior

##### Reverse engineered techniques

- [Bad Apple](https://www.nesdev.org/wiki/Bad_Apple) video compression
- [Codemasters tile compression](https://forums.nesdev.org/viewtopic.php?t=5860)
- [Big Bird's Hide and Speak sample compression](https://forums.nesdev.org/viewtopic.php?t=8675)
- [Battletoads text compression](https://forums.nesdev.org/viewtopic.php?t=8609) (Huffman coding)
- [Rad Racer rendering](https://forums.nesdev.org/viewtopic.php?t=8588)

##### Useful reference materials

###### Books

- Cady, Fredrick M. (1997). *Microcontrollers and Microcomputers: Principles of Software and Hardware Engineering*. New York: Oxford University Press. ISBN 0-19-511008-0.
- Eyes, David; Lichty, Ron (1986). *Programming the 65816 including the 6502, 65C02, and 65802*. New York: Brady Books/Prentice Hall Press (Simon & Schuster, Inc). ISBN 0-89303-789-3. Rights later purchased by Western Design Center.
- Fernandez, Judi N. (1983). *6502 Assembly Language Programming (Self-teaching Guides)*. John Wiley & Sons Inc. ISBN 978-0471861201.
- Leventhal, Lance A. (1986). *6502 Assembly Language Programming 2nd Edition*. Osborne/McGraw-Hill. ISBN 0-07-881216-X.
- Zaks, Rodnay (1983). *Programming the 6502 (Fourth Edition)*. Sybex, Inc. ISBN 0-89588-135-7.
- Zaks, Rodnay (1982). *Advanced 6502 Programming*. Sybex, Inc. ISBN 0-89588-089-X.
- Zaks, Rodnay (1980). *Programming the 6502 (Third Edition)*. Sybex, Inc. ISBN 0-89588-046-6.

###### Online

- [Programming the 65816 (including the 6502, 65C02, and 65802)](http://wdc65xx.com/Programming-Manual/) by Western Design Center
  1. [Programmingthe65816_ProgManual.pdf](http://web.archive.org/web/20170321153712id_/http://www.westerndesigncenter.com/wdc/documentation/Programmingthe65816_ProgManual.pdf) — 54MBytes, created 2015/03/27.
    - This is a full scan of the original Eyes/Lichty book using full images for each page, with the added bonus of OCR being applied so that text is searchable and copy-paste-able. Accurate/reliable given the nature of the scan.
      - [backup copy](https://drive.google.com/file/d/1cMzhGjAZPkxlkJxS7c6cRtRO53KC9v1s/view?usp=sharing) via [Koitsu](https://www.nesdev.org/wiki/User:Koitsu) (primary)
      - [backup copy](https://jdc.koitsu.org/lj/Programmingthe65816_ProgManual.pdf) via [Koitsu](https://www.nesdev.org/wiki/User:Koitsu) (secondary)
  2. [Programmanual.pdf](https://www.nesdev.org/w/images/default/7/76/Programmanual.pdf) (a.k.a. WDC65C816_Program_Manual.pdf) — 1.7MBytes, created 2007/04/16.
    - This is a "pure text" version of the Eyes/Lichty book, however it is rife with very dangerous typos (wrong opcodes, etc.) in many areas, and contains a large number of formatting/layout mistakes not present in the original book. Bill Mensch (6502/65C02/65816 architect/designer) [confirmed these mistakes](http://forums.nesdev.org/viewtopic.php?p=142722#p142722), stating WDC is in the process of fixing them. If at all possible, use the newer PDF mentioned above.
    - It is suspected that WDC has pulled this PDF entirely from [their website](http://65xx.com/Products/Programming_and_Hardware-Manuals/), instead advocating purchasing a "redone" version of the Lichty/Eyes book via Amazon. Kindle and paperback versions are available, but I ([Koitsu](https://www.nesdev.org/wiki/User:Koitsu)) have not reviewed it.

##### Links

- [The infamous 6502.txt](http://www.zophar.net/documents/6502/6502-txt.html): allegedly complete info on the 6502 instructions
- [Machine Language for Beginners](http://www.atariarchives.org/mlb/): a 1983 introduction to 6502 assembly language

<!-- /item: programming__programming-guide -->

## Programming the FDS

<!-- source: NESdev Wiki:Programming the FDS -->
<!-- item: programming__programming-the-fds -->

**分類:** プログラミング

### 書式

`Programming the FDS`

最終編集: 2026-11-21T00:43:23Z rev 24698。出典: https://www.nesdev.org/wiki/Programming_the_FDS

### 説明

| ［画像: [File:画像](https://www.nesdev.org/wiki/File:%E7%94%BB%E5%83%8F)] | This is a **work-in-progress** programming guide based on [ongoing research](https://www.nesdev.org/wiki/User:TakuikaNinja/FDS_Registers) of the FDS. It is yet to be used/tested extensively by developers other than the article author. |
|---|---|

The **[Famicom Disk System](https://www.nesdev.org/wiki/Family_Computer_Disk_System)** (**FDS**) is a disk drive add-on for the Famicom. It provides 32KiB PRG-RAM, 8KiB CHR-RAM, and an 8KiB BIOS ROM containing routines for disk I/O and other common tasks. It also adds nametable arrangement switching, timer IRQs, and a wavetable channel.

#### Terminology

This page uses the following terms in addition to what is defined on the [FDS disk format](https://www.nesdev.org/wiki/FDS_disk_format) article:

- Boot file: A file with the file ID in the file header block set to be less than or equal to the boot read file code. These files will be loaded during the initial load process. Example files: Primary PRG/CHR data, title screen, license screen message
- Non-boot file: A file with the file ID in the file header block set to be greater the boot read file code. These files will not be loaded during the initial load process and thus can only be loaded using the LoadFiles routine. Example files: Save data, PRG/CHR overlays

#### General advice

- The CC65 suite (CA65/LD65) is recommended for FDS development as it has features to automatically define constants for file load addresses and file sizes to use in file header blocks. Linker segments also provide better separation between the disk image and the file data it contains.
- Bypassing the license screen is recommended. See license screen bypass section below.
- $0100-$0103 controls the interrupt vectors, and therefore must contain appropriate values at all times:
  - The license screen bypass code sets $0102-$0103, then jumps to the BIOS reset handler which sets $0100-$0101, so a game can technically get away with not initialising that part of the stack on reset.
  - Game variables located in the stack must be accounted for. Example: If using popslide, configure the build-time constants to prevent overwriting this area.
- Nametable arrangement/mirroring is set using $4025.D3. For hard-wired nametable arrangements, set this once on reset. Otherwise, use the mirror variable at $FA to prevent clobbering other bits.
- If using [FDS BIOS](https://www.nesdev.org/wiki/FDS_BIOS) routines to conserve PRG/disk space, the program must adhere to the RAM layout/usage expected by the routines.
- Cycle-timed NMI handlers need to be adapted to account for cycles spent by the BIOS NMI handler.
- Custom IRQ handlers (selected when $0101 = $C0) need to be adapted for the timer IRQ + cycles spent by the BIOS IRQ handler, and also must account for the [DRAM refresh watchdog](https://www.nesdev.org/wiki/Family_Computer_Disk_System#DRAM_Refresh_Watchdog).
  - Reading $4030 to ack/check IRQ sources conflicts with [DPCM](https://www.nesdev.org/wiki/APU_DMC) channel usage, so these can't reliably be used at the same time. (This is presumed to be why *Akumajou Dracula* uses [sprite-0 hit](https://www.nesdev.org/wiki/PPU_OAM) instead)
- Infrequent PRG/CHR banking can usually be replaced with disk loads. (e.g. between levels)
  - Mid-frame bankswitch operations cannot be ported for this reason.
  - It is recommended to minimise the number of loads/disk swaps before actual gameplay.
  - If loading multiple files at once, check the number of loaded files (value in Y after a LoadFiles call) against an expected value to detect missing files. (Commercial games tend to use error code 40 for this purpose)
- Battery-backed SRAM saves can sometimes be replaced with disk saving.
- If additional disk files/sides have been loaded during gameplay, ensure the correct ones are reloaded after a reset.
  - For double-sided or multi-disk games, it may be preferable to always clear $0102-$0103 in order to force a complete reload from side A of the first disk on reset. The player should be warned of losing unsaved data in these scenarios.

#### RAM usage

The BIOS reserves variables in [zero-page](https://www.nesdev.org/wiki/FDS_BIOS#Zero-page_variables) and the [stack page](https://www.nesdev.org/wiki/FDS_BIOS#Interrupt/Reset_vector_controls). Most of these are modified on reset, so disk programs must avoid conflicting with these variables:

- $00-$0F: Temporary variables for BIOS routines.
- $F1-$F8: Used by BIOS controller reading routines.
- $F9-$FF: Mirrors for write-only registers.
- $0100: NMI flag
- $0101: IRQ flag
- $0102: RESET flag
- $0103: RESET type

The following system RAM pages are also used by certain BIOS routines:

- $0200-$02FF: [OAMDMA](https://www.nesdev.org/wiki/PPU_registers) buffer
- $0300-$03FF: [PPU VRAM buffer](https://www.nesdev.org/wiki/FDS_BIOS#VRAM_buffer_notes)
- $0400-$07FF: [PPU pattern table](https://www.nesdev.org/wiki/PPU_pattern_tables) transfer buffer (LoadTileset calls before the initial load)

#### Reset handler tasks

At power-on and reset, the FDS BIOS does some [init tasks](https://www.nesdev.org/wiki/FDS_BIOS#Power-on_and_reset) (including the initial load) before handing control over to the disk game's reset vector at $DFFC. Ensure the game's reset handler does the following once it gains control:

- *Clear* the [Interrupt Disable flag](https://www.nesdev.org/wiki/Status_flags#I:_Interrupt_Disable). See [DRAM Refresh Watchdog](https://www.nesdev.org/wiki/Programming_the_FDS#DRAM_Refresh_Watchdog) section below for why.
  - The BIOS does a CLI before handing over control, so simply omitting instructions which modify the I flag will also work.
- Init the timer IRQ if desired. Remember to set $0101 = $C0 when using a custom IRQ handler.
  - The BIOS sets $4022 = 0 on reset to disable timer IRQs. It does not alter the reload value in $4020/$4021.
- Set the [APU Frame Counter](https://www.nesdev.org/wiki/APU_Frame_Counter) ($4017) to $40 (4-step mode, no IRQs) if the [sound driver](https://www.nesdev.org/wiki/Audio_drivers) expects 4-step mode.
  - The BIOS sets $C0 (5-step mode, no IRQs) on reset.
- Set the nametable arrangement in $4025.D3:
  - $26 = horizontal arrangement ("vertical mirroring")
  - $2E = vertical arrangement ("horizontal mirroring"), the BIOS sets this mode on reset.
- Init system RAM without conflicting with the RAM usage section above.
  - Init $0100-$0103 if they have been cleared by RAM init code, or changed during gameplay: $0100 = $C0, $0101 = $80, $0102 = $35, $0103 = $AC or $53.
- Init PPU registers (and their mirror variables), palettes, and nametables.
  - The BIOS sets [PPUCTRL](https://www.nesdev.org/wiki/PPU_registers) = $10, [PPUMASK](https://www.nesdev.org/wiki/PPU_registers) = $06, and [PPUSCROLL](https://www.nesdev.org/wiki/PPU_registers) = (0,0) on reset.
  - The BIOS does a [PPU warm-up loop](https://www.nesdev.org/wiki/PPU_power_up_state#Best_practice) on reset.
- Init unused areas of the [PPU pattern tables](https://www.nesdev.org/wiki/PPU_pattern_tables) if desired.
  - The initial loading process will result in unused PPU VRAM containing whatever the BIOS loaded beforehand.

#### Registers

There are many registers available on the FDS. However, disk programs using the BIOS routines generally do not need to access all of them. The following registers are the most relevant for disk programs:

- $4025 write: Bit 3 controls the nametable arrangement, use the mirror variable at $FA to avoid clobbering bits.
- $4020/$4021, $4022 write: Controls the timer IRQ.
- $4030 read: Acknowledge IRQs.
  - Bit 0 = 1 if the timer IRQ was the source.
  - Bit 1 = 1 if the DRAM Refresh Watchdog was the source.
- $4032 read: Bit 0 = 0 if a disk is inserted, 1 if ejected.
- $4040-$408A: [FDS audio](https://www.nesdev.org/wiki/FDS_audio). (audio debug registers at $4090-$4097 can be ignored)

#### DRAM Refresh Watchdog

There is a [DRAM refresh watchdog](https://www.nesdev.org/wiki/Family_Computer_Disk_System#DRAM_Refresh_Watchdog) reported by $4030.D1 which is unimplemented in emulators predating its discovery. It triggers IRQs based on CPU cycles spent accessing DRAM and cycles spent refreshing DRAM rows. Single-instruction infinite loops (e.g. "everything in NMI") and long stretches of PRG-RAM code without enough external memory accesses (i.e. system RAM & MMIO registers) are particularly susceptible to triggering this IRQ, since they starve the watchdog of DRAM row refreshes.

Ignoring this watchdog (by SEIing or disabling it entirely) results in analog DRAM decay behaviour. The safest known approach for handling this watchdog is to preserve $4023 = $83 from the BIOS reset handler, then check for $4030.D1 in the IRQ handler and call Delay131 if the bit is set. For games with no IRQ usage, CLIing during the reset handler (and possibly upon NMI entry) and keeping the BIOS' default IRQ handler selection of $80 (ack + delay) is also safe.

##### Avoiding watchdog IRQs while waiting for NMIs

DRAM refresh watchdog IRQs can cause the IRQ handler to eat into vblank if the NMI handler executes a CLI instruction after starving the watchdog.

Commercial [FDS](https://www.nesdev.org/wiki/Family_Computer_Disk_System) games which do "everything in NMI" tend to contain the following code verbatim to wait for NMIs while avoiding IRQs from the DRAM refresh watchdog:

```
Endless:
  lda $00 ; value/address doesn't matter, just need a memory access outside of PRG-RAM
  jmp Endless
```

This works because the system RAM read cycle increments the 7-bit refresh counter used for DRAM row refreshes. 6 cycles per loop * 128 loops = 768 cycles guarantees a refresh for all DRAM rows, overflowing the refresh counter and reloading the 12-bit CPU cycle timer well before it expires.

Games which do "everything in Main" tend to use a subroutine wrapping the BIOS VINTWait routine with extra code to work around a few footguns:

```
VINTWait_Safe:
  bit $2002 ; clear vblank flag to avoid the vblank NMI bug
  jsr VINTWait ; executing from BIOS ROM refreshes DRAM
  cli ; VINTWait returns with the I flag set, so clear it
  rts
```

A better approach would be to split the work between a Main thread and an [NMI thread](https://www.nesdev.org/wiki/NMI_thread) instead, since the NMI wait loop in this approach should already be reading system RAM.

##### Example IRQ handler

Below is example code for a custom IRQ handler which handles both the Timer IRQ and the DRAM Refresh Watchdog. Ensure that the IRQ flag at $0101 is set to $C0, all other IRQ sources are disabled, and [DPCM](https://www.nesdev.org/wiki/APU_DMC) playback is not active (conflicts with $4030 read) when using this handler.

```
IRQHandler:
  pha ; back up A/X/Y
  txa
  pha
  tya
  pha
  
  lda $4030 ; ack all FDS IRQs
  and #%00000011 ; keep bits for DRAM Refresh Watchdog (D1) and Timer IRQ (D0)
  lsr a ; shift D0 into carry
  bne @Watchdog
  bcc @Exit
  
@TimerIRQ:
  lda #$00
  sta $4022 ; disable Timer IRQs
  
  ; <scroll split and/or further Timer IRQ handling goes here>
  
  jmp @Exit
  
@Watchdog:
  jsr Delay131 ; call $E149 to safely refresh DRAM rows

@Exit:
  pla ; restore Y/X/A and exit
  tay
  pla
  tax
  pla
  rti
```

#### Disk I/O

The LoadFiles routine is used to load additional files after the initial load process. Due to the relatively slow nature of disk I/O compared to mapper bankswitching (especially when changing disk sides), it is best to lay out files as overlays that are loaded infrequently. For example, *Super Mario Bros. 2* (J) allocates PRG-RAM for 4 worlds' worth of level data and loads the appropriate overlay for worlds 1 to 4, 5 to 8, and A to D based on player progress.

The WriteFile routine is used to overwrite a specific file number (not ID) with data from a specified CPU/PPU address. The AppendFile routine adds a new file to the disk instead. Both routines update the file amount block to mark the written file as the final file of the disk side.

As a result, game saves must be contained in the final file on a disk side and is the only file that can be safely modified using the BIOS routines. Because a single file corresponds to a single contiguous byte stream in memory, games with multiple save slots must allocate enough memory to contain concatenated save data. It is recommended to implement save data verification in addition to checking [error codes](https://www.nesdev.org/wiki/FDS_BIOS#Error_list) returned by the BIOS.

The FDS BIOS article has example code for [loading](https://www.nesdev.org/wiki/FDS_BIOS#Example_code_to_load_files) and [saving](https://www.nesdev.org/wiki/FDS_BIOS#Example_code_to_save_a_file) files.

##### Example disk file layouts

Single-sided games:

- Main game data
- Overlays
- Save data

Double-sided games:

- Side A
  - Title screen and save data management
  - Additional overlays
  - Save data
- Side B
  - Main game data
  - Overlays

#### License screen bypass

Bypassing the license screen is recommended as it avoids the need to include the license screen message in source code repositories and assembled disk images.

The following code stub (pointed to by the NMI #3 vector at $DFFA) should be placed in a boot file and loaded before NMIs are enabled by a boot file:

```
; The NMI #3 vector at $DFFA must point to this bypass stub.
; This can either be part of the main PRG code, 
; or loaded into system RAM at $0200-$07FF as a separate file.
bypass_stub:
  lda #$00
  sta $2000 ; disable NMIs
  
  ; put real NMI handler in NMI #3 vector
  lda #<nmi_handler
  sta $DFFA
  lda #>nmi_handler
  sta $DFFB
  
  lda #$35
  sta $0102 ; set reset flag ("boot files loaded")
  lda #$AC
  sta $0103 ; set reset type ($AC or $53), BIOS reset will change this to $53
  jmp ($FFFC) ; invoke the BIOS reset handler
```

The final boot file must then [enable NMIs by loading data into PPUCTRL](https://forums.nesdev.org/viewtopic.php?p=194826#p194826). After that, one of two methods can be used to stall the initial load process until an NMI is triggered:

- A. Append large non-boot files and update the value in the file amount block accordingly. This preserves disk I/O functionality and can therefore load/save files after booting, or be transferred onto a disk using copier software. (Note: The default BIOS used by the [PowerPak](https://www.nesdev.org/wiki/PowerPak) may seek through files too quickly for this method to work with smaller files)
- B. Increase the value in the file amount block by 1 without adding new files. This avoids the need to add extra files (good for programs which "load everything at once") but has the downside of breaking further disk I/O functionality.

There is also an alternate bypass method which [hijacks the disk drive IRQ](https://forums.nesdev.org/viewtopic.php?p=302973#p302973) instead.

#### Porting cartridge games to FDS

##### NROM

The [NROM](https://www.nesdev.org/wiki/NROM) layout of 16/32KiB PRG-ROM + 8KiB CHR-ROM is mostly compatible with the FDS layout of 32KiB PRG-RAM + 8KiB CHR-RAM, hence the many cartridge-to-disk ports (both licensed and unlicensed) released during its commercial life. The following is an overview on how to port an existing NROM project to the FDS.

First, adjust the PRG code:

1. Ensure the PRG code can be assembled into the $6000-$DFFF area ($E000-$FFFF is mapped to the BIOS), and that variable conflicts are avoided. $DFFA-$DFFF must contain the interrupt vectors. ($DFF6 & $DFF8 can contain alternate NMI vectors)
2. Adjust the game's reset handler and main code as described in the above sections.

Once done, a disk image can then be assembled:

1. Start with the disk info block and file amount block.
2. Insert the PRG data as a new boot file. Its file type must be 0 (CPU RAM).
3. Insert the CHR data as a new boot file. Its file type must be 1 (PPU CHR).
4. Set up the license screen bypass as explained above.

##### Other mappers

The following is a list of other mappers/board configurations which can be made compatible with the FDS' memory layout & disk format.

Load once on boot:

- [iNES Mapper 185](https://www.nesdev.org/wiki/CNROM), with the Chip Select value check removed.
- [iNES Mapper 218](https://www.nesdev.org/wiki/INES_Mapper_218), if reads/writes to mirrored addresses are avoided.

With infrequent disk loading:

- [CNROM](https://www.nesdev.org/wiki/CNROM)-like mappers
- [GNROM](https://www.nesdev.org/wiki/GxROM)-like mappers
- [UNROM](https://www.nesdev.org/wiki/UxROM)
- [MMC1](https://www.nesdev.org/wiki/MMC1)
  - SEROM/SHROM/SH1ROM is the most compatible. (especially with 32KiB PRG)
  - SNROM & SKROM were common targets for disk-to-cart ports. (*Metroid*, *Kid Icarus*, *The Legend of Zelda*, etc.)

##### Notes

- If the PRG size is 16KiB or smaller and code execution is confined to CPU $8000-$BFFF, it can fit into PRG-RAM as-is - just add duplicate interrupt vectors at $DFFA-$DFFF. The remaining space can be used for FDS-specific code/data.
- Writes targeting the PRG-ROM/CHR-ROM areas must be accounted for, whether they be mapper register writes, writes intended to be harmless (e.g. *Door Door*), or writes caused by game bugs.

#### Example programs

CA65:

- <https://github.com/bbbradsmith/NES-ca65-example/tree/fds>
- <https://github.com/TakuikaNinja/FDS-BIOS-Dumper>
- <https://github.com/TakuikaNinja/FDS-Mirroring-Test>

ASM6f:

- <https://github.com/TakuikaNinja/asm6f-fds-example>

<!-- /item: programming__programming-the-fds -->

## Programming with 32K PRG banking

<!-- source: NESdev Wiki:Programming with 32K PRG banking -->
<!-- item: programming__programming-with-32k-prg-banking -->

**分類:** プログラミング

### 書式

`Programming with 32K PRG banking`

最終編集: 2026-12-09T10:57:07Z rev 24779。出典: https://www.nesdev.org/wiki/Programming_with_32K_PRG_banking

### 説明

The lack of a fixed memory area at PRG-ROM when using [mappers](https://www.nesdev.org/wiki/Mapper) with 32K PRG banking, such as [AxROM](https://www.nesdev.org/wiki/AxROM), [GNROM](https://www.nesdev.org/wiki/GxROM)/[MHROM](https://www.nesdev.org/wiki/GxROM), [GTROM](https://www.nesdev.org/wiki/GTROM) or [BNROM](https://www.nesdev.org/wiki/INES_Mapper_034#BNROM) often makes new programmers resist using those mappers. However, once the (rather complicated) setup is done, 32K banking provides different kinds of advantages compared to other banking schemes.

| ［画像: [File:画像](https://www.nesdev.org/wiki/File:%E7%94%BB%E5%83%8F)] | This page is in a **work-in-progress** state. |
|---|---|

#### Premise

"**32K PRG banking**" means that the mapper switches the entire PRG memory area at CPU $8000-$FFFF.

Because this banking style does not require complex logic electronics on the board (the higher PRG address lines are directly wired to the register), a number of mappers, especially [boards made using simple logic gates and few registers](https://www.nesdev.org/wiki/Category:Discrete_logic_mappers) often provide this style of PRG banking. On the other hand, this means if using (usually discontinued) [integrated mapper ICs](https://www.nesdev.org/wiki/Category:ASIC_mappers) such as [MMC1](https://www.nesdev.org/wiki/MMC1) or [MMC3](https://www.nesdev.org/wiki/MMC3) isn't an option, using these simple boards made up using [7400 series](https://www.nesdev.org/wiki/Category:7400_series) ICs that are still available these days can be a reasonable choice (boards like [AxROM](https://www.nesdev.org/wiki/AxROM), [GxROM](https://www.nesdev.org/wiki/GxROM) or [BNROM](https://www.nesdev.org/wiki/INES_Mapper_034#BNROM) contain **only one [74LS377](https://www.nesdev.org/wiki/74377) IC**).

32K banking can provide flexible data organization in a different way from mappers with multiple switchable banks/windows. If your data and the code that handles said data fits within a single 32 KiB bank, all of it can be put in one linear bank that *doesn't require additional bankswitching*. For example, instead of splitting the music driver and its sequence data into different banks, both of them can be included in the same bank to have its execution handled within one linear memory space.

#### Simulating a fixed bank

［画像: [File:Simulated fixed-bank diagram.png](https://www.nesdev.org/wiki/File:Simulated_fixed-bank_diagram.png)] UxROM-style 16K + 16KF banking scheme simulated with 32K banking

Including pieces of duplicated code/data in fixed area of each 32K bank *simulates a fixed-bank*, and is almost always done so in practice due to needing to place the interrupt vectors at the end of 6502 memory space. In particular, a reset stub must be included in every bank in order to initialize the PRG bank before jumping to the real reset handler.

In games using [UxROM](https://www.nesdev.org/wiki/UxROM)-style 16K + 16KF banking for example, they can be converted to use 32K banking by copying the last fixed 16 KiB bank at $C000-$FFFF to the end of each 16K bank, like from `{0,1,2,3}` to `{(0+3),(1+3),(2+3),(3+3)}`.<sup>[[1]](https://www.nesdev.org/wiki/Programming_with_32K_PRG_banking#cite_note-1)</sup> With this, the existing bankswitching code switches entire 32K banks instead of the original 16K banks, but since the data mapped at CPU $C000-$FFFF is always the same data, this successfully simulates the original banking scheme.

The size of the simulated fixed-bank doesn't necessarily have to be 16 KiB. It can be arbitrarily sized and smaller is better as it expands the switchable linear space.

If the fixed data is 4 KiB, this means the rest of the memory space (28 KiB) becomes unique per each banks. If it's 24 KiB big, it will simulate [MMC2](https://www.nesdev.org/wiki/MMC2) PRG banking where only one 8 KiB section is effectively switchable.

Although duplicating data may look like a waste of ROM space, it's become a reasonable method nowadays as now the old parallel ROM price per different storage sizes **does not differ at all** (4096 KiB programmable ROM IC can be cheaper in market than a 256 KiB ROM).

#### Executing code from different banks

Writing to the mapper while executing in ROM can crash the CPU if it's not carefully done, as the **write is applied immediately**. Code can be written in such a way that the instructions after the bankswitching operation are always valid:

```
Bank:Address
 $00:$8163   lda #7                       ; bank 7 (currently at bank 0)
 $00:$8165   sta $8000                    ; the bank is switched to 7 at the end of this instruction
 $07:$8168   lda $E11E,x                  ; the bank contains valid instructions after this point
```

Although fast, this involves invasive adjustments of code/data offsets and makes code organization more difficult and therefore this is only used in very specific situations.

##### Far-call interface

An alternative is to simulate the 65816's `JML, JSL, RTL` instructions for a far-call interface. They are like normal `JMP, JSR, RTS` instructions but involve bankswitching at the same time.

It's usually implemented using a few subroutines that exist in a fixed data location. They would-

- receive the target 16-bit address and bank number in any ways, bankswitch to the target bank and jump to the location (`JML`),
- push the 16-bit address and bank number automatically for return and jump (`JSL`),
- or pull them back in order to return from the subroutine (`RTL`).

Such implementation is usually not straightforward because of quite large amount of arguments that have to be involved in order to know where to jump to. With [*"intelligent" argument system*](https://www.nesdev.org/wiki/6502_assembly_optimisations#Use_an_"intelligent"_argument_system) this process can be simplified and straightforward to use. This section will use it as an example.

The "intelligent" argument system manipulates stack to get the bytes (arguments, in this case, the target 16-bit address and bank number) followed by the `JSR` instruction and adjust the return address accordingly.

```
  jsr s_JML                               ; Call helper subroutine (JML)
  .word reset_code_at_bank15              ; Target 16-bit address as an argument
  .byte 15                                ; Target bank number as an argument

  jsr s_JSL                               ; Call helper subroutine (JSL)
  .word subroutine_at_bank6               ; Target 16-bit address as an argument
  .byte 6                                 ; Target bank number as an argument

  jsr s_RTL                               ; Call helper subroutine (RTL)
                                          ; Arguments are not required for long-return
```

**TODO**: finish description.

```
mapper_prg_register = $8000               ; Mapper register responsible for PRG banking
; s_RESTORE_FLAGS = 1                     ; Uncomment this if CPU flags have to be saved after far-call interface

.segment "ZEROPAGE":
current_bank: .res 1                      ; Shadow variable for current 32 KiB bank

s_temp_ptr: .res 2                        ; Temporary variables used for the helper subroutines
s_jump_ptr: .res 2                        ; Another temporary pointer for jumping
s_a_saver: res 1                          ; "A" register saver
s_y_saver: res 1                          ; "Y" register saver
.ifdef s_RESTORE_FLAGS
  s_p_saver: res 1                        ; CPU flags saver
.endif
```

```
.segment "CODE"

;; ================================================================
;; s_JML: Far-jump helper function
;;
;; Usage:
;;  jsr s_JML
;;  .word target_location
;;  .byte target_bank
s_JML:
.ifdef s_RESTORE_FLAGS
  php                                     ; Push current CPU flags to stack
.endif
  sta s_a_saver                           ; Save "A" register
  sty s_y_saver                           ; Save "Y" register
.ifdef s_RESTORE_FLAGS
  pla                                     ; Pull CPU flags as 8-bit content
  sta s_p_saver                           ; Save CPU flags to a variable
.endif

  pla                                     ; Pull the return address to temporary pointer
  sta s_temp_ptr+0
  pla
  sta s_temp_ptr+1

s_finalJump:
  ldy #1                                  ; +1 offset from "jsr" instruction
  lda (s_temp_ptr),y                      ; The first byte followed by the call (16-bit jump location LSB)
  sta s_jump_ptr+0
  iny
  lda (s_temp_ptr),y                      ; The second byte followed by the call (16-bit jump location MSB)
  sta s_jump_ptr+1
  iny
  lda (s_temp_ptr),y                      ; The third byte followed by the call (target bank number)
  sta current_bank                        ; Perform bankswitching
  sta mapper_prg_register

.ifdef s_RESTORE_FLAGS
  lda s_p_saver                           ; Push saved previous CPU flags to stack
  pha
.endif
  lda s_a_saver                           ; Restore "A" register
  ldy s_y_saver                           ; Restore "Y" register
.ifdef s_RESTORE_FLAGS
  plp                                     ; Pull saved CPU flags from stack
.endif
  jmp (s_jump_ptr)                        ; Bank is switched, now jump to the location

;; ================================================================
;; s_JSL: Far-call helper function
;;
;; Usage:
;;  jsr s_JSL
;;  .word target_location
;;  .byte target_bank
s_JSL:
.ifdef s_RESTORE_FLAGS
  php                                     ; Push current CPU flags to stack
.endif
  sta s_a_saver                           ; Save "A" register
  sty s_y_saver                           ; Save "Y" register
.ifdef s_RESTORE_FLAGS
  pla                                     ; Pull CPU flags as 8-bit content
  sta s_p_saver                           ; Save CPU flags to a variable
.endif

  pla                                     ; Pull the return address to temporary pointer
  sta s_temp_ptr+0
  clc
  adc #3                                  ; And adjust return address location to skip the bytes followed by the call
  tay                                     ; Store the adjusted return address LSB to "Y" register temporarily
  pla
  sta s_temp_ptr+1
  adc #0
  pha                                     ; Push the adjusted return address back to stack (MSB first)
  tya
  pha                                     ; And then LSB from "Y" register

  lda current_bank                        ; Now push the return bank number to the stack
  pha

  jmp s_finalJump

;; ================================================================
;; s_RTL: Far-return helper function
;;
;; Usage:
;;  jmp s_RTL
s_RTL:
.ifdef s_RESTORE_FLAGS
  php                                     ; Push current CPU flags to stack
.endif
  sta s_a_saver                           ; Save "A" register
.ifdef s_RESTORE_FLAGS
  pla                                     ; Pull CPU flags as 8-bit content
  sta s_p_saver                           ; Save CPU flags to a variable
.endif

  pla                                     ; Pull the return bank number from stack
  sta current_bank                        ; Perform bankswitching
  sta mapper_prg_register

.ifdef s_RESTORE_FLAGS
  lda s_p_saver                           ; Push saved previous CPU flags to stack
  pha
.endif
  lda s_a_saver                           ; Restore "A" register
.ifdef s_RESTORE_FLAGS
  rti                                     ; Pull the flag from stack and return
.else
  rts                                     ; Normal return
.endif
```

#### Getting bytes from different bank

If loading one or more bytes from different bank is unavoidable, similiar thing done in section [*Far-call interface*](https://www.nesdev.org/wiki/Programming_with_32K_PRG_banking#Far-call_interface) has to be performed, that is:

1. receive the target 16-bit address and bank number in any ways,
2. bankswitch to the target bank number,
3. load the byte from the target 16-bit address,
4. and finally restore the bank and return to the original address.

**TODO**: explain

#### See also

##### Example projects

- [[2]](https://github.com/pinobatch/bnrom-template): CA65 example for [BNROM](https://www.nesdev.org/wiki/INES_Mapper_034#BNROM).

##### References

1. [↑](https://www.nesdev.org/wiki/Programming_with_32K_PRG_banking#cite_ref-1) [[1]](https://bacteriamage.wordpress.com/2019/03/01/how-i-learned-to-play-the-incident-and-other-gtrom-favorites-sans-the-cartridge/): Blog post describing patching some popular [GTROM](https://www.nesdev.org/wiki/GTROM) games to run from other mappers (patches).

<!-- /item: programming__programming-with-32k-prg-banking -->

## Programming with unofficial opcodes

<!-- source: NESdev Wiki:Programming with unofficial opcodes -->
<!-- item: programming__programming-with-unofficial-opcodes -->

**分類:** プログラミング

### 書式

`Programming with unofficial opcodes`

最終編集: 2025-07-02T03:16:59Z rev 22809。出典: https://www.nesdev.org/wiki/Programming_with_unofficial_opcodes

### 説明

The NES CPU has [unofficial opcodes](https://www.nesdev.org/wiki/CPU_unofficial_opcodes) that were officially discouraged, but nevertheless had specific function that can be made useful. This article covers practical ways to make use of them.

- **See: [CPU unofficial opcodes](https://www.nesdev.org/wiki/CPU_unofficial_opcodes)**

#### Disadvantages

Code written with unofficial opcodes is not portable to other variations of the CPU such as the 65C02, HuC6280, 65C816, SPC700, and the like. If sharing code between an NES program and version for another platform with a 6502 family CPU, such as Commodore 64, Atari computers, TurboGrafx-16, or Super NES, consider using unofficial opcodes only in platform-specific code, not shared code.

Because of their rarity of use, some emulators fail to implement unofficial instructions properly and will fail on games that require them.

There are no official mnemonics for unofficial instructions, so the names of various opcodes will vary between documents and implementations. Hex values are used in this document to disambiguate.

Assemblers may have poor support for unofficial mnemonics. ca65 has a [6502X mode](http://cc65.github.io/doc/ca65.html#ss4.3) that enables some of them.

Some unofficial opcodes have unpredictable behaviour, such as [opcode $8B (XAA)](https://www.nesdev.org/wiki/Visual6502wiki/6502_Opcode_8B_(XAA%2C_ANE)) which depends on analog effects.

#### Combined operations

Because of how the 6502's microcode is compressed, some opcodes that share bits with two other opcodes will end up performing operations from both opcodes. A lot of these involve a bitwise AND operation, which is a side effect of the [open-drain](https://en.wikipedia.org/wiki/Open_collector) behavior of NMOS logic. When two instructions put a value into a temporary register inside the 6502 core called "special bus", this creates a [bus conflict](https://www.nesdev.org/wiki/Bus_conflict), and the lower voltage wins because transistors can pull down stronger than resistors can pull up.

ALR #i ($4B ii; 2 cycles) Equivalent to AND #i then LSR A. Some sources call this "ASR"; we do not follow this out of confusion with the mnemonic for [a pseudoinstruction](https://www.nesdev.org/wiki/Synthetic_instructions#Arithmetic_shift_right) that combines CMP #$80 (or ANC #$FF) then ROR. Note that ALR #$FE acts like LSR followed by CLC. Unfortunately, this instruction doesn't work reliably on at least the UM6561AF-2 famiclone chip, and possibly others. ANC #i ($0B ii, $2B ii; 2 cycles) Does AND #i, setting N and Z flags based on the result. Then it copies N (bit 7) to C. ANC #$FF could be useful for sign-extending, much like CMP #$80. ANC #$00 acts like LDA #$00 followed by CLC. ARR #i ($6B ii; 2 cycles) Similar to AND #i then ROR A, except sets the flags differently. N and Z are normal, but C is bit 6 and V is bit 6 xor bit 5. A fast way to perform signed division by 4 is: CMP #$80; ARR #$FF; ROR. This can be extended to larger powers of two. AXS #i ($CB ii, 2 cycles) Sets X to {(A AND X) - #value without borrow}, and updates NZC. One might use TXA AXS #-element_size to iterate through an array of structures or other elements larger than a byte, where the 6502 architecture usually prefers a structure of arrays. For example, TXA AXS #$FC could step to the next [OAM](https://www.nesdev.org/wiki/PPU_OAM) entry or to the next [APU](https://www.nesdev.org/wiki/APU) channel, saving one byte and four cycles over four INXs. Also called **SBX**. LAX (d,X) ($A3 dd; 6 cycles) LAX d ($A7 dd; 3 cycles) LAX a ($AF aa aa; 4 cycles) LAX (d),Y ($B3 dd; 5 or 6 cycles) LAX d,Y ($B7 dd; 4 cycles) LAX a,Y ($BF aa aa; 4 or 5 cycles) Shortcut for LDA value then TAX. Saves a byte and two cycles and allows use of the X register with the (d),Y addressing mode. Notice that the immediate is missing; the opcode that *would* have been LAX is affected by line noise on the data bus. MOS 6502: even the bugs have bugs. SAX (d,X) ($83 dd; 6 cycles) SAX d ($87 dd; 3 cycles) SAX a ($8F aa aa; 4 cycles) SAX d,Y ($97 dd; 4 cycles) Stores the bitwise AND of A and X. As with STA and STX, no flags are affected.

#### RMW instructions

The read-modify-write instructions (INC, DEC, ASL, LSR, ROL, ROR) have few valid addressing modes. These instructions have three more: (d,X), (d),Y, and a,Y. Like store instructions, RMW instructions with a,X, a,Y, and (d),Y addressing modes always have a page crossing penalty even if not crossing a page. And like other RMW instructions, they take two cycles longer than a non-RMW write instruction with the same addressing modes. In some cases, it could be worth it to use these and ignore the side effect on the accumulator.

DCP (d,X) ($C3 dd; 8 cycles) DCP d ($C7 dd; 5 cycles) DCP a ($CF aa aa; 6 cycles) DCP (d),Y ($D3 dd; 8 cycles) DCP d,X ($D7 dd; 6 cycles) DCP a,Y ($DB aa aa; 7 cycles) DCP a,X ($DF aa aa; 7 cycles) Equivalent to DEC value then CMP value, except supporting more addressing modes. LDA #$FF followed by DCP can be used to check if the decrement underflows, which is useful for multi-byte decrements. ISC (d,X) ($E3 dd; 8 cycles) ISC d ($E7 dd; 5 cycles) ISC a ($EF aa aa; 6 cycles) ISC (d),Y ($F3 dd; 8 cycles) ISC d,X ($F7 dd; 6 cycles) ISC a,Y ($FB aa aa; 7 cycles) ISC a,X ($FF aa aa; 7 cycles) Equivalent to INC value then SBC value, except supporting more addressing modes. RLA (d,X) ($23 dd; 8 cycles) RLA d ($27 dd; 5 cycles) RLA a ($2F aa aa; 6 cycles) RLA (d),Y ($33 dd; 8 cycles) RLA d,X ($37 dd; 6 cycles) RLA a,Y ($3B aa aa; 7 cycles) RLA a,X ($3F aa aa; 7 cycles) Equivalent to ROL value then AND value, except supporting more addressing modes. LDA #$FF followed by RLA is an efficient way to rotate a variable while also loading it in A. RRA (d,X) ($63 dd; 8 cycles) RRA d ($67 dd; 5 cycles) RRA a ($6F aa aa; 6 cycles) RRA (d),Y ($73 dd; 8 cycles) RRA d,X ($77 dd; 6 cycles) RRA a,Y ($7B aa aa; 7 cycles) RRA a,X ($7F aa aa; 7 cycles) Equivalent to ROR value then ADC value, except supporting more addressing modes. Essentially this computes A + value / 2, where value is 9-bit and the division is rounded up. SLO (d,X) ($03 dd; 8 cycles) SLO d ($07 dd; 5 cycles) SLO a ($0F aa aa; 6 cycles) SLO (d),Y ($13 dd; 8 cycles) SLO d,X ($17 dd; 6 cycles) SLO a,Y ($1B aa aa; 7 cycles) SLO a,X ($1F aa aa; 7 cycles) Equivalent to ASL value then ORA value, except supporting more addressing modes. LDA #0 followed by SLO is an efficient way to shift a variable while also loading it in A. SRE (d,X) ($43 dd; 8 cycles) SRE d ($47 dd; 5 cycles) SRE a ($4F aa aa; 6 cycles) SRE (d),Y ($53 dd; 8 cycles) SRE d,X ($57 dd; 6 cycles) SRE a,Y ($5B aa aa; 7 cycles) SRE a,X ($5F aa aa; 7 cycles) Equivalent to LSR value then EOR value, except supporting more addressing modes. LDA #0 followed by SRE is an efficient way to shift a variable while also loading it in A.

#### Duplicated instructions

Some instructions are equivalent to others. One possible use of these is for [watermarking](https://www.nesdev.org/wiki/Watermarking) your binary if you want to make leaked executables traceable, such as copies of the ROM sent to testers or even individual cartridges sent to end users.

ADC #i ($69 ii, $E9 ii^$FF, $EB ii^$FF; 2 cycles) SBC #i ($69 ii^$FF, $E9 ii, $EB ii; 2 cycles) $69 and $E9 are official; $EB is not. These three opcodes are nearly equivalent, except that $E9 and $EB add 255-i instead of i.

#### Unimplemented addressing modes

SHX a, Y ($9E aa aa; 5 cycles) An incorrectly-implemented version of STX a,Y. Unless interrupted by DMC DMA on the 4th clock (i.e. RDY goes low between fetching the high byte of the address and the dummy read), data written is ANDed with (high byte of literal address +1). In case there's a page crossing, the high byte of the computed address is ANDed with X regardless of what RDY does. SHY a, X ($9C aa aa; 5 cycles) An incorrectly-implemented version of STY a,X. Exact same as SHX a, Y but swap X and Y.

#### NOPs

No-operation instructions do nothing at all. These can be useful for wasting a small number of cycles, or for skipping past bytes to change the program's control flow, or for adding an in-ROM breakpoint that a specially configured debugging emulator recognizes. They can also be useful for padding or watermarking.

NOP ($1A, $3A, $5A, $7A, $DA, $EA, $FA; 2 cycles) The official NOP ($EA) and six unofficial NOPs do nothing. SKB #i ($80 ii, $82 ii, $89 ii, $C2 ii, $E2 ii; 2 cycles) These unofficial opcodes just read an immediate byte and skip it, like a different address mode of NOP. One of these even works almost the same way on 65C02, HuC6280, and 65C816: BIT #i ($89 ii), whose only difference from the 6502 is that it affects the NVZ flags like the other BIT instructions. Use this SKB if you want your code to be portable to Lynx, TG16, or Super NES. [*Puzznic* uses $89](http://tasvideos.org/forum/viewtopic.php?p=306520#306520), and [*Beauty and the Beast* uses $80](http://forums.nesdev.org/viewtopic.php?p=79142#p79142). Also called **DOP**, **NOP** (distinguished from the 1-byte encoding by the addressing mode). IGN a ($0C aa aa; 4 cycles) IGN a,X ($1C aa aa, $3C aa aa, $5C aa aa, $7C aa aa, $DC aa aa, $FC aa aa; 4 or 5 cycles) IGN d ($04 dd, $44 dd, $64 dd; 3 cycles) IGN d,X ($14 dd, $34 dd, $54 dd, $74 dd, $D4 dd, $F4 dd; 4 cycles) Reads from memory at the specified address and ignores the value. Affects no register nor flags. The absolute version can be used to increment PPUADDR or reset the PPUSTATUS latch as an alternative to BIT. The zero page version has no side effects. IGN d,X reads from both d and (d+X)&255. IGN a,X has the same penalty behavior as other a,X reads, reading from a+X-256 it crosses a page boundary (i.e. if ((a & 255) + X) > 255) Sometimes called TOP (triple-byte no-op), SKW (skip word), DOP (double-byte no-op), or SKB (skip byte). CLD ($D8; 2 cycles) CLV ($B8; 2 cycles) SED ($F8; 2 cycles) These are official. CLD and SED control decimal mode, but on second-source 6502 CPUs without decimal mode such as the 2A03, they do almost nothing; their effect is visible only after a PHP or BRK. You can use them like NOP. And the V flag that CLV clears is rarely used; only ADC, BIT, SBC, the stack ops PLP and RTI, and the unofficial instructions ARR, ISC, and RRA affect it; the BVC and BVS instructions will check it.

The [clockslide](https://www.nesdev.org/wiki/Cycle_counting) (technique for delaying a variable number of cycles) can make use of some of these alternate NOP instructions to perform the slide without affecting the status flags.

#### External links

- [65xx Processor Data](http://www.romhacking.net/documents/318/)

<!-- /item: programming__programming-with-unofficial-opcodes -->

## Text compression

<!-- source: NESdev Wiki:Text compression -->
<!-- item: programming__text-compression -->

**分類:** プログラミング

### 書式

`Text compression`

最終編集: 2026-04-04T10:57:03Z rev 23714。出典: https://www.nesdev.org/wiki/Text_compression

### 説明

**Text compression** refers to techniques that allow fitting more text data into a smaller space. General-purpose compression formats that work well on a platform with relatively plentiful RAM, such as a PC, Nintendo 64, or Nintendo DS, may not work on platforms whose RAM is much smaller, such as the NES.

#### Dictionary compression and DTE

Dictionary compression is a technique where part of the character set is reserved to denote references to a "dictionary". If the byte falls into this range, a string is copied from the dictionary rather than the byte being copied verbatim. It could be considered the textual equivalent of metatiles in scrolling maps. As this compression technique does not require knowledge of past data, it is very easy to implement on machines having little memory like the NES.

Sometimes the compression may be applied recursively, where the dictionary string itself may contain references to other dictionary strings.

Dual-tile encoding, or DTE for short, is a special case of dictionary compression. It is also known as [byte-pair encoding](https://en.wikipedia.org/wiki/Byte_pair_encoding), or digram coding. In this case, the dictionary strings are all two bytes long.

Example implementations:

##### Simon's Quest (FDS/NES)

In *Dracula II: Noroi no Fuuin* and *Castlevania II: Simon's Quest*, the font is 252 symbols long, although only a small part of that is actual text symbols used in dialog text.

| Value | Meaning |
|---|---|
| 00–FA | Print this symbol. |
| FB | Denotes the end of a substring. Restores the string pointer saved by opcode FC. |
| FC | Save current string pointer. The next byte determines the string number; this number will be used to calculate the new string pointer. Interpreting will continue from that address. |
| FE | Newline. |
| FF | End of text. If used in a substring, will not return to the main string. A string that ends in FC can omit the trailing FF, if the substring ends in FF. |

Dictionary strings are arbitrary length. There is room for only one saved string pointer, so substrings can not refer to other substrings, unless it is to terminate the entire string.

The substring mechanism is heavily utilized in the FDS version for common words/phrases. (E.g. スイショウ = crystal) The cartridge versions keep this mechanism, though none of the English text utilizes it.

##### Chrono Trigger (SNES)

In *Chrono Trigger* (SNES) (all versions), the font is 768 symbols long, but a significant number of those symbols can not be printed.

| Value | Meaning |
|---|---|
| 00 | End of string. |
| 01 | Read next byte; print symbol *byte+0x100*. |
| 02 | Read next byte; print symbol *byte+0x200*. |
| 03–20 | Various text effects, references to item tables, and references to party member names. |
| 21–xx | Reference to a dictionary string. xx is a compile-time constant that determines the length of the dictionary. This number is 0x9F in the USA version and 0x3F in the Japanese version. |
| xx+1–FF | Print this symbol. |

Dictionary strings have a length limit of 255 bytes. They are not applied recursively. The dictionary strings are stored in length-data format without an end delimiter.

##### Joel Yliluoma's ppu_read_buffer test (NES)

In Joel Yliluoma's emulator test ROM ppu_read_buffer ([[1]](http://forums.nesdev.org/viewtopic.php?t=8847)) the font is 128 symbols long, and in addition to the alphabet it includes some pre-rendered substrings in variable-width font. The ROM uses a combination of DTE and dictionary for text compression. For DTE, the compression is applied recursively, in both DTE bytes. Additionally the string may contain a jump label to another string, which forms a [DAFSA](https://en.wikipedia.org/wiki/Deterministic_acyclic_finite_state_automaton) that allows the reuse of the same string suffix in different test descriptions.

| Value | Meaning |
|---|---|
| 00 | End of string. |
| 01–80 | Print this symbol. After printing, if the stack pointer is wrong, pop a byte and interpret it rather than loading the next byte from the string. |
| 81–FE | Push DTE_TABLE1[n-0x81] in stack, and interpret DTE_TABLE0[n-0x81]. |
| FF | A 16-bit word follows. This word is loaded as a new string pointer and loading continues from that address. The old string pointer is not saved. |

##### Damian Yerrick's robotfindskitten (NES)

[This implementation](http://forums.nesdev.org/viewtopic.php?f=22&t=11943) of [robotfindskitten](https://en.wikipedia.org/wiki/robotfindskitten) contains a compressor written in Python and a 6502 decompressor. Comments in the compressor (`dte.py`) refer to the method as "digram tree encoding" for two reasons: to emphasize its recursive nature and because code units aren't "tiles", especially when displayed with a proportional font. The decompressor first copies the compressed string into RAM, into the *end* of a fixed size buffer, where the first portion of the buffer (and also the string itself) doubles as a stack for the recursive DTE references. The string is then interpreted from the buffer as follows.

| Value | Meaning |
|---|---|
| 00 | End of string. This code is only interpreted when copying the compressed string. |
| 00–7F | Print this symbol, and increase the reading position in the compressed string. If the reading position is now at the end of the buffer, the string has ended. |
| 80–FF | *Replace* the current character with bpe_table[n×2+1] and decrease the reading position in the compressed string. Read bpe_table[n×2+0] and interpret it. The multiplication by 2 discards the carry. The replaced character will be interpreted next, when the decompressor again reads bytes from the compressed string. |

Decoding recursive DTE references with the hardware stack, rather than a software stack, would permit a scheme where a subroutine is repeatedly called to decompress one character at a time. (E.g. TakuikaNinja's [Dreamful Diskmag](https://github.com/TakuikaNinja/FDS-diskmag/blob/3c9044ca4698f516142bea8e9426fecd34d9a9a8/main.asm#L480) uses such a scheme to update scrolling text) The game however does not do that; it decompresses the entire string first, so that it can then perform operations like word-wrap on the decompressed text.

Ignoring the special meaning of byte 00 when decompressing means that the string itself could include raw 00 bytes, if hidden inside the bytepair tables. They could be used e.g. as newlines. The game however does not do that. Byte 0A acts as a newline, as is traditional on Linux and UNIX systems.

[The NES and Game Boy ports of 240p Test Suite](https://github.com/pinobatch/240p-test-mini) also use DTE for help text.

#### Bitrate reduction methods

##### Fixed-bit encoding

When the character set is small, such as 64 characters at most, strings could be encoded in a bitstream that packs 6 bits per character rather than 8 bits per character. This results in 20 % reduction of data size.

Main article: [Fixed Bit Length Encoding](https://www.nesdev.org/wiki/Fixed_Bit_Length_Encoding)

##### Variable-bit encodings

In variable-bit encodings different symbols are stored in different number of bits.

Example assembler code for reading a MSB-first bit stream (adopted from [Tokumaru's tile decompressor](https://www.nesdev.org/wiki/Tile_compression#Tokumaru)):

```
InitBitReader:
        ; Input:   InputStream = pointer to beginning of bitstream
        ; Output:  Y = buffer position
        ; Clobber: A,ZN
        lda #$80
        sta BitBuffer
        ldy #0
        rts

ReadBits:
        ; Input:   X = number of bits to read (1..8)
        ;          Y = buffer position (modified)
        ; Output:  A = integer read
        ; Clobber: C,ZN
        lda #0
@loop:  jsr ReadBit
        rol a
        dex
        bne @loop
        rts

ReadBit:
        ; Input:   Y = buffer position (modified)
        ; Output:  C = bit
        ; Clobber: ZN
        asl BitBuffer
        bne @ret
        pha
         lda (InputStream), y
         iny
         beq @wrap
@ret0:   rol a
         sta BitBuffer
        pla
@ret:   rts
@wrap:  inc InputStream+1
        bne @ret0
```

Ideally, you would store common symbols using few bits and infrequent symbols using more bits. Which brings us to…

###### Huffman coding

A special case of variable-bit encodings is [Huffman coding](https://en.wikipedia.org/wiki/Huffman_coding). Huffman coding defines the optimal coding for a given set of symbols based on a table of frequencies that each symbol is used.

When combined with static dictionary coding, the technique is called [Huffword](https://pineight.com/mw/?title=Huffword).

###### Arithmetic coding

Huffman coding is also a special case of arithmetic coding. In arithmetic coding, each symbol is represented by a range of binary fractions rather than a particular number of bits. As arithmetic coding was covered by a number of patents up to 1993, and it is calculation intensive, chances are no NES game uses it. However, on the Super NES, the S-DD1 and SPC7110 coprocessors implement a mathematical model that approximates arithmetic coding under license. And by 1999, a design-around called "range coding" was discovered, leading to LZMA compression.

#### LZ based methods

LZ77 operates based on references to previous decompressed data. Decompression requires that either the previous decompressed data be readable or that a sliding window of previous data be kept in RAM. This isn't very efficient on the NES for two reasons: the CPU is connected to only 2K of RAM (plus whatever is in the cartridge), and VRAM can be accessed only during vblank.

Lempel-Ziv methods are incapable of efficient random access on a low-RAM system. Random access to an LZ77 or LZ78 stream works in one of three ways:

- Decompress from the beginning to retrieve a substring. This is time-inefficient for the decompressor.
- Compress each substring independently. As LZ77 relies on correlation within a string, this makes the compressed data larger.
- Buffer the entire decompressed data in RAM. This requires more memory in the decompressor, but the tradeoff may work well on a platform with more RAM, such as the Commodore 64, Genesis, Super NES, or Game Boy Color.

*See also: [Tile compression#LZSS](https://www.nesdev.org/wiki/Tile_compression#LZSS)*

#### See also

- [Compression](https://www.nesdev.org/wiki/Compression)

<!-- /item: programming__text-compression -->

## The frame and NMIs

<!-- source: NESdev Wiki:The frame and NMIs -->
<!-- item: programming__the-frame-and-nmis -->

**分類:** プログラミング

### 書式

`The frame and NMIs`

最終編集: 2017-04-24T15:17:31Z rev 11764。出典: https://www.nesdev.org/wiki/The_frame_and_NMIs

### 説明

The [PPU](https://www.nesdev.org/wiki/PPU) generates a video signal for one frame of animation, then it rests for a brief period called vertical blanking. The CPU can load graphics data into the PPU only during this rest period. From [NMI](https://www.nesdev.org/wiki/NMI) to the pre-render scanline, the NTSC NES PPU stays off the bus for 20 scanlines or 2273 cycles. Taking into account overhead to get in and out of the NMI handler, you can probably use roughly 2250 cycles. To get the most out of limited vblank time, don't compute your changes in vblank time. Instead, prepare a buffer in main RAM (for example, use unused parts of the stack at $0100-$019F) before vblank, and then copy from that buffer into VRAM during vblank. On NTSC, count on being able to copy 160 bytes to nametables or the palette using a moderately unrolled loop, plus one 256-byte display list to OAM.

Original Source: [The frame and NMIs](http://web.archive.org/web/20090714010738/http://nesdevhandbook.googlepages.com/theframe.html) by Disch

#### VBlank, Rendering Time, and NMIs

Many tutorials don't stress how important understanding the frame layout is - in fact, most don't even cover it. At best, they'll casually say something like "you can only draw during VBlank", leaving the reader wondering what in the world VBlank is. This lack of understanding is a major cause of bugs for new NESDev'ers.

Contrary to how it may seem when you run these programs, the code is not executed instantaneously. All code takes a little bit of time to run. While the CPU is spending this time reading your program and executing code, the PPU is simultaneously doing its own work, like things related to outputting video to the TV. When your program communicates with the PPU via one of the registers, you will be poking it at different stages in this process. During some stages, the PPU will be too busy to deal with you, and you will screw things up by trying. This is why it's important to know what stage the PPU is in.

The PPU operates on a series of *frames*. The PPU does all this work to output a frame to the TV, then it repeats the exact same process for the next frame, and the next, and the next. The frame can further be split into two generalized sections: *VBlank* and *Rendering time*.

Rendering time makes up the bulk of the frame. This is the time during which the PPU is fetching tiles, evaluating sprites, and outputting pixels to the screen. The PPU is *very* busy during this time, so busy that if you try to access it with drawing code, you will screw it up and have visible and possibly disastrous glitches in your game. VBlank, on the other hand, is when the PPU is idle. This is when you can do all of your drawing code safely.

A good way to visualize this by thinking of a clock face, and imagining one frame as one hour. VBlank would be a small portion of that hour, say the first 5 minutes (when the minute hand is between 12 and 1). *No matter what you do in your program* the minute hand is always spinning around the clock, moving in and out of that 5-minute butterzone... and the PPU is always moving in and out of VBlank. In order to update the PPU in your game, you must make sure your drawing code falls within that small period of time. Failure to do this will cause all sorts of display glitches.

To make matters even more complicated, as a programmer you have no way to actually see this clock in your code, so there is no way to tell whether or not the PPU is currently in VBlank, or how close to VBlank it is, or how much VBlank time is left. There *is*, however, a way your program can be notified when VBlank first starts (as soon as the minute hand hits the 12 on the clock). This notification comes in the form of an NMI, or "non-maskable interrupt".

Every time that clock hand reaches the 12 and the PPU starts VBlank again, the PPU will attempt to notify you that this has happened. It does this by sending an NMI to your program. These NMIs can be disabled so that you don't have to use them all the time (this is controlled via [$2000 (PPUCTRL)](http://wiki.nesdev.org/w/index.php/PPU_registers#Controller_.28.242000.29_.3E_write)). However, in a game you must use them because they are the *only* [reliable] way to catch VBlank (and thus allow for realtime drawing without turning the PPU off). Plus they are the easiest, most natural, and most convenient logic framerate regulator.

Now, the drawing code I'm talking about so far is stuff that is to be drawn while rendering is enabled. In your program, you *can* disable rendering (aka, "turn off the PPU") via [$2001 (PPUMASK)](http://wiki.nesdev.org/w/index.php/PPU_registers#Mask_.28.242001.29_.3E_write). If rendering is disabled, it is perfectly sane to perform drawing code at any time (even during rendering time). This, however, does not stop that clock hand from moving. Even when 'disabled'. The PPU is still moving in and out of VBlank, and NMIs will still be generated (if enabled).

Note, however, the clear difference between NMI and VBlank. NMI is a notification, whereas VBlank is a time period. A lot of newbies wonder why their drawing code is spilling outside of VBlank when they finish it all before their `rti`. They think that because NMI happens at the start of VBlank, then `rti` must be the end of VBlank. This, of course, is totally wrong. As soon as VBlank happens, it's like a race for you to get all of your drawing code done before time is up. Time may run out long before you hit your `rti`.

#### Separating Drawing from Logic

The key to ensuring that all of your drawing code happens in VBlank is to separate your drawing code from your logic code. A lot of newbies have a "do it now" mentality when it comes to drawing. Say, for example, they want to draw a text message to the user when the A button is pressed. They might try something like this:

```
lda a_button
bne draw_message
```

This might seem like a good way to do it, but it is bad, bad, *bad*. You should almost never write code like this. This is mixing logic code (examining user input and deciding what to do) with drawing code (actually outputting something to the screen).

The reason this is bad is because drawing code requires you be in VBlank. Therefore the above code must be run in VBlank because it draws. However it also does non-drawing stuff (logic), which can be done any time. Putting logic code in VBlank means you're wasting precious VBlank time on code that doesn't need to use it. This means you burn up your VBlank time that much faster, which reduces the amount of drawing you can get done in a frame, and increases the risk of having drawing code spill outside of VBlank.

A solution to this is to *flag* that the drawing needs to be done, and then actually do it next VBlank. This could be done like so:

```
  ;; when processing game logic
  lda a_button
  beq :+          ; if a was pressed...
    inc drawflag  ; set the draw flag
:

  ;; --------------------
  ;;  then, next vblank:

  lda drawflag
  beq :+              ; if draw flag is set
    jsr draw_message  ; actually draw the message
:
```

However, this in and of itself isn't much of an improvement. `draw_message` might require some additional logic of its own. And this method isn't very versatile at all. What if there are 10 different ways the screen could update? Do we keep 10 flags and check them all every VBlank? Not very efficient. In practice, you'll want to do something a little more generalized than this, something that will work with virtually everything.

The better solution to this is to *buffer* your drawing. That is, you copy what you want drawn somewhere to memory, then copy it to the PPU next VBlank. This extra copy might seem wasteful, but in practice it isn't really. It's not as efficient as direct drawing, but the idea is you're sacrificing Rendering time (which you have lots of), to gain more VBlank time (which you have very little of). Doing a little extra work in your logic code to ease up on your drawing code goes a long way.

Buffering is a very common and practical way to accomplish drawing. In fact, you've probably already done it with sprites in your programs. When you update sprite data, you don't write to [OAM ($2004)](http://wiki.nesdev.org/w/index.php/PPU_registers#OAM_data_.28.242004.29_.3C.3E_read.2Fwrite) directly (or at least I should hope not), you write to **shadow OAM** (i.e. a 256-byte region in standard system RAM, most commonly $0200-$02FF) and then later copy that to OAM with Sprite DMA ($4014). That is the same concept that we're doing here. Instead of drawing to the PPU immediately, we're getting it ready to be drawn, and then saying "don't draw it now, draw it next VBlank".

#### Buffer Formats

In order to employ this buffering technique, you need to give yourself room for the buffer in RAM. Just like you need to designate a full page of RAM to shadow OAM, you should probably designate a significant portion of RAM to your drawing buffer. It doesn't have to be a full page, but you don't want to run out of space.

You also need to decide on a data format in which to store the information that tells your drawing code what to draw, and how to draw it. The best way to do this is to have the drawing code know as little as possible about the rest of your program. Make this format as generic and flexible as possible. Most techniques use a system where you have a chain of "*strings*" and each "string" tells the drawing code what to draw, where, and how. This is actually much simpler than it sounds. For example, here's a very simple implementation of such a format, and an example of how it would be used:

```
  byte    0 = length of data (0 = no more data)
  byte    1 = high byte of target PPU address
  byte    2 = low byte of target PPU address
  bytes 3-X = the data to draw (number of bytes determined by the length)
```

If the drawing buffer contains the following data:

```
 05 20 16 CA AB 00 EF 05 01 2C 01 00 00 
  | \___/ \____________/  | \___/  |  |
  |   |         |         |   |    |  |
  |   |         |         |   |    |  length (0, so no more)
  |   |         |         |   |    byte to copy
  |   |         |         |   PPU Address $2C01
  |   |         |         length=1
  |   |         bytes to copy
  |   PPU Address $2016
  length=5
```

Your drawing code, upon coming across this data, would then do the following:

1. Copy 5 bytes (`CA AB 00 EF 05`) to PPU address $2016
2. Copy 1 byte (`00`) to PPU address $2C01
3. Come across a length of 0, and thus stop drawing.

To make this work, you fill *this buffer* during your logic code instead of drawing straight to the PPU. Then in VBlank, you read this buffer and copy the data to the PPU. Because the format lays it out in simple terms, there isn't any heavy calculation that needs to be done to perform this drawing, and thus the drawing can be done very quickly, helping to make sure that it doesn't spill out of VBlank. A format like this is also very flexible. In fact if you make the format flexible enough, you should be able to use it for *everything in the game*.

The above format, while simple and somewhat flexible, does have one major flaw. That being it doesn't allow you to specify whether or not you want to draw vertical rows of tiles (inc-by-32). To add that functionality, you could tweak the format by adding a *flags* byte:

```
  byte    0 = length of data (0 = no more data)
  byte    1 = high byte of target PPU address
  byte    2 = low byte of target PPU address
  byte    3 = drawing flags:
                bit 0 = set if inc-by-32, clear if inc-by-1
  bytes 4-X = the data to draw (number of bytes determined by the length)
```

Same idea, but now we can draw rows or columns of tiles! This makes the format generic enough so that you can use it to do any drawing task.

But wait. We can add even more to this. What if the data we want to draw is already sitting in ROM somewhere? It's a little wasteful to copy it to RAM, then copy it to the PPU when we can just copy it straight from ROM. Maybe you want to tweak the format a bit to allow for that:

```
  byte    3 = drawing flags:
                bit 0 = set if inc-by-32, clear if inc-by-1
                bit 1 = set if copy-from-ROM, clear if copy-from-RAM

     if copy-from-RAM:
  bytes 4-X = the data to draw (number of bytes determined by the length)

     if copy-from-ROM:
  bytes 4,5 = CPU address from which to read the data
```

But *wait*, there's more! What if you want to draw a bunch of zeros? Like to clear a row of tiles or something? Why copy a bunch of zeros to RAM when you can put in a basic RLE scheme:

```
  byte    3 = drawing flags:
                bit 0 = set if inc-by-32, clear if inc-by-1
                bit 1 = set if copy-from-ROM, clear if copy-from-RAM
                bit 2 = set if RLE, clear if not RLE

     if copy-from-RAM, not RLE:
  bytes 4-X = the data to draw (number of bytes determined by the length)

     if copy-from-ROM, not RLE:
  bytes 4,5 = CPU address from which to read the data

     if RLE:
  byte    4 = single byte to repeat 'length' times
```

The possibilities are endless! Beware, however, that the more of these special conditions you add, the bigger and slower your drawing routine gets, which means less stuff can be drawn. It's up to you how far you want to go before drawing the line. Don't get too carried away with super complicated features you don't really need. Remember, the whole point of this is to simplify and quicken the process of drawing, not to make the most feature-rich routine imaginable.

One buffer format appearing in several games is [Stripe Image](https://www.nesdev.org/wiki/Tile_compression#NES_Stripe_Image_RLE). It supports both the increment and RLE modes but doesn't support copying from ROM. The [Popslide library](https://forums.nesdev.org/viewtopic.php?f=22&t=15440) can be used to rapidly copy a Stripe Image buffer from a buffer on the stack page to VRAM.

#### Buffering Other Things

Drawing code is not the only thing that can be buffered. Changes in PPU state, such as scroll changes, turning the PPU on/off, etc, can (and should) be buffered as well, provided the effect truly isn't desired immediately (timed raster effects, for example, might be desired immediately, but that's a later topic).

The first instinct for the newbie is to turn the PPU on and off directly. They'll finish all the drawing they needed to do to get the first screen to display, and they go to switch the PPU on:

```
lda #%00011000
sta $2001
```

They then are shocked to see that when they do this, the screen "jumps" because the PPU was in the middle of Rendering time when they turned it on. The solution for this is simple: Buffer the changes to $2000 (PPUCTRL) and $2001 (PPUMASK). I say you should keep variables called `soft2000` and `soft2001` (really, call them whatever you like). You should then copy these values to the real $2000/$2001 next VBlank. With this setup, when you want to turn the PPU on, you can do the following:

```
lda #%00011000
sta soft2001
```

And take comfort knowing that the PPU will be [safely] turned on next VBlank. This works for turning the PPU off as well, or any other state change. If you need the change to happen "*now*", like for instance if you want to turn the PPU off so you can draw a full new screen to the nametable you'd need to shut the PPU off before you could do any drawing. You can do the following:

```
lda #%00011000
sta soft2001
jsr WaitFrame
```

...where `WaitFrame` is a routine which waits for an NMI to occur before returning. This will ensure the state is changed before the logic code proceeds, but also makes sure the change is safe (in VBlank).

#### When to Turn Off PPU, NMIs

Drawing can be separated into two general types of drawing. You have *bulk drawing* which will happen during a major transition in a game, and you'll have *updating* which will happen constantly as the user is playing the game.

For an example of each of these types, let's say you're making an RPG where the player walks around a scrolling map. When the player takes a step, new tiles will have to be drawn to show the area of the map they're walking towards. This is an example of *updating*. Now when the player gets in a battle, or enters a town or dungeon, you'll have to draw an entirely different image on the screen. This is an example of *bulk drawing*.

Updates should be done in the method we've talked about. Buffer them, and make sure they happen in VBlank. The reason we need VBlank is because you can't switch off the PPU in order to do the drawing otherwise the visual display will black out. Could you imagine the screen flashing black every time you took a step?

Conversely, bulk drawing should *not* be done with the methods described so far. Buffering bulk drawing serves no benefit, since all the drawing couldn't fit in VBlank time anyway. What's more, turning the screen off and having it black for a few frames might even be *desirable* during such transitions. Therefore, you should [safely] switch the PPU off, then do your bulk drawing. It doesn't even hurt to put the bulk drawing right in with the logic code! Go ahead and mix it right in. The only reason that was a bad idea before is because you want to keep unnecessary logic code out of precious VBlank. But now since the PPU is off and we can draw whatever we want, that's a nonissue.

The one exception to the "everything is safe if PPU is off" rule is palette updates. Palette updates should be in VBlank (buffered), even if the PPU is off. This is due to a particular quirk of the NES PPU where pointing its I/O address at the palette while rendering is disabled will cause it to display that particular color on the screen - it won't *kill* anything, but you'll have a weird "rainbow stripe" flash across your screen. This isn't terribly relevant if your game is still booting up, though.

Now you might be thinking, "Well if I'm doing a bulk drawing routine, I want to disable NMIs too because I don't want an NMI to interrupt me while I'm drawing." That is a reasonable thought, but ultimately it's a bad way to go. As a general rule of thumb, *leave NMIs on all the time*. The only time they should be off is during your startup code where you're initializing everything. After that, once you turn them on, leave them on unless you have a very compelling reason to turn them off. There are many reasons for this:

- If you code your NMI handler properly, it will know to do nothing when it has nothing to do. There's no real harm in letting it run even if you don't need it to (other than losing a very small handful of cycles).
- There are things you might want to happen every frame, even during these transitions. For example, you might want the music to keep playing rather than require it pause/stop during the transition. This can be done by updating the music engine in your NMI handler, but is virtually impossible to do if you disable NMIs.
- Once you turn NMIs off, it is very easy to forget to turn them back on. What's worse, if you forget to read $2002 and you turn them on in the middle of VBlank, it will immediately trigger an NMI and cause your handler to run past the end of VBlank, starting all sorts of havoc.

#### Take Full Advantage of NMI

Another newbie issue is that they are often unsure how to use NMI. Some of them either have NMI change a single variable and exit immediately ("everything in main"), or they enable NMIs, then run the main code into an infinite loop, and have their whole game run from the NMI handler ("everything in NMI"). Both of these are ill advised for a full, complex game. If you've done things this way, don't feel bad - even some *commercial games* do it like that. So it's not that those methods don't work, it's just that they're not as advantageous.

What you should realize is that your NMI handler is extremely valuable in that (provided you leave NMIs on) it is the only area of code in your program that is *guaranteed* to run every single frame. Not only every frame, but every *VBlank*. Utilizing this gives you a much tighter grip around how you want the game to operate.

The shortcomings of these "everything in XXX" approaches are that they handle game slowdown poorly, and prevent you from doing some basic things that you should be able to do. For example, taking the "everything in NMI" approach causes all sorts of problems:

- You probably have to disable NMIs when one trips, then re-enable them when logic is done. Otherwise an NMI could trip when you're still doing NMI stuff, which could be disastrous.
- You can't keep the music updated during slowdown, or during bulk drawing transitions, because NMIs will be disabled.
- Slowdown will cause you to "miss" frames. If you're doing a screen split or other raster effect, you won't be able to set it up properly, and the status bar or other effect will be visually glitchy in the next frame.

The "everything in main" approach is none better, and it suffers from the same problems, just introduced differently.

So how do you use NMI to take full advantage of it? All you have to do is keep it enabled all the time, and have it do things that you will always want done every frame. You can have a series of flags to make some tasks conditional for some frames (so you don't have to draw anything if there's nothing to draw, etc). Here's an example of what a better NMI handler and some supporting routines might look like:

```
   ;---------------------------------------

   ;  note I use 'varname = x' for simplicity, but there are many good reasons not
   ; to use this method in a real game.  Assume all these variables have a
   ; unique space in memory

   ; designate a oam and drawing buffer
   oam          = $0200    ; shadow oam
   drawingbuf   = $0300    ; buffer for PPU drawing

   ; other variables
   soft2000     = x    ; buffering $2000 writes
   soft2001     = x    ; buffering $2001 writes

   needdma      = x    ; nonzero if NMI should perform sprite DMA
   needdraw     = x    ; nonzero if NMI needs to do drawing from the buffer
   needppureg   = x    ; nonzero if NMI should update $2000/$2001/$2005
   sleeping     = x    ; nonzero if main thread is waiting for VBlank

   xscroll      = x
   yscroll      = x

   ;--------------------------------------
   ; WaitFrame - waits for VBlank, returns after NMI handler is done

   WaitFrame:
     inc sleeping
     @loop:
       lda sleeping
       bne @loop
     rts

   ;--------------------------------------
   ; DoFrame - same idea as WaitFrame, but also does some other stuff
   ;   that the game logic will want done every frame.  Things that
   ;   shouldn't be put in NMI

   DoFrame:
     lda #1
     sta needdraw
     sta needoam
     sta needppureg
     jsr WaitFrame
     jmp UpdateJoypadData

   ;--------------------------------------
   ; NMI - the NMI handler

   NMI:
     pha         ; back up registers (important)
     txa
     pha
     tya
     pha

     lda needdma
     beq :+
       lda #0      ; do sprite DMA
       sta $2003   ; conditional via the 'needdma' flag
       lda #>oam
       sta $4014

  :  lda needdraw       ; do other PPU drawing (NT/Palette/whathaveyou)
     beq :+             ;  conditional via the 'needdraw' flag
       bit $2002        ; clear VBl flag, reset $2005/$2006 toggle
       jsr DoDrawing    ; draw the stuff from the drawing buffer
       dec needdraw

  :  lda needppureg
     beq :+
       lda soft2001   ; copy buffered $2000/$2001 (conditional via needppureg)
       sta $2001
       lda soft2000
       sta $2000

       bit $2002
       lda xscroll    ; set X/Y scroll (conditional via needppureg)
       sta $2005
       lda yscroll
       sta $2005

  :  jsr MusicEngine

     lda #0         ; clear the sleeping flag so that WaitFrame will exit
     sta sleeping   ;   note that you should not 'dec' here, as sleeping might
                    ;   already be zero (will be the case during slowdown)

     pla            ; restore regs and exit
     tay
     pla
     tax
     pla
     rti

   ;-----------------------------------------
```

With the above code structure, all your program has to do is keep NMI enabled, and all your drawing, scroll setting, and music updating will be done automagically. All you have to do from there is put the stuff you want drawn in your drawing buffer, and `jsr` to 'DoFrame' to keep the game going. It couldn't be easier! This will allow you to keep your logic code easy to follow and straightforward, as well as providing all the other benefits talked about in this doc.

A few things to note about the order and the way in which this example routine does things:

- Timing-critical stuff (drawing code) is done first. Then it moves on to setting the scroll, then to stuff that can be done any time (music updating).
- Nearly everything is conditional (you can make everything conditional if you want). Making the drawing and DMA conditional will prevent the NMI from drawing data that is "not yet finished" (for example, if NMI occurs while you're filling one of the buffers).

#### Being Interrupt-Aware

The above mentioned approach might seem bulletproof. NMI just does its own thing, the logic code is freed from timing concerns, and all you have to do to make it work is update a few variables when you want an onscreen change. Really, though, this approach opens itself up to a different set of problems that the "everything in XXX" methods don't normally have to worry about. Because your handler for NMIs (and your handler for IRQs, for that matter) are doing a substantial workload, and because they are left enabled most/all of the time, they can cause conflicts with your main code and can really cause you serious problems if they happen when your logic code isn't expecting them. In order to prevent these *conflicts* from occurring, your code needs to be *interrupt-aware*.

Conflicts, in this context, are when the NMI/IRQ changes something (either a variable, reg, or other system state) that the main code is using, resulting in the main code doing something *totally* unexpected. A very simple way to visualize this is changing a 6502 reg:

```
;;  if this is your NMI handler
NMI:
  lda #0
  rti

;;  and if you do this somewhere else in your program

RefillPlayerHP:
  lda playermaxhp
  sta playerhp
  rts
```

Do you see the problem? It's subtle, but `RefillPlayerHP` might actually end up *killing* the player! The reason why is because NMIs can happen any time, and if an NMI happens between your `lda` and `sta` commands, you get totally screwed. Here's a flow of what might happen:

```
  lda playermaxhp
                   ; -------->NMI------>
                                      lda #0
                                      rti
                   ; <--------RTI<------
  sta playerhp
  rts
```

The problem is much more obvious when you draw it out like this. You can see that if an NMI happens at that point, you'll be setting the player's hp to zero, instead of refilling it.

Believe it or not, this is *much* more likely to happen than you might think. And if you're using IRQs, it's almost a guarantee that cases like this will come up. What's worse, these problems are *very* hard to diagnose from the symptoms, because they're not easily reproduced. This is why it's so important for your code to be interrupt-aware from day 1.

An easy and very common solution to this particular problem is to backup and restore the 6502's registers by pushing them to the stack first thing in your NMI and IRQ handlers and then restoring them just before your `rti`. This is why many examples (including my example NMI handler above) start with the `pha txa pha tya pha` business. This ensures that A, X, and Y will be unchanged from their original value when NMI exits.

It's not just cpu registers, though. Variable conflicts can also occur. Say you have a generic `ptr` variable that you use somewhere in your logic code to read map data that you're loading. And say the NMI handler is also using it in its drawing routine. The conflict here happens if an NMI occurs during your map loading routine. NMI will overwrite the pointer with what it needs, and when control returns to the main path, you'll start reading map data from whatever NMI was pointing to, rather than what you really wanted.

The solution here is also very simple and easy. Just *do not* have NMI or IRQ share variables or RAM space with your main code (or with each other -- remember that while an IRQ during NMI is impossible, an NMI during IRQ is very possible!). Of course, you'll still need some variables that both your interrupts and your main code use in order to communicate between them, such as `needdraw` in the above example.

Beware, however, that these variables need to be quickly accessible. You are most vulnerable to conflicts when something critical takes multiple instructions. For example, looking at the above you might think "He's got 3 'needsomething' flags up there, and they're all separate variables. That's wasteful. I'm going to combine all of those into a single variable where each bit is a flag." Sounds smart, right? Use 1 byte of RAM instead of 3, and all the flags are consolidated into a single variable. The downside to this, however, is it makes you vulnerable to conflicts because changing a flag now requires a *series* of instructions, rather than a single `sta` command:

```
  lda needflags     ; grab the need flags
  ora #NEEDFLG_DMA  ; flip on the flag marking sprite DMA
  sta needflags     ; write back
```

The conflict here happens when NMI trips between the `lda` and `sta` commands, and when the NMI routine changes `needflags`. This *will* happen sometimes. For instance, the previous NMI handler example performs `dec needflags` after it finishes drawing. It's a good thing that it does this, because otherwise it will waste time drawing the same thing over and over every frame.

Another interesting and often overlooked problem is a subtle *system state* change. Say you're doing a bulk drawing routine and you set the PPU address to $2400:

```
  lda #>$2400
  sta $2006
  lda #<$2400
  sta $2006

;; elsewhere, in your NMI handler:
NMI:
  pha
  bit $2002    ; clear vblank flag

  lda xscroll  ; set the scroll
  sta $2005
  lda yscroll
  sta $2005

  pla
  rti
```

Harmless, right? But there is a disastrous conflict there. Do you see it? It happens when an NMI occurs between the $2006 writes. It's bad in two ways:

1. `bit $2002` will reset the PPU toggle so that the next write to $2006 is the *first* write. This means that your main code won't actually be setting the PPU address to $2400, because the second write actually becomes another first write because of the toggle.
2. Setting the scroll changes the temp PPU address (aka `loopy_t`). This messes with the address the main code is trying to set with its $2006 writes.

Yet another example of this happening is on mappers which require two or more writes in order to bankswitch. If the NMI or IRQ also needs to bankswitch, you have yourself yet another conflict.

Just remember the key to being interrupt-aware is to spot vulnerabilities. You're most vulnerable when something seemingly basic takes several instructions to do. Just be extra careful when writing code like that in your program, and make state changing code in your NMI/IRQ handlers conditional so that your main code can disable it for sections where it might introduce conflict vulnerabilities.

<!-- /item: programming__the-frame-and-nmis -->

## Tile compression

<!-- source: NESdev Wiki:Tile compression -->
<!-- item: programming__tile-compression -->

**分類:** プログラミング

### 書式

`Tile compression`

最終編集: 2026-09-28T18:06:51Z rev 24324。出典: https://www.nesdev.org/wiki/Tile_compression

### 説明

**Tile compression** refers to techniques that allow fitting more graphics data into a smaller space. Programs using [CHR ROM](https://www.nesdev.org/wiki/CHR_ROM_vs._CHR_RAM) cannot use compressed tiles, as their tile data must be stored in the PPU's native format. But programs using CHR RAM can process tile data while copying it from PRG ROM to CHR RAM, and this processing allows storing more tiles in the same space.

#### Run-length encoding

[Run-length encoding](https://en.wikipedia.org/wiki/Run-length_encoding) transforms runs of identical bytes into a shorter sequence of bytes that specifies the length of the run.

In NES tile data, byte-level run-length encoding works well when a row of 8 pixels in a tile is identical to the row above it. It also works well for [nametable](https://www.nesdev.org/wiki/PPU_nametables) data because a horizontal run of blank tiles becomes a single tile.

Pixel-level run-length encoding is much slower but can achieve impressive results within a tile.

There are several different RLE data formats.

##### PCX

The [PCX](https://en.wikipedia.org/wiki/PCX) image format became popular on PC.

| Value | Meaning |
|---|---|
| 00-BF | Write this byte to the output. |
| C0-FF | Read another byte, and write it to the output *n* - 192 times. |

##### PackBits

The [PackBits](https://en.wikipedia.org/wiki/PackBits) format was invented by Apple for MacPaint. It is also used in TIFF files and a few homebrew releases by [Damian Yerrick](https://www.nesdev.org/wiki/User:Tepples).

| Value | Meaning |
|---|---|
| 00-7F | Copy *n* + 1 bytes from input to output. |
| 80 | No operation |
| 81-FF | Read another byte, and write it to the output 257 - *n* times. |

##### Konami RLE

This format is used in the U.S. version of *Contra*, and the Japanese version of *Simon's Quest*. It can be decoded and encoded with the Python program [GraveyardDuck](https://www.romhacking.net/utilities/554/). Compression ratio is more or less identical to PackBits.

| Value | Meaning |
|---|---|
| 00-80 | Read another byte, and write it to the output *n* times. |
| 81-FE | Copy *n* - 128 bytes from input to output. |
| FF | End of compressed data. |

*Blades of Steel* uses a subset of this format reserving a special value for jumping to a new PPU address. See: [Blades of Steel DataCrystal reference](https://datacrystal.romhacking.net/wiki/Blades_of_Steel:ROM_map)

##### Bakutoushi Patton-kun RLE

This format is used in *Bakutoushi Patton-kun* for CHR and PRG files loaded from disk. It can be decoded with the C and Python programs found [here](https://www.romhacking.net/forum/index.php?msg=466349).

The bit-fields and terminator value were likely chosen based on frequency analysis of the source data.

| Value | Meaning |
|---|---|
| 000nnnnn | Copy *n* + 1 bytes to the output. |
| CCCnnnnn | If *C* >= 3, copy *C* + 1 bytes to the output *n* + 1 times. Otherwise, copy *C* bytes to the output *n* + 1 times. |
| 101xxxxx | End of compressed data. |

##### GBA RLUnComp

The BIOS of the Game Boy Advance and Nintendo DS contains a decompressor for an RLE format very similar to PackBits and Konami. As described in [GBATEK](http://problemkaputt.de/gbatek.htm#biosdecompressionfunctions), it has a 4-byte size header followed by this:

| Value | Meaning |
|---|---|
| 00-7F | Copy *n* + 1 bytes from input to output. |
| 80-FF | Read one byte from input and write it to output *n* - 125 times. |

##### PB53

［画像: [File:PB53 illustrated.png](https://www.nesdev.org/wiki/File:PB53_illustrated.png)] Example of a tile encoded with PB53

This codec was conceived by Damian Yerrick as an alternative to PackBits for the [Action 53](https://www.nesdev.org/wiki/Action_53) multicart, and a Python packer and 6502 unpacker are included in the Action 53 menu distribution. Unlike freeform RLE formats such as Konami and PackBits, PB53 operates on 16-byte units, making it easy to divide the decompressed data into fixed-size packets to be sent to the PPU during vblank while rendering is turned on. Like [LZSS](https://en.wikipedia.org/wiki/LZSS), PB53 uses [unary coding](https://en.wikipedia.org/wiki/unary_coding) on the lengths of literal runs to save on overhead from switching between literal and run modes. This means that like LZSS, it has a worst case expansion of 12.5%, but it works fairly well on real tile data and OK on nametable data, which have shorter runs than the high-resolution files for which PackBits was designed. It also has a special mode to accommodate the layout of Shiru's NROM games *LAN Master*, *Lawn Mower*, and *Chase*, which have many identical tiles between the two pattern tables to allow tile animation.

Each tile consists of several 8-byte planes, two planes in the NES implementation. For the first plane in a tile:

| Value | Meaning |
|---|---|
| 00-7F | PB8: After this control byte, copy the following byte from input to output. Then, for each bit in the control byte from 6 to 0, if the bit is 1, repeat the previous byte; otherwise, copy another byte from the input. This is somewhat similar to how control bytes are formatted in LZSS. |
| 80 | Write eight $00 bytes. |
| 81 | Write eight $FF bytes. |
| 82 | Copy one tile (16 bytes) starting one tile back. (Used for a repeated tile, such as the unused tiles in many games.) |
| 83 | Copy one tile starting one segment back, usually 4096 bytes. (Used for pattern tables that share tiles, as seen in several Shiru games. The decoder switches between two instances one segment apart, each with its own input stream and output buffer.) |
| 84 | Write sixteen $00 bytes. (Solid color 0) |
| 85 | Write eight $FF bytes then eight $00 bytes. (Solid color 1) |
| 86 | Write eight $00 bytes then eight $FF bytes. (Solid color 2) |
| 87 | Write sixteen $FF bytes. (Solid color 3) |

For other planes:

| Value | Meaning |
|---|---|
| 00-81 | Same as first plane |
| 82 | Copy previous 8 bytes. (Used for 1-bit tiles with colors 0 and 3.) |
| 83 | Copy previous 8 bytes, bit-inverted. (Used for 1-bit tiles with colors 1 and 2.) |

PB8 is the same as PB53 except that bit 7 of the control byte is not special: it still means repeat the previous byte. It is used in all three of Retrotainment's *Haunted* games, as well as *Full Quiet*, *Garbage Pail Kids: Mad Mike and the Quest for Stale Gum*, the *Cease & Desist* demo, and the title screen of *Xcavator*. From [July 2019](https://github.com/LIJI32/SameBoy/commit/4504de828a188b520a324687a1181af6c45a7e3a) to [May 2020](https://github.com/LIJI32/SameBoy/commit/cb738190be6abca03d1cd3265440908107168a47), the workalike boot ROM included with the Game Boy Color emulator SameBoy used PB8 for the emulator's logo.

PB16 is similar to PB8 with one change: each 1 bit means a repeat of the value two bytes back. (Bit 7 is not special, unlike in PB53.) This distance of two bytes is better for Game Boy and Super NES tile data and Super NES tile maps. It is used in the Game Boy ports of 240p Test Suite and *Magic Floor*.

PB8 and PB16 inspired the creation of PB12 for the SameBoy emulator's boot ROM. So-called "PB12" by NieDzejkob (Jakub Kądziołka) is tuned to the statistics of the 3-color antialiased version of the SameBoy logo. Control bytes are interleaved with literal bytes. Control byte 00000001 is a terminator and thus must not occur in the byte stream. Otherwise, each 2 or 4 bits of the control correspond to a 4-bit word.

| Value | Meaning |
|---|---|
| 00 | copy next byte from input |
| 0100 | Copy 1 byte back, ORed with the same byte shifted left 1 |
| 0101 | Copy 1 byte back, ANDed with the same byte shifted left 1 |
| 0110 | Copy 1 byte back, ORed with the same byte shifted right 1 |
| 0111 | Copy 1 byte back, ANDed with the same byte shifted left 1 |
| 10 | Copy 2 bytes back |
| 11 | Copy 1 byte back |

##### RLEINC

This RLE variant was used by Joel Yliluoma in the Simon's Quest retranslation project. It is very efficient when compressing nametables, which often contain redundancy in more complex forms than simple runs of repeating bytes. Examples include brick walls, which repeat two tiles, and complex graphics that is formed from an ascending series of successive tiles. For bitmap compression, it is slightly inferior to simpler RLE methods.

| Value | Meaning |
|---|---|
| 00–3F | LIT: Copy (n+1) bytes from input to output *backwards* |
| 40 | END: End of stream |
| 41–7F | SEQ: Read next byte b. Put b, (n−0x3F) times; add 1 to b after each iteration |
| 80–9F | DBL: Read next byte b1, and next byte b2. Put b1, (n−0x7D) times; swap b2 and b1 after each iteration |
| A0–FF | RUN: Read byte b. Put b, (0x101−n) times. |

A compressor for this scheme can be found at <http://bisqwit.iki.fi/src/nes-ppu_rleinc_compress.php.txt> (PHP), and a decompressor at <http://bisqwit.iki.fi/src/nes-ppu_rleinc_v2b.inc> (CA65).

JRoatch made [PBJ](http://forums.nesdev.org/viewtopic.php?p=161617#p161617), which adds the PB8 mode from PB53 and a common-byte mode to a modified RLEINC.

##### Bit-based RLE

Most RLE schemes deal with whole bytes. There are also schemes where the compressed data forms a bitstream, that contains integers of different bit widths.

When compressing the combined tile graphics of Super Mario Bros. and Kirby's Adventure, a simple reference RLE algorithm (PackBits) gets a 12% reduction in data size. However, if the algorithm is modified as indicated below, a 21% reduction is achieved. For comparison, the graphics specialized algorithm in PB53 achieves 25% for that data set. Tokumaru compression manages to reduce the data by 41%.

| Bit sequence | Meaning |
|---|---|
| 0000 | End of stream. |
| 0nnn | Copy the next n×8 bits, i.e. *n* bytes, to the output. |
| 1nnn | Read the next 8 bits, and output this byte n+2 times. |

A possible reason why bit-based compression methods are not popular on the NES is that bit-shifts are cumbersome and slow with the 6502 CPU, as it can only shift one bit at a time. The above algorithm is still relatively simple to implement, as it operates on units of 4 bits for the input and full bytes for the output. Coincidentally, it also produced the best compression out of all bit-based RLE algorithms that were brute-force-tested for that dataset.

##### NES Stripe Image RLE

A RLE format mostly used by Nintendo for use in their Arcade ports as well as their Mario games, Also used in some homebrew games!

Format: dest, len, data, [dest, len, data, ]* end

dest: PPU destination address (2 bytes, big endian), to be written to $2006

len: Length (Byte) of PPU Buffer Data:

| Length Value | Meaning |
|---|---|
| 00-3F | Literal to right: Copy *n* + 1 bytes to video memory addresses increasing by 1 |
| 40-7F | Run to right: Copy one byte *n* - 63 times to video memory addresses increasing by 1 |
| 80-BF | Literal down: Copy *n* - 127 bytes to video memory addresses increasing by 32 |
| C0-FF | Run down: Copy one byte *n* - 191 times to video memory addresses increasing by 32 |

data: PPU Data to display

end: End of Data marker. Early games use $00; later games (particularly those with CHR RAM) may use any value with bit 7 set ($80-$FF) to allow writing to the first 16 tiles of video memory.

The FDS BIOS provides a routine to decode a [variant](https://www.nesdev.org/wiki/FDS_BIOS#VRAM_transfer_structure) of this format with support for callable substructures.

See also [Popslide](https://forums.nesdev.org/viewtopic.php?f=22&t=15440), a video memory update buffer framework using the NES stripe image RLE format.

##### SNES Stripe Image RLE

Same RLE format used by Nintendo as above, but for SNES.

Format: dest, len, data, end

dest: PPU Destination: $2116 and $2117

len: Length (Word) of PPU Buffer Data:

| Length Value | Meaning |
|---|---|
| 0000-3FFF | Copy *n* + 1 bytes to PPU buffer |
| 4000-7FFF | Copy *n* + 1 bytes to PPU buffer, with RLE |
| 8000-BFFF | Copy *n* + 1 bytes to PPU buffer, increment 32 bytes |
| C000-FFFF | Copy *n* + 1 bytes to PPU buffer, with RLE, increment 32 bytes |

data: PPU Data to display in 2-byte increments (or word increments)

end: Unlike the NES version, the end byte is $FF or $FFFF.

##### Game Boy Printer

This is an algorithm used by the [Game Boy Printer](https://en.wikipedia.org/wiki/Game_Boy_Printer) accessory that allows for combining runs and raw bytes.

| Value | Meaning |
|---|---|
| 00-7F | Copy *n* + 1 bytes from input to output. |
| 80-FF | Read another byte, and write it to the output *n* - 126 times. |

#### Pixel based

##### Codemasters

This is a Markov chain (predictive) algorithm that packs predictions in varying number of bits. It works on packets measured in whole tiles, and compresses mostly pixel by pixel, making it slow. [Explained on forum](http://forums.nesdev.org/viewtopic.php?p=48658#p48658).

###### Tokumaru

Tokumaru discovered an improvement to the way the frequency tables are changed in Codemasters algorithm, and [released](http://forums.nesdev.org/viewtopic.php?p=54230#p54230) the compressor and decompressor as open source. And open-source rewrite of the encoder and decoder with slightly better performance can be downloaded at: <http://bisqwit.iki.fi/source/tokumaru.html>

The compressed data begins with a byte that tells how many tiles it encodes. 256 is maximum. Technically this byte can be ignored, if you already know how many tiles you are going to decode.

After the byte, any number of blocks follows. Each block begins with a *color description table*. This table tells how to encode transitions between colors in tiles belonging to this block.

There are four elements in this table, from 3 to 0, for color *n*. Each element begins with a two-bit integer *ncolors[n]*, that tells how many different colors that may follow a pixel of this particular color. After the number of colors, comes a pivot color *a* that is encoded as follows:

| Value | Applicable when | Meaning |
|---|---|---|
| nothing | *ncolors[n]=0* | No pivot color |
| 1 bit: 0 | *ncolors[n]>0* | Pivot color *a* is 1 if *n < 1*, 0 otherwise. |
| 2 bits: 10 | *ncolors[n]>0* | Pivot color *a* is 2 if *n < 2*, 1 otherwise. |
| 2 bits: 11 | *ncolors[n]>0* | Pivot color *a* is 3 if *n < 3*, 2 otherwise. |

The table of transition colors is then calculated using *n*, *a*, and the number of colors *ncolors[n]*. First, two other colors *b* and *c* are calculated. They are the first color indexes that are neither *n* nor *a*. E.g. if *a=2* and *n=1*, *b* and *c* become 0 and 3 respectively.

| When *ncolors[n]* is | Table of possible transition colors *next[n]* is |
|---|---|
| 0 | [] |
| 1 | [a] |
| 2 | [b,c] |
| 3 | [a,b,c] |

For compression purposes, ideally *ncolors[n]* should be chosen to be the numbers of distinct colors that actually can follow the color *n*, based on measuring the tile data, and, if *ncolors[n]=3*, the pivot color *a* should be the color that is transitioned into most often from color *n*. This transition in tile data will be encoded in two bits, while the other transitions are encoded in three bits. For other values of *ncolors[n]*, the choice of pivot color is mandated by the actual possible colors.

After the *color description table*, comes *tile data* encoding 16 bytes, or 8×8 pixels. Each tile is comprised of eight *rows* of pixels. Each pixel row begins with 1 bit, that tells whether the row is to be copied. If the bit is set, the previously decoded row is duplicated, and no other data is encoded for this pixel row. At the start of the block, the "previously decoded row" is assumed to contain zero bytes. The previous row is not reset between different tiles, unless a new block begins. If the bit was clear, eight pixels follow for *x* coordinates 0 to 7. Each pixel is encoded as follows, depending on the color *c* of the previous pixel:

| Value | Applicable when | Meaning |
|---|---|---|
| 2 bits | *x = 0* | The color of the first pixel *c* is encoded as a 2-bit integer. |
| nothing | *ncolors[c]=0* | *c* does not change, and nothing is encoded. |
| 1 bit: 1 | *ncolors[c]>0* | *c* does not change from previous pixel. |
| 1 bit: 0 | *ncolors[c]=1* | *c* becomes *next[c][0]*. |
| 2 bits: 00 | *ncolors[c]>1* | *c* becomes *next[c][0]*. |
| 2 bits: 01 | *ncolors[c]=2* | *c* becomes *next[c][1]*. |
| 3 bits: 010 | *ncolors[c]=3* | *c* becomes *next[c][1]*. |
| 3 bits: 011 | *ncolors[c]=3* | *c* becomes *next[c][2]*. |

After each full tile, if there are still remaining tiles to be decoded, comes one bit that tells what comes next. Value 1 means a new block start, with a new *color description table*. Value 0 means that more *tile data* will follow.

#### Common byte

##### Oracle common byte

This codec, used in *The Legend of Zelda: Oracle of Seasons* and *The Legend of Zelda: Oracle of Ages* according to [Dwedit](http://forums.nesdev.org/viewtopic.php?p=130355#p130355), is roughly comparable to RLE in complexity. For each 16-byte block, the compressor determines the most common byte in that block. The compressed data for each block starts with a 2-byte mask, then the most common byte, then other bytes in order that aren't the most common.

To decode a block: First read the two-byte mask. If the entire mask is zero, set the bit corresponding to the first byte to true. Then read the most common byte. For each bit in the mask, if the bit is 1, write the most common byte to output; otherwise, copy one byte.

Maximum expansion is 12.5% for any block that has 16 different bytes in it: two bytes of mask and 16 bytes of data.

#### LZSS

A lot of games on platforms after the NES use [LZ77](https://en.wikipedia.org/wiki/LZ77) family compression methods such as [LZSS](https://en.wikipedia.org/wiki/LZSS), which generalizes run-length encoding to allow copying data from several bytes ago, not just the previous byte. Few NES games use LZ77 because the NES's limited work RAM and limited access to video memory make it difficult to resolve back references. (Fewer still use LZW or any other LZ78-based method because of patents that subsisted through the NES, Super NES, and Nintendo 64 eras.)

In LZSS, the mask contains 8 commands, each either to copy a literal byte or to copy a back reference. determines whether the next 8 things are literal bytes or back references. Once all commands have been processed, read another mask.

Read a mask byte from input. For each bit in the mask byte: If the bit is 0, this is a literal: Copy one byte from input to output. Otherwise, this is a back-reference: Read and decode a length and distance from input. These will be positive integers. Copy *length* bytes from the previous output, *distance* bytes before now, to output.

LZSS flavors vary mainly in how they encode lengths and distances.

##### LZ77UnComp

The BIOS of the Game Boy Advance and Nintendo DS has a built-in decompressor for a straightforward LZSS flavor with 3- to 18-byte references into the previous 4096 bytes of output. The data format is described in [Martin Korth's GBATEK](http://problemkaputt.de/gbatek.htm#biosdecompressionfunctions).

Caution: In data intended for decompression directly to the GBA or DS video memory, the second byte of a 16-bit word cannot refer to the first byte of the same word. So the encoder must not write a run with distance 1 that starts at an odd offset.

##### Oracle LZ

This flavor of LZSS is used in *The Legend of Zelda: Oracle* games for Game Boy Color according to [Dwedit](http://forums.nesdev.org/viewtopic.php?p=130355#p130355).

An entire compressed block can be compressed with one of two subtypes of Oracle LZ: short word mode and long word mode. Short words use references of 2 to 8 bytes into the previous 32 bytes of output, and long words use references of 3 to 33 bytes into the previous 2048 bytes. (A length value of 0 means read an additional byte and use that as the length.) Only short words would work very well on NES.

##### Pokémon LZ

This compression scheme is used in the second-generation Pokémon games on the Game Boy. It is used for bitmap compression.

A byte n is read and split into two parts: code = n >> 5, and c = n & 0x1F. Byte 0xFF marks the end of the stream. Otherwise the *code* is interpreted as follows:

| code | Meaning |
|---|---|
| 0 | Copy the next *c* + 1 bytes to the output. |
| 1 | Read another byte, and write it to the output *c* + 1 times. |
| 2 | Read another byte b1 and byte b2, and write byte b1 to the output *c* + 1 times, swapping b1 and b2 after each write. |
| 3 | Write a zero byte (0x00) to the output *c* + 1 times. |
| 4 | Read byte b. If b < 0x80, then read byte b2; offset is b×256+b2 bytes from the output stream beginning. Else offset = b bytes *behind* from the current output stream end. Copy *c* + 1 bytes from the output stream at offset to the output. |
| 5 | Read byte b. If b < 0x80, then read byte b2; offset is b×256+b2 bytes from the output stream beginning. Else offset = b bytes *behind* from the current output stream end. Copy *c* + 1 bytes from the output stream at offset to the output, *reversing the bits in each byte*. |
| 6 | Read byte b. If b < 0x80, then read byte b2; offset is b×256+b2 bytes from the output stream beginning. Else offset = b bytes *behind* from the current output stream end. Copy *c* + 1 bytes from the output stream at offset to the output, *decrementing the read position after each write* (i.e. reverse the data). |
| 7 | Read another byte b. Change code = (c >> 2), and change c = (c & 3) × 256 + b. Re-interpret code according to this table. |

##### Chrono Trigger LZ

This compression scheme is used in Square‘s Chrono Trigger for the SNES for compression of graphics and various data.

The data consists of packets. Each packet begins with a 16-bit offset, which gives the packet ending offset relative to the beginning of compressed data. At that offset, there is always a control byte. The first control byte sets the size of offsets: If the byte is < 0xC0, then *offsetsbits*=12. Else *offsetbits*=11. Interpreting the offsetbits is done only once. The higher-order two bits in the control bytes of all other packets are ignored. The *counter* is assigned a default value of 8.

The decompression loop goes as follows:

1. If the packet end has been reached, a control byte is read, and *counter* is assigned the low 6 bits of that byte (i.e. *counter* = byte & 0x3F). If the *counter* is zero, the decompression is complete and ends there. If the counter was nonzero, a new 16-bit packet end offset is read.
2. If the end of the packet has not yet been reached, a *mask* byte is read.
  - If the mask byte is zero, then next eight bytes are copied verbatim to the output. The counter is not affected.
  - If the mask byte was nonzero, its each *bit* is read, beginning from the lowest-order bit. The number of bits to be read is determined by *counter* (which is in range 1—63, i.e. it can be both smaller and greater than eight).
    - If the *bit* is zero, a single byte is copied verbatim to the output.
    - If the bit is nonzero, a 16-bit number is read from the input. *offset* becomes the lowest-order *offsetbits* from that number, and *length* is the rest of the bits plus 3. The decompressor copies *length* bytes from *offset* bytes behind to the output.
    - After all bits have been read, the *counter* is reset to the default value of 8, and the decompression loop continues.

#### External links

- [Ad Hoc Compression Methods: RLE](https://hbfs.wordpress.com/2009/04/14/ad-hoc-compression-methods-rle/) describes various pixel-level RLE methods applied to a drawing of a Pokémon
- [Donut](https://forums.nesdev.org/viewtopic.php?t=17313) - A fast and efficient CHR compression library by JRoatch.
- [A collection of CHR files that can be used to test compression.](https://forums.nesdev.org/viewtopic.php?p=55526#p55526)

<!-- /item: programming__tile-compression -->

