# ハードウェア・ピンナウト

出典: NESdev Wiki https://www.nesdev.org/wiki/ (MediaWiki API 経由で取得し項目ごとに再構成)。Wiki の免責ページは投稿情報はパブリックドメインとみなす旨を宣言していますが、既定ライセンスの設定はなく、投稿者によっては個別のライセンス表明があります。権利関係はこの一式の LICENSES.md を参照してください。

出典: NESdev Wiki の記事ページ（112 項目）。項目は題名順です。各項目の冒頭に出典ページと項目スラッグを示します。生成日: 2026-12-13。取得日: 2026-12-12。

## 4021

<!-- source: NESdev Wiki:4021 -->
<!-- item: hardware__4021 -->

**分類:** ハードウェア・ピンナウト

### 書式

`4021`

最終編集: 2024-06-27T05:28:34Z rev 21942。出典: https://www.nesdev.org/wiki/4021

### 説明

The **4021** is an 8-bit shift register, used in the [standard NES and Famicom controllers](https://www.nesdev.org/wiki/Standard_controller) to latch and output button inputs serially. The **74165** is a similar 8-bit shift register which can be a suitable substitute.

The 4021 stores 8 bits of state in its register when latched, and outputs them one at a time serially when clocked.

#### 4021 Pinout

```
       .--\/--.
PI-8 ->|01  16|-- Vcc
  Q6 <-|02  15|<- PI-7
  Q8 <-|03  14|<- PI-6
PI-4 ->|04  13|<- PI-5
PI-3 ->|05  12|-> Q7
PI-2 ->|06  11|<- Serial In
PI-1 ->|07  10|<- Clock
 Vss --|08  09|<- Parallel/Serial Control
       '------'
```

- **Vcc** - Circuit voltage, usually +5V supply.
- **Vss** - Negative voltage, usually ground.
- **Parallel/Serial Control** - When high, the **PI** inputs are latched into the bits of its register. When low, the *Clock* input can be activated.
- **Clock** - When the *Parallel/Serial Control* is low, and *Clock* transitions from low to high, each register bit is shifted into to the next higher bit. The value in *Q1* is replaced by *Serial In*, and the value of *Q8* is discarded.
- **PI-n** - Parallel input, replaces bit *Qn* while *Parallel/Serial Control* is high.
- **Qn** - Register state output, the current state of bit 'n'. *Q1-Q5* are internal and cannot be read directly.
- **Serial In** - Replaces *Q1* when shifted by a *Clock*.

The standard controller connects signals from the [controller port](https://www.nesdev.org/wiki/Controller_port_pinout) directly to the 4021:

- **+5V** -> **Vcc**
- **GND** -> **Vss**, **Serial In**
- **OUT** -> **Parallel/Serial Control** - The last write to $4016:0 controls the latch.
- **CLK** -> **Clock** - This is normally high. It goes low when *Q8* is read, then returns high to shift the register when the read is finished.
- **D0** <- **Q8** - Reading the serial output.

By connecting *Q8* of one 4021 to the *Serial In* of another, multiple chips can be chained together into a longer register of 16 bits or more.

#### 74165 Pinout

The 74165 is very similar to the 4021, and aside from pin reordering, is almost compatible except for the inverted latch control:

- */PL* is inverted compared to the 4021's 'Parallel/Serial Control'.
- The 74165 numbers its bits 0-7 instead of 1-8.
- Only the last bit is output, instead of the last three, though it also has a second inverted output.

```
       .--\/--.
 /PL ->|01  16|-- Vcc
  CP ->|02  15|<- /CE
  D4 <-|03  14|<- D3
  D5 <-|04  13|<- D2
  D6 <-|05  12|<- D1
  D7 <-|06  11|<- D0
 /Q7 <-|07  10|<- Ds
 GND --|08  09|-> Q7
       '------'
```

- **Vcc** - Circuit voltage, usually +5V supply.
- **GND** - Ground.
- **/PL** - When low, the *Dn* inputs are latched into the register. When high the *CP* input takes effect. This is inverted, compared to the 4021's *Parallel/Serial Control'*. One or both of *CP* and */CE* should be high when */PL* goes from low to high.
- **CP** and **/CE** - Clock input and clock enable. When */CE* is low, a low-to-high transition of *CP* will shift each register bit into the next higher bit. The value in *Q0* is replaced by *Ds*, and the value in *Q7* is discarded. These two pins are interchangeable and internally are simply combined as a logical OR.
- **Dn** - Parallel input, replaces bit *Qn* while */PL* is low. Same as *PI-n* on 4021 but numbered 0-7 instead of 1-8.
- **Q7** - Register state output, the current state of bit 7. *Q0-Q6* are internal and cannot be read directly.
- **/Q7** - Complementary/inverted *Q7*.
- **Ds** - Replaces *Q0* when clocked.

#### Datasheets

- [Ti CD4021B](https://www.ti.com/lit/ds/symlink/cd4021b-q1.pdf)
- [74HC165](http://www.datasheetcatalog.org/datasheet/philips/74HC_HCT165_CNV_2.pdf)

<!-- /item: hardware__4021 -->

## 6264 static RAM

<!-- source: NESdev Wiki:6264 static RAM -->
<!-- item: hardware__6264-static-ram -->

**分類:** ハードウェア・ピンナウト

### 書式

`6264 static RAM`

最終編集: 2026-08-26T08:19:19Z rev 24145。出典: https://www.nesdev.org/wiki/6264_static_RAM

### 説明

The **6264** is an 8 KiB static RAM, available in 70 to 200 nanosecond access time variants. It can function on both the NES PPU's 8080 style bus (separate /WE and /OE strobes) or on the CPU's 6500 style bus (by grounding /OE and connecting the R/W signal to /WE).

#### 6116

Certain Konami VRC boards take a 24-pin 2Kx8 bit SRAM:

```
      ,---\/---.
 A7 - | 1    24| - VCC
 A6 - | 2    23| - A8
 A5 - | 3    22| - A9
 A4 - | 4    21| - /WE
 A3 - | 5    20| - /OE
 A2 - | 6    19| - A10
 A1 - | 7    18| - /CS1
 A0 - | 8    17| - D7
 D0 - | 9    16| - D6
 D1 - |10    15| - D5
 D2 - |11    14| - D4
GND - |12    13| - D3
      `--------'
```

(Source: [MB8416](http://matthieu.benoit.free.fr/cross/data_sheets/MB8416-20.pdf); [6116](https://www.idt.com/document/dst/6116sala-data-sheet))

#### 6264 Pinout (62256 in parentheses)

The 6264 has been used for work RAM and save RAM in numerous NES games, commonly [decoded at $6000-$7FFF](https://www.nesdev.org/wiki/PRG_RAM_circuit).

The 62256 is used in *RacerMate Challenge II*, *Romance of the Three Kingdoms II*, and a few Famicom games.

Note that 62256 does not have second enable line.

- 6264: 8Kx8 bit SRAM
- 62256: 32Kx8 bit SRAM

```
            ,----\/----.
 (A14) NC - | 1      28| - VCC
      A12 - | 2      27| - /WE
       A7 - | 3      26| - CS2 (A13) 
       A6 - | 4      25| - A8      
       A5 - | 5      24| - A9      
       A4 - | 6      23| - A11       
       A3 - | 7      22| - /OE       
       A2 - | 8      21| - A10       
       A1 - | 9      20| - /CS1    
       A0 - |10      19| - D7      
       D0 - |11      18| - D6      
       D1 - |12      17| - D5      
       D2 - |13      16| - D4      
      GND - |14      15| - D3      
            `----------'
```

#### 621024 Pinout (62512 in parentheses)

In the NES, these chips might be used in "EPROM emulators", or devices into which a game is loaded from an external source (such as a connected personal computer or a NAND flash) before it runs.

Note that 62512 does not have second enable line.

- 621024: 128Kx8 bit SRAM
- 62512: 512Kx8 bit SRAM (breaks name pattern)

```
            .----\/----.
 (A18) NC - | 1      32| - VCC
      A16 - | 2      31| - A15
      A14 - | 3      30| - CS2 (A17)
      A12 - | 4      29| - /WE
       A7 - | 5      28| - A13
       A6 - | 6      27| - A8      
       A5 - | 7      26| - A9      
       A4 - | 8      25| - A11       
       A3 - | 9      24| - /OE       
       A2 - |10      23| - A10       
       A1 - |11      22| - /CS1    
       A0 - |12      21| - D7      
       D0 - |13      20| - D6      
       D1 - |14      19| - D5      
       D2 - |15      18| - D4      
      GND - |16      17| - D3      
            `----------'
```

#### Signal descriptions

A0-A17 address lines D0-D7 data lines /CS1 and (when present) CS2 (chip selects 1 and 2) when /CS1 is low and CS2 is high, the chip is selected and will accept input or provide output to the data bus. /WE (write enable) when the chip is selected, if this pin is low, the eight-bit data D will be written to the address inside the RAM specified by A. /OE (output enable) when the chip is selected, if this pin is low and /WE is high, the eight bit data in the RAM at address A will be output onto the pins D.

The difference between /OE and the chip selects is that the 6264 responds much faster to /OE, but it draws less power when the chip selects are deasserted.

Note that when the RAM was selected via /CS1 (and CS2) and both /OE and /WE are pulled low, /WE overrides /OE so this works for 2A03's 6500-style bus as well. In other words, if /OE is tied to GND always, /WE is essentially works as R/W signal.

A circuit to generate /CS1 for decoding a 6264 RAM at $6000-$7FFF is described at [PRG RAM circuit](https://www.nesdev.org/wiki/PRG_RAM_circuit). It can also be used to decode a 62256 if you have latches available to control A13 and A14.

<!-- /item: hardware__6264-static-ram -->

## 6578 pinout

<!-- source: NESdev Wiki:6578 pinout -->
<!-- item: hardware__6578-pinout -->

**分類:** ハードウェア・ピンナウト

### 書式

`6578 pinout`

最終編集: 2024-10-28T14:00:14Z rev 22168。出典: https://www.nesdev.org/wiki/6578_pinout

### 説明

```
                                        _______
                               IRQ1 -> / 1 100 \ <- /IRQ4
                              IRQ2 -> / 2  _ 99 \ <- IRQ3
                               NC -- / 3  (_) 98 \ -> $4016.1
                         JOY1CLK <- / 4        97 \ -> $4016.0
                        KEY_CLK -> / 5          96 \ <- $4016.1
                       KEY_DAT -> / 6            95 \ -> JOY2CLK
                      PRG A20 <- / 7              94 \ <- $4017.0
                     PRG A19 <- / 8                93 \ <- $4016.0
                    PRG A18 <- / 9                  92 \ -> AEN
                   PRG A17 <- / 10                   91 \ <- /RST
                  PRG A16 <- / 11                     90 \ -- GND
                  /EXRAM <- / 12                       89 \ -> AUDIO
                  I/O 7 <> / 13                         88 \ -> VIDEO
                 I/O 6 <> / 14                           87 \ -- VCC
                  VCC -- / 15                             86 \ <> Crystal 2
             CPU A11 <- / 16                               85 \ <> Crystal 1
                 M2 <- / 17                                 84 \ <> I/O 0
           CPU A10 <- / 18                                   83 \ <> I/O 1
          CPU A12 <- / 19                                     82 \ <> I/O 2
          CPU A9 <- / 20                                       81 \ <> I/O 3
        CPU A13 <- / 21                                        80 / <> PPU D4
        CPU A8 <- / 22                                        79 / <> PPU D3
      CPU A14 <- / 23                                        78 / <> PPU D5
      CPU A7 <- / 24                                        77 / <> PPU D2
     CPU D7 <> / 25                                        76 / <> PPU D6
    CPU A6 <- / 26                                        75 / <> PPU D1
   CPU D6 <> / 27                                        74 / <> PPU D7
  CPU A5 <- / 28                                        73 / <> PPU D0
 CPU D5 <> / 29                                        72 / -> /PTR_ST
CPU A4 <- / 30                                        71 / <- REGION
CPU D4 <> \ 31                                       70 / <- TEST2
 CPU A3 <- \ 32                                     69 / <- TEST 1
  CPU D3 <> \ 33                                   68 / <> I/O 4
   CPU A2 <- \ 34                                 67 / <> I/O 5
    CPU D2 <> \ 35                               66 / -> PPU A14
     CPU A1 <- \ 36                             65 / -> PPU A13
      CPU D1 <> \ 37                           64 / -> PPU A0
       CPU A0 <- \ 38                         63 / -> PPU A12
        CPU D0 <> \ 39                       62 / -> PPU A1
        CPU R/W <- \ 40                     61 / -> PPU A11
         /ROMSEL <- \ 41                   60 / -> PPU A2
               NC -- \ 42                 59 / -> PPU A10
               GND -- \ 43               58 / -> PPU A3
                VCC -- \ 44             57 / -> PPU A9
              /RTCAS <- \ 45           56 / -> PPU A4
                  /PW <- \ 46         55 / -> PPU A8
                   /PR <- \ 47       54 / -> PPU A5
                    GND -- \ 48     53 / -> PPU A7
                 PPU /WR <- \ 49   52 / -> PPU A6
                  PPU /RD <- \ 50 51 / -> /XVRAM
                              -------
```

Legend: Input: -> [6578] <- Output: <- [6578] -> Multidirect: <> [6578] <> Power/Other: -- [6578] -- Unknown: ?? [6578] ??

- NC: No Connection; Leave Floating
- /EXRAM: CS for External RAM ($6000 - $7FFF); Active Low
- /RTCAS: Signal of Address Strobe for RTC
- /PW: Write Signal for peripheral at $4080 - $43xx
- /PR: Read Signal for $4080 - $43xx
- /XVRAM: /CS of External VRAM (PPU $8000 - $FFFF)
- TESTx: Test Pins, Leave Floating
- REGION: 0 = PAL; 1 = NTSC
- /PTR_ST: Signal for Printer to Strobe Data
- AEN: For extending peripheral; like "AEN" signal of ISA bus of PC ($41xx - $43xx)
- IRQx: IRQ Input. Active High, except for /IRQ4, which is active low

Source: <http://playpower.pbworks.com/w/file/fetch/58323638/SH6578%208-bit%20Educational%20Computer%20Chipset.pdf>

<!-- /item: hardware__6578-pinout -->

## 7400

<!-- source: NESdev Wiki:7400 -->
<!-- item: hardware__7400 -->

**分類:** ハードウェア・ピンナウト

### 書式

`7400`

最終編集: 2014-03-07T03:56:18Z rev 128。出典: https://www.nesdev.org/wiki/7400

### 説明

The 7400 (variants 74LS00, 74HC00) is a 74-series logic IC with four independent 2-Input NAND gates.

#### 7400 Pinout

```
        .--\/--.
  1A -> |01  14| -- +5V
  1B -> |02  13| <- 4A
  1Y <- |03  12| <- 4B
  2A -> |04  11| -> 4Y
  2B -> |05  10| <- 3A
  2Y <- |06  09| <- 3B
 Gnd -- |07  08| -> 3Y
        `------'
```

#### Signal descriptions

Y is low if A and B are both high, and is high if either A or B is low.

<!-- /item: hardware__7400 -->

## 7402

<!-- source: NESdev Wiki:7402 -->
<!-- item: hardware__7402 -->

**分類:** ハードウェア・ピンナウト

### 書式

`7402`

最終編集: 2022-12-14T22:58:23Z rev 20124。出典: https://www.nesdev.org/wiki/7402

### 説明

The **7402** (variants 74LS02, 74HC02) is a 74-series logic IC with four independent 2-input NOR gates.

#### 7402 Pinout

```
        .--\/--.
  1Y <- |01  14| -- +5V
  1A -> |02  13| -> 4Y
  1B -> |03  12| <- 4A
  2Y <- |04  11| <- 4B
  2A -> |05  10| -> 3Y
  2B -> |06  09| <- 3A
 Gnd -- |07  08| <- 3B
        `------'
```

#### Signal descriptions

Y is low if either A or B is high, and is high if A and B are both low.

#### Bus Conflict Suppression Implementation

```
74HC02     -- Connection
----------------------------
+5V        -- +5V
02         -- CPU R/W
03         -- CPU R/W
01 (02+03) -- 12 = /(CPU R/W)
11         -- /ROMSEL
12         -- 12
13 (11+12) -- 08, 09 = ROMSEL AND CPU R/W
08         -- 13
09         -- 13
10 (08+09) -- PRG /OE = /(ROMSEL AND CPU R/W)
Others     -- GND
```

This is sometimes used in discrete logic mappers to prevent [bus conflicts](https://www.nesdev.org/wiki/Bus_conflict) (e.g. [ANROM](https://www.nesdev.org/wiki/AxROM)). By combining **/ROMSEL** with **CPU R/W**, the PRG chip can have its output enabled (**/OE**) only during reads, preventing a conflict with its [latch](https://www.nesdev.org/wiki/74161) writes.

See: [Cartridge connector](https://www.nesdev.org/wiki/Cartridge_connector), [74161](https://www.nesdev.org/wiki/74161)

<!-- /item: hardware__7402 -->

## 7404

<!-- source: NESdev Wiki:7404 -->
<!-- item: hardware__7404 -->

**分類:** ハードウェア・ピンナウト

### 書式

`7404`

最終編集: 2018-10-18T22:16:06Z rev 139。出典: https://www.nesdev.org/wiki/7404

### 説明

The **7404** (variants 74LS04, 74HC04) is a 74-series logic IC with six independent inverters (NOT gates).

#### 7404 Pinout

```
        .--\/--.
  1A -> |01  14| -- +5V
  1Y <- |02  13| <- 6A
  2A -> |03  12| -> 6Y
  2Y <- |04  11| <- 5A
  3A -> |05  10| -> 5Y
  3Y <- |06  09| <- 4A
 Gnd -- |07  08| -> 4Y
        '------'
```

#### Signal descriptions

Y is the logical inverse of A (1 if A is 0 and vice versa).

<!-- /item: hardware__7404 -->

## 7408

<!-- source: NESdev Wiki:7408 -->
<!-- item: hardware__7408 -->

**分類:** ハードウェア・ピンナウト

### 書式

`7408`

最終編集: 2018-10-18T22:21:04Z rev 144。出典: https://www.nesdev.org/wiki/7408

### 説明

The **7408** (variants 74LS08, 74HC08) is a 74-series logic IC with four independent 2-input AND gates.

#### 7408 Pinout

```
        .--\/--.
  1A -> |01  14| -- +5V
  1B -> |02  13| <- 4A
  1Y <- |03  12| <- 4B
  2A -> |04  11| -> 4Y
  2B -> |05  10| <- 3A
  2Y <- |06  09| <- 3B
 Gnd -- |07  08| -> 3Y
        `------'
```

#### Signal descriptions

Y is high if both A and B are high. Y is low if at least one of A and B is low.

<!-- /item: hardware__7408 -->

## 7410

<!-- source: NESdev Wiki:7410 -->
<!-- item: hardware__7410 -->

**分類:** ハードウェア・ピンナウト

### 書式

`7410`

最終編集: 2017-07-12T07:48:00Z rev 149。出典: https://www.nesdev.org/wiki/7410

### 説明

The **7410** (variants 74LS10, 74HC10) is a 74-series logic IC with three independent 3-Input NAND gates.

#### 7410 Pinout

```
        .--\/--.
  1A -> |01  14| -- +5V
  1B -> |02  13| <- 1C
  2A -> |03  12| -> 1Y
  2B -> |04  11| <- 3C
  2C -> |05  10| <- 3B
  2Y <- |06  09| <- 3A
 Gnd -- |07  08| -> 3Y
        `------'
```

#### Signal descriptions

Y is low if all of A, B and C are high, and is high if any of A, B or C is low.

<!-- /item: hardware__7410 -->

## 74138

<!-- source: NESdev Wiki:74138 -->
<!-- item: hardware__74138 -->

**分類:** ハードウェア・ピンナウト

### 書式

`74138`

最終編集: 2026-12-05T10:21:40Z rev 24768。出典: https://www.nesdev.org/wiki/74138

### 説明

The 74138 (common variants 74LS138, 74HC138) is a 3-to-8-line decoder/demultiplexer in the 7400 series. The decoder has one active high and two active low enables and is often used to calculate complex boolean functions.

#### Pinout

```
       .---v---.
  S0 ->|1    16|-- VCC
  S1 ->|2    15|-> /Y0
  S2 ->|3    14|-> /Y1
/EN1 ->|4    13|-> /Y2
/EN2 ->|5    12|-> /Y3
+EN3 ->|6    11|-> /Y4
 /Y7 <-|7    10|-> /Y5
 GND --|8     9|-> /Y6
       `-------'
```

#### Signal descriptions

It computes the following function:

- S0-S2 : select which /Yx line to pull low
- /EN1, /EN2, EN3 : if they aren't respectively 0, 0 and 1, the all outputs of /Yx pins will be forced to high
- /Y0-/Y7 : output signals
- VCC, GND : power supply

| Truth Table |  |  |  |  |  |  |  |  |  |  |  |  |  |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EN3 | /EN2 | /EN1 | A2 | A1 | A0 | /Y0 | /Y1 | /Y2 | /Y3 | /Y4 | /Y5 | /Y6 | /Y7 |
| 0 | x | x | x | x | x | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| x | 1 | x | x | x | x | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| x | x | 1 | x | x | x | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 1 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 1 | 1 |
| 1 | 0 | 0 | 0 | 1 | 0 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 1 |
| 1 | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 1 |
| 1 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 |
| 1 | 0 | 0 | 1 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 0 | 1 | 1 |
| 1 | 0 | 0 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 0 | 1 |
| 1 | 0 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0 |

The [NINA-03](https://www.nesdev.org/wiki/NINA-003-006) boards use a 74'138 for their peculiar register range mask.

<!-- /item: hardware__74138 -->

## 74139

<!-- source: NESdev Wiki:74139 -->
<!-- item: hardware__74139 -->

**分類:** ハードウェア・ピンナウト

### 書式

`74139`

最終編集: 2026-09-22T15:56:52Z rev 24302。出典: https://www.nesdev.org/wiki/74139

### 説明

The **74139** (common variants 74LS139, 74HC139) is a dual 2-to-4-line decoder/demultiplexer in the 7400 series. Each side of the chip is a decoder with one active low enable from a 2-bit address to four active low signals. The two decoders can be wired independently, or a /Y from one decoder can be wired to the /EN on the other to calculate more complex combinational logic functions.

#### 74139 Pinout

```
        .---v---.
A /EN -o|1    16|-- VCC
 A S0 --|2    15|o- B /EN
 A S1 --|3    14|-- B S0
A /Y0 -o|4    13|-- B S1
A /Y1 -o|5    12|o- B /Y0
A /Y2 -o|6    11|o- B /Y1
A /Y3 -o|7    10|o- B /Y2
  GND --|8     9|o- B /Y3
        `-------'
```

#### Signal descriptions

The chip includes two independent decoders.

- VCC, GND : power supply
- S0, S1 : select which /Yx line to pull low
- /EN : force all /Yx outputs to be high when this pin is high
- /Y0-/Y3 : output signals

| Truth Table |  |  |  |  |  |  |
|---|---|---|---|---|---|---|
| /EN | S1 | S0 | /Y0 | /Y1 | /Y2 | /Y3 |
| 0 | 0 | 0 | 0 | 1 | 1 | 1 |
| 0 | 0 | 1 | 1 | 0 | 1 | 1 |
| 0 | 1 | 0 | 1 | 1 | 0 | 1 |
| 0 | 1 | 1 | 1 | 1 | 1 | 0 |
| 1 | x | x | 1 | 1 | 1 | 1 |

The NES contains a 74LS139 to produce the /ROMSEL signal from M2 and A15, as well as the /CS signals for the internal CPU RAM and PPU memory-mapped registers.

#### References

- [Philips 74HC139 datasheet](http://www.datasheetcatalog.com/datasheets_pdf/7/4/H/C/74HC139.shtml)

<!-- /item: hardware__74139 -->

## 74153

<!-- source: NESdev Wiki:74153 -->
<!-- item: hardware__74153 -->

**分類:** ハードウェア・ピンナウト

### 書式

`74153`

最終編集: 2017-07-13T01:28:16Z rev 157。出典: https://www.nesdev.org/wiki/74153

### 説明

The **74153** (variants 74LS153, 74HC153) is a 74-series logic IC with two 4-input multiplexers sharing the same select lines.

#### 74153 Pinout

```
       .--\/--.
/1E -> |01  16| -- +5V
 S1 -> |02  15| <- /2E
1I3 -> |03  14| <- S0
1I2 -> |04  13| <- 2I3
1I1 -> |05  12| <- 2I2
1I0 -> |06  11| <- 2I1
 1Y <- |07  10| <- 2I0
Gnd -- |08  09| -> 2Y
       `------'
```

#### Signal descriptions

If /nE is high, then nY outputs low. Otherwise, nY copies the value of the pin nIx where x is chosen with S1 (msbit) and S0 (lsbit).

Many unlicensed multicarts used this IC as two independent one-of-two multiplexers via clever wiring of the inputs. If nI3 and nI2 are connected to one signal, and nI1 and nI0 are connected to another, then the output is selected by just the S1 pin. Similarly, if nI3 and nI1 are connected to one signal, and nI2 and nI0 are connected to another, then the output is selected by just the S0 pin.

Unlicensed multicarts almost always used this to select between H and V [mirroring](https://www.nesdev.org/wiki/Mirroring) and between 16KiB and 32KiB PRG games.

<!-- /item: hardware__74153 -->

## 74157

<!-- source: NESdev Wiki:74157 -->
<!-- item: hardware__74157 -->

**分類:** ハードウェア・ピンナウト

### 書式

`74157`

最終編集: 2023-04-16T18:09:03Z rev 21051。出典: https://www.nesdev.org/wiki/74157

### 説明

The **74157** (variants 74LS157, 74HC157) is a 74-series logic IC with four 2-input multiplexers sharing a single select line.

#### 74157 Pinout

```
       .--\/--.
  S -> |01  16| -- +5V
1I0 -> |02  15| <- /E
1I1 -> |03  14| <- 4I0
 1Y <- |04  13| <- 4I1
2I0 -> |05  12| -> 4Y
2I1 -> |06  11| <- 3I0
 2Y <- |07  10| <- 3I1
Gnd -- |08  09| -> 3Y
       `------'
```

#### Signal descriptions

If /E is high, then all 4 Y output pins output as low, otherwise, if S is low, for each set of pins starting with the same number, Y is equal to I0, otherwise, if S is high, then Y is equal to I1.

Function table (L/H/X = low/high/irrelevant):

| /E | S | I0 | I1 | Y |
|---|---|---|---|---|
| H | X | X | X | L |
| L | L | L | X | L |
| L | L | H | X | H |
| L | H | X | L | L |
| L | H | X | H | H |

#### References

- [TI - SN74LS157](https://www.ti.com/product/SN74LS157)

<!-- /item: hardware__74157 -->

## 74161

<!-- source: NESdev Wiki:74161 -->
<!-- item: hardware__74161 -->

**分類:** ハードウェア・ピンナウト

### 書式

`74161`

最終編集: 2022-12-14T23:04:18Z rev 20125。出典: https://www.nesdev.org/wiki/74161

### 説明

The **74161** (common variants 74LS161, 74HC161) is a 74-series logic 4-bit latch and upwards counter.

The [74377](https://www.nesdev.org/wiki/74377) octal D flip-flop can be used instead where an 8-bit latch is needed.

Several discrete logic [mappers](https://www.nesdev.org/wiki/Mapper) use it as a latch.

#### 74161 Pinout

```
              .--\/--.
     /Clear -o|01  16|-- +5V
      Clock --|02  15|-- CarryOut
         D0 --|03  14|-- Q0
         D1 --|04  13|-- Q1
         D2 --|05  12|-- Q2
         D3 --|06  11|-- Q3
CountEnable --|07  10|-- CarryIn
        Gnd --|08  09|o- /Load
              `------'
```

#### Signal descriptions

While /Clear is low, Q is reset to 0.

When CountEnable and CarryIn are both high, a low-to-high transition on Clock increases the value of Q by 1, wrapping from 15 to 0.

CarryOut is high when CarryIn is high and Q is 15.

/Load causes Q to be set to the value of D on a low-to-high transition of Clock.

#### Latch Implementation

```
74HC161     -- NES
-----------------------
+5V         -- +5V
/Clear      -- +5V
Clock       -- /ROMSEL
/Load       -- CPU R/W
D0-D3       -- CPU D0-D3 (or any arbitrary selection)
Q0-Q3       -- (PRG or CHR chip high address lines)
CountEnable -- GND
CarryIn     -- GND
GND         -- GND
```

In most discrete logic mappers, the 74161 is used as a latch.

- **/Clear** high, **CountEnable** low, and **CarryIn** low.
- **/Load** is connected to **CPU R/W**, which goes low in preparation for a write.
- **Clock** is connected to **/ROMSEL**, which goes high when the CPU address is $8000 or above (A15) and stable/ready (M2).

Additionally, a [7402](https://www.nesdev.org/wiki/7402) is sometimes used to disable the PRG ROM during writes, preventing [bus conflicts](https://www.nesdev.org/wiki/Bus_conflict).

See: [Cartridge connector](https://www.nesdev.org/wiki/Cartridge_connector)

<!-- /item: hardware__74161 -->

## 74174

<!-- source: NESdev Wiki:74174 -->
<!-- item: hardware__74174 -->

**分類:** ハードウェア・ピンナウト

### 書式

`74174`

最終編集: 2012-07-14T22:55:09Z rev 164。出典: https://www.nesdev.org/wiki/74174

### 説明

The **74174** (common variants 74LS174, 74HC174) is a 74-series logic Hex D-Type Flip-Flop with clear. Several discrete logic [mappers](https://www.nesdev.org/wiki/Mapper) use it as a latch.

#### 74174 Pinout

```
              .--\/--.
     /Clear -o|01  16|-- +5V
         Q0 --|02  15|-- Q5
         D0 --|03  14|-- D5
         D1 --|04  13|-- D4
         Q1 --|05  12|-- Q4
         D2 --|06  11|-- D3
         Q2 --|07  10|-- Q3
        Gnd --|08  09|<- Clock
              `------'
```

#### Signal descriptions

While /Clear is low, Q is reset to 0.

A low-to-high transition of Clock causes Q to be set to the value of D.

<!-- /item: hardware__74174 -->

## 74193

<!-- source: NESdev Wiki:74193 -->
<!-- item: hardware__74193 -->

**分類:** ハードウェア・ピンナウト

### 書式

`74193`

最終編集: 2026-10-13T10:51:50Z rev 24436。出典: https://www.nesdev.org/wiki/74193

### 説明

The **74193** is a 74-series synchronous 4-bit binary up/down counter.

#### Pinout

```
74193 Pinout  
 
                          .--__--. 
                     D1 ->|01  16|-- VCC 
                     Q1 <-|02  15|<- D0 
                     Q0 <-|03  14|<- +Clear 
                   Down ->|04  13|-> Borrow Out 
                     Up ->|05  12|-> Carry Out 
                     Q2 <-|06  11|<- /Load
                     Q3 <-|07  10|<- D2 
                    GND --|08  09|<- D3 
                          '------' 
```

#### Signal descriptions

- VCC, GND: power supply
- D0-D3: data inputs
- Q0-Q3: counter outputs
- /Load: copy the current content of D to Q when this pin is low
- Up, Down: count up or down the Q at the **rising edge** of these pins
- +Clear: set all Q contents to 0 when this pin is high
- Carry Out, Borrow Out: **normally high**, becomes low when the counter was at 15 (Carry Out) or 0 (Borrow Out) and the **falling edge** of Up/Down happens, **stays low** until the **rising edge** of Up/Down

#### Signal diagram

```
Q0-Q3 (dec) 00000  1   2   1   0     15...   0          1     0  15         14
            |||||  |   |   |   |     |||||   |          |     |  |          |
D0-D3 (dec) xxxxx  x   x   x   x     15...   x          x     x  x          x
            |||||  |   |   |   |     |||||   |          |     |  |          |
Up          xxxxx__/^\_/^\___________xxxxx___/^^^\______/^^^\_________________
Down        xxxxx__________/^\_/^\___xxxxx____________________/\_/^^^\______/^

Carry Out   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^\______/^^^^^^^^^^^^^^^^^^^^^
Borrow Out  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^\______/^

/Load       xxxxx^^^^^^^^^^^^^^^^^^^^\___/^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
+Clear      ^^^^^\____________________________________________________________

_ = low
^ = high
/ = rising edge
\ = falling edge
x = doesn't matter
```

Source: [[1]](https://www.futurlec.com/Datasheet/74ls/74LS193.pdf)

<!-- /item: hardware__74193 -->

## 7427

<!-- source: NESdev Wiki:7427 -->
<!-- item: hardware__7427 -->

**分類:** ハードウェア・ピンナウト

### 書式

`7427`

最終編集: 2023-08-04T00:03:27Z rev 21204。出典: https://www.nesdev.org/wiki/7427

### 説明

The **7427** (variants 74LS27, 74HC27) is a 74-series logic IC with three independent 3-input NOR gates.

#### 7427 Pinout

```
       .--\/--.
 1A -> |01  14| -- +5V
 1B -> |02  13| <- 1C
 2A -> |03  12| -> 1Y
 2B -> |04  11| <- 3C
 2C -> |05  10| <- 3B
 2Y <- |06  09| <- 3A
Gnd -- |07  08| -> 3Y
       `------'
```

#### Signal descriptions

Y is high if all of A, B and C are low. Y is low if any of A, B or C is high.

#### References

- [GIICM – 7400 series TTL IC's: 7400...7449](https://www.kingswood-consulting.co.uk/giicm/7400.html#7427)

<!-- /item: hardware__7427 -->

## 7432

<!-- source: NESdev Wiki:7432 -->
<!-- item: hardware__7432 -->

**分類:** ハードウェア・ピンナウト

### 書式

`7432`

最終編集: 2022-12-14T23:14:35Z rev 20128。出典: https://www.nesdev.org/wiki/7432

### 説明

The **7432** (variants 74LS32, 74HC32) is a 74-series logic IC with four independent 2-input OR gates.

#### 7432 Pinout

```
        .--\/--.
  1A -> |01  14| -- +5V
  1B -> |02  13| <- 4A
  1Y <- |03  12| <- 4B
  2A -> |04  11| -> 4Y
  2B -> |05  10| <- 3A
  2Y <- |06  09| <- 3B
 Gnd -- |07  08| -> 3Y
        `------'
```

#### Signal descriptions

For each set of pins starting with the same number, Y is high if either A or B are high.

#### Fixed Bank Implementation

```
7432 -- Connection
------------------
+5V  -- +5V
01   -- CPU A14
02   -- 74161 Q0
03   -- PRG A14 = CPU A14 OR 74161 Q0
04   -- CPU A14
05   -- 74161 Q1
06   -- PRG A15 = CPU A14 OR 74161 Q1
09   -- CPU A14
10   -- 74161 Q2
08   -- PRG A16 = CPU A14 OR 74161 Q2
12   -- CPU A14
13   -- 74161 Q3
11   -- PRG A17 = CPU A14 OR 74161 Q3
Gnd  -- GND
```

For a discrete logic mapper, this can be used to provide a fixed bank at $C000-FFFF by overriding a [74161](https://www.nesdev.org/wiki/74161) latch output with **CPU A14** (e.g. [UxROM](https://www.nesdev.org/wiki/UxROM)).

<!-- /item: hardware__7432 -->

## 74377

<!-- source: NESdev Wiki:74377 -->
<!-- item: hardware__74377 -->

**分類:** ハードウェア・ピンナウト

### 書式

`74377`

最終編集: 2022-12-14T23:05:50Z rev 20126。出典: https://www.nesdev.org/wiki/74377

### 説明

The 74377 chip (common variants 74LS377, 74HC377) is an octal D flip-flop, used as a latch in mappers like [Color Dreams](https://www.nesdev.org/wiki/Color_Dreams) and stores eight bits of data.

If only four or less bits are needed, a [74161](https://www.nesdev.org/wiki/74161) may be used instead.

See also: [74161 Latch Implementation](https://www.nesdev.org/wiki/74161#Latch_Implementation)

#### 74377 Pinout

```
     .--\/--.
/WE -| 1  20|- Vcc
 Q0 -| 2  19|- Q7
 D0 -| 3  18|- D7
 D1 -| 4  17|- D6
 Q1 -| 5  16|- Q6
 Q2 -| 6  15|- Q5
 D2 -| 7  14|- D5
 D3 -| 8  13|- D4
 Q3 -| 9  12|- Q4
GND -|10  11|- CLK
     `------'
```

#### Signal descriptions

- Vcc: Connect to +5V
- GND:
- CLK: Load clock
- /WE: Write enable
- D0-7: Inputs, connected to CPU D0-D7
- Q0-7: Outputs, connected to PRG and CHR ROM address lines

D0-7 are copied to Q0-7 when CLK rises (0 to 1) while /WE is low.

#### References

- Philips Semiconductors. [74HC377: Octal D-type flip-flop with data enable; positive-edge trigger](http://www.alldatasheet.com/datasheet-pdf/pdf/15594/PHILIPS/74HC377.html)

<!-- /item: hardware__74377 -->

## 74670

<!-- source: NESdev Wiki:74670 -->
<!-- item: hardware__74670 -->

**分類:** ハードウェア・ピンナウト

### 書式

`74670`

最終編集: 2026-08-27T00:40:35Z rev 24148。出典: https://www.nesdev.org/wiki/74670

### 説明

The **74670** is a tri-state 4x4 register file 74-series logic IC, often used to reduce chip count when having many registers in the implementaion.

##### Pinout

```
74670 Pinout  
 
                         .--__--. 
                     D1 -|01  16|- VCC 
                     D2 -|02  15|- D0 
                     D3 -|03  14|- Write A0 
                Read A1 -|04  13|- Write A1 
                Read A0 -|05  12|- /WE 
                     Q3 -|06  11|- /OE 
                     Q2 -|07  10|- Q0 
                    GND -|08  09|- Q1 
                         '------' 
```

##### Signal descriptions

- D0-D3 : data input lines
- Q0-Q3 : data output lines
- Write A0-A1 : write register selection
- Read A0-A1 : read register selection
- /WE : copy the current content of D0-D3 to the selected register when this pin is low
- /OE : output the current content of the selected register when this pin is low, otherwise high-impedance
- VCC, GND : power supply

<!-- /item: hardware__74670 -->

## 74688

<!-- source: NESdev Wiki:74688 -->
<!-- item: hardware__74688 -->

**分類:** ハードウェア・ピンナウト

### 書式

`74688`

最終編集: 2026-08-27T05:05:23Z rev 24150。出典: https://www.nesdev.org/wiki/74688

### 説明

The **74688** is an 8-bit identity comparator 74-series logic IC. This IC is useful for decoding one specific and fine range of address.

##### Pinout

```
74688 Pinout  
 
                         .--__--. 
                    /CE -|01  20|- VCC 
                     A0 -|02  19|- /A=B 
                     B0 -|03  18|- B7 
                     A1 -|04  17|- A7 
                     B1 -|05  16|- B6 
                     A2 -|06  15|- A6 
                     B2 -|07  14|- B5 
                     A3 -|08  13|- A5 
                     B3 -|09  12|- B4 
                    GND -|10  11|- A4 
                         '------' 
```

##### Signal descriptions

- A0-A7 : 8-bit content A
- B0-B7 : 8-bit content B
- /A=B : low when the 8-bit contents of A and B are identical
- /CE : /A=B pin is forced to output high when this pin is 1
- VCC, GND : power supply

<!-- /item: hardware__74688 -->

## 7474

<!-- source: NESdev Wiki:7474 -->
<!-- item: hardware__7474 -->

**分類:** ハードウェア・ピンナウト

### 書式

`7474`

最終編集: 2024-04-05T16:06:47Z rev 21745。出典: https://www.nesdev.org/wiki/7474

### 説明

The **7474** (variants 74LS74, 74HC74) is a 74-series logic IC with two independent D flip-flops.<sup>[[1]](https://www.nesdev.org/wiki/7474#cite_note-1)</sup>

#### Pinout

```
         .--\/--.
/1RST -> |01  14| -- +5V
   1D -> |02  13| <- /2RST
 1CLK -> |03  12| <- 2D
/1SET -> |04  11| <- 2CLK
   1Q <- |05  10| <- /2SET
  /1Q <- |06  09| -> 2Q
  Gnd -- |07  08| -> /2Q
         `------'
```

#### Signal descriptions

For each flip-flop:

| Inputs | Outputs |  |  |  |  |
|---|---|---|---|---|---|
| /RST | /SET | CLK | D | Q | /Q |
| L | H | X | L | H |  |
| H | L | H | L |  |  |
| L | N |  |  |  |  |
| H | L | X | U |  |  |
| ↑ | H | H | L |  |  |
| L | L | H |  |  |  |

L = low, H = high, ↑ = low to high, X = don't care, N = nonstable, U = unchanged.

#### References

1. [↑](https://www.nesdev.org/wiki/7474#cite_ref-1) <https://www.ti.com/lit/ds/symlink/sn74ls74a.pdf>

<!-- /item: hardware__7474 -->

## 7485

<!-- source: NESdev Wiki:7485 -->
<!-- item: hardware__7485 -->

**分類:** ハードウェア・ピンナウト

### 書式

`7485`

最終編集: 2026-10-14T15:00:41Z rev 24446。出典: https://www.nesdev.org/wiki/7485

### 説明

The 7485 (74LS85, 74HC85) is a digital magnitude comparator IC.

#### 7485 Pinout

```
       .--\/--.
  B3 --|1   16|-- VCC
IA<B --|2   15|-- A3
IA=B --|3   14|-- B2
IA>B --|4   13|-- A2
QA>B --|5   12|-- A1
QA=B --|6   11|-- B1
QA<B --|7   10|-- A0
 GND --|8    9|-- B0
       `------'
```

#### Signal descriptions

- A3-A0: 4-bit number A
- B3-B0: 4-bit number B
- IA<B: Cascade from next lower nibble (use false for lowest)
- IA=B: Cascade from next lower nibble (use true for lowest)
- IA>B: Cascade from next lower nibble (use false for lowest)
- QA<B: True if A < B, false if A > B
- QA=B: False if A < B or A > B
- QA>B: False if A < B, true if A > B

If A is not equal to B, the cascading inputs have no effect.

This IC has been proposed as the PRG ROM decoder for [NROM-368](https://www.nesdev.org/wiki/NROM-368).

#### References

- [TI 7485 datasheet](http://www.ti.com/lit/ds/sdls123/sdls123.pdf)

<!-- /item: hardware__7485 -->

## 7486

<!-- source: NESdev Wiki:7486 -->
<!-- item: hardware__7486 -->

**分類:** ハードウェア・ピンナウト

### 書式

`7486`

最終編集: 2023-08-04T00:04:17Z rev 21205。出典: https://www.nesdev.org/wiki/7486

### 説明

The 7486 (variants 74LS86, 74HC86) is a 74-series logic IC with four independent 2-input XOR gates.

#### 7486 Pinout

```
        .--\/--.
  1A -> |01  14| -- +5V
  1B -> |02  13| <- 4A
  1Y <- |03  12| <- 4B
  2A -> |04  11| -> 4Y
  2B -> |05  10| <- 3A
  2Y <- |06  09| <- 3B
 Gnd -- |07  08| -> 3Y
        `------'
```

#### Signal descriptions

Y is low if A and B are the same (both low or both high). Y is high if A and B are different (A high and B low or vice versa).

#### References

- [GIICM – 7400 series TTL IC's: 7450...7499](https://www.kingswood-consulting.co.uk/giicm/7450.html#7486)

<!-- /item: hardware__7486 -->

## 8000M pinout

<!-- source: NESdev Wiki:8000M pinout -->
<!-- item: hardware__8000m-pinout -->

**分類:** ハードウェア・ピンナウト

### 書式

`8000M pinout`

最終編集: 2024-11-17T21:12:49Z rev 22222。出典: https://www.nesdev.org/wiki/8000M_pinout

### 説明

8000M or 8000M-1: 28-pin 0.6" PDIP. (Canonically [iNES Mapper 227](https://www.nesdev.org/wiki/INES_Mapper_227))

```
                .---\/---.
     PPU /WE -> |1     28| -- VCC
    CPU M2(*)-> |2     27| <- CPU A14     
      CPU A7 -> |3     26| <- CPU R/W     
      CPU A6 -> |4     25| <- CPU A8      
      CPU A5 -> |5     24| <- CPU A9      
      CPU A4 -> |6     23| <- PPU A11     
      CPU A3 -> |7     22| -> (**)        
      CPU A2 -> |8     21| <- PPU A10     
      CPU A1 -> |9     20| <- CPU /ROMSEL 
      CPU A0 -> |10    19| -> CHR /WE     
     PRG A14 <- |11    18| -> CIRAM A10   
     PRG A15 <- |12    17| -> PRG A19 (***)	
     PRG A16 <- |13    16| -> PRG A18
         GND -- |14    15| -> PRG A17     
                `--------'
```

This chip appears either in PDIP or epoxy blob package. Cartridges with blob package have often GG1 markings near the mapper blob.

*Notes:*

- Pin 2 is in fact positive reset. Cartridges connect CPU M2 signal here via 2.2k resistor. There must be large capacitance inside as probing this pin during cartidge operation shows triangle wave instead of square.
- Pin 17 for cartridges with < 1MB drives 74157 which switches what connects A3..A0 to PRG ROM (CPU A via some fixed solder pad)
- Pin 22 is output that changes its value after some M2 cycles (probably output of restored reset signal, not used in any of analyzed cartridges)

Sources:

- BBS: <https://forums.nesdev.org/viewtopic.php?t=24115>

<!-- /item: hardware__8000m-pinout -->

## Aladdin deck enhancer pinout

<!-- source: NESdev Wiki:Aladdin deck enhancer pinout -->
<!-- item: hardware__aladdin-deck-enhancer-pinout -->

**分類:** ハードウェア・ピンナウト

### 書式

`Aladdin deck enhancer pinout`

最終編集: 2023-04-16T10:36:20Z rev 21047。出典: https://www.nesdev.org/wiki/Aladdin_deck_enhancer_pinout

### 説明

```
                 Deck | CART | Deck
                       ------ 
                NC    |01  36| -- +5V
                NC    |02  35| <- $C000.2 OR CPU A14
$C000.3 OR CPU A14 -> |03  34| <- $C000.1 OR CPU A14
                NC    |04  33| <- ROM /OE
                NC    |05  32| <- ROM /CE
            CPU A0 -> |06  31| -> CPU D0
            CPU A1 -> |07  30| -> CPU D1
            CPU A2 -> |08  29| -> CPU D2
            CPU A3 -> |09  28| -> CPU D3
            CPU A4 -> |10  27| -> CPU D4
            CPU A5 -> |11  26| -> CPU D5
            CPU A6 -> |12  25| -> CPU D6
            CPU A7 -> |13  24| -> CPU D7
            CPU A8 -> |14  23| <- $C000.0 OR CPU A14
            CPU A9 -> |15  22| <- CPU A13
           CPU A10 -> |16  21| <- CPU A12
           CPU A11 -> |17  20| <- $8000.4
               GND -- |18  19| <- $8000.3
                       ------ 
               2x18 pin 0.1" edge connector
```

Notes:

- Pins 01-18 are on the label side (01 = leftmost)
- ROM /OE is logically (not CPU R/W) or CPU /ROMSEL
- ROM /CE is grounded in Aladdin Deck Enhancer 1.1 and driven by PIC16C54 in 2.0
- Single game cartridges wire ROM as: PRG A17 = $C000.3, PRG A16 = $C000.2, PRG A15 = $C000.1, PRG A14 = $C000.0
- Quattro cartridges wire ROM as: PRG A17 = $8000.3, PRG A16 = $8000.4, PRG A15 = $C000.1, PRG A14 = $C000.0
- All Aladdin Deck Enhancer games use vertical mirroring, as there is no mirroring control on this port

Source:

- [BBS - Aladdin Deck Enhancer / CCU_v2.00 CF30288 pinouts](http://forums.nesdev.org/viewtopic.php?f=9&t=19781&p=273471#p273471)

<!-- /item: hardware__aladdin-deck-enhancer-pinout -->

## BU3266 / BU3270 pinout

<!-- source: NESdev Wiki:BU3266 / BU3270 pinout -->
<!-- item: hardware__bu3266-bu3270-pinout -->

**分類:** ハードウェア・ピンナウト

### 書式

`BU3266 / BU3270 pinout`

最終編集: 2025-10-20T19:08:44Z rev 23156。出典: https://www.nesdev.org/wiki/BU3266_/_BU3270_pinout

### 説明

Custom Nintendo PIO chip found in the New Famicom (HVC-101). This replaces the U3 (139) and the U7/U8 (368).

```
          .---v---.  
INV 3I -> |01   32| -- +5V
INV 3O <- |02   31| -> INV 3B1
    M2 -> |03   30| -> INV 3B2
   A15 -> |04   29| -> /ROMSEL
   A14 -> |05   28| -> PPU /CE
   A13 -> |06   27| -> CPU RAM /CE
 P1 D0 -> |07   26| <- INV 2I
 P0 D0 -> |08   25| -> INV 2O
 P1 D1 -> |09   24| -> CPU D0
 P0 D1 -> |10   23| -> CPU D1
 P1 D2 -> |11   22| <- /INP0 ($4016 /RD)
 P0 D2 -> |12   21| <- /INP1 ($4017 /RD)
 P1 D3 -> |13   20| -> CPU D2
 P1 D4 -> |14   19| -> CPU D3
   GND -- |15   18| -> CPU D4
INV 1I -> |16   17| -> INV 1O
          '-------'  
```

Notes:

- INV 1I/O (16-17) = Audio Inverter
- INV 2I/O (25-26) = PA13 Inverter
- INV 3I/O/B1/B1 (01,02,30,31) = unused (intended for CIC clock based on topology) [[1]](https://forums.nesdev.org/viewtopic.php?p=268199#p268199)

Sources:

- [nes_pio_pinout.txt](http://nesdev.org/nes_pio_pinout.txt)
- [BBS - AV Famicom JIO Chip Replacement Idea](https://forums.nesdev.org/viewtopic.php?t=16764)

<!-- /item: hardware__bu3266-bu3270-pinout -->

## Bandai Datach pinout

<!-- source: NESdev Wiki:Bandai Datach pinout -->
<!-- item: hardware__bandai-datach-pinout -->

**分類:** ハードウェア・ピンナウト

### 書式

`Bandai Datach pinout`

最終編集: 2023-05-08T15:22:45Z rev 21112。出典: https://www.nesdev.org/wiki/Bandai_Datach_pinout

### 説明

Bandai Datach: 32-pin 0.1" card edge ([iNES Mapper 157](https://www.nesdev.org/wiki/INES_Mapper_157))

```
  **CHR A13 <- |  1 32 | -- +5V
    PRG A16 <- |  2 31 | -> ??CHR A12??
    PRG A15 <- |  3 30 | -> PRG A17
    CPU A12 <- |  4 29 | -> PRG A14
     CPU A7 <- |  5 28 | -> CPU A13
     CPU A6 <- |  6 27 | -> CPU A8
     CPU A5 <- |  7 26 | -> CPU A9
     CPU A4 <- |  8 25 | -> CPU A11
     CPU A3 <- |  9 24 | -> /ExternalROMRead
     CPU A2 <- | 10 23 | -> CPU A10
     CPU A1 <- | 11 22 | <> I2C SDA
     CPU A0 <- | 12 21 | <> CPU D7
     CPU D0 <> | 13 20 | <> CPU D6
     CPU D1 <> | 14 19 | <> CPU D5
     CPU D2 <> | 15 18 | <> CPU D4
     GND    -- | 16 17 | <> CPU D3
```

Notes:

- Pin 1 is used for the external I²C EEPROM clock.
- Pin 31 is Naruko's educated guess

This is almost the standard JEDEC ROM pin order.

Source: [Naruko](https://seesaawiki.jp/famicomcartridge/d/Bandai%20Datach)

<!-- /item: hardware__bandai-datach-pinout -->

## Bandai FCG pinout

<!-- source: NESdev Wiki:Bandai FCG pinout -->
<!-- item: hardware__bandai-fcg-pinout -->

**分類:** ハードウェア・ピンナウト

### 書式

`Bandai FCG pinout`

最終編集: 2026-11-14T05:00:44Z rev 24670。出典: https://www.nesdev.org/wiki/Bandai_FCG_pinout

### 説明

[Bandai FCG-1/LZ93D36 and FCG-2](https://www.nesdev.org/wiki/Bandai_FCG_board): 42-pin shrink PDIP ([iNES Mapper 016](https://www.nesdev.org/wiki/INES_Mapper_016))

```
            .---\/---.
       ? <- | 01  42 | -- +5V
      M2 -> | 02  41 | -> ?
 CPU A13 -> | 03  40 | -> PRG A17
 CPU A14 -> | 04  39 | -> PRG A15
  CPU A3 -> | 05  38 | -> PRG A14
  CPU A2 -> | 06  37 | -> PRG A16
  CPU A1 -> | 07  36 | <- CPU D7
  CPU A0 -> | 08  35 | <- CPU D6
 /ROMSEL -> | 09  34 | <- CPU D5
  CPU D0 -> | 10  33 | <- CPU D4
  CPU D1 -> | 11  32 | <- CPU D3
  CPU D2 -> | 12  31 | -> /IRQ
     R/W -> | 13  30 | -> CIRAM A10
 PPU /RD -> | 14  29 | -> CHR A17
 CHR A15 <- | 15  28 | -> CHR A14
 CHR A12 <- | 16  27 | -> CHR A13
 PPU A10 -> | 17  26 | -> CHR A11
 PPU A11 -> | 18  25 | -> CHR A16
 PPU A12 -> | 19  24 | -> CHR A10
 PPU A13 -> | 20  23 | -> CHR /CE
     GND -- | 21  22 | <- ?
            '--------'
```

Pin 22 is grounded on at least one FCG-1 board and one FCG-2 board, and floating on at least one FCG-2.

In FCG-2, pin 41 generates about 375ns long active-low strobes per every 256 CPU cycles when the IRQ counter is running, presumably the borrow strobe of LSB counter.

<!-- /item: hardware__bandai-fcg-pinout -->

## Bandai Karaoke Studio pinout

<!-- source: NESdev Wiki:Bandai Karaoke Studio pinout -->
<!-- item: hardware__bandai-karaoke-studio-pinout -->

**分類:** ハードウェア・ピンナウト

### 書式

`Bandai Karaoke Studio pinout`

最終編集: 2025-01-21T01:43:16Z rev 22384。出典: https://www.nesdev.org/wiki/Bandai_Karaoke_Studio_pinout

### 説明

Bandai Karaoke Studio: 30-pin card edge ([iNES Mapper 188](https://www.nesdev.org/wiki/INES_Mapper_188))

```
    Gnd -- | 01  30 | -> CPU A13
CPU A12 <- | 02  29 | -> PRG A14
CPU A11 <- | 03  28 | -> PRG A15
CPU A10 <- | 04  27 | -> PRG A16
 CPU A9 <- | 05  26 | -> PRG A17
 CPU A8 <- | 06  25 | -> /ExternalROMRead
 CPU A7 <- | 07  24 | <> D7
 CPU A6 <- | 08  23 | <> D6
 CPU A5 <- | 09  22 | <> D5
 CPU A4 <- | 10  21 | <> D4
 CPU A3 <- | 11  20 | <> D3
 CPU A2 <- | 12  19 | <> D2
 CPU A1 <- | 13  18 | <> D1
 CPU A0 <- | 14  17 | <> D0
    Vcc -- | 15  16 | -- Gnd
```

Source: [Enri](http://cmpslv3.stars.ne.jp/Famic/Famic.htm) (scroll down to "カラオケスタジオの回路図")

<!-- /item: hardware__bandai-karaoke-studio-pinout -->

## Bandai LZ93D50 pinout

<!-- source: NESdev Wiki:Bandai LZ93D50 pinout -->
<!-- item: hardware__bandai-lz93d50-pinout -->

**分類:** ハードウェア・ピンナウト

### 書式

`Bandai LZ93D50 pinout`

最終編集: 2023-05-08T17:38:36Z rev 21114。出典: https://www.nesdev.org/wiki/Bandai_LZ93D50_pinout

### 説明

```
           .---\/---.                      
        ?? |  1  52 | -- +5V                                       PPU A10 -> /  1  52 \ -> CHR A12? (=EXT PRG P31)
        ?? |  2  51 | -> PRG RAM /CS                              PPU A11 -> /  2    51 \ -> CHR A15?
PRG /CE <- |  3  50 | ?? ?                               PPU A12? (=GND) -> /  3      50 \ <- PPU /RD? (=GND)
    +5V ?? |  4  49 | ?? +5V                            PPU A13? (=GND) -> /  4        49 \ <- CPU R/W
     M2 -> |  5  48 | ?? ?                                           ? ?? /  5          48 \ <- CPU D2
CPU A13 -> |  6  47 | -> PRG A17                                  GND -- /  6            47 \ <- CPU D1
CPU A14 -> |  7  46 | -> PRG A15                                 SDA ?? /  7              46 \ <- CPU D0
 CPU A3 -> |  8  45 | -> PRG A14                            SCL INT <- /  8                45 \ <- CPU /ROMSEL
 CPU A2 -> |  9  44 | -> PRG A16                          ? (=GND) -> /  9                  44 \ <- CPU A0
 CPU A1 -> | 10  43 | <- CPU D7                          CHR /CE? <- / 10                    43 \ <- CPU A1
 CPU A0 -> | 11  42 | <- CPU D6                         CHR A10? <- / 11                      42 \ <- CPU A2
/ROMSEL -> | 12  41 | <- CPU D5                        CHR A16? <- / 12                        41 \ <- CPU A3
 CPU D0 -> | 13  40 | <> CPU D4            CHR A11? (=6264 P1) <- / 13                          40 \ ?? ?
 CPU D1 -> | 14  39 | <- CPU D3            CHR_A13? (=SCL_EXT) <- \ 14                          39 / <- CPU A14
 CPU D2 -> | 15  38 | -> /IRQ                          CHR A14? <- \ 15                        38 / <- CPU A13
    R/W -> | 16  37 | -> CIRAM A10                      CHR A17? <- \ 16                      37 / <- M2
PPU /RD -> | 17  36 | -> CHR A17                        CIRAM A10 <- \ 17                    36 / ?? ?
CHR A15 <- | 18  35 | -> CHR A14                                 ? ?? \ 18                  35 / -> PRG /CE (=EXT ROM /RD)
CHR A12 <- | 19  34 | -> CHR A13                               /IRQ <- \ 19                34 / ?? ?
PPU A10 -> | 20  33 | -> CHR A11                              CPU D3 -> \ 20              33 / -- GND
PPU A11 -> | 21  32 | -> CHR A16                               CPU D4 -> \ 21            32 / -- VCC
PPU A12 -> | 22  31 | -> CHR A10                                CPU D5 -> \ 22          31 / -> /$6000-$7FFF (=74368's/OE)
PPU A13 -> | 23  30 | -> CHR /CE                                 CPU D6 -> \ 23        30 / ?? ?
    GND -- | 24  29 | <- **                                       CPU D7 -> \ 24      29 / ?? ?
      ? ?? | 25  28 | -> I²C SCL                                  PRG A16 <- \ 25    28 / -> PRG A17
    GND -- | 26  27 | <> I²C SDA                                   PRG A14 <- \ 26  27 / -> PRG A15
           '--------'                         
Bandai LZ93D50: 52-pin shrink PDIP                                 Bandai LZ93D50P: QFP52 0.65mm pitch
(Canonically iNES Mapper 159)                                   (Canonically iNES Mapper 157)                                      
                                                         
** Grounded on BA-JUMP2. Floating on other games.         * This chip is used only in Datach Joint System Adapter with
   Seems likely to be an enable for reading I²C from        non-canonical connections (marked as =...)
   $6000-$7fff (internal pullup, normally floating)       * Behaviour of pins ending with "?" is not confirmed, but it
                                                            is suggested by their location identical to PDIP version 
```

Bandai's variants of the LZ93D50 are almost as bad as [MMC1](https://www.nesdev.org/wiki/MMC1_pinout).

[BA-JUMP2](https://www.nesdev.org/wiki/INES_Mapper_153): supports PRG RAM instead of I²C, replaces banked CHR-ROM with unbanked CHR-RAM, and increases PRG max to 512KiB:

```
PPU /RD -> | 17  36 | -> n/c
    n/c <- | 18  35 | -> n/c
    n/c <- | 19  34 | -> n/c
PPU A10 -> | 20  33 | -> n/c
PPU A11 -> | 21  32 | -> n/c
    GND -> | 22  31 | -> PRG A18
    GND -> | 23  30 | -> n/c
    GND -- | 24  29 | <- GND
      ? ?? | 25  28 | -> PRG RAM +CS
    GND -- | 26  27 | <> n/c
           '--------'
```

[Datach Joint ROM System](https://www.nesdev.org/wiki/INES_Mapper_157): Two separate I²C clocks, replaces banked CHR-ROM with unbanked CHR-RAM, and external barcode reader.

This IC is actually a 52-pin QFP, with a slightly different pin order from the PDIP instantiation. The pertinent changes:

- I²C SCL is only for the internal EEPROM
- CHR A13 is External I²C SCL
- WRAM /CS drives a tristateable buffer that connects barcode data to CPU D3.

See also:

- <http://seesaawiki.jp/famicomcartridge/d/Bandai%20Datach>
- <http://seesaawiki.jp/famicomcartridge/d/Bandai%20LZ93D50%20standard>

<!-- /item: hardware__bandai-lz93d50-pinout -->

## Bandai M60001-0115P pinout

<!-- source: NESdev Wiki:Bandai M60001-0115P pinout -->
<!-- item: hardware__bandai-m60001-0115p-pinout -->

**分類:** ハードウェア・ピンナウト

### 書式

`Bandai M60001-0115P pinout`

最終編集: 2020-10-19T14:06:11Z rev 980。出典: https://www.nesdev.org/wiki/Bandai_M60001-0115P_pinout

### 説明

(Bandai) Mitsubishi M60001-0115P: 28-pin 0.6" PDIP ([iNES Mapper 188](https://www.nesdev.org/wiki/INES_Mapper_188))

```
            .--\/--.
    blue -> |01  28| -- +5V
  yellow -> |02  27| -> internal PRG /CE
  orange -> |03  26| -> external PRG /CE
 PPU A11 -> |04  25| -> VRAM A10
 PPU A10 -> |05  24| -> LatchedD6
 ROM R/W -> |06  23| -> PRG A14
 /ROMSEL -> |07  22| -> PRG A15
 CPU A14 -> |08  21| -> PRG A16
 CPU A13 -> |09  20| -> PRG A17
 CPU A12 -> |10  19| ??
 CPU D0  <> |11  18| <- CPU D6
 CPU D1  <> |12  17| <- CPU D5
 CPU D2  <> |13  16| <- CPU D4
     GND -- |14  15| <- CPU D3
            '------'
```

The color names were silkscreened on the PCB. They are the wires from the microphone.

This mapper has the dubious distinction of failing to prevent bus conflicts but also being too complex to comfortably say "it's just a couple silicon dice in a single package", unlike the [Sunsoft-1](https://www.nesdev.org/wiki/Sunsoft_1_pinout) and [-2](https://www.nesdev.org/wiki/Sunsoft_2_pinout). The described functionality is equivalent to *five* 74xx ICs. (74377, ½ 74139, ½ 7420, ½ 74244, 7432)

The M60001 prefix was used by Mitsubishi for custom orders: the M60001-0103P was used in the Joyball for the Famicom: [[1]](http://www.raphnet.net/electronique/famicom_to_nes/index_en.php)

See also: [naruko's writeup](http://seesaawiki.jp/famicomcartridge/d/%a5%ab%a5%e9%a5%aa%a5%b1%a5%b9%a5%bf%a5%b8%a5%aa)

<!-- /item: hardware__bandai-m60001-0115p-pinout -->

## Battery holder

<!-- source: NESdev Wiki:Battery holder -->
<!-- item: hardware__battery-holder -->

**分類:** ハードウェア・ピンナウト

### 書式

`Battery holder`

最終編集: 2024-09-10T04:09:07Z rev 22055。出典: https://www.nesdev.org/wiki/Battery_holder

### 説明

| ［画像: [File:画像](https://www.nesdev.org/wiki/File:%E7%94%BB%E5%83%8F)] | The information presented in this article is out of date and provides a riskier, more intrusive repair method. Better alternative methods exist, but the article has yet to be updated. As such, **Proceed with repairs at your own risk.** |
|---|---|

Adding a **battery holder** to an NES Game Pak PCB with a dead battery lets a player use that Game Pak to save again. There are many tutorials online that show one how to replace batteries by using electrical tape to wrap the new battery onto the cartridge and hold it in place. This method does not seem very stable. Both methods listed herein differentiate themselves by replacing the battery with a battery holder, which allows for easy replacement of batteries as they wear out and ensures that the battery is always held in rigidly by the design of the holder itself. The first method details how to do this by hot-gluing the battery holder to the bottom side of the NES cartridge. The second method shows how to do this by hot-gluing the battery holder beside the NES cartridge.

#### Disclaimer

This tutorial is not a guarantee that anyone utilizing the same method will have the same results. Even the youngest Nintendo cartridges are now 15 years old and applying heat to an electronic component shortens its lifespan. I can only guarantee that these methods have worked for me and I have had only positive results from employing them. Follow the instructions in this tutorial AT YOUR OWN RISK.

#### Materials

The first 11 items are shown in Figure 1 with numbers to show their location. Some of the other materials will be shown in their own sections.

1. 3.8mm Security Bit
2. CR2032 Battery
3. CR2032 Battery Holder
4. Soldering Iron
5. Diagonal Cutter
6. Wire Stripper
7. Hot glue gun (low temp)
8. Solder
9. 22 or 24 AWG (0.2-0.3 mm²) Stranded Wire
10. Solder Wick
11. Solder Sucker

Other materials:

1. Rubbing Alcohol
2. Q-Tips (Between 2-6)
3. Dremel or other rotary tool (Method 1 Only)
  1. 2-56 x ¼” screws (Optional – used only if cart screws are lost)
4. Needle-Nose pliers (Optional)

［画像: [File:BatteryTutorial01.jpg](https://www.nesdev.org/wiki/File:BatteryTutorial01.jpg)] Figure 1 – Tools and Required Components for Changing an NES Battery.

##### Notes

The 3.8mm security bit is not available at stores and can only be purchased online. You will almost certainly want some sort of driver that the bit will attach to, so that you can make turning it easier.

Make sure that the CR2032 battery holder is an insertion mount type rather than a surface mount type. A surface mount type would be much more difficult to apply with this method. I use Radio Shack model 270-009.

You will want a soldering iron with a thin tip so that you only heat the components that you want to heat. The iron that I employee is 40 watts which may be too much for a small scale electronic application such as this one. If you are unused to soldering or have little confidence in your technique then I recommend using a 30 or 25 watt iron so that you do not cause unnecessary damage from heat.

Choosing the right diagonal cutters is difficult. I often employ two of various sizes. This is because you want a small cutter to be able to work on the small confines of the board, but I have only been able to cut through the “prongs” holding the battery on to the circuit board by using a much larger cutter.

For the wire strippers, simply choose a type that has a setting for the size of wire that you will be using.

Make sure that your hot glue gun is the low temp variety. High temp may be stronger over a greater range of temperatures but it also takes much longer to set. The NES cartridge is unlikely to get hot enough to melt the low temp glue under normal operating conditions so it should be sufficient for your needs. However, if you have the time and wish to hold your battery holder in place long enough for high temp variety to set then that is also a valid option.

I use 60/40 0.32 diameter rosin-core solder but any small gauge solder should work.

#### Method 1

This is my preferred method for replacing the batteries on NES carts with battery holders.

##### Opening the case

Take your NES security bit and apply it to the NES cartridge screws as shown in Figure 2. Turn counter-clockwise and turn slowly. The screws easily strip out the threads on the cartridge but don’t worry if you do that, we’ll cover a solution later on.

［画像: [File:BatteryTutorial02.jpg](https://www.nesdev.org/wiki/File:BatteryTutorial02.jpg)] Figure 2 – NES Security Screw Locations

##### Removing the battery

After you have removed the security screws, you should be able to locate the battery as shown in Figure 3. Please note that the boards within NES cartridges do vary so your board and the location of the battery may change but the battery itself will look the same as shown in the picture every time. From here on we will always refer to this side of the board as the “top”.

You will note that the battery is held in place by two metal prongs – one below the battery and one above. Take your diagonal cutters and cut both prongs. Try to be careful by removing the battery in such a way that it doesn’t touch any part of the board. When you are done, your board should look like it does in Figure 4.

At this point I would desolder the remains of the prongs. Use your solder wick and solder sucker in combination to remove enough solder to pull these free. Discussing soldering and desoldering technique is beyond the scope of this tutorial but there are plenty of references on the internet. The only real thing to keep in mind is that you should not apply heat to the board for extended periods of time as this can only shorten the life of the cart. If you are worried about your technique then I suggest practicing on old circuit boards or buying a demo board from Radio Shack or some other hardware store.

［画像: [File:BatteryTutorial03.jpg](https://www.nesdev.org/wiki/File:BatteryTutorial03.jpg)] Figure 3 – NES Board with battery

［画像: [File:BatteryTutorial04.jpg](https://www.nesdev.org/wiki/File:BatteryTutorial04.jpg)] Figure 4 – NES board without battery

##### Adding the battery holder

Take the CR2032 battery holder and find the end with the two pointed metal terminals that look like legs. Cut about half of the leg off with your diagonal cutters. Then “tin” the leg. Tinning refers to melting a small amount of solder on the leg which will make it easier to solder a wire to it easier. Now take your battery holder press it up against the edge of the board so that the main circular part of the holder is aligned with the flat edge of the board. I find it best to do this as close as possible to where the battery was positioned on the board in the first place (such as on the left hand side of the board shown in Figure 4). Also make sure that the battery holder’s “arm” which holds the battery down is also facing toward you and that the side of the holder where the arm is mounted is closer to the “+” terminal on the board.

Now flip the entire set over so that you are looking at the “bottom” of the board and the battery holder. The previous step of aligning everything while looking at the top of the board can be skipped once you have done this enough times. While holding everything steady, now take your hot glue gun and glue the battery holder to the board. Hold the battery holder in place for some time to allow the glue to dry. Once it is dry you may want to add more glue in various locations to make a stronger hold. Make sure that you provide some support while doing this since the existing glue can be heated up by new glue and become soft again. The finished product should look like Figure 5.

［画像: [File:BatteryTutorial05.jpg](https://www.nesdev.org/wiki/File:BatteryTutorial05.jpg)] Figure 5 – Battery holder glued to NES board (Method 1)

##### Wiring the holder

You are now ready to wire from the “+” and “-“ terminals of the board shown in Figure 4 to the battery holder. Cut two pieces of wire longer than what you think that you need. Strip back the wire about ¼” and tin the exposed portion. Place each wire in the “+” and “-“ terminals placing them in from the bottom side of the board so that you can only see a small portion of the tinned wire on the top side of the board. Now flip the board so that the top is facing up and solder the wire in place on the board.

If you have positioned the battery holder as shown in Figure 5 then each wire will connect to the side of the battery terminal closest to it. Now measure how much wire you need from end to the other , giving yourself about an extra ¼”. Now cut the wire at that point, strip back ¼”, and tin the exposed wire. Place the tinned portion of the wire against the leg of the battery holder. You should be able to briefly touch this pair with the solder iron to cause them to melt together. We do this step this way for speed so that the glue won’t get to hot and go soft.

If you look at the top of the board now, it should look like Figure 6 shown below.

［画像: [File:BatteryTutorial06.jpg](https://www.nesdev.org/wiki/File:BatteryTutorial06.jpg)] Figure 6 – Completed board with battery holder. (Method 1)

##### Finishing up

Now place a battery in the CR2032 battery holder so that the “+” side is facing toward the arm. Place the board back in your NES cartridge shell as it was when you removed it. Put the two halves of the shell together and use the security bit to put the screws back in again. This time turn clockwise and remember to do it slowly or you will strip the threads on the cartridge. If this does happen or if you lose one of the screws then buy enough #2-56 x ¼” screws at your local hardware store for your needs and screw those in their place. These are large enough that they will create their own threads on the cartridge.

##### Pros and cons

The main advantage to this method is that there is no internal pressure in the cartridge. Nothing on the board sticks out enough for you to have to force the two sides of the NES shell together.

The one con that I have heard is that the long-term strength of the glue is untested. While this is true, this method ensures that even if the glue does get soft and the battery holder does fall, nothing bad will happen. Basically, the battery holder will move down a millimeter or two and touch the NES shell which will then stop it from moving. The shell is made of an insulator and will not conduct electricity. At the same time, the wires are semi-rigid and will keep the battery from sliding around so there will be no damage.

#### Method 2

This is not my preferred method but it is tried and true and developed by a professional NES reproduction cart maker. After you have done steps 4.1 and 4.2, do the following:

##### Adding the battery holder

Turn the board so that the bottom is facing toward you. Place the battery holder on top of the board so that the legs are just hanging off of the longer edge opposite the copper terminals. Place it as near as possible on this edge to the position that the battery originally resided in. Turn the battery holder so that the side where the arm that holds the battery down is nearer the “+” terminal on the board as shown in Figure 4.

Now take your hot glue gun and glue it in place. You should only have to keep the battery holder from moving around while you wait for the glue to set. The finished product should look like Figure 7 shown below.

［画像: [File:BatteryTutorial08.jpg](https://www.nesdev.org/wiki/File:BatteryTutorial08.jpg)] Figure 8 – Battery holder glued to NES board (Method 2)

##### Wiring the battery holder

You are now ready to wire from the “+” and “-“ terminals of the board shown in Figure 4 to the battery holder. Cut two pieces of wire longer than what you think that you need. Strip back the wire about ¼” and tin the exposed portion. Place each wire in the “+” and “-“ terminals placing them in from the top side of the board so that you can only see a small portion of the tinned wire on the bottom side of the board. Now flip the board so that the facing is facing up and solder the wire in place on the board.

If you have positioned the battery holder as shown in Figure 8 then each wire will connect to the side of the battery terminal closest to it. Now measure how much wire you need from end to the other , giving yourself about an extra ¼”. Now cut the wire at that point, strip back ¼”, and tin the exposed wire. Place the tinned portion of the wire against the leg of the battery holder. You should be able to briefly touch this pair with the solder iron to cause them to melt together. We do this step this way for speed so that the glue won’t get to hot and go soft.

If you look at the top of the board now, it should look like Figure 9 shown below.

［画像: [File:BatteryTutorial09.jpg](https://www.nesdev.org/wiki/File:BatteryTutorial09.jpg)] Figure 9 – Completed Board with Battery Holder (Method 2)

##### Finishing up

Now place a battery in the CR2032 battery holder so that the “+” side is facing toward the arm. Your battery holder has now made the NES board taller so you will have to modify your cart now. As you can see in Figure 10, there are two ridges on the inside of the cart shell. One of these is right above where the battery will reside and will hit against the battery. Take your dremel and grind down this ridge. You can see the after picture in Figure 11.

［画像: [File:BatteryTutorial10.jpg](https://www.nesdev.org/wiki/File:BatteryTutorial10.jpg)] Figure 10 – Inside of the NES Shell

［画像: [File:BatteryTutorial11.jpg](https://www.nesdev.org/wiki/File:BatteryTutorial11.jpg)] Figure 11 – Inside of the NES Shell with the ridge ground down.

Now you will want to put the two halves of your NES shell together. Note that even with the ridge ground down, the cart will hit against the battery and you may have trouble putting the two halves together. Do not be surprised if you see something like Figure 12 if you are not applying any pressure to the two halves to keep them together.

［画像: [File:BatteryTutorial12.jpg](https://www.nesdev.org/wiki/File:BatteryTutorial12.jpg)] Figure 12 – Shell using Method 2 with no pressure.

Take your NES security bit with one hand and force the two halves of the shell together with your others and screw in the security screws. Turn clockwise and turn slowly to prevent stripping the threads in the NES cartridge shell. Remember to use #2-56 x ¼” screws if stripping does occur. It is normal for the shell to make a creaking noise whenever you touch it due to the forces on the inside trying to push the two halves apart.

##### Pros and cons

I no longer use this method because I am concerned about the long-term effect that it will have on the shell and board mechanically. Because the shell is plastic, it bows slightly since the battery holder is constantly pressing against it. I fear that cracks will form and eventually the shell might break. It definitely has a bad effect on the threads in the NES carts. Their tendency to strip becomes much higher since the shell is constantly fighting against the screws to snap open and it is difficult to remove the screws slowly enough for this not to become a problem.

The main pro is that this method definitely has far greater mechanical strength with respect to the battery holder. The battery holder is certain to remain in place rigidly on the board with this method.

#### Acknowledgements

Thanks to Nesreproductions.com for developing Method 2 which inspired me to create Method 1.

<!-- /item: hardware__battery-holder -->

## Battle Box

<!-- source: NESdev Wiki:Battle Box -->
<!-- item: hardware__battle-box -->

**分類:** ハードウェア・ピンナウト

### 書式

`Battle Box`

最終編集: 2026-10-20T04:05:33Z rev 24484。出典: https://www.nesdev.org/wiki/Battle_Box

### 説明

The Battle Box is a Famicom [expansion port](https://www.nesdev.org/wiki/Expansion_port) device holding 512 bytes of EEPROM.

The TC89102 EEPROMs used are similar to standard microwire EEPROMs, except that the address is entered before the command. Each are configured for 7 bits of address and 16 bits of data.

Supported games:

- *Battle Stadium - Senbatsu Pro Yakyuu* (1 team slot)
- *Armadillo* (4 save slots)
- *J-League Fighting Soccer - The King of Ace Strikers* (2 team slots)
- *Seiryaku Simulation - Inbou no Wakusei - Shancara* (1 auto-save slot, manual states it will overwrite other files)

#### Hardware interface

##### Input

###### ($4017 Read)

```
7  bit  0
---- ----
xxxW Rxxx
   | |
   | +---- see below
   +------ Data line to the two EEPROMs
```

The data line toggles after each time this is read, so the actual value is the opposite of what was last read. You cannot directly set the data output; you must read this port until it's the opposite of what you want.

###### ($4016 Write)

```
7  bit  0
---- ----
xxxx xxxS
        |
        +- Clock line to the two TC89102 EEPROMs
```

If "S" is high during a read from $4017, it toggles which of two EEPROMs are enabled.

##### Output

###### ($4017 Read)

```
7  bit  0
---- ----
xxxW Rxxx
   | |
   | +---- bitwise NOT of the value read from the EEPROM
   +------ see above
```

#### See also

- [Krzysiobal's reverse-engineered schematic and the TC89102 datasheet](https://forums.nesdev.org/viewtopic.php?t=22685)
- [Github Gist](https://gist.github.com/TakuikaNinja/9dfb280275690c33801a80376b8456f8) - Python script for listing files within Battle Box saves, with support for unscrambling data saved from Mesen2/CE.

#### References

- <https://problemkaputt.de/everynes.htm#storagebattlebox>

<!-- /item: hardware__battle-box -->

## Bus conflict

<!-- source: NESdev Wiki:Bus conflict -->
<!-- item: hardware__bus-conflict -->

**分類:** ハードウェア・ピンナウト

### 書式

`Bus conflict`

最終編集: 2026-07-04T17:50:48Z rev 24010。出典: https://www.nesdev.org/wiki/Bus_conflict

### 説明

A **bus conflict** occurs when two logic devices output different values on the same [bus](https://en.wikipedia.org/wiki/Bus_(computing)) line. When two signals are asserted at the same voltage, the one with less impedance generally wins. In the NES, this generally happens when a program writes to a [mapper](https://www.nesdev.org/wiki/Mapper) whose registers overlap ROM but the ROM does not shut off its output, causing a potential conflict on the PRG data bus. Most ASIC based mappers include logic to disable the ROM's output enable during writes, putting the ROM's outputs into a high-impedance state and preventing the bus conflict. But many mappers, especially [discrete logic mappers](https://www.nesdev.org/wiki/Category:Discrete_logic_mappers), do not.

#### Programming around bus conflicts

If you are using a mapper with bus conflicts, make sure that all devices on the bus are asserting the same value by writing to a ROM location that already contains the value that you are writing. For instance, to switch to bank 5 in [UNROM or UOROM](https://www.nesdev.org/wiki/UxROM), write a 5 to a ROM location that already contains a 5.

One common way to do this is to perform an immediate load and then store over the opcode:

```
@loadInstruction:
  ldy #5
  sty @loadInstruction+1
```

To switch to a bank based on the value of a variable, put it in an indexed register and then perform an absolute indexed store:

```
  lda curMapBank
  tax
  sta bankBytes,x
; ...
bankBytes:
  .byt $00, $01, $02, $03, $04, $05, $06, $07
```

#### Emulating bus conflicts

Many emulators have incorrectly assumed that the CPU "wins" all bus conflicts; that is, that the mapper circuitry sees the signals from the CPU more strongly than the signals from the PRG ROM and acts solely on the CPU. Quite a few early programs in [iNES](https://www.nesdev.org/wiki/INES) format were developed without taking bus conflicts into account and do not work correctly when run on real hardware. In general, the authors of these programs did not know at the time that bus conflicts existed. These programs can, however, be made to run by adding ROM-disabling circuitry like that of [ANROM](https://www.nesdev.org/wiki/AxROM) or the positive chip enable of the PRG ROM chips used with [AOROM](https://www.nesdev.org/wiki/AxROM). [NES 2.0 submappers](https://www.nesdev.org/wiki/NES_2.0_submappers) can be used to specify that these programs must be run without bus conflicts.

The following classes of iNES files will often contain bugs causing bus conflicts:

- Old homebrew ROMs: Old documents did not mention the possibility of bus conflicts.
- Mapper hacks: Early RAM cartridges, such as those by Front Fareast, implement [mapper 2](https://www.nesdev.org/wiki/UxROM) and [mapper 3](https://www.nesdev.org/wiki/CNROM) without bus conflicts. Several games on the FFE CD are ports of [MMC1](https://www.nesdev.org/wiki/MMC1) games to this mapper 2 variant; GoodNES lists these with `[hM02]`. For this and other reasons (the code to operate an MMC1 was slightly larger than that for mapper 2), early English translations of the Famicom game *Final Fantasy II* were likewise made to run on this mapper 2 variant.
- Buggy games, homebrew, or hacks: Code or tables to avoid bus conflicts may have been written incorrectly, or a jump may have sent the program counter to somewhere that isn't code.

It has been confirmed through [testing](http://forums.nesdev.org/viewtopic.php?p=109708#p109708) that both the CPU and the mask ROMs used in the NES era drive a 0 more strongly than a 1, as one would expect based on the logic's implementation. Sunsoft UNROM games *Shanghai II* and *Pescatore* attempt to work around AND-type bus conflict this way by writing the bankswitch register at $C000 that contains the value $07. This implies that an emulator should use the bitwise AND of the value from the CPU and the value from the ROM. However, programmers must not rely on this undefined behavior. Logging a warning when emulating a bus conflict can help modern developers identify bugs in their games and potentially help debug issues in an emulator's PRG ROM bank switching.

#### See also

- [Mappers with bus conflicts](https://www.nesdev.org/wiki/Category:Mappers_with_bus_conflicts)
- [Open bus](https://www.nesdev.org/wiki/Open_bus_behavior) - The opposite condition where nothing is currently trying to output to the bus.

<!-- /item: hardware__bus-conflict -->

## C5052-13 pinout

<!-- source: NESdev Wiki:C5052-13 pinout -->
<!-- item: hardware__c5052-13-pinout -->

**分類:** ハードウェア・ピンナウト

### 書式

`C5052-13 pinout`

最終編集: 2023-04-16T10:56:14Z rev 21049。出典: https://www.nesdev.org/wiki/C5052-13_pinout

### 説明

The **C5052-13** is a mapper chip with [MMC1](https://www.nesdev.org/wiki/MMC1) and [MMC3](https://www.nesdev.org/wiki/MMC3) functionality.

```
            .--\/--. 
     +5V -- |01  40| <- CPU A0
    mode -> |02  39| <- CPU A1
 PRG A13 <- |03  38| <- M2
 PRG A14 <- |04  37| <- CPU A12
 PRG A15 <- |05  36| <- CPU A13
 PRG A16 <- |06  35| <- CPU A14
 PRG A17 <- |07  34| <- CPU D4
 PRG A18 <- |08  33| <- CPU D5
 PRG /CE <- |09  32| <- CPU /ROMSEL
WRAM +CE <- |10  31| <- CPU D6
 CHR A10 <- |11  30| <- CPU D7
 CHR A11 <- |12  29| <- CPU D0
 CHR A12 <- |13  28| <- CPU R/!W
 CHR A13 <- |14  27| -> CIRAM A10
 CHR A14 <- |15  26| <- CPU D1
 CHR A15 <- |16  25| <- CPU D2
 CHR A16 <- |17  24| <- CPU D3
 CHR A17 <- |18  23| -> PPU A12
    /IRQ <- |19  22| -> PPU A11
     GND -- |20  21| -> PPU A10
            `------' 
            C5052-13 
```

#### References

- [BBS - Interesting mapper: C5052-13 (DIP40)](https://forums.nesdev.org/viewtopic.php?f=9&t=19248)

<!-- /item: hardware__c5052-13-pinout -->

## CCU v2.00 CF30288 pinout

<!-- source: NESdev Wiki:CCU v2.00 CF30288 pinout -->
<!-- item: hardware__ccu-v2-00-cf30288-pinout -->

**分類:** ハードウェア・ピンナウト

### 書式

`CCU v2.00 CF30288 pinout`

最終編集: 2024-02-21T01:44:00Z rev 21622。出典: https://www.nesdev.org/wiki/CCU_v2.00_CF30288_pinout

### 説明

Camerica CCU: 28-pin 0.4" shrink PDIP marked "CCU_V2.00 CF30288 N X 9240 PHILLIPINES" (Mappers [71](https://www.nesdev.org/wiki/INES_Mapper_071) and [232](https://www.nesdev.org/wiki/INES_Mapper_232))

```
           .---v---.
 CPU M2 -> |01   28| ??
 CPU D4 -> |02   27| ??
 CPU D3 -> |03   26| ??
 CPU D2 -> |04   25| ??
 CPU D1 -> |05   24| -> ROM /OE
 CPU D0 -> |06   23| ??
    VCC -- |07   22| -- GND
 CPU A0 -> |08   21| -> CIC STUN
CPU A13 -> |09   20| -> $C000.3 OR CPU A14
CPU A14 -> |10   19| -> $8000.3
/ROMSEL -> |11   18| -> $C000.2 OR CPU A14
CPU R/W -> |12   17| -> $8000.4
        ?? |13   16| -> $C000.1 OR CPU A14
        ?? |14   15| -> $C000.0 OR CPU A14
           '-------'
        28-pin 0.4" shrink DIP
```

Notes:

- This chip is used in *Aladdin Deck Enhancer 1.1/2.0* and *Super Sports Challenge*
- CIC STUN pin is used only in *Aladdin Deck Enhancer 1.1*

- Source: [[1]](http://forums.nesdev.org/viewtopic.php?f=9&t=19781&p=273471#p247213)

<!-- /item: hardware__ccu-v2-00-cf30288-pinout -->

## CIC lockout chip

<!-- source: NESdev Wiki:CIC lockout chip -->
<!-- item: hardware__cic-lockout-chip -->

**分類:** ハードウェア・ピンナウト

### 書式

`CIC lockout chip`

最終編集: 2026-08-19T02:31:55Z rev 24095。出典: https://www.nesdev.org/wiki/CIC_lockout_chip

### 説明

The frontloading NES has a **CIC Lockout Chip**, a microcontroller that performs a proprietary handshake, as an anticompetitive measure. The [Famicom](https://www.nesdev.org/wiki/Family_Computer) and toploading NES consoles do not contain this chip. The abbreviation CIC is short for "Checking Integrated Circuit" according to Nintendo's patents.

#### Overview

Both the lockout chip inside the NES and the one on the cartridge are the same IC. The one inside the NES acts as a lock and the one in the cartridge a key. The difference is how they are hooked up. The system is wired so that the output of one CIC is connected to the input of other and vice versa. LOCK/KEY is pulled to +5V inside the NES and grounded on the Cart. Both share the same 4MHZ clock on pin 6. The RESET pin on the key is connected to SLAVE CIC RESET on the lock. The lock's RESET pin is connected to the system reset bus. This can be demonstrated by inserting a game with the system already on. The NES will not work until you press the reset button which will reset the lock CIC, which in turn resets the key. /CPU & PPU RESET is not connected on the key, on the lock it is connected to the CPU and PPU reset pins. Pins 11-15 are grounded on both CIC's in an NES; these are actually used in multi-game systems so that multiple CICs may be addressed within one system. Finally VCC goes to +5V.

Once the system comes out of power-on or reset, the Lock sends the appropriate reset and initialization signals to the key. The key must then return the correct response, otherwise the lock will pull the /CPU & PPU RESET line low with a 1Hz square wave. Since both share the same clock and the lock is able to reset the key, both CIC's stay in sync with each other.

#### Regions

One purpose of the CIC was to restrict the usage of NES consoles and games to the regions they were distributed in, in order to combat out-of-region imports. This was especially important for the PAL and Asian regions since third-parties such as Mattel, ASD, and Bandai were responsible for distributing the NES in those regions before Nintendo subsidiaries were created.

The table below summaries the CIC regions used in 72-pin cartridges. (The [Famicom Network System](https://www.nesdev.org/wiki/Family_Computer_Network_System) contains CICs but does not use 72-pin connectors)

| CIC Code | CIC Region |
|---|---|
| 3193 | NTSC |
| 6113 | NTSC |
| 3197 | PAL-A |
| 3195 | PAL-B |
| 3196 | Asia |
| 3198 | [FamicomBox](https://www.nesdev.org/wiki/FamicomBox) |

##### Determining cartridge CIC regions

It may be useful to identify the CIC region of a game without physical access to a frontloader NES, screwdriver, or the cartridge itself. To determine the CIC region of a licensed NES game:

1. Inspect the cartridge's front label. If it contains an ID code (e.g. *NES-SM-USA* for the USA release of *Super Mario Bros.*) or only a region code, then look up the region code in the table below.
  - Some PAL games may specify PAL-A/B on the front label.
  - FamicomBox cartridges have yellow labels with no ID code, and are upside-down compared to standard NES cartridges.
2. If the ID code is not present (such as in early first-party releases), check the rear label, box, or manual for possible region codes.
3. Otherwise, open the cartridge using the correct screwdriver and inspect the CIC itself.

The table below maps the known region codes to their respective CIC regions.

| Region Code | Meaning | CIC Region |
|---|---|---|
| USA | United States of America | NTSC |
| CAN | Canada | NTSC |
| AUS | Australia | PAL-A |
| GBR | Great Britain | PAL-A |
| ITA | Italy | PAL-A |
| UKV | United Kingdom | PAL-A |
| EEC | European Economic Community | PAL-B |
| ESP | España (Spain) | PAL-B |
| FRA | France | PAL-B |
| FRG | Federal Republic of Germany | PAL-B |
| GPS | Multiple countries (English box with local-language sticker & manual) | PAL-B |
| HOL | Holland (Netherlands) | PAL-B |
| KOR | Korea (Hyundai Comboy) | PAL-B |
| NOE | Nintendo of Europe | PAL-B |
| SCN | Scandinavia (Denmark, Norway, Sweden, Finland, Iceland) | PAL-B |
| SWE | Sweden | PAL-B |
| ASI | Asia | Asia |
| HKG | Hong Kong | Asia |

Codes which only appear on boxes/manuals (TODO: CIC regions):

- GRE - Greece
- ISR - Israel

Codes which only appear on rear cartridge labels (usually to denote languages):

- ASD - logo for Audio Sound Distribution (distributor of early FRA releases, later merged/replaced by Bandai)
- DAS - Deutsch (German) & Spanish
- EAI - England, Australia (Oceania), Italy
- FAH - French & Hollands (Dutch)

Officially rebranded regional variants (TODO: verify console CICs):

- Playtronic (Brazil) - NTSC ([PAL-M video](https://en.wikipedia.org/wiki/PAL-M) conversion is handled by an additional board)
- Samurai (India) - Asia

#### Disabling

Disabling the CIC is a popular after-market modification which allows out-of-region games to boot on the frontloader NES, though game compatibility is not guaranteed. This is especially useful on PAL units due to the A/B region split.

##### Two-wire method

Using just two wires, the CIC can be held in reset and the console's reset button can directly control the CPU and PPU's /RESET inputs instead. Compared to the pin 4 method, this has the advantage of being reversible while still being fairly simple to do. It is done by connecting the lock CIC's pin 7 (CIC RESET in) to the 74HCU04 inverter's pin 1 (oscillator), and the 74HCU04 inverter's pin 2 to the lock CIC's pin 9 (CPU and PPU /RESET in).

##### Pin 4 method

When communication between the two CICs fails, it is only the lock, not the key, the asserts its reset output. Therefore, configuring the CIC in the console as a key prevents it from resetting. This can be done by disconnecting the console CIC's pin 4 from the board. Optionally, this disconnected pin can be tied to ground, but the CIC has internal pulldowns that make the pin read as 0 even if left floating.

#### Defeating

Boards made by [Camerica](https://en.wikipedia.org/wiki/Camerica), [Color Dreams](https://en.wikipedia.org/wiki/Color_Dreams), [AVE](https://en.wikipedia.org/wiki/American_Video_Entertainment), and [AGCI](https://en.wikipedia.org/wiki/American_Game_Cartridges), as well as older Famicom to NES adapters, contain a charge pump to create waveforms involving -5V, which freezes the CIC. Later runs of frontloading NES consoles have diodes to protect against out-of-spec voltages on the CIC data pins, but not on the reset pins.

In late 2006, Tengen's "Rabbit" chip was completely reverse-engineered and a [PIC](https://en.wikipedia.org/wiki/PIC_microcontroller)-based [clone](http://forums.nesdev.org/viewtopic.php?t=1219) was successfully made.

#### Pinout

- [CIC lockout chip pinout](https://www.nesdev.org/wiki/CIC_lockout_chip_pinout)

#### Reference

- The CIC is explained in US patents 4,799,635 and 5,070,479.
- A CIC stun circuit/IC is patented in US patent 5,004,232. Chips based on this patent were used in [NINA-001/NINA-002](https://www.nesdev.org/wiki/INES_Mapper_034#NINA-001/NINA-002).
- <https://www.thelegendofnes.com/ntsc-pal>
- <https://www.thelegendofnes.com/id-codes>
- <https://www.thelegendofnes.com/brazil>

<!-- /item: hardware__cic-lockout-chip -->

## CIC lockout chip pinout

<!-- source: NESdev Wiki:CIC lockout chip pinout -->
<!-- item: hardware__cic-lockout-chip-pinout -->

**分類:** ハードウェア・ピンナウト

### 書式

`CIC lockout chip pinout`

最終編集: 2015-03-06T13:33:44Z rev 1153。出典: https://www.nesdev.org/wiki/CIC_lockout_chip_pinout

### 説明

#### NES [CIC lockout chip](https://www.nesdev.org/wiki/CIC_lockout_chip)

```
                 ----_----
 Data Out 01 <-x|P0.0  Vcc|--- 16 +5V
 Data In  02 x->|P0.1 P2.2|x-x 15 Gnd
 Seed     03 x->|P0.2 P2.1|x-x 14 Gnd
 Lock/Key 04 x->|P0.3 P2.0|x-x 13 Gnd
 N/C      05 x- |Xout P1.3|<-x 12 Gnd/Reset speed B
 Clk in   06  ->|Xin  P1.2|<-x 11 Gnd/Reset speed A
 Reset    07  ->|Rset P1.1|x-> 10 Slave CIC reset
 Gnd      08 ---|Gnd  P1.0|x-> 09 /Host reset
                 ---------

P0.x = I/O port 0
P1.x = I/O port 1
P2.x = I/O port 2
Xin  = Clock Input
Xout = Clock Output
Rset = Reset
Vcc  = Input voltage
Gnd  = Ground
->|  = input
<-|  = output
-x|  = unused as input
x-|  = unused as output
---  = Neither input or output

The CIC is a primitive 4-bit microcontroller. It contains the following registers:

+-+         +-------+  +-------+-------+-------+-------+
|C|         |   A   |  |       |       |       |       |
+-+         +-+-+-+-+  +- - - - - - - - - - - - - - - -+
            |   X   |  |       |       |       |       |
        +---+-+-+-+-+  +- - - - - - - - - - - - - - - -+
        |     P     |  |       |       |       |       |
        | PH|   PL  |  +- - - - - - - - - - - - - - - -+
+-------+-+-+-+-+-+-+  |       |       |       |       |
|         IC        |  +- - - - - - - -R- - - - - - - -+
+-+-+-+-+-+-+-+-+-+-+  |       |       |       |       |
|                   |  +- - - - - - - - - - - - - - - -+
+- - - - - - - - - -+  |       |       |       |       |
|                   |  +- - - - - - - - - - - - - - - -+
+- - - - -S- - - - -+  |       |       |       |       |
|                   |  +- - - - - - - - - - - - - - - -+
+- - - - - - - - - -+  |       |       |       |       |
|                   |  +- - - - - - - - - - - - - - - -+
+-+-+-+-+-+-+-+-+-+-+

A  = 4-bit Accumulator
C  = Carry flag
X  = 4-bit General register
P  = Pointer, used for memory access
PH = Upper 2-bits of P
PL = Lower 4-bits of P, used for I/O
IC = Instruction counter, to save some space; it counts in a polynominal manner instead of linear manner
S  = Stack for the IC register
R  = 32 nibbles of RAM
There are also 512 (768 for the 3195A) bytes of ROM, where the executable code is stored.
```

#### Kevtris' CIClone Lockout chip pinout

```
                          ,---_---.
                 +5V 1 ---|01   08|-- 8 GND
                 CLK 2 x->|02   07|<-x /Force NTSC
 Lockout functioning 3 <-x|03   06|x-> Data Out
             Data In 4 x->|04   05|<-x Reset
                          `-------'
```

Lockout functioning (3) This signal goes high when the lockout chip successfully completes 64 frames. The "lockout functioning" pin is only for debug use. Do not rely on it as some form of cartridge power up reset. Due to toploaders lacking the 4MHz clock, this pin will float or do odd things in those systems. Cutting pin 4 of the lockout chip on a frontloader will cause the pin never to go high. /Force NTSC (7) Pulling this pin low forces the chip into NTSC only (3193 only) mode. The three PAL modes are not usable. Floating (disconnecting) this pin allows the chip to try all 4 regions.

#### krikzz's AVR ATtiny13 Lockout chip pinout

```
                          ATtiny13A
                          ,---_---.
                    nc -x |1     8| --- VCC 
          (NES-71) clk x->|2     7| <-x rst (NES-70)
                   led <-x|3     6| <-x din (NES-34)
                   GND ---|4     5| x-> dout(NES-35)
                          `-------'
```

The pin "led" is low when the lockout is functioning normally, high when the chip is trying to change region.

<!-- /item: hardware__cic-lockout-chip-pinout -->

## Camerica BF909x pinout

<!-- source: NESdev Wiki:Camerica BF909x pinout -->
<!-- item: hardware__camerica-bf909x-pinout -->

**分類:** ハードウェア・ピンナウト

### 書式

`Camerica BF909x pinout`

最終編集: 2024-04-08T08:02:36Z rev 21754。出典: https://www.nesdev.org/wiki/Camerica_BF909x_pinout

### 説明

```
                  .--v--.                   |                   .--v--.                   |                   .--v--.
           +5V -- |01 20| <- CPU A14        |            +5V -- |01 20| <- CPU A14        |            +5V -- |01 20| <- CPU A14    
       CPU R/W -> |02 19| <- CPU A13        |        CPU R/W -> |02 19| <- CPU A13        |        CPU R/W -> |02 19| <- CPU A13
       PRG /CE <- |03 18| -> $C000.1 OR A14 |        PRG /CE <- |03 18| -> $C000.1 OR A14 |        PRG /CE <- |03 18| -> $C000.1 OR A14 
$C000.0 OR A14 <- |04 17| -> $C000.2 OR A14 | $C000.0 OR A14 <- |04 17| -> $8000.4        | $C000.0 OR A14 <- |04 17| -> $8000.4  
            M2 -> |05 16| <- ??             |             M2 -> |05 16| <- ??             |             M2 -> |05 16| -> $C000.2 OR A14 
        CPU A0 -> |06 15| <- CPU /ROMSEL    |         CPU A0 -> |06 15| <- CPU /ROMSEL    |         CPU A0 -> |06 15| <- ?? 
        CPU D0 -> |07 14| -> $C000.3 OR A14 |         CPU D0 -> |07 14| -> $8000.3        |         CPU D0 -> |07 14| <- CPU /ROMSEL
        CPU D1 -> |08 13| -> CIC stun       |         CPU D1 -> |08 13| -> CIC stun       |         CPU D1 -> |08 13| -> CIC stun               
        CPU D2 -> |09 12| <- CPU D4         |         CPU D2 -> |09 12| <- CPU D4         |         CPU D2 -> |09 12| <- CPU D4
           GND -- |10 11| <- CPU D3         |            GND -- |10 11| <- CPU D3         |            GND -- |10 11| <- CPU D3
                  '-----'                   |                   '-----'                   |                   '-----'
                  BF9093                    |                   BF9096                    |                   BF9097

       $C000.3 OR CPU A14 = PRG A17         |        $8000.3            = PRG A17         |       $8000.4            = CIRAM A10 in Firehawk
       $C000.2 OR CPU A14 = PRG A16         |        $8000.4            = PRG A16         |       $C000.2 OR CPU A14 = PRG A16 
       $C000.1 OR CPU A14 = PRG A15         |        $C000.1 OR CPU A14 = PRG A15         |       $C000.1 OR CPU A14 = PRG A15
       $C000.0 OR CPU A14 = PRG A14         |        $C000.0 OR CPU A14 = PRG A14         |       $C000.0 OR CPU A14 = PRG A14
```

Notes:

- All chips are 20-pin 0.3" PDIP
- Register $8000 is at $8000-$BFFF
- Register $C000 is at $C000-$FFFF
- ?? is unknown input, tied to GND in all cartridges
- BF9093 is used in 64 kB / 128 kB / 256 kB NES & 256 kB Famicom singles ([iNES Mapper 071](https://www.nesdev.org/wiki/INES_Mapper_071) [submapper 0](https://www.nesdev.org/wiki/NES_2.0_submappers#071:_0))
- BF9096 is used in NES/Famicom Quattro multicarts ([iNES Mapper 232](https://www.nesdev.org/wiki/INES_Mapper_232))
- BF9097 is used in Firehawk ([iNES Mapper 071](https://www.nesdev.org/wiki/INES_Mapper_071) [submapper 1](https://www.nesdev.org/wiki/NES_2.0_submappers#071:_1_Fire_Hawk)) and in 64 kB Famicom singles (pins 17, 16 are not wired here)
- CIC stun latches inverse of CPU A0 when writing at $E000-$FFFF
- Pinout from [Kevtris](http://kevtris.org/mappers/camerica/) is not accurate

Source: [[1]](https://forums.nesdev.org/viewtopic.php?t=21092)

<!-- /item: hardware__camerica-bf909x-pinout -->

## Camerica CME-01 pinout

<!-- source: NESdev Wiki:Camerica CME-01 pinout -->
<!-- item: hardware__camerica-cme-01-pinout -->

**分類:** ハードウェア・ピンナウト

### 書式

`Camerica CME-01 pinout`

最終編集: 2021-06-03T14:40:01Z rev 1480。出典: https://www.nesdev.org/wiki/Camerica_CME-01_pinout

### 説明

Camerica CME-01: 0.6" 28-pin PDIP ([Mapper 71](https://www.nesdev.org/wiki/INES_Mapper_071) or [Mapper 232](https://www.nesdev.org/wiki/INES_Mapper_232) depending on PCB)

```
                                     .---v---.
(R)  $C000.2 OR CPU-A14 (PRG A16) <- |01   28| -- VCC
(R)  $C000.1 OR CPU-A14 (PRG A15) <- |02   27| -> $C000.3 OR CPU-A14 (PRG A17) (R)
                   (R,N)  CPU-A12 -> |03   26| -> $C000.0 OR CPU-A14 (PRG A14) (R)
                     (N)  CPU-A14 -> |04   25| <- CPU A13 (R,N)
                     (N) CPU /RMS -> |05   24| -> PRG /CE (R)
                     (N)  CIC+RST -> |06   23| -> PRG /OE (R)
                     (N)  CPU R/W -> |07   22| <> CPU D7  (R,N)
                   (n/c)  $8000.4 <- |08   21| <> CPU D0  (R,N)
                   (n/c)  $8000.2 <- |09   20| <> CPU D6  (R,N)
                   (n/c)  $8000.3 <- |10   19| <> CPU D1  (R,N)
                           MOSFET <- |11   18| <> CPU D5  (R,N)
                     10MHz CLK IN -> |12   17| <> CPU D2  (R,N)
                    10MHz CLK OUT <- |13   16| <> CPU D4  (R,N)
                              GND -- |14   15| <> CPU D3  (R,N)
                                     '-------'
```

The data bus injects a NOP slide for a fixed amount of time, relying on using the MOSFET connected to the MOSFET output to brown out the NES's power supply and crash the CIC.

- Appears in *Cosmic Spacehead*[[1]](http://bootgod.dyndns.org:7777/profile.php?id=4588) and *Super Adventure Quests* [[2]](https://www.jammarcade.net/tag/codemasters/)
- Source: [Krzysiobal](https://forums.nesdev.org/viewtopic.php?f=9&t=19808)

<!-- /item: hardware__camerica-cme-01-pinout -->

## Cartridge board reference

<!-- source: NESdev Wiki:Cartridge board reference -->
<!-- item: hardware__cartridge-board-reference -->

**分類:** ハードウェア・ピンナウト

### 書式

`Cartridge board reference`

最終編集: 2014-05-08T00:50:22Z rev 1520。出典: https://www.nesdev.org/wiki/Cartridge_board_reference

### 説明

This section contain a list of the known cartridge boards used in games produced by or under license from Nintendo:

##### Board reference

[AxROM](https://www.nesdev.org/wiki/AxROM) AMROM, ANROM, AN1ROM, AOROM BxROM [BNROM](https://www.nesdev.org/wiki/INES_Mapper_034) [CxROM](https://www.nesdev.org/wiki/CxROM) [CNROM](https://www.nesdev.org/wiki/CNROM), [CPROM](https://www.nesdev.org/wiki/CPROM) [DxROM](https://www.nesdev.org/wiki/DxROM) ([N108](https://www.nesdev.org/wiki/Namcot_108_family_pinout)) DEROM, DRROM [ExROM](https://www.nesdev.org/wiki/ExROM) ([MMC5](https://www.nesdev.org/wiki/MMC5)) EKROM, [ELROM](https://www.nesdev.org/wiki/ELROM), ETROM, EWROM [FxROM](https://www.nesdev.org/wiki/FxROM) ([MMC4](https://www.nesdev.org/wiki/MMC4)) FJROM, FKROM [GxROM](https://www.nesdev.org/wiki/GxROM) GNROM, MHROM HxROM ([MMC6](https://www.nesdev.org/wiki/MMC6)) HKROM [JxROM](https://www.nesdev.org/wiki/JxROM) ([Sunsoft FME-7](https://www.nesdev.org/wiki/Sunsoft_FME-7)) JSROM, JLROM [NROM](https://www.nesdev.org/wiki/NROM) HROM, NROM-128, NROM-256, RROM, SROM [PxROM](https://www.nesdev.org/wiki/MMC2) ([MMC2](https://www.nesdev.org/wiki/MMC2)) PNROM, PEEOROM [SxROM](https://www.nesdev.org/wiki/MMC1) ([MMC1](https://www.nesdev.org/wiki/MMC1)) SAROM, SBROM, SCROM, SEROM, SFROM, SGROM, SHROM, SJROM, SKROM, SLROM, SL1ROM, SL2ROM, SL3ROM, SLRROM, SNROM, SOROM, SUROM, SXROM [TxROM](https://www.nesdev.org/wiki/TxROM) ([MMC3](https://www.nesdev.org/wiki/MMC3)) TEROM, TFROM, TGROM, TKROM, TLROM, TNROM, [TQROM](https://www.nesdev.org/wiki/INES_Mapper_119), TR1ROM, TSROM, TVROM [TxSROM](https://www.nesdev.org/wiki/INES_Mapper_118) [TKSROM](https://www.nesdev.org/wiki/TKSROM), [TLSROM](https://www.nesdev.org/wiki/TLSROM) [UxROM](https://www.nesdev.org/wiki/UxROM) UNROM, [UN1ROM](https://www.nesdev.org/wiki/INES_Mapper_094), UOROM

##### See also

- [Board table](https://www.nesdev.org/wiki/Board_table) of what board each commercial NES game uses
- [Cartridge connector](https://www.nesdev.org/wiki/Cartridge_connector) pinout

<!-- /item: hardware__cartridge-board-reference -->

## Cartridge connector

<!-- source: NESdev Wiki:Cartridge connector -->
<!-- item: hardware__cartridge-connector -->

**分類:** ハードウェア・ピンナウト

### 書式

`Cartridge connector`

最終編集: 2026-08-31T13:37:09Z rev 24187。出典: https://www.nesdev.org/wiki/Cartridge_connector

### 説明

#### Pinout of 60-pin Famicom consoles and cartridges

This diagram represents a top-down view looking directly into the connector. Pins 01–30 are on the label side of the cartridge, left to right.

The pitch, or pin spacing, of this connector is 2.54mm. This corresponds to 0.1 inch.

```
  (front)                 (back)
  Famicom    | Cart  |    Famicom
              -------
      GND -- |01   31| -> CartridgePresent or 5V supply, depending
  CPU A11 -> |02   32| <- M2
  CPU A10 -> |03   33| <- CPU A12
   CPU A9 -> |04   34| <- CPU A13
   CPU A8 -> |05   35| <- CPU A14
   CPU A7 -> |06   36| <> CPU D7
   CPU A6 -> |07   37| <> CPU D6
   CPU A5 -> |08   38| <> CPU D5
   CPU A4 -> |09   39| <> CPU D4
   CPU A3 -> |10   40| <> CPU D3
   CPU A2 -> |11   41| <> CPU D2
   CPU A1 -> |12   42| <> CPU D1
   CPU A0 -> |13   43| <> CPU D0
  CPU R/W -> |14   44| <- /ROMSEL (/A15 + /M2)
     /IRQ <- |15   45| <- Audio from 2A03
      GND -- |16   46| -> Audio to RF
  PPU /RD -> |17   47| <- PPU /WR
CIRAM A10 <- |18   48| -> CIRAM /CE
   PPU A6 -> |19   49| <- PPU /A13
   PPU A5 -> |20   50| <- PPU A7
   PPU A4 -> |21   51| <- PPU A8
   PPU A3 -> |22   52| <- PPU A9
   PPU A2 -> |23   53| <- PPU A10
   PPU A1 -> |24   54| <- PPU A11
   PPU A0 -> |25   55| <- PPU A12
   PPU D0 <> |26   56| <- PPU A13
   PPU D1 <> |27   57| <> PPU D7
   PPU D2 <> |28   58| <> PPU D6
   PPU D3 <> |29   59| <> PPU D5
      +5V -- |30   60| <> PPU D4
              -------
```

- pin 31: On certain revisions of the RF modulator board, pin 31 connects only to the TV/Game switch on the RF modulator board, meaning that the RF modulator is only allowed to send video if a cartridge connects pin 30 to pin 31. On other RF modulator board revisions, pin 31 is connected to the normal 5V supply.

#### Pinout of 72-pin NES consoles and cartridges

This diagram represents a top-down view looking directly into the connector. On a front-loader, pins 01–36 are the top side of the connector. Pins 36–01 are on the label side of the cartridge, left to right.

The pitch, or pin spacing, of this connector is 2.50mm. This does *NOT* correspond to 0.1 inch.

| ［画像: [File:画像](https://www.nesdev.org/wiki/File:%E7%94%BB%E5%83%8F)] | **PPU A10 and PPU A11 (pins 63 and 62) are in reverse order (i.e. not sequential/linear) on the NES!** |
|---|---|

| ［画像: [File:画像](https://www.nesdev.org/wiki/File:%E7%94%BB%E5%83%8F)] | **The pitch, or pin spacing, of this connector is 2.50mm. This does *NOT* correspond to 0.1 inch. Typical female board edge connectors are not compatible.** |
|---|---|

```
 (front/top)           (back/bottom)
      NES    | Cart  |    NES
              -------
      +5V -- |36   72| -- GND
 CIC toMB <- |35   71| <- CIC CLK
CIC toPak -> |34   70| <- CIC +RST
   PPU D3 <> |33   69| <> PPU D4
   PPU D2 <> |32   68| <> PPU D5
   PPU D1 <> |31   67| <> PPU D6
   PPU D0 <> |30   66| <> PPU D7
   PPU A0 -> |29   65| <- PPU A13
   PPU A1 -> |28   64| <- PPU A12
   PPU A2 -> |27   63| <- PPU A10
   PPU A3 -> |26   62| <- PPU A11
   PPU A4 -> |25   61| <- PPU A9
   PPU A5 -> |24   60| <- PPU A8
   PPU A6 -> |23   59| <- PPU A7
CIRAM A10 <- |22   58| <- PPU /A13
  PPU /RD -> |21   57| -> CIRAM /CE
    EXP 4    |20   56| <- PPU /WR
    EXP 3    |19   55|    EXP 5
    EXP 2    |18   54|    EXP 6
    EXP 1    |17   53|    EXP 7
    EXP 0    |16   52|    EXP 8
     /IRQ <- |15   51|    EXP 9
  CPU R/W -> |14   50| <- /ROMSEL (/A15 + /M2)
   CPU A0 -> |13   49| <> CPU D0
   CPU A1 -> |12   48| <> CPU D1
   CPU A2 -> |11   47| <> CPU D2
   CPU A3 -> |10   46| <> CPU D3
   CPU A4 -> |09   45| <> CPU D4
   CPU A5 -> |08   44| <> CPU D5
   CPU A6 -> |07   43| <> CPU D6
   CPU A7 -> |06   42| <> CPU D7
   CPU A8 -> |05   41| <- CPU A14
   CPU A9 -> |04   40| <- CPU A13
  CPU A10 -> |03   39| <- CPU A12
  CPU A11 -> |02   38| <- M2
      GND -- |01   37| <- SYSTEM CLK
              -------
```

#### Additional pinout notes

- For the Famicom: most chips and components appear on the opposite side of the PCB from the label in Famicom cartridges. (Nintendo boards follow this convention, but third party boards vary.)
- For the NES: most chips and components appear on the label side of the PCB in NES cartridges.
- Active-Low signals are indicated by a / (slash) symbol.
- The NES and Famicom connectors have a similar arrangement; the connector on the NES is mostly a mirror image of the Famicom's.
- Most cartridge PCBs made by Nintendo are numbered the same way as indicated in these diagrams.

#### Comparison

| Pin(s) | 60-pin Famicom | 72-pin NES |
|---|---|---|
| +5V, GND | ✓ | ✓ |
| CPU A0-A14, D0-D7, R/W, M2, /ROMSEL, /IRQ |  |  |
| PPU A0-A13, D0-D7, /RD, /WR, /A13 |  |  |
| CIRAM A10, /CE |  |  |
| [Audio in/out](https://www.nesdev.org/wiki/Category:Expansion_audio) | ✓ | ✗ |
| CartridgePresent |  |  |
| [CIC pins](https://www.nesdev.org/wiki/CIC_lockout_chip) | ✗ | ✓ |
| [EXP 0-9](https://www.nesdev.org/wiki/Expansion_port#NES) |  |  |
| SYSTEM CLK |  |  |

#### Signal descriptions

| ［画像: [File:画像](https://www.nesdev.org/wiki/File:%E7%94%BB%E5%83%8F)] | **Unless otherwise specified, these signals are from the console's viewpoint. So an input is a signal driven by the cartridge to the console, and an output is a signal driven by the console to the cartridge connector.** |
|---|---|

- **+5V** : 5V Power supply from the main voltage regulator.
- **GND** : 0V power supply.
- **SYSTEM CLK** : Main oscillator frequency output. It is only available on 72-pin connectors, and its speed varies between NTSC (21MHz) and PAL (27MHz) machines.
- **M2** : Also called PHI2 (φ2) in official docs (however, see the [CPU M2 and CLK description](https://www.nesdev.org/wiki/CPU_pinout#Signal_description) for additional details). This is the CPU clock output. In both the rising and the falling edge of the signal (or essentially the entire period M2 is high), the address bus and R/W signal is valid. For both reads and writes, data is only guaranteed or required to be valid at the falling edge of this signal.

```
 M2        . _______/^^^^^^^\____
 ADDR, R/W . ___<==============>_
 DATA (R)  . _____________<====>_  
 DATA (W)  . ___________<======>_
```

- **CPU R/W** : The Read/Write signal output from the CPU. This signal is high during CPU reads and low during CPU writes (switches from one mode to another only when M2 is low).
- **CPU A0..A14** : Also called just A0..A14 in official docs, or CPU A0..A14 (to not confuse with address outputs of [mappers](https://www.nesdev.org/wiki/Mapper) sharing the same number). This is the CPU address bus. It is stable when M2 is high. Note that A15 exists, but is not directly available on the connector (instead /ROMSEL is provided, see below).
- **CPU D0..D7** : Also called just D0..D7 in official docs, or CPU D0..D7. This is the CPU bidirectional data bus. It goes high impedance on reads, allowing external memory chips to place their data here.
- **/ROMSEL**: This pin outputs the logical NAND of M2 and CPU A15. It is low when the CPU reads or writes to $8000–$FFFF and when the address is stable, allowing to enable ROM chips directly. [Advanced mappers](https://www.nesdev.org/wiki/Category:ASIC_mappers) use more logic between this pin and the actual PRG /CE (to avoid [bus conflicts](https://www.nesdev.org/wiki/Bus_conflict), for example). Using this signal is the only way to determine the state of A15, therefore it's needed for any mappers doing any address decoding.
- **/IRQ** : Interrupt request input. Pull low to trigger an interrupt to the CPU. There is an internal pull-up resistor in the NES/Famicom, so it can be left floating if interrupts aren't used. NES hardware can safely pull the pin high or low (as cart is the only "external" source), but [PlayChoice-10](https://www.nesdev.org/w/index.php?title=PlayChoice-10&action=edit&redlink=1) modules must treat it as an open-collector input.
- **Audio from 2A03** : Audio output from the 2A03's sound generation hardware, already amplified. Only exists with 60-pins connectors.
- **Audio to RF** : Usually just tied to the audio from 2A03. This one goes directly to the sound output of the console. This allows cartridges to mix audio with their own audio sources. This is not directly present on 72-pins connectors.
- **EXP0..9** : These connect to the [expansion port](https://www.nesdev.org/wiki/Expansion_port#NES) on the bottom of the NES-001 and have no predefined meaning, so they can be used by any cartridge and expansion device pair for whatever purpose. EXP6 has become the standard for expansion audio. See [EXP pins](https://www.nesdev.org/wiki/EXP_pins) for detailed pin usage.
- **PPU /WR** : Also called /WE in official docs. This signal is low when the PPU is writing. On its falling edge, the address and data are stable.
- **PPU /RD** : Also called /RD in official docs. This signal is low when the PPU is reading. On its falling edge, the address is stable, and the data should be stable until its rising edge.
- **PPU A0..A13** : Also called PA0..13 in official docs. This is the PPU's address bus. Most boards tie PPU A13 directly to the /CE of CHR ROM or CHR RAM to map it into [pattern table](https://www.nesdev.org/wiki/PPU_pattern_tables) space ($0000–$1FFF) without any extra logic.
- **PPU D0..D7** : Also called PD0..7 in official documentation. This is the PPU's bidirectional data bus. Goes high impedance when PPU /RD goes low allowing memory devices to place their data here.
- **PPU /A13** : The inverted form of PPU A13. Typically used to map [nametables](https://www.nesdev.org/wiki/PPU_nametables) and [attribute tables](https://www.nesdev.org/wiki/PPU_attribute_tables) to $2000–$3FFF.
- **CIRAM /CE** : Also called VRAM /CS. This signal is used as an input to enable the internal 2k of VRAM (used for name table and attribute tables typically, but could be made for another use). This signal is usually directly connected with PPU /A13, but carts using their own RAM for name table and attribute tables will have their own logic implemented.
- **CIRAM A10** : Also called VRAM A10. This is the 1K bank selection input for internal VRAM. This is used to control how the nametables are banked; in other words, this selects [nametable arrangement](https://www.nesdev.org/wiki/Mirroring#Nametable_Mirroring). Connect to PPU A10 for horizontal arrangement or PPU A11 for vertical arrangement. Connect it to a software operated latch to allow bank switching of two separate name tables in single-screen mirroring (as in [AxROM](https://www.nesdev.org/wiki/AxROM)). Many mappers have software operated mirroring selection: they multiplex PPU A10 and PPU A11 into this pin, selected by a latch.
- **CIC +RST** and **CIC CLK** : On the top-loading NES-101, these two are connected to +5V and PPU D4 respectively. The other two CIC pins float.

<!-- /item: hardware__cartridge-connector -->

## CopyNES

<!-- source: NESdev Wiki:CopyNES -->
<!-- item: hardware__copynes -->

**分類:** ハードウェア・ピンナウト

### 書式

`CopyNES`

最終編集: 2026-03-14T14:38:25Z rev 23654。出典: https://www.nesdev.org/wiki/CopyNES

### 説明

［画像: [File:CopyNES.jpg](https://www.nesdev.org/wiki/File:CopyNES.jpg)] CopyNES

［画像: [File:CopyNES-Kit.jpg](https://www.nesdev.org/wiki/File:CopyNES-Kit.jpg)] CopyNES's Kit

**CopyNES** is an add-on board that is installed inside a front-loader NES and connected to a computer via USB or parallel port, depending on the version of the board. The CopyNES allows dumping games, reading and writing saved games, etc.

The original CopyNES was designed by Kevtris [[1]](http://kevtris.org/Projects/copynes/), and a USB version has long been produced by RetroUSB [[2]](http://www.retrousb.com/product_info.php?products_id=36).

#### External links

- [Kevin Horton's CopyNES page](http://kevtris.org/Projects/copynes/)
- [CopyNESW](https://www.qmtpro.com/~nes/copynes/) – Original Windows CopyNES client, supports both USB (merged from the "Blue" version below) and Parallel versions
- [USB Copy NES Blue](https://github.com/bbbradsmith/usbcopynesblue) - Updated version of Windows USB-only CopyNES client with various fixes
- [USB CopyNES at the RetroUSB store](http://www.retrousb.com/product_info.php?products_id=36)

<!-- /item: hardware__copynes -->

## DIS23C01 pinout

<!-- source: NESdev Wiki:DIS23C01 pinout -->
<!-- item: hardware__dis23c01-pinout -->

**分類:** ハードウェア・ピンナウト

### 書式

`DIS23C01 pinout`

最終編集: 2026-11-10T15:58:15Z rev 24659。出典: https://www.nesdev.org/wiki/DIS23C01_pinout

### 説明

DAOU ROM CONTROLLER DIS23C01 Daou 245 ([Mapper 156](https://www.nesdev.org/wiki/INES_Mapper_156))

```
                                   _____
                                  /     \                             Orientation:
                     NC (cut) -- / 1  64 \ -- NC (cut)                --------------------
                     GND (*) -- / 2    63 \ <- CPU A1                     51         33
                     CPU A2 -> / 3  (o) 62 \ <- CPU A0                     |         |
                    CPU A3 -> / 4        61 \ ?? always low               .-----------.
                   CPU A4 -> / 5          60 \ ?? always low           52-|o DAOU    o|-32
                 CPU R/W -> / 6            59 \ -- VCC                    |  DIS23C01 |
                    GND -- / 7              58 \ ?? alway high (cut)   64-|o DaOU 245 |-20
               CPU A14 -> / 8                57 \ ?? always high          \-----------'
                  GND -- / 9                  56 \ ?? always high          |         |
             CIR A10 <- / 10                   55 \ ?? always high       01         19
            PRG /CE <- / 11                     54 \ ?? always high
 /IRQ (always low) <- / 12                       53 \ ?? always high
          PRG A14 <- / 13                         52 \ ?? always high
         PRG A15 <- / 14      DAOU DIS23C01       51 / ?? always high
        PRG A16 <- / 15      Package QFP-64      50 / <- CPU D7
       PRG A17 <- / 16        1.00mm pitch      49 / <- CPU D6
      PRG A18 <- / 17         (20mm × 14mm)    48 / <- CPU D5
     PRG A19 <- / 18                          47 / <- CPU D4
    PRG A20 <- / 19                          46 / <- CPU D3
    CHR A10 <- \ 20                         45 / <- CPU D2
         GND -- \ 21                       44 / <- CPU D1
      CHR A11 <- \ 22                     43 / <- CPU D0
       CHR A12 <- \ 23                   42 / -- GND       
        CHR A13 <- \ 24                 41 / <- M2         
             VCC -- \ 25               40 / <- PPU A12     
always high (cut) ?? \ 26             39 / <- PPU A11      
           CHR A14 <- \ 27           38 / <- PPU A10       
            CHR A15 <- \ 28         37 / -- GND            
             CHR A16 <- \ 29       36 / <- CPU /ROMSEL     
              CHR A17 <- \ 30     35 / -- GND            
               CHR A18 <- \ 31   34 / -- VCC             
                CHR A19 <- \ 32 33 / ?? always high                 
                            \     /                      
                             \   /                       
                              \ /                        
                               V
```

Notes:

- pins 1, 64 - no internal connection; externally cut from the package (NC)
- pin 2 - no external con, internally connected to other ground pins
- pins 26, 58 - externally cut
- PRG A pins reflect the bank being set only when M2 is high; when M2 is low, they always go high
- CIRAM A10 is not connected to mapper (premanently wired to GND) on this board (Koko Adventure)
- IRQ pin seems to be non-functional (it is always low)
- This board uses weird pinouts for PRG/CHR eproms (32 holes, pin 2 and 24 both shorted and connected to PRG/CHR A16 respectively), but eproms have pins 24 cut and not soldered to anything (floating)
- A lot of not used pins (but showing signs of internal connection) suggests that this chip maybe some kind of PLD instead of ASIC (just like [BF909x](https://www.nesdev.org/wiki/Camerica_BF909x_pinout) from Codemasters)

Source: [[1]](https://forums.nesdev.org/viewtopic.php?t=24076)

<!-- /item: hardware__dis23c01-pinout -->

## DIY dumper from scratch

<!-- source: NESdev Wiki:DIY dumper from scratch -->
<!-- item: hardware__diy-dumper-from-scratch -->

**分類:** ハードウェア・ピンナウト

### 書式

`DIY dumper from scratch`

最終編集: 2026-03-14T14:43:58Z rev 23656。出典: https://www.nesdev.org/wiki/DIY_dumper_from_scratch

### 説明

Explanations available at : <https://forums.nesdev.org/viewtopic.php?t=25735>

<!-- /item: hardware__diy-dumper-from-scratch -->

## EXP pins

<!-- source: NESdev Wiki:EXP pins -->
<!-- item: hardware__exp-pins -->

**分類:** ハードウェア・ピンナウト

### 書式

`EXP pins`

最終編集: 2024-10-15T10:17:30Z rev 22128。出典: https://www.nesdev.org/wiki/EXP_pins

### 説明

The EXP pins are expansion pins present on the 72-pin NES cartridge connector and which connect to the expansion port on the bottom of the NES-001 console. These pins were not used by any officially released consumer device, but are used by various unlicensed devices and the [FamicomBox](https://www.nesdev.org/wiki/FamicomBox) hotel console.

#### Pin summary

| Device | EXP0 | EXP1 | EXP2 | EXP3 | EXP4 | EXP5 | EXP6 | EXP7 | EXP8 | EXP9 | Type |
|---|---|---|---|---|---|---|---|---|---|---|---|
| [Broke Studio discrete mapper cartridges](https://www.nesdev.org/wiki/EXP_pins#Broke_Studio_discrete_mapper_cartridges) | ✓ |  |  |  |  | ✓ |  |  |  |  | Cartridge |
| [Broke Studio MMC mapper cartridges](https://www.nesdev.org/wiki/EXP_pins#Broke_Studio_MMC_mapper_cartridges) |  |  |  |  |  | ✓ | ♪ |  |  | ♪ | Cartridge |
| [Broke Studio Rainbow mapper cartridges](https://www.nesdev.org/wiki/EXP_pins#Broke_Studio_Rainbow_mapper_cartridges) |  |  |  |  |  | ✓ | ♪ |  |  | ♪ | Cartridge |
| [CopyNES](https://www.nesdev.org/wiki/EXP_pins#CopyNES) | ✓ |  |  |  |  |  |  |  |  |  | Console |
| [Everdrive N8](https://www.nesdev.org/wiki/Everdrive_N8) |  |  |  |  |  |  | ♪ |  |  |  | Cartridge |
| [Everdrive N8 Pro](https://www.nesdev.org/wiki/Everdrive_N8_Pro) | ~ | ~ | ~ | ~ | ~ | ~ | ♪ | ~ | ~ | ~ | Cartridge |
| [Expansion Port Sound Module (EPSM)](https://www.nesdev.org/wiki/EXP_pins#Expansion_Port_Sound_Module_(EPSM)) |  | ✓ | ♪ | ✓ | ✓ |  | ♪ | ✓ | ✓ | ♪ | Expansion |
| [ExROM (MMC5)](https://www.nesdev.org/wiki/EXP_pins#ExROM_(MMC5)) |  |  |  |  |  | ✓ | ♪ |  |  |  | Cartridge |
| [Extended NES I/O (ENIO)](https://www.nesdev.org/wiki/EXP_pins#Extended_NES_I/O_(ENIO)) | ~ | ~ | ~ | ~ | ~ | ✓ | ♪ | ✓ | ✓ | ✓ | Expansion |
| [Famicom-to-NES adapter](https://www.nesdev.org/wiki/EXP_pins#Famicom-to-NES_adapter) |  |  | ♪* |  |  |  | ♪* |  |  |  | Cartridge |
| [FamicomBox](https://www.nesdev.org/wiki/EXP_pins#FamicomBox) | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Console |
| [INL cartridges](https://www.nesdev.org/wiki/EXP_pins#INL_cartridges) | ✓* | ✓* | ✓* | ✓* | ✓* | ✓* | ♪ |  |  | ♪ | Cartridge |
| [INL Expansion Audio Dongle Slim](https://www.nesdev.org/wiki/EXP_pins#INL_Expansion_Audio_Dongle_Slim) |  |  |  |  |  |  | ♪ |  |  | ~ | Expansion |
| [Muramasa NES FDS](https://www.nesdev.org/wiki/EXP_pins#Muramasa_NES_FDS) | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ♪ | ✓ | ✓ | ✓ | Expansion |
| [NES Hub](https://www.nesdev.org/wiki/EXP_pins#NES_Hub) | ~ | ~ | ~♪ | ~ | ~ | ~ | ~♪ | ~ | ~ | ~♪ | Expansion |
| [NES-21G-CPU-72P](https://www.nesdev.org/wiki/EXP_pins#NES-21G-CPU-72P) | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Cartridge |
| [PowerPak](https://www.nesdev.org/wiki/EXP_pins#PowerPak) | ✓ | ~ | ~ | ~ | ~ | ~ | ♪ | ~ | ~ |  | Cartridge |
| [PowerPak Lite](https://www.nesdev.org/wiki/EXP_pins#PowerPak_Lite) | ✓ |  |  |  |  |  |  |  |  |  | Cartridge |
| [Simple Famicom Expansion Audio Module (SFEAM)](https://www.nesdev.org/wiki/EXP_pins#Simple_Famicom_Expansion_Audio_Module_(SFEAM)) |  |  | ♪* |  |  |  | ♪ |  |  | ♪* | Expansion |
| [TinyNES](https://www.nesdev.org/w/index.php?title=TinyNES&action=edit&redlink=1) |  |  |  |  |  |  | ♪ |  |  |  | Console |

✓ : This pin is used. ♪ : This pin is used for expansion audio output (cartridge) or input (expansion device or console). * : This pin is used by some, but not all such devices. ~ : This pin is connected, but lacks a specific function.

#### Pin notes

| Pin | Pin exists on: | Notes |  |
|---|---|---|---|
| NES-001 | NES-101 |  |  |
| EXP0 | ✓ | ✓ | Some modern cartridges connect EXP0 to ground, likely because of the presence of a ground pin on the Famicom's cartridge connector in the region where the EXP pins are placed on the NES' connector. This provides no benefit because consoles don't put ground there, and it adds risk because a console or expansion port signal could be unexpectedly shorted to ground. For example, inserting such a cartridge into the FamicomBox can short 5V to ground through this pin, causing damage to the cartridge or console. |
| EXP1 | ✓ | ✓ |  |
| EXP2 | ✓ |  | EXP2 is used by some Famicom-to-NES adapters for expansion audio, but no cartridges are known to use it for this purpose. |
| EXP3 | ✓ |  |  |
| EXP4 | ✓ | ✓ |  |
| EXP5 | ✓ |  |  |
| EXP6 | ✓ |  | EXP6 has become the standard console input for expansion audio and is used by flash carts, modern homebrew, and modern Famicom-to-NES adapters. |
| EXP7 | ✓ | ✓ |  |
| EXP8 | ✓ | ✓ |  |
| EXP9 | ✓ | ✓ | Because EXP6 is not present on the NES-101, EXP9 is often used as a secondary audio output so the NES-101 can be modified to use it. |

**Note**: On the NES-101, the EXP pins that don't exist are not even present on the cartridge slot; that is, there is no metal making contact with those cartridge pins, preventing their use. The other EXP pins connect to the board, but are not routed anywhere, so they are available for console modifications.

#### Devices

##### Broke Studio discrete mapper cartridges

Broke Studio's NROM, BNROM, and UNROM512 boards use EXP0 and EXP5 for programming and ROM and CIC, respectively.

```
   Programmer     |      Cart       |     Programmer
                   -----------------
                         ...
                  |20 EXP4
                  |19 EXP3   EXP5 55| <- ATtiny13 AVR reset
                  |18 EXP2   EXP6 54|
                  |17 EXP1   EXP7 53|
   PRG-ROM /WE -> |16 EXP0   EXP8 52|
                             EXP9 51|
                          ...
```

##### Broke Studio MMC mapper cartridges

Broke Studio's MMC board uses EXP5 for programming the CIC and outputs expansion audio on both EXP6 and EXP9. These audio outputs are tied together.

```
 Programmer or                           Programmer or
 Expansion port   |      Cart       |    Expansion Port
                   -----------------
                         ...
                  |20 EXP4
                  |19 EXP3   EXP5 55| <- ATtiny13 AVR reset
                  |18 EXP2   EXP6 54| -> audio
                  |17 EXP1   EXP7 53|
                  |16 EXP0   EXP8 52|
                             EXP9 51| -> audio
                          ...
```

##### Broke Studio Rainbow mapper cartridges

Broke Studio's Rainbow mapper board uses EXP5 for programming the CIC and is capable of outputting *different* expansion audio on each of EXP6 and EXP9. The Rainbow mapper itself produces just one audio stream, which software can choose to output on either or both of these pins. However, the cartridge pins connect to separate FPGA pins, and so another mapper implemented on the same board could output unique audio on each.

```
 Programmer or                           Programmer or
 Expansion port   |      Cart       |    Expansion Port
                   -----------------
                         ...
                  |20 EXP4
                  |19 EXP3   EXP5 55| <- ATtiny13 AVR reset
                  |18 EXP2   EXP6 54| -> audio 1
                  |17 EXP1   EXP7 53|
                  |16 EXP0   EXP8 52|
                             EXP9 51| -> audio 2
                          ...
```

##### CopyNES

The [CopyNES](https://www.nesdev.org/wiki/CopyNES) allows the 2A03 to control EXP0. It's used to write to RAM carts, such as the PowerPak Lite.

##### Expansion Port Sound Module (EPSM)

The [EPSM](https://www.nesdev.org/wiki/Expansion_Port_Sound_Module) can be written through either a cart-agnostic universal access mode or a mapper-specific mode, where the cartridge decodes the address and passes chip enable and address bits via EXP pins. It also accepts expansion audio input on EXP2, EXP6, and EXP9, to support as wide a variety of cartridges as possible.

```
Expansion Port    |      Cart       |    Expansion Port
                   -----------------
                          ...
       EPSM A1 <- |20 EXP4
     EPSM /CE2 <- |19 EXP3   EXP5 55|
         audio <- |18 EXP2   EXP6 54| -> audio
     EPSM /CE1 <- |17 EXP1   EXP7 53| -> EPSM A0
                  |16 EXP0   EXP8 52| -> EPSM CE3
                             EXP9 51| -> audio
                          ...
```

##### ExROM (MMC5)

ExROM boards, using [MMC5](https://www.nesdev.org/wiki/MMC5), are configured for expansion audio output on EXP6, though the boards must also have the appropriate resistors and capacitors populated for this to function. EXP5, which is pulled low in the cart, is used as a PRG-RAM read disable.

```
Expansion Port    |      Cart       |    Expansion Port
                   -----------------
                          ...
                  |20 EXP4
                  |19 EXP3   EXP5 55| <- PRG-RAM /OE
                  |18 EXP2   EXP6 54| -> audio
                  |17 EXP1   EXP7 53|
                  |16 EXP0   EXP8 52|
                             EXP9 51|
                          ...
```

##### Extended NES I/O (ENIO)

The [ENIO](https://www.nesdev.org/wiki/Extended_NES_I/O) CPU board can be accessed through either a cart-agnostic compatibility mode or a direct addressing mode, where the cartridge decodes the address and passes R/W and /CE to the ENIO via EXP pins. EXP5 and EXP7-9 are passed to the CPU board, handling R/W, /CE, and presumably other currently-undocumented functionality. EXP6 is used as an expansion audio input. EXP0-4 are routed to an unpopulated header for expansion use.

```
      Expansion Port    |      Cart       |    Expansion Port
                         -----------------
                                ...
ENIO J4 header pin 7 ?? |20 EXP4
ENIO J4 header pin 8 ?? |19 EXP3   EXP5 55| ?? unknown (ENIO CPU board)
ENIO J4 header pin 5 ?? |18 EXP2   EXP6 54| -> audio
ENIO J4 header pin 6 ?? |17 EXP1   EXP7 53| -> ENIO R/W
ENIO J4 header pin 3 ?? |16 EXP0   EXP8 52| -> ENIO /CE
                                   EXP9 51| ?? unknown (ENIO CPU board)
                                ...
```

##### Famicom-to-NES adapter

Some Famicom-to-NES adapters connect expansion audio to an EXP pin. If connected, modern adapters typically use EXP6, though EXP2 has been observed due to its proximity to the audio-to-RF pin on the Famicom cartridge connector.

##### FamicomBox

The [FamicomBox](https://www.nesdev.org/wiki/FamicomBox) uses the EXP pins primarily to indicate slot ID to the cartridge's 3198 CIC. 9 of the pins are tied to some combination of ground and 5V, which can cause damage to non-FamicomBox cartridges that use EXP pins. One additional pin provides A15, which is not used by any contemporary game. Unlike the NES-001, the FamicomBox does not route any of these pins to any external port for expansion use.

```
 FamicomBox    |      Cart       |    FamicomBox
                -----------------
                       ...
    CPU A15 -> |20 EXP4
/SlotIndex3 -> |19 EXP3   EXP5 55| -- GND
/SlotIndex2 -> |18 EXP2   EXP6 54| -- GND
/SlotIndex1 -> |17 EXP1   EXP7 53| -- GND
/SlotIndex0 -> |16 EXP0   EXP8 52| -- +5V
                          EXP9 51| -- +5V
                       ...
```

##### INL cartridges

Infinite NES Lives cartridges use EXP pins for various purposes, though not universally across all boards. EXP6 and EXP9 are used to output expansion audio to the console. Newer boards use EXP0 as PRG-ROM /WE for writing the cartridges, with a pullup on the board. Some boards use EXP0-3 (and EXP4 on dual-CPLD boards) for a JTAG interface. When an ATtiny13 is used for the CIC, EXP5 acts as AVR reset. The ATtiny13 is configured for high voltage power supply (HVPS) programming at 12v.

```
 Programmer or                           Programmer or
 Expansion port   |      Cart       |    Expansion Port
                   -----------------
                          ...
                  |20 EXP4
                  |19 EXP3   EXP5 55|
                  |18 EXP2   EXP6 54| -> audio
                  |17 EXP1   EXP7 53|
   PRG-ROM /WE -> |16 EXP0   EXP8 52|
                             EXP9 51| -> audio
                          ...
```

```
 Programmer or                           Programmer or
 Expansion port   |      Cart       |    Expansion Port
                   -----------------
                         ...
CPLD2 JTAG TCK -> |20 EXP4
CPLD1 JTAG TCK -> |19 EXP3   EXP5 55| <- ATtiny13 AVR reset
      JTAG TMS -> |18 EXP2   EXP6 54| -> audio
      JTAG TDI -> |17 EXP1   EXP7 53|
      JTAG TDO -> |16 EXP0   EXP8 52|
                             EXP9 51| -> audio
                          ...
```

##### INL Expansion Audio Dongle Slim

This expansion port adapter enables expansion audio input on EXP6. While it only has pins on EXP6 and audio mix input by default, pins can be added to it on EXP9 and audio output, though they aren't routed anywhere on the board. Because EXP6 is the default for expansion audio output and the NES-001 is the only console with this expansion port, connecting to EXP9 is unlikely to be useful.

##### Muramasa NES FDS

Because the NES-001 doesn't easily allow a cartridge to connect with another device via an external cable, Muramasa's NES FDS connects the RAM adapter cartridge and disk drive via the EXP pins.

```
            Expansion Port    |      Cart       |    Expansion Port
                               -----------------
                                      ...
                serial out <- |20 EXP4
            (R/W) $4034.W2 <- |19 EXP3   EXP5 55| <- serial in
 (transfer reset) $4035.W1 <- |18 EXP2   EXP6 54| -> audio
(write protected) $4032.R2 -> |17 EXP1   EXP7 53| -> $4025.W0 (motor control)
    (disk /ready) $4032.R1 -> |16 EXP0   EXP8 52| <- $4032.R0 (disk /inserted)
                                         EXP9 51| <- battery
                                      ...
```

##### NES Hub

The [NES Hub](https://www.nesdev.org/w/index.php?title=NES_Hub&action=edit&redlink=1) can be configured with DIP switches to use any combination of EXP2, EXP6, and EXP9 for expansion audio. It also exposes all 10 EXP signals on a mini DisplayPort connector for use by other devices. Note that the pins are different on the source (NES Hub) and destination (EXP addon) side; the pinout below uses source/destination for pins.

```
                             Expansion Port    |      Cart       |    Expansion Port
                                                -----------------
                                                       ...
                        EXP addon pin 11/15 ?? |20 EXP4
                        EXP addon pin 09/17 ?? |19 EXP3   EXP5 55| ?? EXP addon pin 03/12
EXP addon pin 10/05, and (optionally) audio <? |18 EXP2   EXP6 54| ?> EXP addon pin 01/08, and (optionally) audio
                        EXP addon pin 12/03 ?? |17 EXP1   EXP7 53| ?? EXP addon pin 05/10
                        EXP addon pin 15/11 ?? |16 EXP0   EXP8 52| ?? EXP addon pin 06/06
                                                          EXP9 51| ?> EXP addon pin 04/04, and (optionally) audio
                                                       ...
```

##### NES modem

The NES modem is an unreleased official expansion device that would have allowed online access. It is highly likely this device uses the EXP pins, but no specifics are known.

##### NES-21G-CPU-72P

The [NES-21G-CPU-72P](https://www.nesdev.org/wiki/User:Lidnariq/NES-21G-CPU-72P) board is used in some Nintendo test cartridges and uses the EXP pins to interact with an unknown device. The last value written to $6000 is outputted over 8 EXP pins, with the high bit also signaling whether the M2 and the system clock inputs are not functioning. EXP6 indicates when $6000 is being read, and it is speculated that this would cause the expansion device to drive the latched data onto the CPU data lines. EXP5 is used, but its effect is currently unknown; it may control the PRG-ROM's /OE.

```
Expansion Port    |      Cart       |    Expansion Port
                   -----------------
                          ...
      $6000.R4 <- |20 EXP4
      $6000.R3 <- |19 EXP3   EXP5 55| <- unknown
      $6000.R2 <- |18 EXP2   EXP6 54| -> $6000 /read
      $6000.R1 <- |17 EXP1   EXP7 53| -> $6000.R7 OR clocks bad
      $6000.R0 <- |16 EXP0   EXP8 52| -> $6000.R6
                             EXP9 51| -> $6000.R5
                          ...
```

##### PowerPak

The [PowerPak](https://www.nesdev.org/wiki/PowerPak) uses EXP0 to allow the CopyNES to program the boot ROM. EXP1-8 are connected to the FPGA and can be used, but only EXP6 has been (for expansion audio output). EXP9 is not connected, and some users have bridged it with EXP6 to enable expansion audio on NES-101 consoles.

```
  Expansion Port    |      Cart       |    Expansion Port
                     -----------------
                            ...
     FPGA pin 22 ?? |20 EXP4
     FPGA pin 20 ?? |19 EXP3   EXP5 55| ?? FPGA pin 19
     FPGA pin 27 ?? |18 EXP2   EXP6 54| -> audio (FPGA pin 23)
     FPGA pin 12 ?? |17 EXP1   EXP7 53| ?? FPGA pin 94
boot ROM program -> |16 EXP0   EXP8 52| ?? FPGA pin 41
                               EXP9 51|
                            ...
```

##### PowerPak Lite

The [PowerPak Lite](https://www.nesdev.org/w/index.php?title=PowerPak_Lite&action=edit&redlink=1) is programmed with settings for the current game by a CopyNES via EXP0.

##### Simple Famicom Expansion Audio Module (SFEAM)

This expansion port adapter enables expansion audio input on EXP2, EXP6, or EXP9. It comes with a resistor populated only for EXP6 audio, leaving EXP2 and EXP9 disconnected by default.

<!-- /item: hardware__exp-pins -->

## EXP283 pinout

<!-- source: NESdev Wiki:EXP283 pinout -->
<!-- item: hardware__exp283-pinout -->

**分類:** ハードウェア・ピンナウト

### 書式

`EXP283 pinout`

最終編集: 2025-11-04T11:44:23Z rev 23235。出典: https://www.nesdev.org/wiki/EXP283_pinout

### 説明

The first release of [Based Loaded](https://nescartdb.com/profile/view/745/bases-loaded) has a patcher IC labelled "EXP283" (shrink DIP42) that patches the game to make the NMI handler safely reentrant. Subsequent releases instead have the NMI handler detect reentry and return early.

It appears to do two things:

- Reads from PRG ROM ADDRESS & $7FFF == $0180 replace the byte with $60; this replaces a lda $0573 with lda $6073
- Reads from $6000-$6FFF return MMC1 PRG A15 through A17 on D4-D6.

```
            NC ?? | 1   42 | -- +5V
            NC ?? | 2   41 | <- MMC1 PRG A17
            NC ?? | 3   40 | <- MMC1 PRG A15
            NC ?? | 4   39 | <- MMC1 PRG A14
            NC ?? | 5   38 | <- CPU A12
            NC ?? | 6   37 | <- CPU A13
            NC ?? | 7   36 | <- CPU A7
            NC ?? | 8   35 | <- CPU A8
            NC ?? | 9   34 | <- CPU A6
PRG RAM +CE IN -> | 10  33 | <- CPU A9
           GND ?? | 11  32 | <- CPU A5
        CPU D7 <> | 12  31 | <- CPU A11
        CPU D6 <> | 13  30 | <- CPU A4
        CPU D5 <> | 14  29 | <- MMC1 PRG A16
        CPU D4 <> | 15  28 | <- CPU A3
        CPU D3 <> | 16  27 | <- CPU A10
        CPU D2 <> | 17  26 | <- CPU A2
        CPU D1 <> | 18  25 | -> PRG ROM /CE OUT
        CPU D0 <> | 19  24 | <- CPU A1
            NC ?? | 20  23 | <- MMC1 PRG /CE IN
           GND -- | 21  22 | <- CPU A0
```

<!-- /item: hardware__exp283-pinout -->

## Expansion port

<!-- source: NESdev Wiki:Expansion port -->
<!-- item: hardware__expansion-port -->

**分類:** ハードウェア・ピンナウト

### 書式

`Expansion port`

最終編集: 2025-11-03T03:12:46Z rev 23221。出典: https://www.nesdev.org/wiki/Expansion_port

### 説明

Both the NES and Famicom have expansion ports that allow peripheral devices to be connected to the system.

See also: [Input devices](https://www.nesdev.org/wiki/Input_devices)

#### Famicom

The Famicom has a 15-pin (male) port on the front edge of the console (officially known as the expand connector).

Because its two default controllers were not removable like the NES, [peripheral devices](https://www.nesdev.org/wiki/Input_devices) had to be attached through this expansion port, rather than through a [controller port](https://www.nesdev.org/wiki/Controller_port_pinout) as on the NES.

This was commonly used for third party controllers, usually as a substitute for the built-in controllers, but sometimes also as a 3rd and 4th player.

##### Pinout

```
       (top)    Famicom    (bottom)
               Male DA-15
                 /\
                |   \
joypad 2 /D0 ?? | 08  \
                |   15 | -- +5V
joypad 2 /D1 -> | 07   |
                |   14 | -> /OE for joypad 1 ($4016 read strobe)
joypad 2 /D2 -> | 06   |
                |   13 | <- joypad 1 /D1
joypad 2 /D3 -> | 05   |
                |   12 | -> OUT0 ($4016 write data, bit 0, strobe on pads)
joypad 2 /D4 -> | 04   |
                |   11 | -> OUT1 ($4016 write data, bit 1)
        /IRQ ?? | 03   |
                |   10 | -> OUT2 ($4016 write data, bit 2)
       SOUND <- | 02   |
                |   09 | -> /OE for joypad 2 ($4017 read strobe)
         Gnd -- | 01  /
                |   /
                 \/
```

##### Signal descriptions

- **Joypad 1 /D1**, **Joypad 2 /D0-/D4**: Joypad data lines, which are inverted before reaching the CPU. Joypad 1 /D1 and joypad 2 /D1-/D4 are exclusively inputs, but on the RF Famicom, Twin Famicom, and Famicom Titler, joypad 2 /D0 is supplied by the permanently-connected player 2 controller, making it an output. In contrast, the AV Famicom features user-accessible controller ports and thus detachable controllers, allowing joypad 2 /D0 to potentially be an input. At least one expansion port device, the Multi Adapter AX-1, expects joypad 2 /D0 to be an output.
- **Joypad 1 /OE**, **Joypad 2 /OE**: Output enables, asserted when reading from $4016 for joypad 1 and $4017 for joypad 2. Joypads are permitted to send input values at any time and often use /OE just as a clock to advance a shift register. Internally, the console uses /OE to know when to put the joypad input onto the CPU data bus.
- **OUT2-0**: Joypad outputs from the CPU matching the values written to $4016 D2-D0. These are updated every APU cycle (every 2 CPU cycles).
- **/IRQ**: The direction of this signal depends on the cartridge being used. Some cartridges use a push/pull /IRQ driver, which doesn't permit anything else to disagree, preventing input on this pin. Otherwise, it can be used as an input.
- **SOUND**: Analog audio output. In the RF Famicom, this is before expansion audio is mixed in. In the AV Famicom, it is after. It is possible to use this for audio input, but is inadvisable; there is no single way to mix in audio that is compatible with all consoles and all cartridges, and in most cases, the voltage must be carefully balanced to mix linearly with the signal output by the console's hex inverter.

#### NES

The NES has a 48-pin card edge located on the underside of the NES, beneath a plastic tab which must be cut or broken to expose the connector. The connector is exceptionally thick (2.6mm), thicker than standard PCB thicknesses. The port containing the connector is slightly keyed in the front-side corners.

Because the NES had [controller ports](https://www.nesdev.org/wiki/Controller_port_pinout) on the front that allowed different devices to be plugged in, the expansion port was a kind of "back up plan" for Nintendo that was never used commercially.

##### Pinout

```
                              (back)       NES       (front)
                                        +-------\
                                 +5V -- |01   48| -- +5V
                                 Gnd -- |02   47| -- Gnd
                     Audio mix input -> |03   46| -- NC
                                /NMI <> |04   45| -> OUT2 ($4016 write data, bit 2)
                                 A15 <- |05   44| -> OUT1 ($4016 write data, bit 1)
                                EXP9 ?? |06   43| -> OUT0 ($4016 write data, bit 0, strobe on sticks)
                                EXP8 ?? |07   42| ?? EXP0
                                EXP7 ?? |08   41| ?? EXP1
                                EXP6 ?? |09   40| ?? EXP2
                                EXP5 ?? |10   39| ?? EXP3
($4017 read strobe) /OE for joypad 2 <- |11   38| ?? EXP4
                        joypad 1 /D1 -> |12   37| -> /OE for joypad 1 ($4016 read strobe)
                        joypad 1 /D3 xx |13   36| xx joypad 1 /D4
                                /IRQ <> |14   35| xx joypad 1 /D0
                        joypad 2 /D2 -> |15   34| -> duplicate of pin 37
                        joypad 2 /D3 xx |16   33| <- joypad 1 /D2
                 duplicate of pin 11 <- |17   32| <> CPU D0
                        joypad 2 /D4 xx |18   31| <> CPU D1
                        joypad 2 /D0 xx |19   30| <> CPU D2
                        joypad 2 /D1 -> |20   29| <> CPU D3
                           Video out <- |21   28| <> CPU D4
                     Amplified audio <- |22   27| <> CPU D5
       unregulated power adapter vdd -- |23   26| <> CPU D6
                     4.00MHz CIC CLK <- |24   25| <> CPU D7
                                        +-------/
```

##### Signal notes

- All joypad input lines /D0-/D4 are logically inverted before reaching the CPU. A high signal will be read as a 0 and vice versa.
- xx in above pinout: Joypad 1 and 2 /D0, /D3, and /D4 are available as an input if no peripheral is connected to the corresponding [joystick port](https://www.nesdev.org/wiki/Controller_port_pinout) that uses those bits:
  - e.g. /D0 is unavailable if a [Standard controller](https://www.nesdev.org/wiki/Standard_controller) or [Four score](https://www.nesdev.org/wiki/Four_player_adapters) is plugged in, and
  - /D3 and /D4 are unavailable if a [Zapper](https://www.nesdev.org/wiki/Zapper), [Arkanoid controller](https://www.nesdev.org/wiki/Arkanoid_controller), or [Power Pad](https://www.nesdev.org/wiki/Power_Pad) is plugged in.
- /NMI is open-collector.
- /IRQ depends on the cartridge—most ASICs seem to use a push-pull driver instead of relying on the pull-up resistor inside the console.
  - Because of this, a series 1kΩ resistor should be included to safely use the /IRQ signal in the expansion port.
  - This resistor is enough to logically overcome the internal 10kΩ pull-up, and will also limit any ASIC's output-high current to 5mA if your expansion device tries to drive it low at the same time.
- See [EXP pins](https://www.nesdev.org/wiki/EXP_pins) for notes about the ten EXP pins.
- See [Standard controller](https://www.nesdev.org/wiki/Standard_controller) and [Controller port pinout](https://www.nesdev.org/wiki/Controller_port_pinout) for more information about controller connections.

<!-- /item: hardware__expansion-port -->

## FDS RAM adaptor cable pinout

<!-- source: NESdev Wiki:FDS RAM adaptor cable pinout -->
<!-- item: hardware__fds-ram-adaptor-cable-pinout -->

**分類:** ハードウェア・ピンナウト

### 書式

`FDS RAM adaptor cable pinout`

最終編集: 2026-09-18T06:41:01Z rev 24285。出典: https://www.nesdev.org/wiki/FDS_RAM_adaptor_cable_pinout

### 説明

| ［画像: [File:画像](https://www.nesdev.org/wiki/File:%E7%94%BB%E5%83%8F)] | This article is pending updates to verify the pin functions (based on documentation for other devices using QD drives) and the FDS register mappings. |
|---|---|

The [FDS](https://www.nesdev.org/wiki/Family_Computer_Disk_System) RAM adapter requires a cable to be connected to the disk drive (physical or emulated) in order to facilitate disk transfers.

#### Diagram

Open-end view of the RAM adapter's disk drive connector.

```
 ████████████████████████████████
 ████████████████████████████████
 ███  1   3   5   7   9   11  ███
 ███                          ███
 ███  2   4   6   8   10  12  ███
 \██████████████████████████████/
  \████████████████████████████/
```

#### Pin meanings

| pin # | 2C33 register | *[2C33 pin](https://www.nesdev.org/wiki/RP2C33_pinout) | *RAM pins | I/O | signal description |
|---|---|---|---|---|---|
| 1 | $4025.2 | 50 | 5 (green) | Output | /write gate (TODO: active low or high?) |
| 2 | - | 64 | 12 (cyan) | Output | VCC (+5VDC) |
| 3 | $4025.1 | 48 | 7 (violet) | Output | /motor on |
| 4 | - | 32 | 1 (brown) | Output | VEE (ground) |
| 5 | $4024<sup>[[1]](https://www.nesdev.org/wiki/FDS_RAM_adaptor_cable_pinout#cite_note-shiftreg-1)</sup> | 52 | 3 (orange) | Output | /write data (TODO: active low or high?) |
| 6 | $4033.7 | 37 | 11 (pink) | Input | busy |
| 7 | $4032.2 | 47 | 8 (grey) | Input | write protect (TODO: active low or high?) |
| 8 | - | - | - | Input | motor VCC† |
| 9 | $4031<sup>[[1]](https://www.nesdev.org/wiki/FDS_RAM_adaptor_cable_pinout#cite_note-shiftreg-1)</sup> | 51 | 4 (yellow) | Input | read data |
| 10 | $4032.0 | 45 | 10 (black) | Input | /media set |
| 11 | $4032.1 | 46 | 9 (white) | Input | /ready |
| 12 | $4025.0 | 49 | 6 (blue) | Output | /reset |

```
notes on symbols
----------------
I/O: input/output
/ : Indicates a signal which is active on a low (0) condition.
* :	These are corresponding pinouts for the 2C33 I/O chip, and the other  end  
of the RAM adaptor cable, which both are located inside the RAM adaptor.
† :	The RAM adaptor does not use this signal (there is no wire in the cable 
to carry the signal). An electronically controlled 5-volt power supply 
inside the disk drive unit generates the power that appears here. This power 
is also shared with the drive's internal electric motor. Therefore, the 
motor only comes on when there is voltage on this pin.
```

#### Signal Descriptions

##### Pin 1 (Output) /write gate ($4025.2)

While active, this signal indicates that data appearing on the "/write data" pin is to be written to the storage media.

##### Pin 3 (Output) /motor on ($4025.1)

This signal controls the drive motor by default.

TODO: If "/write gate" is active, $4025.D0 ("/reset"?) seems to forcefully stop the motor and disable the write logic.

##### Pin 5 (Output) /write data

This is the serial data the RAM adaptor issues to be written to the storage media on the "/write gate" condition.

##### Pin 6 (Input) busy ($4033.7)

After the RAM adaptor issues a "/motor on" signal, the BIOS will check the status of this input to see if the disk drive motor has turned on. If this input is found to be inactive, the BIOS interprets this as the disk drive's batteries having failed. Essentially, this signal's operation is identical to the above mentioned "motor VCC" signal, except that this is a TTL signal version of it.

TODO: This signal may be controlling the drive LED as well?

##### Pin 7 (Input) write protect ($4032.2)

When active, this signal indicates to the RAM adaptor that the current media is write protected.

##### Pin 9 (Input) read data

When "/motor on" is active, data that is progressively read off the storage media is expected to appear here.

##### Pin 10 (Input) /media set ($4032.0)

Also called "/media sw (switch)". When active, this signal indicates the presence of storage media.

##### Pin 11 (Input) /ready ($4032.1)

The falling edge of this signal would indicate to the RAM adaptor that the disk drive has acknowledged the "/motor on" signal, and the disk drive head is currently at the beginning of the disk (most outer track). While this signal remains active, this indicates that the disk head is advancing across the disk's surface, and appropriate data can be transferred to/from the disk. This signal would then go inactive if the head advances to the end of the disk (most inner track), or if the "/motor on" signal becomes inactive.

##### Pin 12 (Output) /reset ($4025.0)

While active, this instructs the storage media pointer to be reset (and stay reset) at the beginning of the media. When inactive, the media pointer is to be advanced at a constant rate, and data progressively transferred to/from the media (via the media pointer).

TODO: The "/reset" logic specified in devices like the Yamaha MDF1 seems simpler than this "media pointer" nonsense. It probably just stops the motor, blocks the write logic, and makes "/ready" go inactive.

#### Notes

1. ↑ <sup>[1.0](https://www.nesdev.org/wiki/FDS_RAM_adaptor_cable_pinout#cite_ref-shiftreg_1-0)</sup> <sup>[1.1](https://www.nesdev.org/wiki/FDS_RAM_adaptor_cable_pinout#cite_ref-shiftreg_1-1)</sup> Parallel/serial conversion is done via a pair of shift registers inside 2C33

#### References

- [Forum thread](https://forums.nesdev.org/viewtopic.php?t=26678): FDS/Mitsumi Quick Disk Drive

<!-- /item: hardware__fds-ram-adaptor-cable-pinout -->

## FDS expansion port pinout

<!-- source: NESdev Wiki:FDS expansion port pinout -->
<!-- item: hardware__fds-expansion-port-pinout -->

**分類:** ハードウェア・ピンナウト

### 書式

`FDS expansion port pinout`

最終編集: 2026-12-09T08:41:12Z rev 24778。出典: https://www.nesdev.org/wiki/FDS_expansion_port_pinout

### 説明

The [FDS](https://www.nesdev.org/wiki/Family_Computer_Disk_System) has an expansion port located at the rear of the RAM adapter, covered by a shutter. (Labelled as *Expansion Port B* on the Twin Famicom) The unreleased [Famicom Network Adapter](https://www.nesdev.org/wiki/Family_Computer_Network_Adapter) was designed to use this port.

A few unlicensed devices are also known to use the port:

- *[ILine-PC](https://www.nesdev.org/wiki/ILine-PC)* (*Iライン-PC*) - to connect the FDS to a PC's printer port.
- *Super Copy System: Hacker Pro Digital* - for use with disk copier software of the same name.

#### Diagram

Open end view of the external connector.

```
         -------
         |  --  \
  +5V -- | 1||2  | <> EXT6
 EXT5 <> | 3||4  | <> EXT4
 EXT3 <> | 5||6  | <> EXT2
 EXT1 <> | 7||8  | <> EXT0
SOUND <- | 9||10 | -- GND
         |  --  /
         -------
```

#### Signal descriptions

- **+5V** : 5V Power supply from the main voltage regulator.
- **GND** : 0V Power supply.
- **EXT0..6** : Bidirectional - outputs from $4026.D0..D6 and inputs to $4033.D0..D6. (open-collector with 4.7K ohm pull-ups)
  - EXT1..2 are altered when $4025.D5 = 0 but its purpose is unknown.
- **SOUND** : Analog audio output, after the [FDS audio](https://www.nesdev.org/wiki/FDS_audio) is mixed in.

#### References

- <https://web.archive.org/web/20140920224500/green.ap.teacup.com/junker/119.html> ([PDF rehosted on forum](https://forums.nesdev.org/viewtopic.php?t=25219))
- [Forum thread](https://forums.nesdev.org/viewtopic.php?t=25882): I2 ILine-PC

<!-- /item: hardware__fds-expansion-port-pinout -->

## FPA-PAL-S01 pinout

<!-- source: NESdev Wiki:FPA-PAL-S01 pinout -->
<!-- item: hardware__fpa-pal-s01-pinout -->

**分類:** ハードウェア・ピンナウト

### 書式

`FPA-PAL-S01 pinout`

最終編集: 2022-02-07T22:13:33Z rev 19100。出典: https://www.nesdev.org/wiki/FPA-PAL-S01_pinout

### 説明

**FPA-PAL-S01** and **FPA-92-S01**: 22-pin 0.4" PDIP ([Four Score](https://www.nesdev.org/wiki/Four_player_adapters) and Famicom Four-Player Adapter)

Present in NES FOUR SCORE, both PAL and NTSC; and in HORI 4 PLAYERS ADAPTOR

```
           .---v---.
 P2 CLK <- |01   22| -- +5V
 P2 D0  -> |02   21| <- /4P (LOW) or 2P (HIGH)
 P3 CLK <- |03   20| -> P1 CLK
 P3 D0  -> |04   19| <- P1 D0
 P4 CLK <- |05   18| -> P1,P2,P3,P4 STROBE (BUFFERED)
 P4 D0  -> |06   17| <- STROBE
TURBO B -> |07   16| -> $4016 D0
TURBO A -> |08   15| <- $4016 CLK
  XTAL1 -> |09   14| -> $4017 D0
  XTAL2 <- |10   13| <- $4017 CLK
    GND -- |11   12| <- SIGNATURE SELECT (*)
           `-------`

PIN 12 | $4016 reads 16-24  | $4017 reads 16-24
 GND   |       $10          |        $20
 +5V   |       $20          |        $10
```

Source: [[1]](https://forums.nesdev.org/viewtopic.php?p=238272#p239781)

<!-- /item: hardware__fpa-pal-s01-pinout -->

## Famicom cartridge dimensions

<!-- source: NESdev Wiki:Famicom cartridge dimensions -->
<!-- item: hardware__famicom-cartridge-dimensions -->

**分類:** ハードウェア・ピンナウト

### 書式

`Famicom cartridge dimensions`

最終編集: 2022-09-18T15:34:45Z rev 19841。出典: https://www.nesdev.org/wiki/Famicom_cartridge_dimensions

### 説明

This page documents the dimensions of common Famicom cartridges, including their cartridge shell and their corresponding PCB type. The source files are open-source and available on [Github](https://github.com/Gumball2415/NES-Famicom-Cartridge-Dimensions).

*TODO: identify more cartridge shell forms*

#### Famicom cartridge shell outline

##### Small cartridge form

###### HVC-TxROM

*TODO: measure and publish dimensions*

###### HVC-NROM/CNROM

*TODO: measure and publish dimensions*

##### Large cartridge form

###### HVC-ExROM

*TODO: measure and publish dimensions*

##### Miscellaneous cartridge forms

*TODO: document and measure other forms*

#### Famicom cartridge PCB outline

These outlines of different cartridge PCB types are based on the most space-filling variant, so that designers may choose to cut off unused portions that their designs may not need. Some outlines of cartridges with no maximally space filling PCB are thus modified to be such, with measurements being based on adjacent types made by the same producer.

Each cartridge type varies in how the 60 pin card edge is implemented. The pin pitch is 2.54mm, with 2 rows of 30 pads. Each pad may be uniform in dimensions, or slightly thicker and longer for power/ground.

##### HVC-Ax/Fx/Px/Sx/TxROM (MMC1-4 mapper boards)

This outline is based on measurements from a HVC-TGROM-01 type cartridge PCB, compatible with any cartridge shell that supports any HVC-Ax/Fx/Px/Sx/TxROM PCB or similar/bigger. These measurements are measured with vernier calipers with 0.05 mm accuracy. Note that this outline also details where the soldermask ends for the card edge.

［画像: [File:HVC-TGROM-01-board.svg](https://www.nesdev.org/wiki/File:HVC-TGROM-01-board.svg)] Technical drawing of the outlines of an HVC-TGROM-01 type cartridge PCB.

| Dimensions |  |  |
|---|---|---|
| Designator | Dimensions in mm (±0.05 mm) | Description |
| A | 90 | Board width |
| A.1 | 78.4 | Card edge width |
| A.2 | 81 | Notched width |
| A.2.1 | 43 | Inset board width 1 |
| A.2.2 | 33 | Inset board width 2 |
| B | 46.1 | Board height |
| B.1 | 23.2 | Inset board height 1 |
| B.2 | 20.9 | Inset board height 2 |
| B.3 | 10.7 | Card edge depth |
| C | 1.2 | Board thickness |
| D.1 | 3 | Card edge base to pad top |
| D.2 | 4 | Card edge base to soldermask keepout |
| D.3 | 6.7 | Power pad height |
| D.4 | 5.7 | Signal pad height |
| E.1 | 0.57 | Power pad to card edge side |
| E.2 | 1.57 | Signal pad to card edge side |
| E.3 | 2.6 | Power pad width |
| E.4 | 1.6 | Signal pad width |
| E.5 | 0.94 | Space between pads |
| E.6 | 2.54 | Pad spacing |

##### HVC-ExROM

*TODO: measure and publish dimensions*

##### HVC-N/Cx/Gx/UxROM 01-05 (discrete mapper boards)

This outline is based on measurements from a HVC-CNROM-256K-01 type cartridge PCB, augmented with dimensions from a HVC-TGROM-01 type PCB. This is compatible with any cartridge shell that supports any HVC-N/Cx/Gx/UxROM 01-05 PCB or similar/bigger. These measurements are measured with vernier calipers with 0.05 mm accuracy. Note that this outline also details where the soldermask ends for the card edge.

［画像: [File:HVC-CNROM-256K-01-board.svg](https://www.nesdev.org/wiki/File:HVC-CNROM-256K-01-board.svg)] Technical drawing of the outlines of an augmented HVC-CNROM-256K-01 type cartridge PCB.

| Dimensions |  |  |
|---|---|---|
| Designator | Dimensions in mm (±0.05 mm) | Description |
| A | 90 | Board width |
| A.1 | 78.4 | Card edge width |
| A.2 | 68 | Notched width |
| A.2.1 | 31.5 | Inset board width 1 |
| A.2.2 | 26.5 | Inset board width 2 |
| A.3 | 39.5 | Hole 1 to board edge |
| A.4 | 1/2 of A | Hole 2 to board edge |
| A.5 | 3 | Hole 1 diameter |
| A.6 | 5 | Hole 2 diameter |
| B | 46.1 | Board height |
| B.1 | 23.2 | Inset board height 1 |
| B.2 | 20.9 | Inset board height 2 |
| B.3 | 10.7 | Card edge depth |
| B.4 | 19.8 | Hole 1 center height |
| B.5 | 10.3 | Hole 2 center height |
| C | 1.2 | Board thickness |
| D.1 | 3 | Card edge base to pad top |
| D.2 | 4 | Card edge base to soldermask keepout |
| D.3 | 6.7 | Power pad height |
| D.4 | 5.7 | Signal pad height |
| E.1 | 0.57 | Power pad to card edge side |
| E.2 | 1.57 | Signal pad to card edge side |
| E.3 | 2.6 | Power pad width |
| E.4 | 1.6 | Signal pad width |
| E.5 | 0.94 | Space between pads |
| E.6 | 2.54 | Pad spacing |

<!-- /item: hardware__famicom-cartridge-dimensions -->

## Family Noraebang Karaoke pinout

<!-- source: NESdev Wiki:Family Noraebang Karaoke pinout -->
<!-- item: hardware__family-noraebang-karaoke-pinout -->

**分類:** ハードウェア・ピンナウト

### 書式

`Family Noraebang Karaoke pinout`

最終編集: 2020-02-25T23:06:17Z rev 2995。出典: https://www.nesdev.org/wiki/Family_Noraebang_Karaoke_pinout

### 説明

Family Noraebang Karaoke: 45 pin card expansion ([iNES 2.0 Mapper 515](https://www.nesdev.org/wiki/NES_2.0_Mapper_515))

```
            .------.
 CPU R/W <- |23  01| -- GND
     +5V -- |24  02| -- GND
 CPU A7  <- |25  03| -- GND
 CPU A12 <- |26  04|    NC
 CPU A5  <- |27  05| -- +5V
 CPU A6  <- |28  06| -> PRG A18
 CPU A3  <- |29  07| -- GND
 CPU A4  <- |30  08| -> PRG A17
 CPU A1  <- |31  09| -> PRG A20
 CPU A2  <- |32  10| -> PRG A16
 CPU D0  -> |33  11| -> PRG A19
 CPU A0  <- |34  12| -> PRG A15
 CPU D2  -> |35  13| -- VCC
 CPU D1  -> |36  14| -> CPU A13
    GND  -- |37  15| -> PRG A14
    GND  -- |38  16| -> CPU A9
 CPU D3  -> |39  17| -> CPU A8
    GND  -- |40  18| <- /IRQ
 CPU D5  -> |41  19| -> CPU A10
 CPU D4  -> |42  20| -> PRG A21
 CPU D7  -> |43  21| -> M2
 CPU D6  -> |44  22| -> CPU /ROMSEL
CPU A11  <- |45    |
            '------'
             ^   ^----- bottom side (this row is shifted by half of pin width)
             +--------- label side
```

Source: [[1]](https://forums.nesdev.org/viewtopic.php?f=9&t=16124&sid=d372720780756a42eca14f75373fdef9&start=45#p213771)

<!-- /item: hardware__family-noraebang-karaoke-pinout -->

## French NES RGB output pinout

<!-- source: NESdev Wiki:French NES RGB output pinout -->
<!-- item: hardware__french-nes-rgb-output-pinout -->

**分類:** ハードウェア・ピンナウト

### 書式

`French NES RGB output pinout`

最終編集: 2025-10-13T13:52:12Z rev 23125。出典: https://www.nesdev.org/wiki/French_NES_RGB_output_pinout

### 説明

Uniquely, the French NES contained a PAL-to-RGB conversion chip in the metal box and no RF nor composite output.

This is the view of the back of the console:

```
            UP                DOWN
                  +-----\
Composite Sync <- | F  A | -> Mono audio
          Blue <- | G  B | -- Ground
         Green <- | H  C | -- Ground
           Red <- | I  D | -- Ground
SCART "SELECT" <- | J  E | -> SCART "STATUS"
                  +-----/
```

SCART pin 16 "Select" means the video is encoded as RGB. Here it's 5V via a 100Ω resistor.

SCART pin 8 "Status" high requests displaying the video from this connector. Here it's 12V via a half-wave rectifier, 1kΩ resistor, and shunt zener.

<!-- /item: hardware__french-nes-rgb-output-pinout -->

## Fukutake Study Box

<!-- source: NESdev Wiki:Fukutake Study Box -->
<!-- item: hardware__fukutake-study-box -->

**分類:** ハードウェア・ピンナウト

### 書式

`Fukutake Study Box`

最終編集: 2026-04-28T07:27:18Z rev 23785。出典: https://www.nesdev.org/wiki/Fukutake_Study_Box

### 説明

**StudyBox**

| **Company** | Fukutake Shoten |
|---|---|
| **Complexity** | ASIC |
| **BIOS PRG ROM size** | 256KiB |
| **PRG RAM capacity** | 16KiB & 32 KiB |
| **CHR capacity** | 8KiB |
| **Tape Length** | ~30 Minutes |
| **Mirroring** | 4 Fixed |
| **Bus conflicts** | No |
| **IRQ** | Yes |
| **Audio** | Yes |

The **StudyBox** is a tape based educational game accessory for the Famicom released by Fukutake Shoten in April 1986. There are three known hardware revisions but only the last one has turned up outside of Japan. This page describes the third revision: model **SBX-01**.

- **Model 1000**: First model in a form factor similar to the [Family Computer Disk System](https://www.nesdev.org/wiki/Family_Computer_Disk_System). Was leased out to users and never sold.
- **Model 1500**: A single-unit model. Not much is known about it.
- **SBX-01**: The most common model. Sold to customers directly during its lifespan.

The Model 1000 and SBX-01 contain different firmware different enough that tapes for one system will not work on the other. Some packet header data differs and the script opcodes are completely different.

There are four known main sets of tapes for the StudyBox: Enjoy English, Enjoy English+, Newton Land Science, and Newton Land Arithmetic. Each set is twelve lessons/tapes long and come with a corresponding workbook. There are also a handful of auxiliary tapes that don't seem to have an associated workbook.

#### Hardware

The StudyBox device contains a large 256KiB PRG ROM, extra PPU RAM (2KiB) for 4 screens of nametables, 8KiB CHR RAM, two 32KiB PRG RAMs, a Hitachi HG62E08R38 gate array, a Toshiba TMP42C60P5351 microcontroller, and on the actual cassette mechanism, a Fujitsu MB88505H microcontroller.

#### Banks

- PPU $0000-$1FFF: 8KiB non-banked CHR-RAM
- PPU $2800-$2FFF: 2KiB non-banked PPU nametable RAM
- CPU $4400-$4FFF: 4KiB fixed to the first bank of RAM A (see below)
- CPU $5000-$5FFF: 16KiB switched RAM A
- CPU $6000-$7FFF: 32KiB switched RAM B
- CPU $8000-$BFFF: 256KiB Switched ROM
- CPU $C000-$FFFF: Fixed ROM bank 0

##### Partial Bank at $4400

The partial RAM A bank starting at $4400 is aligned to $4000. In other words, address $4400 is the same as $5400 if the $5000 range has the first bank loaded. The data that would be mapped to $4000-$43FF is only accessible when mapped to the $5000-$5FFF range.

#### Registers

##### Data From Tape ($4200 Read)

```
   7  bit  0
   ---------
   DDDD DDDD
   |||| ||||
   ++++-++++- Data
```

An IRQ is fired when data is ready to be read from this register.

##### Tape Read Status ($4201 Read)

```
   7  bit  0
   ---------
   D?S? xxxx
   |||| ||||
   |||| ++++- Unused
   |||+------ Unknown
   ||+------- Data region status
   |+-------- Unknown
   +--------- Decoder disabled
```

##### Tape Drive Status ($4202 Read)

```
   7  bit  0
   ---------
   xRxx Pxxx
   |||| ||||
   |||| |+++- Unused
   |||| +---- Power Supply not connected
   ||++------ Unused
   |+-------- Shift ready for next bit / tape ready?
   +--------- Unused
```

The power supply bit is used, however it doesn't trip when the unit is unplugged. This is checked during the reset routine and will display an error message if set. Amusingly, the error message will display an image of the rear of the system that does not match the hardware.

##### RAM Page Select ($4200 Write)

```
   7  bit  0
   ---------
   BBxx xxAA
   |||| ||||
   |||| ||++- Select RAM bank mapped to $5000-$5FFF
   ||++-++--- Unused
   ++-------- Select RAM bank mapped to $6000-$7FFF
```

##### ROM Page Select ($4201 Write)

```
   7  bit  0
   ---------
   xxxx CCCC
   |||| ||||
   |||| ++++- Select ROM bank mapped to $8000-$BFFF
   ++++------ Unused
```

##### Tape Drive Control ($4202 Write)

```
   7  bit  0
   ---------
   O?RC ?AID
   |||| ||||
   |||| |||+- Data decoding enable??
   |||| ||+-- IRQ enable
   |||| |+--- Tape audio enable
   |||| +---- Unknown
   |||+------ Pulse low to clock data bit
   ||+------- Pulse low to reset drive controller
   |+-------- Unknown
   +--------- Output data bit
```

###### Observed Commands

- $00: Seek backwards to start of current page?
- $01-$07: Skip forward *N* pages
- $41-$47: Skip backward *N*-$40 pages
- $FF: ?? (skip to end of data block??)

#### Tapes

Programs were distributed on standard audio cassette tapes. These tapes are stereo, containing data on the right channel and recorded audio on the left. The tapes use a 4800 bits-per-second [Modified Frequency Modulation (MFM)](https://en.wikipedia.org/wiki/Modified_frequency_modulation) encoding.

There are no external physical controls for the tape drive. The drive is controlled entirely in software.

##### Data Format

Data on the tapes are grouped into pages, each page consists of segments, and each segment is split into packets. There are six types of segments:

- Header
- Delay
- CHR Data
- Nametable/Sprite Data
- Script Data
- Padding

Header, delay, and padding segments are all a single packet. The header contains a non-unique, zero-based, Page number and a checksum. The page number in the header corresponds directly to the one-based page number entered on the title screen. Delay and padding segments are both one large packet and are used to synchronize the tape data with the audio track. Any time audio is playing the tape is either loading data or reading either a delay or padding packet.

CHR, Nametable, and Script data segments are split into 128-byte packets. Each packet contains a simple XOR checksum as the last byte of data.

##### Script

Each tape program is controlled by a script. The script a domain specific stack-based language. Reverse engineering work is still ongoing.

#### See Also

- [StudyBox file format](https://www.nesdev.org/wiki/StudyBox_file_format)
- <http://cah4e3.shedevr.org.ru/dumping_2005.php>
- <https://github.com/TASEmulators/fceux/blob/master/src/boards/186.cpp>
- <https://tcrf.net/StudyBox>
- <https://github.com/SourMesen/Mesen/files/2920256/studybox.org.txt>

<!-- /item: hardware__fukutake-study-box -->

## GMNFC 01 pinout

<!-- source: NESdev Wiki:GMNFC 01 pinout -->
<!-- item: hardware__gmnfc-01-pinout -->

**分類:** ハードウェア・ピンナウト

### 書式

`GMNFC 01 pinout`

最終編集: 2020-08-23T07:56:37Z rev 3177。出典: https://www.nesdev.org/wiki/GMNFC_01_pinout

### 説明

```
                                                  +-------+                    
                                          +5V -- / 001 128 \ -- GND
                                          M2 -> / 002   127 \ -- GND
                                    CPU A11 -> / 003     126 \ <- CIR /CS
                                   CPU A12 -> / 004       125 \ <- CIR A10
                                      GND -- / 005         124 \ <- PPU /RD
                           SLAVE CPU A13 <- / 006           123 \ -> SLAVE CIR A10
                                 CPU A9 -> / 007             122 \ <- PPU A13
                         SLAVE CPU A14 <- / 008               121 \ -> SLAVE PPU A13
                               CPU A8 -> / 009                 120 \ NC
                              CPU D7 <> / 010                   119 \ -> EPR /OE
                             CPU A7 -> / 011                     118 \ -> EPR A13
                            CPU D6 <> / 012                       117 \ <- PPU A10
                           CPU A6 -> / 013                         116 \ <- CPU A13
                          CPU D5 <> / 014                           115 \ <- CPU A14
                         CPU A5 -> / 015                             114 \ ??
                        CPU D4 <> / 016                               113 \ -- +5V
                          +5V -- / 017                                 112 \ ??
                     CPU A14 -> / 018                                   111 \ ??
                        GND -- / 019                                     110 \ ??
                    CPU D3 <> / 020                                       109 \ ??
                   CPU A3 -> / 021                                         108 \ <- /RESET
                  CPU D2 <> / 022                                           107 \ <> RAM D7
                        NC / 023                                             106 \ -- +5V
                CPU A2 -> / 024                                               105 \ NC
               CPU D1 <> / 025                                                 104 \ <> RAM D5
              CPU A1 -> / 026                                                   103 \ <> RAM D6
             CPU D0 <> / 027                                                     102 \ <> RAM D4
            CPU A0 -> / 028                                                       101 \ -- XTAL
SLAVE CPU /ROMSEL <- / 029                                                         100 \ -- GND
     CPU /ROMSEL -> / 030                                                           099 \ ??
        CPU R/W -> / 031                                                             098 \ -- GND
           GND -- / 032                           GMNFC 01                            097 \ -- GND
               ?? \ 033                            OKI                                096 / ??
                ?? \ 034                                                             095 / ??
   SLAVE PPU /RD <- \ 035                                                           094 / ??
    SLAVE CIR /CS <- \ 036                                                         093 / -- +5V
                   ?? \ 037                                                       092 / ??
                    ?? \ 038                                                     091 / -- GND
                     ?? \ 039                                                   090 / ??
                      ?? \ 040                                                 089 / ??
                       NC \ 041                                               088 / ??
                        ?? \ 042                                             087 / NC
                         ?? \ 043                                           086 / -- +5V
                          ?? \ 044                                         085 / ??
                           ?? \ 045                                       084 / -- GND
                            ?? \ 046                                     083 / ??
                             ?? \ 047                                   082 / ??
                              ?? \ 048                                 081 / ??
                           +5V -- \ 049                               080 / <> RAM D2
                                ?? \ 050                             079 / ??
                                 ?? \ 051                           078 / <> RAM D3
                                  ?? \ 052                         077 / -- GND
                                   ?? \ 053                       076 / <> RAM D0
                                    ?? \ 054                     075 / <> RAM D1
                                     ?? \ 055                   074 / -> LA04 / LA00
                                      NC \ 056                 073 / -> LA07 / LA12
                                       ?? \ 057               072 / -> LA03 / LA06
                                   ALE1 <- \ 058             071 / -> LA10 / LA08
                                 RAM /WE <- \ 059           070 / -> LA14
                                          ?? \ 060         069 / -> LA16 / LA13
                                      ALE2 <- \ 061       068 / -> LA15 / LA09
                                    RAM /OE <- \ 062     067 / -> LA05 / LA02
                                         GND -- \ 063   066 / -> LA01 / LA11
                                          GND -- \ 064 065 / -- +5V
                                                  +------+/
```

Source: [[1]](https://forums.nesdev.org/viewtopic.php?f=9&t=20529)

<!-- /item: hardware__gmnfc-01-pinout -->

## Hardware pinout

<!-- source: NESdev Wiki:Hardware pinout -->
<!-- item: hardware__hardware-pinout -->

**分類:** ハードウェア・ピンナウト

### 書式

`Hardware pinout`

最終編集: 2026-09-21T23:51:41Z rev 24298。出典: https://www.nesdev.org/wiki/Hardware_pinout

### 説明

This section groups all possible [hardware pinouts](https://www.nesdev.org/wiki/Category:Pinouts) into a single page.

##### Accessories

- Nintendo's Famicom Disk System [RP2C33](https://www.nesdev.org/wiki/RP2C33_pinout) chip
- Galoob's Game Genie [galoob](https://www.nesdev.org/wiki/NES_Game_Genie_IC_pinout) chip
- Game Action Replay's [OKI GMNFC 01](https://www.nesdev.org/wiki/GMNFC_01_pinout) chip
- [Controller Port](https://www.nesdev.org/wiki/Controller_port_pinout)
- [Infrared Controllers'](https://www.nesdev.org/wiki/Infrared_controllers) chips
- Joypad chips: [UM6582](https://www.nesdev.org/wiki/UM6582_pinout)
- Famicom 3D glasses: [SHARP IX0043AE](https://www.nesdev.org/wiki/SHARP_IX0043AE_pinout)
- Nintendo's Four Score [FPA-PAL-S01](https://www.nesdev.org/wiki/FPA-PAL-S01_pinout) chip

##### Connector

- [Cartridge connector for the NES and Famicom](https://www.nesdev.org/wiki/Cartridge_connector)
- [NES Controller](https://www.nesdev.org/wiki/Controller_port_pinout)
- [NES Expansion Port](https://www.nesdev.org/wiki/Expansion_port)
- [Famicom Expansion Port](https://www.nesdev.org/wiki/Expansion_port)
- [Konami QT adapter pinout](https://www.nesdev.org/wiki/Konami_QT_adapter_pinout)
- [Codemasters' Aladdin Deck Enhancer](https://www.nesdev.org/wiki/Aladdin_deck_enhancer_pinout)
- [Bandai Datach](https://www.nesdev.org/wiki/Bandai_Datach_pinout)
- [Bandai Karaoke Studio](https://www.nesdev.org/wiki/Bandai_Karaoke_Studio_pinout)
- [Family Noraebang Karaoke](https://www.nesdev.org/wiki/Family_Noraebang_Karaoke_pinout)
- [Nantettatte!! Baseball](https://www.nesdev.org/wiki/Nantettatte%21%21_Baseball_pinout)
- [FDS RAM Adapter](https://www.nesdev.org/wiki/FDS_RAM_adaptor_cable_pinout)
- [FDS Expansion Port](https://www.nesdev.org/wiki/FDS_expansion_port_pinout)

##### MMC

- Nintendo: [MMC1](https://www.nesdev.org/wiki/MMC1_pinout), [MMC2](https://www.nesdev.org/wiki/MMC2_pinout), [MMC3](https://www.nesdev.org/wiki/MMC3_pinout), [MMC4](https://www.nesdev.org/wiki/MMC4_pinout), [MMC5](https://www.nesdev.org/wiki/MMC5_pinout), [MMC6](https://www.nesdev.org/wiki/MMC6_pinout)
- Camerica: [BF9093, BF9096, BF9097](https://www.nesdev.org/wiki/Camerica_BF909x_pinout), [CME-01](https://www.nesdev.org/wiki/Camerica_CME-01_pinout), [CCU_v2.00 CF30288](https://www.nesdev.org/wiki/CCU_v2.00_CF30288_pinout)
- Irem: [G-101](https://www.nesdev.org/wiki/Irem_G-101_pinout), [H3001](https://www.nesdev.org/wiki/Irem_H3001_pinout), [TAM-S1](https://www.nesdev.org/wiki/Irem_TAM-S1_pinout)
- Konami: [VRC1](https://www.nesdev.org/wiki/VRC1_pinout), [VRC2 and VRC4](https://www.nesdev.org/wiki/VRC2_pinout), [VRC3](https://www.nesdev.org/wiki/VRC3_pinout), [VRC5](https://www.nesdev.org/wiki/VRC5_pinout), [VRC6](https://www.nesdev.org/wiki/VRC6_pinout), [VRC7](https://www.nesdev.org/wiki/VRC7_pinout)
- Sunsoft: [1](https://www.nesdev.org/wiki/Sunsoft_1_pinout), [2](https://www.nesdev.org/wiki/Sunsoft_2_pinout), [3](https://www.nesdev.org/wiki/Sunsoft_3_pinout), [4](https://www.nesdev.org/wiki/Sunsoft_4_pinout), [5 and FME7](https://www.nesdev.org/wiki/Sunsoft_5_pinout), [6](https://www.nesdev.org/wiki/Sunsoft_6_pinout)
- Namco: [108, 109, 118, 119, also Tengen 337001 and MIMIC-1](https://www.nesdev.org/wiki/Namcot_108_family_pinout), [129, 163, 175, and 340](https://www.nesdev.org/wiki/Namcot_163_family_pinout)
- Taito: [TC0190](https://www.nesdev.org/wiki/Taito_TC0190_pinout), [TC0350](https://www.nesdev.org/wiki/Taito_TC0350_pinout), [TC0690](https://www.nesdev.org/wiki/Taito_TC0690_pinout), [X1-005](https://www.nesdev.org/wiki/Taito_X1-005_pinout), [X1-017](https://www.nesdev.org/wiki/Taito_X1-017_pinout)
- Bandai: [FCG-1 and FCG-2](https://www.nesdev.org/wiki/Bandai_FCG_pinout), [LZ93D50](https://www.nesdev.org/wiki/Bandai_LZ93D50_pinout), [M60001-0115P](https://www.nesdev.org/wiki/Bandai_M60001-0115P_pinout)
- Sachen: [SA8259A](https://www.nesdev.org/wiki/Sachen_SA8259A_pinout), [“74LS374N”](https://www.nesdev.org/wiki/Sachen_74LS374N_pinout)
- Kaiser: [KS-201](https://www.nesdev.org/wiki/KS-201_pinout), [KS 202](https://www.nesdev.org/wiki/VRC3_pinout), [KS 203](https://www.nesdev.org/wiki/MMC1_pinout), [KS 204](https://www.nesdev.org/wiki/Namcot_108_family_pinout)
- NTDEC: [NTDEC TC-112](https://www.nesdev.org/wiki/NTDEC_TC-112_pinout), [NTDEC8801](https://www.nesdev.org/wiki/NTDEC8801_pinout)
- Yoko: [PT8154](https://www.nesdev.org/wiki/PT8154_pinout), [PT8159](https://www.nesdev.org/wiki/PT8159_Pinout)
- Tengen: [337006 / RAMBO-1](https://www.nesdev.org/wiki/Tengen_RAMBO-1_pinout)
- Jaleco: [SS 88006](https://www.nesdev.org/wiki/Jaleco_SS_88006_pinout)
- Huang: [1](https://www.nesdev.org/wiki/C5052-13_pinout), [2](https://www.nesdev.org/wiki/C5052-13_pinout)
- Acclaim: [Acclaim MC-ACC](https://www.nesdev.org/wiki/MC-ACC_pinout)
- TXC: [05-00002-010](https://www.nesdev.org/wiki/TXC_05-00002-010_pinout)
- Other: [C5052-13](https://www.nesdev.org/wiki/C5052-13_pinout), [SPCN 2810](https://www.nesdev.org/wiki/SPCN_2810_pinout), [DIS23C01](https://www.nesdev.org/wiki/DIS23C01_pinout), [SMD133 (AA6023)](https://www.nesdev.org/wiki/SMD133_(AA6023)_pinout), [C5052](https://www.nesdev.org/wiki/C5052-13_pinout), [8000M](https://www.nesdev.org/wiki/8000M_pinout), [Mapper 208](https://www.nesdev.org/wiki/Mapper_208_pinout)

##### Micro Processors / Controllers

- [2A03 (NES/Famicom CPU)](https://www.nesdev.org/wiki/CPU_pinout)
- [CIC lockout chip](https://www.nesdev.org/wiki/CIC_lockout_chip_pinout)

##### Audio chips

- [HT-2880](https://www.nesdev.org/wiki/HT-2880_pinout)
- [WR550400/WR550402](https://www.nesdev.org/wiki/WR550400/WR550402_pinout)
- [UM5100](https://www.nesdev.org/wiki/UM5100_pinout)
- [M50805](https://www.nesdev.org/wiki/M50805_pinout)
- [µPD7755C/µPD7756C](https://www.nesdev.org/wiki/%CE%9CPD7755C/%C2%B5PD7756C_pinout)
- [YM2149F](https://www.nesdev.org/wiki/YM2149F_pinout)
- [YM2413](https://www.nesdev.org/wiki/YM2413_pinout)
- [WR550400/WR550402](https://www.nesdev.org/wiki/WR550400/WR550402_pinout)
- [MPD7755C/µPD7756C](https://www.nesdev.org/wiki/%CE%9CPD7755C/%C2%B5PD7756C_pinout)

##### Video Chips

- [2C02 (NES/Famicom PPU)](https://www.nesdev.org/wiki/PPU_pinout)
- [UM6558 and UM6559](https://www.nesdev.org/wiki/UM6558_and_UM6559_pinout)
- [NEC MK5060](https://www.nesdev.org/wiki/MK5060_pinout)
- [Sony V7021](https://www.nesdev.org/wiki/V7021_pinout)

##### NES on a Chip

- [UM6561](https://www.nesdev.org/wiki/UM6561_pinout)
- [UM6578](https://www.nesdev.org/wiki/6578_pinout)
- [SP-80](https://www.nesdev.org/wiki/SP-80_pinout)
- [UM6561A](https://www.nesdev.org/w/index.php?title=UM6561A_pinout&action=edit&redlink=1)
- [VT01](https://www.nesdev.org/wiki/VT01_Pinout)
- [VT02](https://www.nesdev.org/wiki/VT02_/_VT03_pinout)

##### Logic ICs

- [4021](https://www.nesdev.org/wiki/4021) latch used in controllers
- [7400 Series](https://www.nesdev.org/wiki/Category:7400_series) (e.g. [7486](https://www.nesdev.org/wiki/7486), [74139](https://www.nesdev.org/wiki/74139), [74161](https://www.nesdev.org/wiki/74161))
- [BU2366/BU3270](https://www.nesdev.org/wiki/BU3266_/_BU3270_pinout)

##### Memory

- [6264 SRAM Family](https://www.nesdev.org/wiki/6264_static_RAM), [LH2833 custom FDS DRAM](https://www.nesdev.org/wiki/LH2833_pinout)
- [Mask ROMs, EPROMs, Special-purpose ROMs](https://www.nesdev.org/wiki/Mask_ROM_pinout)

##### Misc

- [KC5373B-010](https://www.nesdev.org/wiki/KC5373B-010_pinout) (CIC Stun)
- [GMNFC 01](https://www.nesdev.org/wiki/GMNFC_01_pinout)

<!-- /item: hardware__hardware-pinout -->

## ILine-PC

<!-- source: NESdev Wiki:ILine-PC -->
<!-- item: hardware__iline-pc -->

**分類:** ハードウェア・ピンナウト

### 書式

`ILine-PC`

最終編集: 2026-12-09T08:40:37Z rev 24777。出典: https://www.nesdev.org/wiki/ILine-PC

### 説明

The ILine-PC (Iライン-PC) is an unlicensed [FDS expansion port](https://www.nesdev.org/wiki/FDS_expansion_port_pinout) device made by I2 (アイ・ツー). It connects the [Famicom Disk System](https://www.nesdev.org/wiki/Family_Computer_Disk_System) to an NEC PC's Centronics printer port.

Supported software:

- *ILine-Driver* (FDS) and *Tiny Monitor* (PC-88/98) - development kit (can be used in conjunction with the [Souseiki Fammy](https://www.nesdev.org/wiki/Souseiki_Fammy))
- *Kodakara-kun* - disk file copier?

#### Interface

The ILine-PC connects the FDS RAM adapter and PC sides with entirely passive wiring.

```
Signal directions: -> = $4033 read, <- = $4026 write

Centronics 36    FDS expansion port
-------------    ------------------
 /STROBE   1  ->  3  EXT5
 DATA0     2  ->  8  EXT0
 DATA1     3  ->  7  EXT1
 DATA2     4  ->  6  EXT2
 DATA3     5  ->  5  EXT3
 DATA4     6  ->  4  EXT4
 DATA5     7      n/c
 DATA6     8      n/c
 DATA7     9  --  1  +5V
 /ACK     10      n/c
 BUSY     11  <-  2  EXT6
 12-18            n/c
 GND   19-27  --  10  GND
 28-36            n/c
                  9  SOUND (n/c)
```

#### References

- <https://forums.nesdev.org/viewtopic.php?t=25882>

<!-- /item: hardware__iline-pc -->

## INLretro

<!-- source: NESdev Wiki:INLretro -->
<!-- item: hardware__inlretro -->

**分類:** ハードウェア・ピンナウト

### 書式

`INLretro`

最終編集: 2026-04-23T15:41:18Z rev 23768。出典: https://www.nesdev.org/wiki/INLretro

### 説明

［画像: [File:INLretroOriginal.jpg](https://www.nesdev.org/wiki/File:INLretroOriginal.jpg)] INLretro

The INLretro is a multi-consoles cartridge dumper/flasher device created by InfiniteNesLives in 2016.

Since 2018, it replaced the [Kazzo](https://www.nesdev.org/wiki/Kazzo) device.

Since 2021, the project seems to be closed.

#### Hardware (INLretro)

The board includes 6 connectors for various consoles :

- Nintendo NES (72 pins)
- Famicom (60 pins)
- Super Nintendo (SNES) / SFC (62 pins)
- Sega Genesis / MegaDrive (MD) (64 pins)
- Nintendo 64 (N64) (50 pins)
- Gameboy / GameBoyAdvance (GBA) (32 pins)

It works with a [STM32F070RB](https://www.st.com/en/microcontrollers-microprocessors/stm32f070rb.html) microcontroller and a 74HC374 chip.

It needs to be connected to an USB port of a computer (for example), so it can be used without an original console (contrary to [CopyNES](https://www.nesdev.org/wiki/CopyNES)).

[STM32F070RB](https://www.st.com/en/microcontrollers-microprocessors/stm32f070rb.html) microcontroller is an Arm Cortex-M0 32-bit RISC core operating at a 48 MHz frequency with 128 Kbytes of Flash memory that contains the INLretro firmware that can be modified and updated.

#### Software (INLretro-progdump)

INLretro hardware works with the associated software ***INLretro-progdump*** which works on Windows, Linux and Mac.

The official software is available on Gitlab : <https://gitlab.com/InfiniteNesLives/INL-retro-progdump>

It uses LUA scripts for dumping or flashing cartridges.

For now, it supports essentially :

- FAMICOM and Nintendo NES cartridges
- SNES/SFC HiROM et LoROM cartridges

The explanations in the following paragraphs are based on the Linux version.

#### Compilation/Installation and Execution

Commands to execute in a terminal :

- ***Dependencies installation :***

```
   sudo apt-get install libusb-1.0-0-dev
```

- ***INLretro compilation / installation :***

```
   mkdir INLretro
   cd INLretro
   git clone https://gitlab.com/InfiniteNesLives/INL-retro-progdump.git
   cd INL-retro-progdump/host
   make unix
```

***Note :*** Compilation warnings can be ignored.

- ***Execution :***

```
   su
   ./inlretro -c NES -s scripts/inlretro2.lua -m nrom -x 256 -y 128 -d dumpfile.nes
```

***Note :*** For Windows, the executable is already compiled in the ***INL-retro-progdump-master/host*** directory, and the syntax is "***inlretro.exe***" in replacement of "***./inlretro***"

#### Usage

Syntax :

```
 ./inlretro -c [CONSOLE] -s scripts/inlretro2.lua -m [DUMP_SCRIPT] -x [PRG_SIZE_IN_KB] -y [CHR_SIZE_IN_KB] -d dumpfile.nes
 ./inlretro -c [CONSOLE] -s scripts/inlretro2.lua -m [DUMP_SCRIPT] -x [PRG_SIZE_IN_KB] -y [CHR_SIZE_IN_KB] -p flashfile.nes
```

| Parameter | Description |
|---|---|
| ***[CONSOLE]*** | This argument can be : NES, GBA, N64, GENESIS "***NES***" is used for NES or FAMICOM cartridges |
| ***[DUMP_SCRIPT]*** | For NES console, this argument can be : action53, bnrom, cdream, cninja, cnrom, dualport, easynsf, fme7, mapper30, mmc1, mmc3, mmc4, mmc5, nrom, unrom or another mapper that can be added in ***INL-retro-progdump-master/host/scripts/nes*** directory, and in the ***mappers*** variable in the ***nes_exec()*** function of ***INL-retro-progdump-master/host/scripts/inlretro2.lua*** |
| ***[PRG_SIZE_IN_KB]*** | The size of the PRG in KBytes |
| ***[CHR_SIZE_IN_KB]*** | The size of the CHR in KBytes |
| ***-d dumpfile.nes*** | For dumping the cartridge in the file ***dumpfile.nes*** |
| ***-p flashfile.nes*** | For flashing the file ***flashfile.nes*** in the cartridge |

**Example :**

```
 ./inlretro -c NES -s scripts/inlretro2.lua -m mmc3 -x 256 -y 128 -d SuperMarioBros3.nes
```

This command permits to dump the cartridge "***Super Mario Bros 3***" which is ***MMC3*** mapper and have ***256*** Kb of PRG and ***128*** Kb of CHR.

#### INLretro scripts

INLretro-progdump uses LUA scripts to dump or flash cartridges.

LUA scripts for NES or FAMICOM cartridges are in the directory : **INL-retro-progdump-master/host/scripts/nes**

The LUA syntax is heavier and more complex than the Anago syntax, but it offers additional capabilities. An INLretro script can be 7 times larger or more than an Anago script for the same mapper.

##### Add and run a new LUA dumping script

Basically, a LUA dumping script has the structure :

| mapperXXXX.lua |
|---|
| local mapperXXXX = {} local function create_header( file, prgKB, chrKB ) end local function init_mapper( debug ) end local function dump_prgrom( file, rom_size_KB, debug ) end local function dump_chrrom( file, rom_size_KB, debug ) end local function process( process_opts, console_opts ) end mapperXXXX.process = process return mapperXXXX |

***XXXX*** is the mapper's number.

The name of the dumping script needs to be identical than the local variable inside : ***mapperXXXX***.lua

**Warning :** Using lowercase letters and numbers for the variable and the filename works fine, but using capital letters isn't possible because the program is case-insensitive.

For adding a script, there is 2 steps :

1. Save the new script with .lua extension in the directory **INL-retro-progdump-master/host/scripts/nes**
2. Add the new script name in the **mappers** variable of **nes_exec()** function in the main application logic script **INL-retro-progdump-master/host/scripts/inlretro2.lua** :

```
 [...]
 function nes_exec(process_opts, console_opts)
     [...]
     local mappers = {
         action53_tsop = require "scripts.nes.action53_tsop",
         action53 = require "scripts.nes.action53",
         bnrom = require "scripts.nes.bnrom",
         [...],
         mapperXXXX = require "scripts.nes.mapperXXXX"
     }
 [...]
```

The new script can be run in command-line with :

```
 ./inlretro -c NES -s scripts/inlretro2.lua -m mapperXXXX -x 256 -y 128 -d dumpfile.nes
```

##### Content of a LUA script

Contrary to Anago, the names of the functions in the LUA scripts are not defined in the INLretro 's software code (except the *process()* function) but in the LUA script itself, so the functions can be named freely. But for convention and lisibility of scripts, it's better to use the same as those existant.

A basic LUA dumping script contains 5 functions.

Several mappers may have additional functions like *dump_wram()*, but this is uncommon.

For a basic LUA flashing script, replace *dump_prgrom()* and *dump_chrrom()* functions by the 2 functions :

```
   local function flash_prgrom(file, rom_size_KB, debug)
   ...
   end
   local function flash_chrrom(file, rom_size_KB, debug)
   ...
   end
```

A complete LUA script contains both dumping and flashing functions.

- ***Function create_header()***

This function writes the header in the dump file. The common content is something like :

```
 local function create_header( file, prgKB, chrKB )
     nes.write_header( file, prgKB, chrKB, mapperNumber, mirroring )
 end
```

| ***file*** ***prgKB*** ***chrKB*** | No modification needed on these parameters that are transmitted by the command-line. |
|---|---|
| ***mapperNumber*** | The number of the mapper to write in the header of the dump file. The value type is Integer. |
| ***mirroring*** | If mirroring=***"VERT"***, mirroring is set to vertical in the header of the dump file. Else (for example : ***"HORZ"***), mirroring is set to horizontal in the header of the dump file. The value type is String. |

**Example :**

```
 local function create_header( file, prgKB, chrKB )
     nes.write_header( file, prgKB, chrKB, 58, "VERT")
 end
```

In this example, the mapper is set to ***58*** and the mirroring to ***vertical*** in the header of the dump file.

- ***Function init_mapper()***

This function is only used for mappers that need to be initialized like MMC1, FME7 or others.

In many cases, this function is empty.

- ***Function dump_prgrom()***

This function contains the method for dumping PRG rom. Basically, for a cartridge whose PRG banks are ***16Kb*** and dump formula is ***0x8000 | i*** (i : iteration counter), this function can be :

```
 local function dump_prgrom( file, rom_size_KB, debug )
     --PRG-ROM dump 16KB at a time
     local KB_per_read = 16
     local num_reads = rom_size_KB / KB_per_read
     local read_count = 0
     local addr_base = 0x80	-- $8000
     
     print("CPU dump :")
     while ( read_count < num_reads )
     do
         if debug then print( "dump PRG part ", read_count, " of ", num_reads) end
         
         --optional one-second pause to reduce stress on the chips--      
         local time=os.clock()+1
         while time>os.clock()
         do
         end
     
         local addrpart = 0x8000 | read_count
         local datapart = 0
     
         dict.nes("NES_CPU_WR", addrpart , datapart)
         dump.dumptofile( file, KB_per_read, addr_base, "NESCPU_PAGE", false )
     
         read_count = read_count + 1
     end
 end
```

***Main functions used :***

*1) function nes(opcode, addrpart , datapart)*

| ***opcode*** | Value can be ***"NES_CPU_WR"*** , ***"NES_PPU_WR"*** , ***"M2_LOW_WR"*** , ***"M2_HIGH_WR"*** , ***"NES_CPU_RD"*** , ***"NES_PPU_RD"*** ... All possible values of opcode are in ***INL-retro-progdump-master/shared/shared_dict_nes.h*** The value type is String. |
|---|---|
| ***addrpart*** | Formula depending of the base address for the dump and the iteration variable ***read_count*** based on the ***CPU_Ax*** description (x=0 to 15). Example : ***0x8000 \| read_count*** |
| ***datapart*** | Formula depending of the iteration variable ***read_count*** based on the ***CPU_Dx*** description (x=0 to 7). Example : ***read_count*** |

If ***opcode = "NES_CPU_WR"***, this function is equivalent to the Anago function : ***cpu_write(d, addrpart, datapart);***.

*2) function dumptofile(file, sizeKB, map, mem, debug)*

| ***file*** | Output file. |
|---|---|
| ***sizeKB*** | Size of the read in KBytes. |
| ***map*** | Base address where to read datas. Cf Warning below. |
| ***mem*** | Size of the page to read. Value can be : ***NESCPU_PAGE*** , ***NESPPU_PAGE*** , ***NESCPU_4KB*** , ***NESPPU_1KB*** All possible values of mem are in ***INL-retro-progdump-master/shared/shared_dict_buffer.h*** |
| ***debug*** | ***true*** for debug ***false*** for no debug |

This function is equivalent to the Anago function : ***cpu_read(d, address, banksize)*** with ***map*** corresponding to ***address*** and ***sizeKB = banksize / 1024***.

***Warning :***

In a lot of case, if ***address=0x8000*** with Anago, it gives ***map=0x80*** with INLretro.

But for several mappers (MMC1, FME7, ...), ***address=0x8000*** with Anago is traduced by ***map=0x08*** with INLretro.

If the dump file contains only 0xFF bytes, it can be useful to try to replace ***map=0x80*** by ***map=0x08*** for getting datas from the cartridge.

- ***Function dump_chrrom()***

This function contains the method for dumping CHR rom. Basically, for a cartridge whose CHR banks are ***8Kb*** and dump formula is ***0x8000 | i*** (i : iteration counter), this function can be :

```
 local function dump_chrrom( file, rom_size_KB, debug )
     --CHR-ROM dump 8KB at a time
     local KB_per_read = 8
     local num_reads = rom_size_KB / KB_per_read
     local read_count = 0
     local addr_base = 0x00	-- $0000
     
     print("PPU dump :")
     while ( read_count < num_reads )
     do
         if debug then print( "dump CHR part ", read_count, " of ", num_reads) end
         
         --optional one-second pause to reduce stress on the chips--      
         local time=os.clock()+1
         while time>os.clock()
         do
         end
         
         dict.nes("NES_CPU_WR", 0x8000 | read_count , 0)
         dump.dumptofile( file, KB_per_read, addr_base, "NESPPU_PAGE", false )
         
         read_count = read_count + 1
     end
 end
```

- ***Function process()***

This function is the entry point of the script. It's like the ***main*** function in C. Its role is to run the other functions :

```
 local function process(process_opts, console_opts)
     [...]
     init_mapper()
     [...]
     create_header(file, prg_size, chr_size)
     [...]
     dump_prgrom(file, prg_size, false)
     dump_chrrom(file, chr_size, false)
     [...]
 end
```

##### How to convert an Anago script in an INLretro LUA script ?

This table describes differences and correspondences between the two syntaxes : the left part in Anago syntax can be traduced by the right part in INLretro syntax.

| Anago | INLretro |
|---|---|
| Mapper and mirroring in the *board* variable : board <- { ... mappernum = ***194***, ... ... vram_mirrorfind = ***true*** }; Note : vram_mirrorfind = true is vertical mirroring vram_mirrorfind = false is horizontal mirroring | Mapper and mirroring in the *create_header()* function : local function create_header( file, prgKB, chrKB ) nes.write_header( file, prgKB, chrKB, ***194***, "***VERT***") end |
| PRG size and CHR size in the script and in bytes : board <- { ... cpu_romsize = ***262144***, ... ... ppu_romsize = ***131072***, ... }; Note : 262144 bytes = 256 Kbytes 131072 bytes = 128 Kbytes | PRG size and CHR size in the command-line and in Kbytes : ./inlretro -c NES -s scripts/inlretro2.lua -m mmc3 -x ***256*** -y ***128*** -d SuperMarioBros3.nes Note: Commonly used syntax, but it can also be set in the script with : variables *prg_size* and *chr_size* in *process()* function. |
| CPU banksize and PPU banksize in bytes in the *board* variable: board <- { ... cpu_banksize = ***0x4000***, ... ... ppu_banksize = ***0x2000***, ... }; Note : 0x4000 = 16384 bytes = 16 Kbytes 0x2000 = 8192 bytes = 8 Kbytes | CPU banksize and PPU banksize in Kbytes in the *dump_prgrom()* and *dump_chrrom()* functions : ... local function dump_prgrom( file, rom_size_KB, debug ) --PRG-ROM dump ***16KB*** at a time local KB_per_read = ***16*** ... end ... local function dump_chrrom( file, rom_size_KB, debug ) --CHR-ROM dump ***8KB*** at a time local KB_per_read = ***8*** ... end ... |
| Write address and data formula in *cpu_dump()* and *ppu_dump()* functions : ***cpu_write***(d, ***0x8000 \| i***, ***0***); | Write address and data formula in *dump_prgrom()* and *dump_chrrom()* functions : dict.nes("NES_***CPU_WR***", ***0x8000 \| read_count***, ***0***) |
| Read address in *cpu_dump()* and *ppu_dump()* functions : cpu_read(d, ***0x8000***, ***banksize***); | Read address in *dump_prgrom()* and *dump_chrrom()* functions : ... dump.dumptofile( file, ***KB_per_read***, ***0x80***, "NESCPU_PAGE", false ) ... Note : *KB_per_read* corresponds to *banksize* in the Anago script converted in Kbytes *0x80* corresponds to address *0x8000* in the Anago script *NESCPU_PAGE* is commonly used because it gets all the datas in the page |
| Read 2 consecutive 16Kb banks (0x8000 + 0x4000 = 0xc000) : board <- { ... cpu_banksize = ***0x8000***, ... }; ... cpu_read(d, ***0x8000***, 0x4000); cpu_read(d, 0xc000, 0x4000); ... Note : 0x8000 = 32768 bytes = 32 Kbytes 0x4000 = 16384 bytes = 16 Kbytes The 2 *cpu_read()* have to be separated to avoid Anago error : length range must be 0x000000 to 0x004000 | Read 1 x 32Kb bank : ... local KB_per_read = ***32*** ... local addr_base = ***0x80*** -- $8000 ... dump.dumptofile( file, ***KB_per_read***, addr_base, "NESCPU_PAGE", false ) ... Note : With INLretro getting a 32Kb bank doesn't generate any error |

#### Common Errors

##### Plug error

```
   [ERROR] (source/usb_operations.c:159: errno: Resource temporarily unavailable) Could not find INL retro-prog USB device
   open_usb_device went to error
   freeing device list
   deinitializing libusb
   [ERROR] (source/inlprog.c:361: errno: None) Unable to open INL retro-prog usb device handle.
   Fatal error encountered, exiting.
```

**Solution :** The device isn't plugged to the USB port.

##### USB permission error

```
   [ERROR] (source/usb_operations.c:110: errno: Permission denied) Unable to open USB device: Access denied (insufficient permissions)., 
   
   DEVICE FOUND, BUT CAN'T OPEN DEVICE, VERIFY DRIVERS ARE INSTALLED!!!
   open_usb_device went to error
   freeing device list
   deinitializing libusb
   -------------------------------------------------------
   Denied Permission is expected for initial use on Linux.
   See udev-rule-help/Readme.txt in host dir for help gaining permission.
   Try command with sudo for a cheap temporary solution.
   [ERROR] (source/inlprog.c:361: errno: None) Unable to open INL retro-prog usb device handle.
   Fatal error encountered, exiting.
```

**Solution :** This error indicates that the user doesn't have the permission for accessing to USB device.

A simple workaround is to run INLretro in ***root*** mode in a terminal, though this causes dumped ROM files to have root ownership/permissions :

```
   su
   ./inlretro -c NES -s scripts/inlretro2.lua -m nrom -x 256 -y 128 -d dumpfile.nes
```

or :

```
   sudo ./inlretro -c NES -s scripts/inlretro2.lua -m nrom -x 256 -y 128 -d dumpfile.nes
```

The proper solution is to create a [udev](https://wiki.archlinux.org/title/Udev) rule to add the INLretro device to a group with appropriate USB/serial permissions, such as *uucp* on Arch.

##### Mapper error

```
   Successfully found and connected to INL retro-prog
   Device firmware version: 2.3.x 
   firmware app ver request:	3
   UNSUPPORTED MAPPER: 	mapperXXXX
```

**Solution :** This error indicates that the mapper isn't in the list. Go to [Add a script](https://www.nesdev.org/wiki/INLretro#Add_and_run_a_new_LUA_dumping_script) section to add it.

##### 0xFF error

All seem to be correct in the process but the dump file contains only 0xFF bytes.

**Solutions :**

1. Unplug the INLretro dumper from the computer for a while to let it rest. Plug it back in after several minutes.
2. Try to replace ***addr_base = 0x80*** by ***0x08*** in ***dumptofile(file, KB_per_read, addr_base, "NESCPU_PAGE", false)*** function in the dumping script.

#### Related Links

- [Original announcement of INLretro dumper](https://forums.nesdev.org/viewtopic.php?p=202107&hilit=INLretro#p202107)

- [INL's Website for INLretro dumper](https://www.infiniteneslives.com/inlretro.php)

- [Official INLretro-progdump software on Gitlab](https://gitlab.com/InfiniteNesLives/INL-retro-progdump)

<!-- /item: hardware__inlretro -->

## Irem G-101 pinout

<!-- source: NESdev Wiki:Irem G-101 pinout -->
<!-- item: hardware__irem-g-101-pinout -->

**分類:** ハードウェア・ピンナウト

### 書式

`Irem G-101 pinout`

最終編集: 2013-10-07T06:54:00Z rev 6038。出典: https://www.nesdev.org/wiki/Irem_G-101_pinout

### 説明

Irem G-101: 52-pin 0.6" high-density PDIP (canonically [iNES Mapper 032](https://www.nesdev.org/wiki/INES_Mapper_032))

```
                 .--\/--.
          GND -- | 1  52| -- +5V
       (f) M2 -> | 2  51| -> CIRAM A10 (f)
      (f) R/W -> | 3  50| ??
  (f) /ROMSEL -> | 4  49| -> PRG /CE (r)
  (f) PPU A13 -> | 5  48| ??
  (f) PPU RD# -> | 6  47| ??
  (f) CPU A14 -> | 7  46| ??
  (f) CPU A13 -> | 8  45| -> CHR /OE (r)
 (fr) CPU A12 -> | 9  44| ??
  (fr) CPU A2 -> |10  43| -> (always high)
  (fr) CPU A1 -> |11  42| -> (always high)
  (fr) CPU A0 -> |12  41| -> PRG A17 (r)
  (f) PPU A12 -> |13  40| -> PRG A16 (r)
  (f) PPU A11 -> |14  39| -> PRG A15 (r)
  (f) PPU A10 -> |15  38| -> PRG A14 (r)
  (fr) CPU D7 -> |16  37| -> PRG A13 (r)
  (fr) CPU D6 -> |17  36| ??
  (fr) CPU D5 -> |18  35| -> CHR A17 (f)
  (fr) CPU D4 -> |19  34| -> CHR A16 (f)
  (fr) CPU D3 -> |20  33| -> CHR A15 (f)
  (fr) CPU D2 -> |21  32| -> CHR A14 (f)
  (fr) CPU D1 -> |22  31| -> CHR A13 (f)
  (fr) CPU D0 -> |23  30| -> CHR A12 (f)
            ? ?? |24  29| -> CHR A11 (f)
         mode -> |25  28| -> CHR A10 (f)
          GND -- |26  27| -- +5V
                 '------'
```

- mode tied to +5V: PRG banking mode selectable by software
- mode tied to gnd: PRG banking mode fixed to 8+8+16F (as in *Major League*)
- For the game *Major League*, CIRAM A10 is not connected to the G-101, and is instead simply tied to +5V

Reference: <http://w.livedoor.jp/famicomcartridge/d/Irem%20G-101>

<!-- /item: hardware__irem-g-101-pinout -->

## Irem H3001 pinout

<!-- source: NESdev Wiki:Irem H3001 pinout -->
<!-- item: hardware__irem-h3001-pinout -->

**分類:** ハードウェア・ピンナウト

### 書式

`Irem H3001 pinout`

最終編集: 2020-11-05T19:43:29Z rev 6042。出典: https://www.nesdev.org/wiki/Irem_H3001_pinout

### 説明

Irem IF-H3001: 48-pin 0.6" DIP (canonically [mapper 65](https://www.nesdev.org/wiki/INES_Mapper_065))

```
               .--\/--.
        n/c -- |01  48| -> +5V
        n/c -- |02  47| -> CHR A17
    PRG A18 <- |03  46| -> CHR-A16
    PRG A17 <- |04  45| -> CHR-A15
    PRG-A16 <- |05  44| -> CHR-A14
    PRG-A15 <- |06  43| -> CHR-A13
    PRG-A14 <- |07  42| -> CHR-A12
    PRG-A13 <- |08  41| -> CHR-A11
        GND -- |09  40| -> CHR-A10
         M2 -> |10  39| -- GND
    CPU-A14 -> |11  38| -> PRG RAM /CE
    CPU-A13 -> |12  37| -> /IRQ     
    CPU-A12 -> |13  36| -> CIR-A10  
    CPU-R/W -> |14  35| -> CHR-/CE  
CPU-/ROMSEL -> |15  34| -> PRG-/CE 
     CPU-A2 -> |16  33| -> delayed M2
     CPU-A1 -> |17  32| <- PPU-A12  
     CPU-A0 -> |18  31| <- PPU-A11  
    PPU-A13 -> |19  30| <- PPU-A10  
    PPU-/RD -> |20  29| <- CPU-D7  
     CPU-D2 -> |21  28| <- CPU-D6  
     CPU-D1 -> |22  27| <- CPU-D5  
     CPU-D0 -> |23  26| <- CPU-D4  
        GND -- |24  25| <- CPU-D3  
               '------'
```

References: [[1]](http://forums.nesdev.org/viewtopic.php?f=9&t=19778)

<!-- /item: hardware__irem-h3001-pinout -->

## Irem TAM-S1 pinout

<!-- source: NESdev Wiki:Irem TAM-S1 pinout -->
<!-- item: hardware__irem-tam-s1-pinout -->

**分類:** ハードウェア・ピンナウト

### 書式

`Irem TAM-S1 pinout`

最終編集: 2020-02-20T03:31:10Z rev 6044。出典: https://www.nesdev.org/wiki/Irem_TAM-S1_pinout

### 説明

Irem TAM-S1: 28-pin 0.3" PDIP (Canonically [mapper 97](https://www.nesdev.org/wiki/INES_Mapper_097))

```
                     Irem's TAM-S1 IC
                        .---v---.
             PRG A18 <- |01   28| <- CPU A14 (f)
         (r) PRG A16 <- |02   27| -> PRG A17 (r)
         (r) PRG A15 <- |03   26| -> PRG A14 (r)
        (rf) PPU A10 -> |04   25| -> PRG /A17
        (rf) PPU A11 -> |05   24| -> CIRAM A10 (f)
    (Gnd) prgce mode -> |06   23| <- n/c
                 GND -- |07   22| <- n/c
             xor a14 -> |08   21| -- +5V
             (f) R/W -> |09   20| -> PRG /CE (r)
       (Gnd) data in -> |10   19| <- /ROMSEL (f)
            data out <Z |11   18| <- CPU D7 (rf)
         (rf) CPU D0 -> |12   17| <- CPU Dx  (+5v)
         (rf) CPU D1 -> |13   16| <- CPU D4  (Gnd)
         (rf) CPU D2 -> |14   15| <- CPU D3 (rf)
                        '-------'
```

Pins 6, 8, 22, and 23 all permit configuration of how the mapper works, but are inaccessible by default.

When the value latched by pin 17 is low, pin 11 is a copy of pin 10. When high, pin 11 is high-impedance. Together, these three pins could be modified to either extend PRG support to 1MB, or to allow one kind of 1-screen mirroring.

Tying pin 8 low instead yields the more standard UNROM-like memory layout with the fixed bank at higher addresses.

ROM is enabled during writes to the region where the bankswitching register **isn't**, much like the self-flashable versions of [UNROM 512](https://www.nesdev.org/wiki/UNROM_512). The existing game, however, uses mask ROM and so cannot use this functionality.

- Source: [Krzysiobal](https://forums.nesdev.org/viewtopic.php?t=19769)

<!-- /item: hardware__irem-tam-s1-pinout -->

## Jaleco SS 88006 pinout

<!-- source: NESdev Wiki:Jaleco SS 88006 pinout -->
<!-- item: hardware__jaleco-ss-88006-pinout -->

**分類:** ハードウェア・ピンナウト

### 書式

`Jaleco SS 88006 pinout`

最終編集: 2024-11-29T16:08:10Z rev 22246。出典: https://www.nesdev.org/wiki/Jaleco_SS_88006_pinout

### 説明

Jaleco SS 88006: 42-pin 0.6" shrink DIP (Canonically [mapper 18](https://www.nesdev.org/wiki/INES_Mapper_018))

```
                  SS 88006
                 .---\/---.
       (f) M2 -> |01    42| -- VCC
(frw) CPU A12 -> |02    41| -> PRG RAM +CE (w)
  (f) CPU A13 -> |03    40| -> PRG RAM /CE (w) (Also shorted to RAM /OE)
  (f) CPU A14 -> |04    39| -> PRG RAM /WE (w)
  (r) PRG /CE <- |05    38| -> µPD775x /RESET
  (r) PRG A15 <- |06    37| -> µPD775x /START
  (r) PRG A14 <- |07    36| -> CIRAM A10 (f)
  (r) PRG A13 <- |08    35| <- OR B (PPU /RD)
  (r) PRG A16 <- |09    34| -> CHR A17 (r)
  (r) PRG A17 <- |10    33| -> CHR A10 (r)
  (r) PRG A18 <- |11    32| -> CHR A16 (r)
 (frw) CPU A1 -> |12    31| -> CHR A11 (r)
 (frw) CPU A0 -> |13    30| -> CHR A13 (r)
 (frw) CPU D0 -> |14    29| -> CHR A12 (r)
 (frw) CPU D1 -> |15    28| -> CHR A14 (r)
 (frw) CPU D2 -> |16    27| -> CHR A15 (r)
 (frw) CPU D3 -> |17    26| -> OR Y (unused)
      (f) R/W -> |18    25| <- OR A (PPU A13)
  (f) /ROMSEL -> |19    24| <- PPU A12 (f)
     (f) /IRQ <- |20    23| <- PPU A11 (f)
          GND -- |21    22| <- PPU A10 (f)
                 '--------'
```

The integral OR gate on pin 26, intended for use with a 28-pin 128KiB CHR-ROM, seems to be too slow. [[1]](https://forums.nesdev.org/viewtopic.php?p=246719#p246719) To support a 28-pin 128KiB CHR-ROM, some PCBs include an external [7432](https://www.nesdev.org/wiki/7432).

The associated ADPCM IC is wired as:

```
           µPD7755/6C
                __  __
(I4) PRG D6 -> |01\/18| <- PRG D5 (I3)
(I5) PRG D7 -> |02  17| <- PRG D4 (I2)
   (I6) GND -> |03  16| <- PRG D3 (I1)
   (I7) GND -> |04  15| <- PRG D2 (I0)
(volume) R2 -> |05  14| <- /START
  sound out <- |06  13| <- /CS (Always connected to GND)
     (BUSY) <- |07  12| <- X1
     /RESET -> |08  11| -> X2
        GND -- |09  10| -- VCC
               '------'
```

For games that use the ADPCM IC, it's wired as:

```
                150                (µPD775X.6)
      +5V------/\/\/------+------- AVO
                          |
From 2A03------/\/\/------+------- To RF
(Cart.45)       330                (Cart.46)

                 1K
      +5V------/\/\/------ REF (µPD775X.7)
```

Most PCBs (JF-24, -25, -29, and -37 without RAM; JF-27 and -40 with RAM and without ADPCM) have jumpers to configure operation:

- 0 ohm through-hole jumpers on the component side:
  - J1 connects CHR ROM /CE = pin 20 of 28 = pin 22 of 32 to PPU A13.
  - J2 connects the same pin to the output of the OR gate.

- Cut-and-solder jumpers on the solder side:
  - J3 connects SS 88006 pin 19 to card edge /ROMSEL
  - J4 connects the same pin to the delayed copy of the same signal generated by the 7432.
  - J5 connects SS 88006 pin 1 to card edge M2
  - J6 connects the same pin to the delayed copy of the same signal generated by the 7432.

JF-23 does not have any jumpers; it is always wired as though J2, J3, and J5 were shorted.

No PCBs have been seen with J4 or J6 enabled, not even on boards that could support it.

Jaleco's 32-pin CHR ROMs are neither a JEDEC-standard pinout, nor the same as Nintendo's proprietary 32-pin CHR ROMs. Like Nintendo, pin 24 remained A16, and pin 2 became PPU /RD. However, on JF-29, JF-37, and JF-40, A17 is instead on pin 30, and other PCBs don't have a trace for A17 at all.

Source: [[2]](https://forums.nesdev.org/viewtopic.php?t=19727)

<!-- /item: hardware__jaleco-ss-88006-pinout -->

## KC5373B-010 pinout

<!-- source: NESdev Wiki:KC5373B-010 pinout -->
<!-- item: hardware__kc5373b-010-pinout -->

**分類:** ハードウェア・ピンナウト

### 書式

`KC5373B-010 pinout`

最終編集: 2023-02-17T03:23:30Z rev 20425。出典: https://www.nesdev.org/wiki/KC5373B-010_pinout

### 説明

```
              .--v--.
CIC-TO-PAK -> |01 16| (*)
    PPU-A0 -> |02 15| --[C]-> CIC-TO-MB
       VCC -- |03 14| <- \___ one of those pins connects to CIC-CLK
       VCC -- |04 13| <- /
       GND -- |05 12| -- VCC
          +-- |06 11| --+
          +-- |07 10| --+
          +-- |08 09| --+
          |   '-----'   |
          +-------------+--[charge pump] -> CIC-RST
```

```
*Pin 16 is either tied to pin 15 or left floating, depending on the board
```

This chip was found in many NES NTDEC games and acted like CIC stun [[1]](https://forums.nesdev.org/viewtopic.php?p=246918#p246918), [[2]](https://forums.nesdev.org/viewtopic.php?p=204138#p204138)

It's exact behviour is unknown, but PPU-A0 is probably a source of high frequency signal, whose current is amplified and available on pins 6-11. Next, going through charge pump, a negative voltage of around -4V is produced which disables NES' internal CIC.

The role of other signals (CIC-TO-PAK, CIC-TO-MB, CIC-CLK) is open question.

<!-- /item: hardware__kc5373b-010-pinout -->

## KS-201 pinout

<!-- source: NESdev Wiki:KS-201 pinout -->
<!-- item: hardware__ks-201-pinout -->

**分類:** ハードウェア・ピンナウト

### 書式

`KS-201 pinout`

最終編集: 2020-09-28T20:53:01Z rev 6142。出典: https://www.nesdev.org/wiki/KS-201_pinout

### 説明

National Semiconductor KS-201: 28-pin DIP (Canonically [NES 2.0 Mapper 554](https://www.nesdev.org/wiki/NES_2.0_Mapper_554))

```
           .-\_/-.
 CPU M2 -> |01 28| -- +5V              
 CPU A1 -> |02 27| -> PRG A13
 CPU A2 -> |03 26| -> PRG A14
 CPU A3 -> |04 25| -> PRG A15
 CPU A4 -> |05 24| -> PRG A16
 CPU A5 -> |06 23| -> CHR A13
 CPU A6 -> |07 22| -> CHR A14
 CPU A7 -> |08 21| -> CHR A15
 CPU A8 -> |09 20| -> CHR A16
 CPU A9 -> |10 19| -> PRG /CE
CPU A10 -> |11 18| <- unknown input (VCC)
CPU A11 -> |12 17| <- CPU /ROMSEL
CPU A12 -> |13 16| <- CPU A14
    GND -- |14 15| <- CPU A13
           '-----'
```

This was also used on [NES 2.0 Mapper 312](https://www.nesdev.org/wiki/NES_2.0_Mapper_312):

```
           .-\_/-.
 CPU M2 -> |01 28| -- +5V              
 CPU A1 -> |02 27| -> PRG /A14
 CPU A2 -> |03 26| -> PRG A15
 CPU A3 -> |04 25| -> PRG A16
 CPU A4 -> |05 24| -> n/c
 CPU A5 -> |06 23| -> n/c
 CPU A6 -> |07 22| -> n/c
 CPU A7 -> |08 21| -> n/c
 CPU A8 -> |09 20| -> n/c
 CPU A9 -> |10 19| -> n/c
CPU A10 -> |11 18| <- unknown input (VCC)
CPU A11 -> |12 17| <- CPU /A14
    n/c -> |13 16| <- CPU /ROMSEL
    GND -- |14 15| <- CPU A13
           '-----'
```

<!-- /item: hardware__ks-201-pinout -->

## Kazzo

<!-- source: NESdev Wiki:Kazzo -->
<!-- item: hardware__kazzo -->

**分類:** ハードウェア・ピンナウト

### 書式

`Kazzo`

最終編集: 2026-04-25T11:52:41Z rev 23775。出典: https://www.nesdev.org/wiki/Kazzo

### 説明

［画像: [File:KazzoPrototype.jpg](https://www.nesdev.org/wiki/File:KazzoPrototype.jpg)] Kazzo - Initial prototype (2011)

［画像: [File:KazzoOriginalVersion3.0.jpg](https://www.nesdev.org/wiki/File:KazzoOriginalVersion3.0.jpg)] Kazzo revision 3.0 (2011)

［画像: [File:KazzoLast.jpg](https://www.nesdev.org/wiki/File:KazzoLast.jpg)] Kazzo - Last version

［画像: [File:KazzoAliexpress.jpg](https://www.nesdev.org/wiki/File:KazzoAliexpress.jpg)] Kazzo copy from Aliexpress

［画像: [File:AdapterNEStoFAMICOM.jpg](https://www.nesdev.org/wiki/File:AdapterNEStoFAMICOM.jpg)] Adapter Nintendo NES 72 pins female to FAMICOM 60 pins male

［画像: [File:KazzoAndAdapter.jpg](https://www.nesdev.org/wiki/File:KazzoAndAdapter.jpg)] Kazzo with adapter Nintendo NES 72 pins female to FAMICOM 60 pins male

The **Kazzo** is a Famicom/NES cartridge dumper/flasher device made by Naruko before 2009.

It is still available on marketplaces, and used to be sold by InfiniteNesLives.

The Anago software is used to operate the device.

In 2018, InfiniteNesLives created the [INLretro](https://www.nesdev.org/wiki/INLretro) dumper/flasher to address the Kazzo's limitations.

#### Hardware (Kazzo)

The first version of Kazzo is a simple dumper composed of 3 logical chips : ATMEGA164 + 2 x 74HC175 , and only one FAMICOM connector. It needs to be connected to an USB port of a computer (for example), so it can be used without an original console (contrary to [CopyNES](https://www.nesdev.org/wiki/CopyNES)). The next version added a Nintendo NES connector.

It allows to dump :

- FAMICOM cartridges
- Nintendo NES cartridges (by using an adapter Nintendo NES / FAMICOM for the first version or copies versions)

Even if the project is closed, several copies of the original Kazzo PCB can be found on MarketPlaces, like Aliexpress. Usually, these copies are built with logical chips like ATMEGA16 + 74HC574, or others. They have either an USB-B port or an USB-C port for connecting to the computer.

These copies work like the original Kazzo dumper, so they can be used with Anago to dump the content of a cartridge, or to flash a blank cartridge.

For the first version or copies versions, dumping a Nintendo NES cartridge requires :

- 1 Kazzo dumper
- 1 adapter Nintendo NES 72 pins female to FAMICOM 60 pins male

#### Software (Anago)

Kazzo dumper works with the Anago software, which is the result of the Unagi project. This software was initially built for Windows, but a portage has been created for Linux. It works in command-line.

AnagoWx is a graphical software for Kazzo dumper under Windows.

Two different versions of Anago using two different syntaxes for scripts exist :

- *Version 0.6.2 (mainline)* :

```
   https://github.com/sharkpp/unagi_kazzo
   https://github.com/sharkpp/unagi_client
```

- *Version 0.6.0l (legacy)* :

```
   https://github.com/zerkerX/anago
```

Scripts syntax differences between the two versions :

| Anago 0.6.2 mainline | Anago 0.6.0l legacy |
|---|---|
| cpu_rom = {size_base = 0x8000, size_max = 0x8000, banksize = 0x4000} | cpu_romsize = 0x8000, cpu_banksize = 0x4000 |
| cpu_ram = {size_base = 0x2000, size_max = 0x2000, banksize = 0x2000} | ***No equivalence*** |
| ppu_rom = {size_base = 0x4000, size_max = 0x4000, banksize = 0x2000} | ppu_romsize = 0x4000, ppu_banksize = 0x2000 |
| dofile("file.ai") | ***No include file possible*** |
| local ar = [i, i\|2, i\|4, i\|5]; cpu_write(d, 0x8000, ar); | ***No array possible*** |

The legacy version (0.6.0l) is easy to compile and use but has some limitations and works only on Linux system.

The explanations in the following paragraphs are based on the Anago's legacy version.

#### Compilation/Installation and Execution

These commands work on a Linux Debian 13 system.

Linux Live versions can be run on an USB key or a CD/DVD without any installation on the computer. A Debian Live version can be downloaded at :

<https://cdimage.debian.org/mirror/cdimage/archive/>

Note : Select directories with ***-live*** suffix, and next, the architecture of the processor (amd64, ...).

Example : Common Debian 13 Live version image :

<https://cdimage.debian.org/mirror/cdimage/archive/13.3.0-live/amd64/iso-hybrid/debian-live-13.3.0-amd64-lxde.iso>

##### Anago 0.6.2 mainline

Commands to execute in a terminal :

- ***Dependencies installation :***

```
   sudo apt-get install libsquirrel-dev libusb-dev libwxgtk3.2-dev
```

- ***Anago 0.6.2 compilation / installation :***

```
   mkdir anago-main
   cd anago-main
   git clone https://github.com/sharkpp/unagi_kazzo.git
   git clone https://github.com/sharkpp/unagi_client.git
   mv unagi_kazzo/ kazzo
   cd unagi_client
   mkdir -p SQUIRREL2 && cd SQUIRREL2
   includeDirectory=$(ls -d /usr/include/squirrel*/ | head -n 1)
   libDirectory=$(find /usr/lib* -name "libsquirrel*.so" -print | head -n 1 | sed -e 's/^\(\/[^\/]*\/[^\/]*\)\/.*$/\1\//g')
   ln -s "${includeDirectory}" include
   ln -s "${libDirectory}" lib
   cd ..
   sed -i 's/Werror/Wno-error/g' anago/anago.mk
   libSquirrel=$(find /usr/lib* -name "libsquirrel*.so" -print | head -n 1 | sed -e 's/^\/\([^\/]*\/\)*lib\(.*\)\.so$/\2/g')
   libSqstdlib=$(find /usr/lib* -name "libsqstdlib*.so" -print | head -n 1 | sed -e 's/^\/\([^\/]*\/\)*lib\(.*\)\.so$/\2/g')
   sed -i 's/\-lsquirrel[^ \t\n\r]*/-l'"${libSquirrel}"'/g' anago/anago.mk
   sed -i 's/\-lsqstdlib[^ \t\n\r]*/-l'"${libSqstdlib}"'/g' anago/anago.mk
   sed -i 's/GetPropVal/GetAttribute/g' anago/nescartxml.cpp
   sed -i 's/sq_setprintfunc(v, print_stdout);/sq_setprintfunc(v, print_stdout, NULL);/g' anago/squirrel_wrap.c
   sed -i 's/sq_setprintfunc(v, print_other);/sq_setprintfunc(v, print_other, NULL);/g' anago/squirrel_wrap.c
   cd anago
   make -f Makefile.unix
```

- ***Execution :***

```
   su
   ./anago d nrom.ad dumpfile.nes
```

##### Anago 0.6.0l legacy

Commands to execute in a terminal :

- ***Dependencies installation :***

```
   sudo apt install libsquirrel-dev libncurses-dev libusb-dev cmake
```

- ***Anago 0.6.0l compilation / installation :***

```
   mkdir anago-legacy
   cd anago-legacy
   git clone https://github.com/zerkerX/anago.git
   cd anago
   mkdir build
   cd build
   export CFLAGS="$CFLAGS -fcommon"
   cmake ..
   make
   cp ../scripts/*.nut .
```

- ***Execution :***

```
   su
   ./anago d ../scripts/nrom.ad dumpfile.nes
```

#### Usage

If the Anago executable file is installed in the ***build*** directory, the easy way is to copy the files ***dumpcore.nut***, ***flashcore.nut*** and ***flashdevice.nut*** in the same directory :

```
   cd build
   cp ../scripts/*.nut .
```

Global syntax (for Linux) :

```
 ./anago mode script_file target_file [...]
```

***NB :*** For Windows, the syntax is "***anago.exe***" in replacement of "***./anago***"

##### Dump Mode

Used to create iNES ROM images from carts.

Syntax :

```
 ./anago d?? script_file dump_file mapper
```

| Parameter |  | Description |
|---|---|---|
| ***d??*** | Dumping progress display with ncurses |  |
| ***D??*** | Dumping progress display is same as unagi.exe |  |
| ***d??*** or ***D??*** | If given, the ***??*** portion determines the length of the ROM to dump in multiples of the mapper's configured width for the program ROM portion and character ROM portion respectively. For example, UNROM boards use 128KB PRG ROMs while UOROM boards use 256KB ROMs. A dumper script is provided for UNROM. To dump a UOROM board, use the UNROM script with the d2 option. |  |
| ***?*** | ***2*** | 2 is applicable for unrom.ad, mmc3.ad and mmc5.ad (the first ***?*** is for CPU increase, the second ***?*** is for PPU increase) |
| ***4*** | 4 is applicable for mmc5.ad (the first ***?*** is for CPU increase, the second ***?*** is for PPU increase) |  |
| ***script_file*** | Specifies ***.ad***, ***.ae*** or ***.ag*** file for target cartridge |  |
| ***dump_file*** | Output file, typically ending in ***.nes*** |  |
| ***mapper*** | If given, overrides the mapper number in the output iNES ROM image. This is useful for mapper ASICs that are assigned multiple iNES mapper numbers such as MMC3/6. |  |

***Example 1.1 : Getting an image for UNROM***

```
 ./anago d unrom.ad unrom.nes
```

Anago gets vram mirroring connection from target cartridge.

***Example 1.2 : Getting an image for UOROM***

```
 ./anago d2 unrom.ad unrom.nes
```

UOROM data size is twice that of UNROM. This must be specicifed by hand.

***Example 2 : Getting an image for Metal Slader Glory / ELROM***

```
 ./anago d22 mmc5.ad hal_4j.nes
```

In many cases, it is enough by 2M+2M to dump images for MMC5. MMC5 can manage 8M+8M. Please specify it individually according to capacity.

***Example 3 : Getting an image for Ys III / TKSROM***

```
 ./anago d mmc3.ad vfr_q8_12.nes 118
```

Enter digits on last commandline word to change mapper number for MMC3 variants.

##### Flash Programming Mode

Write to Flash ROM chips on specially prepaired flash carts.

Syntax :

```
 ./anago f?? script_file programming_file prg_chip chr_chip
 ./anago F?? script_file programming_file prg_chip chr_chip
 ./anago a?? script_file programming_file prg_chip chr_chip
```

| Parameter |  | Description |
|---|---|---|
| ***f??*** | Usual mode |  |
| ***F??*** | Validate written memory and abort if there is a discrepancey. |  |
| ***a??*** | Use ***DRIVER_DUMMY*** |  |
| ***f??*** or ***F??*** | If given, the ***??*** portion controls the fill mode for the PRG and CHR Flash ROM chips respectively. If omitted, Fill Mode is assumed. Use ***DRIVER_KAZZO*** |  |
| ***?*** | ***f*** | Fill mode. The entire ROM chip is overwritten, duplicating the PRG or CHR ROM contents as many times as nessecary to fill the chip. This is the slowest option but may be needed under some curcumstances. If unsure, use this mode. In general, if your mapper has an unknonw power-on state or the top address lines of the ROM may float at runtime, always use this mode. |
| ***t*** | Only writes the ROM image once to the top-most portion of the chip. This mode is typically safe for CHR-ROM for any mapper, as the power-on state is immaterial with a proper initialization routine. |  |
| ***b*** | Only writes the ROM image once to the bottom-most portion of the chip. Use with caution, most mapper's power-on states are incompatible with this mode. |  |
| ***e*** | Write nothing for this memory device. This is equivalent to specifiying a dummy device. |  |
| ***script_file*** | Specifies ***.af*** or ***.ag*** file for target cartridge. |  |
| ***programming_file*** | Specifies the input iNES image file. |  |
| ***prg_chip*** ***chr_chip*** | Specifies the Flash ROM chip present for each memory type in the target flash cart. Supported devices are listed in "***flashdevice.nut***" : ***dummy*** , ***W29C020*** , ***W29C040*** , ***W49F002*** , ***EN29F002T*** , ***AM29F040B*** , ***PM29F002T*** , ***MBM29F080A***. "***dummy***" is a special device name that will transfer no data. Use this to avoid overwriting one of the memory chips. |  |

***Example 1.1 : Tranfer 1M+1M image to mmc3 / TLROM***

```
 ./anago f mmc3.af tlrom_1M_1M.nes AM29F040B AM29F040B
```

In this case the board is configured with 4M flash ROMs. The MMC3 can only map 2M of CHR-ROM, so the high address line is assumed to be tied (either high or low). Anago would transfer the PRG portion four times to fill the PRG chip, and the CHR portion two times to fill the CHR chip.

***Example 1.2 : Tranfer 1M+1M image to mmc3 / TLROM***

```
 ./anago ftt mmc3.af tlrom_1M_1M.nes AM29F040B AM29F040B
```

In this example the PRG and CHR ROMs are only written once, this time to the top portion of each chip, in order to save time. The program code will need to be aware of this arrangement and only use the top-most bank numbers.

***Example 1.3 : Tranfer 1M+1M image to mmc3 / TLROM***

```
 ./anago fbt mmc3.af tlrom_1M_1M.nes AM29F040B AM29F040B
```

In this example the PRG ROM is written to the bottom 1M of the PRG ROM chip and the CHR ROM is written to the top 1M of the CHR ROM chip. The origional author remarks that this often works with Konami and Namcot titles.

Incidentally, mmc3 is not compatible with Namcot 109. The 109 board has hard-wired vram mirroring, mmc3 does not. Furthermore Namcot 106 is a fictitious device with well known extra sound. Don't miss 109 and 106.

- Note that the second translator does not fully understand the meaning of the above paragraph.

***Example 2 : Transfer UNROM(1M) image to UOROM***

```
 ./anago ft uorom.af unrom.nes AM29F040B
```

If charcter memory is RAM, charcter device can be skip. Again the program will need to only use the upper bank numbers.

***Example 3 : Transferring only charcter ROM image to mmc1/ SLROM***

```
 ./anago ftt mmc1_slrom.af skrom.nes dummy AM29F040B
 ./anago fet mmc1_slrom.af skrom.nes AM29F040B AM29F040B
```

Both commands result in the same behavior. Choose the one that suits your taste.

***Notes :***

- If the concepts of Top and Bottom transfer are not clear, and their impact and requirements on your software are not obvious, please use the full transfer mode at all times.

- Anago does not have WRAM reading or writing mode at this time. Please use the Unagi utility for this purpose if needed.

#### Anago scripts

Extensions for Anago scripts are :

| ***.ad*** | for dumping scripts (that contain functions : ***cpu_dump()*** and ***ppu_dump()*** (without ***cpu_ram_access()***)) |
|---|---|
| ***.ae*** | for dumping scripts (that contain function : ***cpu_ram_access()***) |
| ***.af*** | for flashing scripts (that contain functions : ***cpu_transfer()*** and ***ppu_transfer()***) |
| ***.ag*** | for both dumping and flashing scripts (that contain functions : ***cpu_dump()***, ***ppu_dump()***, ***cpu_transfer()*** and ***ppu_transfer()***) |
| ***.ai*** | for include scripts (that are called by other scripts with the ***dofile()*** function) |

##### Dumping scripts

An Anago dumping script is mainly composed of 3 parts :

- Initialization variable "***board***" :

```
 board <- {
   mappernum = XXX,
   cpu_romsize = XXX, cpu_banksize = XXX,
   ppu_romsize = XXX, ppu_banksize = XXX,
   ppu_ramfind = false, vram_mirrorfind = false
 };
```

| ***mappernum*** | Mapper number |
|---|---|
| ***cpu_romsize*** | Size of the PRG to dump in bytes. It can be set in decimal, hexadecimal or with the constant "***mega***" (Example : cpu_romsize = 2 * mega) |
| ***cpu_banksize*** | Size of the bank dumped at each iteration |
| ***ppu_romsize*** | Size of the CHR to dump in bytes. It can be set in decimal, hexadecimal or with the constant "***mega***" (Example : ppu_romsize = 2 * mega) |
| ***ppu_banksize*** | Size of the bank dumped at each iteration |
| ***ppu_ramfind*** |  |
| ***vram_mirrorfind*** | Mirroring type (true = vertical mirroring / false = horizontal mirroring) |

- ***cpu_dump()*** function (to dump PRG part) :

```
 function cpu_dump(d, pagesize, banksize)
```

| ***pagesize*** | The number of iteration. The value of this parameter is the result of what has been set in the ***board*** variable : pagesize = cpu_romsize / cpu_banksize |
|---|---|
| ***banksize*** | The value of this parameter is the value set in the ***board*** variable for cpu_banksize |

- ***ppu_dump()*** function (to dump CHR part) :

```
 function ppu_dump(d, pagesize, banksize)
```

| ***pagesize*** | The number of iteration. The value of this parameter is the result of what has been set in the ***board*** variable : pagesize = ppu_romsize / ppu_banksize |
|---|---|
| ***banksize*** | The value of this parameter is the value set in the ***board*** variable for ppu_banksize |

In basic scripts, ***cpu_dump()*** and ***ppu_dump()*** functions contains a loop :

```
 for (local i = 0; i < pagesize; i++) {
   cpu_write(d, addressPart, dataPart);
   cpu_read(d, address, banksize);
 }
```

| ***addressPart*** | Formula depending of the base address for the dump and the iteration variable i (Example : 0x8000 \| i) based on the ***CPU_Ax*** description (x=0 to 15) |
|---|---|
| ***dataPart*** | Formula depending of the iteration variable i based on the ***CPU_Dx*** description (Example : i) (x=0 to 7) |
| ***address*** | Address where to read the bank (Example : 0x8000) |
| ***pagesize*** | Generally, the value of the parameter of the function but it can be different |
| ***banksize*** | Generally, the value of the parameter of the function but it can be different |

##### Flashing scripts

An Anago flashing script is mainly composed of 4 parts :

- Initialization variable "***board***" :

```
 board <- {
   mappernum = XX, vram_mirrorfind = false,
   cpu = {banksize = XXXX, maxsize = XXXXXX},
   ppu = {banksize = XXXX, maxsize = XXXXXX}
 };
```

- ***program_initalize()*** function :

```
 function program_initalize(d, cpu_banksize, ppu_banksize)
```

- ***cpu_transfer()*** function (to flash PRG part) :

```
 function cpu_transfer(d, start, end, cpu_banksize)
```

- ***ppu_transfer()*** function (to flash CHR part) :

```
 function ppu_transfer(d, start, end, ppu_banksize)
```

#### Common Errors

##### Linker error

```
 /usr/bin/ld : CMakeFiles/anago.dir/reader_dummy.c.o:(.data.rel.ro.local+0x0) : définitions multiples de « DRIVER_DUMMY »; CMakeFiles/anago.dir/anago.c.o:(.rodata+0x60) : défini pour la première fois ici
 /usr/bin/ld : CMakeFiles/anago.dir/reader_kazzo.c.o:(.data.rel.ro.local+0x0) : définitions multiples de « DRIVER_KAZZO »; CMakeFiles/anago.dir/anago.c.o:(.rodata+0x0) : défini pour la première fois ici
 collect2: error: ld returned 1 exit status
 make[2]: *** [CMakeFiles/anago.dir/build.make:298 : anago] Erreur 1
 make[1]: *** [CMakeFiles/Makefile2:96 : CMakeFiles/anago.dir/all] Erreur 2
 make: *** [Makefile:171 : all] Erreur 2
```

**Solution :** This error can be solved by adding the ***-fcommon*** option for the ld linker before compilation :

In the Anago root directory (***anago-master/***), run in a terminal :

```
   rm -rf build
   mkdir build
   cd build
   export CFLAGS="$CFLAGS -fcommon"
   cmake ..
   make
   cp ../scripts/*.nut .
```

##### USB permission error

```
 Could not find USB device "kazzo" with vid=0x16c0 pid=0x5dc; code: 1
 reader open error
```

**Solution :** This error indicates that the user doesn't have the permission for accessing to USB device.

A simple workaround is to run Anago in ***root*** mode in a terminal, though this causes dumped ROM files to have root ownership/permissions :

```
   su
   ./anago d ../scripts/nrom.ad dumpfile.nes
```

or :

```
   sudo ./anago d ../scripts/nrom.ad dumpfile.nes
```

The proper solution is to create a [udev](https://wiki.archlinux.org/title/Udev) rule to add the Kazzo device to a group with appropriate USB/serial permissions, such as *uucp* on Arch.

##### Core error

```
 dump core script error
```

**Solution :** The files ***dumpcore.nut*** , ***flashcore.nut*** and ***flashdevice.nut*** must be into the same directory than the Anago executable or into one of the directories :

- ***.***
- ***${HOME}***/.config/anago/
- ***CMAKE_INSTALL_PREFIX***/***SHARE_DIR***

Example : In the Anago build directory (***anago-master/build/***), run in a terminal :

```
   cp ../scripts/*.nut .
   ./anago d ../scripts/nrom.ad dumpfile.nes
```

##### Script Syntax error

```
 AN ERROR HAS OCCURRED [the index 'cpu_romsize' does not exist]
 
 CALLSTACK
 *FUNCTION [dump()] dumpcore.nut line [8]
 
 LOCALS
 [vram] 1
 [increase_ppu] 1
 [increase_cpu] 1
 [mappernum] XXX
 [d] USERPOINTER
 [this] TABLE
```

**Solution :** Rewrite the script with the syntax corresponding to the Anago version program.

For example, if the script syntax was written for the Anago mainline version :

```
 board <- {
     mappernum = XXX,
     cpu_rom = {
       size_base = XXXXXX, size_max = XXXXXX, banksize = 0x4000
     },
     ppu_rom = {
       size_base = YYYYYY, size_max = YYYYYY, banksize = 0x2000
     },
     ppu_ramfind = false, vram_mirrorfind = true
   };
```

The valid syntax for the Anago 0.6.0l legacy version is :

```
 board <- {
     mappernum = XXX,
     cpu_romsize = XXXXXX, cpu_banksize = 0x4000,
     ppu_romsize = YYYYYY, ppu_banksize = 0x2000,
     ppu_ramfind = false, vram_mirrorfind = true
   };
```

#### Related Links

- [INL's announcement of starting selling Kazzo dumpers](https://forums.nesdev.org/viewtopic.php?t=7912)

- [INL's Website for Kazzo dumper](https://infiniteneslives.com/kazzo.php)

- [Original Unagi project](https://web.archive.org/web/20180408011450/https://ja.osdn.net/projects/unagi/wiki/kazzo_intro_en)

- [Official software for Kazzo](https://www.dropbox.com/s/f15d778hoacz0sp/kazzo.zip)

| md5sum kazzo.zip | b4b924d0432fdaa0e13271136d77ef05 |
|---|---|

Anago legacy release (Linux portage of Anago) :

- <https://github.com/zerkerX/anago>
- <https://github.com/hernan43/anago-linux>

| Releases | MD5SUM | Date | Size |
|---|---|---|---|
| [0.6.0l](https://github.com/zerkerX/anago/archive/refs/heads/master.zip) | 0df72848e948fdebe0df4cfcdd82ecad | Mar 30, 2019 | 66462 bytes |

Anago mainline release :

- <https://github.com/sharkpp/unagi_kazzo>
- <https://github.com/sharkpp/unagi_client>

Anago scripts (Github repository for getting and adding Anago scripts) :

- <https://github.com/arantius/anago-scripts>

<!-- /item: hardware__kazzo -->

## Konami QT adapter pinout

<!-- source: NESdev Wiki:Konami QT adapter pinout -->
<!-- item: hardware__konami-qt-adapter-pinout -->

**分類:** ハードウェア・ピンナウト

### 書式

`Konami QT adapter pinout`

最終編集: 2020-02-22T13:00:49Z rev 6159。出典: https://www.nesdev.org/wiki/Konami_QT_adapter_pinout

### 説明

```
                    +-----+
             GND -- |01 21| -- VCC
          CPU A6 -> |02 22| <- CPU A8
         CPU A11 -> |03 23| <- CPU A9
          CPU A4 -> |04 24| <- CPU A5
          CPU A3 -> |05 25| <- CPU A10
          CPU A2 -> |06 26| <> CPU D7
         CPU A12 -> |07 27| <- CPU A7
          CPU D6 <> |08 28| <- CPU R/W
          CPU D5 <> |09 29| <- CPU A1
          CPU D4 <> |10 30| <- CPU A0
             GND -- |11 31| -- GND
          CPU D3 <> |12 32| <> CPU D0
          CPU D2 <> |13 33| <> CPU D1
         PRG A13 -> |14 34| <- PRG A14
         PRG A15 -> |15 35| <- PRG A16
EXT PRG ROM0 /CE -> |16 36| <- PRG A17
EXT PRG ROM1 /CE -> |17 37| <- EXT PRG ROM2 /CE
                  ? |18 38| <- PRG RAM A12
EXT PRG RAM /CE  -- |19 39| ?    
             VCC -- |20 40| -- VCC
                    +-----+
```

**Notes:**

- Pins 1-20 are on label side

**Source:**

- [BBS](http://forums.nesdev.org/viewtopic.php?f=2&t=19237&start=15#p242297)

<!-- /item: hardware__konami-qt-adapter-pinout -->

## LH2833 pinout

<!-- source: NESdev Wiki:LH2833 pinout -->
<!-- item: hardware__lh2833-pinout -->

**分類:** ハードウェア・ピンナウト

### 書式

`LH2833 pinout`

最終編集: 2024-12-02T10:51:16Z rev 22265。出典: https://www.nesdev.org/wiki/LH2833_pinout

### 説明

LH2833: custom DRAM chip 28-pin 0.6" DIP

```
                          .---\/---.
(tied to CPU M2) +CS1? -> | 01  28 | -- +5V
                  /RAS -> | 02  27 | <- +CS2? (tied to CPU A13)
                PRG A0 -> | 03  26 | <- +CS3? (tied to CPU A14)
            PRG A3/A10 -> | 04  25 | <- +CS4? (tied to CPU /ROMSEL)
            PRG A2/A9  -> | 05  24 | <- PRG A4/A11
            PRG A1/A8  -> | 06  23 | <- PRG A5/A12
                CPU A7 -> | 07  22 | <- PRG A6/A13
                /CAS0  -> | 08  21 | <- R/W 
                /CAS1  <- | 09  20 | <- /CS? (tied to GND)
                          | 10  19 | <> CPU D4
                CPU D5 <> | 11  18 | <> CPU D3
                CPU D6 <> | 12  17 | <> CPU D2
                CPU D7 <> | 13  16 | <> CPU D1
                   GND -- | 14  15 | <> CPU D0
                          '--------'

Chip is enabled for $6000-$DFFF, so pins 1, 25, 26, 27 must be
internally used as address inputs to chip enable:

CPU M2 | /ROMSEL | A14 | A13 || Enabled?
   1   |    1    |  1  |  1  ||    Y
   x   |    0    |  0  |  0  ||    Y
   x   |    0    |  0  |  1  ||    Y
   x   |    0    |  1  |  0  ||    Y
```

<!-- /item: hardware__lh2833-pinout -->

## MC-ACC pinout

<!-- source: NESdev Wiki:MC-ACC pinout -->
<!-- item: hardware__mc-acc-pinout -->

**分類:** ハードウェア・ピンナウト

### 書式

`MC-ACC pinout`

最終編集: 2024-03-07T16:05:54Z rev 21653。出典: https://www.nesdev.org/wiki/MC-ACC_pinout

### 説明

[MC-ACC](https://www.nesdev.org/wiki/MMC3#IRQ_Specifics) chip: (40-pin 0.6" DIP)

```
               .--\/--.
        GND ?? |01  40| -- 5V
(r) PRG A16 <- |02  39| -> PRG A18 (r)
(r) PRG A15 <- |03  38| -> PRG A17 (r)
(n) CPU A14 -> |04  37| -> PRG A14 (r)
(n) CPU A13 -> |05  36| -> PRG A13 (r)
        n/c ?? |06  35| <- CPU R/W (n)
        n/c ?? |07  34| <- /ROMSEL (n)
        n/c ?? |08  33| -> PRG /OE (r)
(nr) CPU A0 -> |09  32| <- CPU D7 (nr)
(nr) CPU D0 -> |10  31| <- CPU D6 (nr)
(nr) CPU D1 -> |11  30| <- CPU D5 (nr)
(nr) CPU D2 -> |12  29| <- CPU D4 (nr)
(r) CHR A16 <- |13  28| <- CPU D3 (nr)
(r) CHR A15 <- |14  27| -> CIRAM A10 (n)
(r) CHR A14 <- |15  26| -> CHR A17 (r)
(r) CHR A13 <- |16  25| -> /IRQ (n)
(r) CHR A12 <- |17  24| <- PPU A12 (n)
(r) CHR A11 <- |18  23| <- PPU A11 (n)
(r) CHR A10 <- |19  22| <- PPU A10 (n)
        GND -- |20  21| <- M2 (n)
               '------'

39: confirmed in [1]
24: on the 55741 PCB, deglitched and shaped as MCACCA12IN = AND(PPUA12,AND(AND(AND(PPUA12)))). Kevtris's notes
```

Source: <https://forums.nesdev.org/viewtopic.php?p=16795#p16795>

<!-- /item: hardware__mc-acc-pinout -->

## MK5060 pinout

<!-- source: NESdev Wiki:MK5060 pinout -->
<!-- item: hardware__mk5060-pinout -->

**分類:** ハードウェア・ピンナウト

### 書式

`MK5060 pinout`

最終編集: 2024-08-19T07:47:35Z rev 22020。出典: https://www.nesdev.org/wiki/MK5060_pinout

### 説明

This chip was used at least in Micro Genius IQ-201 (MK5060) [[1]](http://forums.nesdev.org/viewtopic.php?f=9&t=7912&view=next) and an aftermarket mod board for the PC Engine (NEC MK5060-A) [[2]](http://notinmame.blogspot.com/2015/11/pc-engine-core-grafx-pal-rf-to-rgb.html). Its role was to halt the PPU for 3.3 ms at the end of frame (but before the VBLANK). This was achieved by disabling the PPU's primary clock for that time. That way, frame period (NMI frequency) was extended from 16.7 ms (60 Hz) to 20 ms (50 Hz), slowing down the game and audio speed, but keeping PPU/CPU clock ratio and thus saving NTSC compatibility intact.

External components are used to extract from the composite video signal frame and scanline start pulses, which are used to clock the internal counter. At the last render scanline, chip puts PPU into sleep mode, which lasts 3.3ms. MK5060 also watches the PPU/CE line, probably in case if CPU requested to read/write from PPU at the time it is put into sleep, it would be immediately woken up. Additionally, if PPU rendering is disabled during frame, it fools MK5060.

Early Hong Kong Famicoms (HVC-CPU-NPC-18-01) use the MK5060, but later ones (HVC-CPU-NPC-26-01) use a different, Nintendo-branded chip (20-pin N NPC26) that serves a similar purpose.

```
                                       .--\/--.
high during frame sync & back porch ?? |01  24| -- +5V
                               GND  -- |02  23| ?? wired to pin 1
                                NC  ?? |03  22| -- GND
               colorbust shift 240* <- |04  21| <- saturation input?
               colorbust shift 120* <- |05  20| -- +5V
               colorbust shift 0*   <- |06  19| -> \ 21.x MHZ clock  to PPU
        21.x MHz clock from famicom -> |07  18| -> / 
         high during frame sync     <- |08  17| -> 4.43365 MHz clock output
          low during frame sync     <- |09  16| <- 17.7345 MHz clock input
                         PPU /CE    -> |10  15| <- hue input? (?)
                60Hz (H) / 50Hz (L) -> |11  14| <- scanline sync pulse (?)
                                GND -- |12  13| -- +5V
                                       '------'
```

<!-- /item: hardware__mk5060-pinout -->

## Mask ROM pinout

<!-- source: NESdev Wiki:Mask ROM pinout -->
<!-- item: hardware__mask-rom-pinout -->

**分類:** ハードウェア・ピンナウト

### 書式

`Mask ROM pinout`

最終編集: 2025-10-04T15:37:30Z rev 23042。出典: https://www.nesdev.org/wiki/Mask_ROM_pinout

### 説明

#### 8kB / 16kB / 32kB / 64kBytes (28pin) ROMs

Nintendo used by default JEDEC standard compatible pinouts for all their mask ROMs of 64 kBytes and below (but some particular boards might be exceptions !). Names [in brackets] applies when the corresponding address pin is unused. On boards where an adress pin is never used (for example, A15 is never used on [NROM](https://www.nesdev.org/wiki/NROM) boards as the ROM can't be greater than 32k), what is in brackets connects to the unused pin.

```
  27C64/128/256/512 EPROM pinout

              ---_---
 [+5V] A15 - |01   28| - +5V
       A12 - |02   27| - A14 [PGM]
       A7  - |03   26| - A13 [NC]
       A6  - |04   25| - A8
       A5  - |05   24| - A9
       A4  - |06   23| - A11
       A3  - |07   22| - /OE
       A2  - |08   21| - A10
       A1  - |09   20| - /CE
       A0  - |10   19| - D7
       D0  - |11   18| - D6
       D1  - |12   17| - D5
       D2  - |13   16| - D4
       GND - |14   15| - D3
              -------
```

#### 128/256/512 KBytes (28/32pin) ROMs

Nintendo used the standard pinout for (extremely rare) prototype boards intended to take a 27C010/020/040 EPROM. But retail Game Paks made by Nintendo have mask ROMs with a different pinout which is not compatible. This pinout, with reshuffled enable lines and higher address lines, allows a 32-pin hole to take a 28-pin 128 KiB PRG ROM in pin 3 to pin 30.

For games using 256 KiB and larger ROMs, other companies producing Famicom or NES boards used either epoxy blobs or standard EPROM pinout. But games with 128 KiB of PRG were more often in a 28-pin package than not.

On Nintendo's boards where PRG A18 is never used, pin 2 is connected with pin 22.

Nintendo's MMC5 boards use the same pinout for both PRG and CHR ROMs, and even 128 KB PRG ROMs are 32-pin so they can have a VCC pin.

```
        CHR ROM, PRG ROM, and 27C010/020/040/080 EPROM pinouts compared
 
 MMC5    CHR        PRG      EPROM                   EPROM        PRG   CHR   MMC5
                                         ---_---
 A17    A17 [+5V]  A17      [VPP] A19 - |01   32| - +5V
 A18    /OE        A18 [/CE]      A16 - |02   31| - A18 [PGM]    +5V    /CE2   /CE2
                                  A15 - |03   30| - A17 [NC]     +5V    +5V    A19
                                  A12 - |04   29| - A14
                                  A7  - |05   28| - A13
                                  A6  - |06   27| - A8
                                  A5  - |07   26| - A9
                                  A4  - |08   25| - A11
                                  A3  - |09   24| - /OE          A16    A16    A16
                                  A2  - |10   23| - A10
                                  A1  - |11   22| - /CE          /CE    GND    /CE
                                  A0  - |12   21| - D7
                                  D0  - |13   20| - D6
                                  D1  - |14   19| - D5
                                  D2  - |15   18| - D4
                                  GND - |16   17| - D3
                                         -------

PRG and CHR pins are listed only if they differ from EPROM.
```

#### Variants

Here is a list of multiple variants of Nintendo's pinouts above. Only a couple of enable pins typically differs (which are shown in bold).

##### Nintendo RROM CHR ROM pinout - 8 KBytes (28pin)

This particular board is functionally identical to NROM but with a strange CHR pinout :

```
  RROM Non-standard 64-kbit CHR pinout
             ---_---
      A7  - |01   28| - +5V
      A6  - |02   27| - A8
      A5  - |03   26| - A9
      A4  - |04   25| - A12
      A3  - |05   24| - /CE
      +5V - |06   23| - NC
      +5V - |07   22| - /OE
      A2  - |08   21| - A10
      A1  - |09   20| - A11
      A0  - |10   19| - D7
      D0  - |11   18| - D6
      D1  - |12   17| - D5
      D2  - |13   16| - D4
      GND - |14   15| - D3
             -------
```

##### Nintendo SROM CHR ROM pinout - 8 KBytes (24pin)

This particular board is functionally identical to NROM but the CHR uses a 24-pin 8KB ROM with pinout very similar to the 27C32:

```
  SROM  23C62/64 JEDEC-Standard 64-kbit CHR pinout
            ---_---
      A7 - |01   24| - Vcc
      A6 - |02   23| - A8
      A5 - |03   22| - A9
      A4 - |04   21| - A12
      A3 - |05   20| - /OE
      A2 - |06   19| - A10
      A1 - |07   18| - A11
      A0 - |08   17| - D7
      D0 - |09   16| - D6
      D1 - |10   15| - D5
      D2 - |11   14| - D4
     Gnd - |12   13| - D3
            -------
```

With only one output enable, the board synthesizes the signal (/OE = PPU A13 + PPU /RD) using two transistors and a resistor.

##### Nintendo STROM

This board uses three 23C62, 8 KBytes, 24 pin MASK ROMs (two as PRG-ROM and one as CHR-ROM) and a few discrete elements for an address decoder [[1]](https://forums.nesdev.org/viewtopic.php?f=9&t=3447&p=274110#p25434)

##### Nintendo AOROM PRG ROM pinout - 128/256/KBytes (32pin)

Very slight variant of the standard PRG-ROM pinout above, where an additional active high enable line is used to prevent bus conflicts.

```
              ---_---
       A17 - |01   32| - +5V
       /CE - |02   31| - CE (R/W)
       A15 - |03   30| - +5V
       A12 - |04   29| - A14
       A7  - |05   28| - A13
       A6  - |06   27| - A8 
       A5  - |07   26| - A9
       A4  - |08   25| - A11
       A3  - |09   24| - A16
       A2  - |10   23| - A10
       A1  - |11   22| - /CE
       A0  - |12   21| - D7
       D0  - |13   20| - D6
       D1  - |14   19| - D5
       D2  - |15   18| - D4
      GND  - |16   17| - D3
              -------
```

Japanese *After Burner* connects two such 128 kB mask roms in parallel (pin 2 = PPU /RD, pin 22 = SS4-CHR-/CE, pin31 = SS4-CHR-A17), which implies that one of them needs to have pin 31 active low and the other active high. [[2]](https://nescartdb.com/profile/view/3806/after-burner)

#### Signal descriptions

A0-A12 address D0-D7 data /CE, /OE The ROM will output data at address A on pins D only if all its CE (chip enable) and OE (output enable) pins are active (CE active high, /CE active low). /CE is sometimes called /CS (chip select). A memory responds faster to /OE than to /CE but draws less current while /CE is not asserted. PGM, VPP Used only during EPROM programing / erasing process.

See [Cartridge connector](https://www.nesdev.org/wiki/Cartridge_connector) for other signals descriptions.

#### Converting a donor board

To convert a cartridge board to accept EPROM:

1. Compare the pinout of your EPROM to the mask ROM pinout expected by the board.
2. Lift any pins whose signals differ.
3. Solder short wires to the corresponding holes.
4. Solder down the memory or socket with the pins that do not differ.
5. Solder each lifted pin to the hole with the same signal.

#### See also

- [NES EPROM Conversions](http://nesdev.org/NES%20EPROM%20Conversions.txt) by Drk. Instructions on how to modify certain boards to use EPROMs.
- [NES ROM pinouts](http://nesdev.org/NES%20ROM%20Pinouts.txt) by Drk. Covers all PRG, CHR, and RAM chips used in NES cartridges.
- [EPROM pinouts](http://nesdev.org/EPROM%20Pinouts.txt) by Drk.
- [Advanced MMC3 NES Reproduction Tutorial](http://callanbrown.com/index.php/advanced-mmc3-nes-reproduction) by Callan Brown
- [SNROM to SUROM](http://forums.nesdev.org/viewtopic.php?p=171375#p171375) by Ice Man

<!-- /item: hardware__mask-rom-pinout -->

## NES Game Genie IC pinout

<!-- source: NESdev Wiki:NES Game Genie IC pinout -->
<!-- item: hardware__nes-game-genie-ic-pinout -->

**分類:** ハードウェア・ピンナウト

### 書式

`NES Game Genie IC pinout`

最終編集: 2018-02-12T02:35:18Z rev 8439。出典: https://www.nesdev.org/wiki/NES_Game_Genie_IC_pinout

### 説明

See also: [Game Genie](https://www.nesdev.org/wiki/Game_Genie)

```
                  .---\/---.  
    CC PRG /CE <- | 01  48 | <- PPU A13 on NES
 Genie ROM /CE <- | 02  47 | -> CHR A13 on CC
       /ROMSEL -> | 03  46 | <- PPU /RD
       CPU R/W -> | 04  45 | <- PPU  A2
       CPU  A0 -> | 05  44 | <- PPU  A4
       CPU  A1 -> | 06  43 | <- PPU  A5
       CPU  A2 -> | 07  42 | <- PPU  A6
       CPU  A3 -> | 08  41 | <- PPU  A7
       CPU  A4 -> | 09  40 | <> CPU  D0
       CPU  A5 -> | 10  39 | <> CPU  D1
       CPU  A6 -> | 11  38 | <> CPU  D2
           GND -- | 12  37 | <> CPU  D3
       CPU  A7 -> | 13  36 | -- +5V
       CPU  A8 -> | 14  35 | <> CPU  D4
       CPU  A9 -> | 15  34 | <> CPU  D5
       CPU A10 -> | 16  33 | <> CPU  D6
       CPU A11 -> | 17  32 | <> CPU  D7
       CPU A12 -> | 18  31 | -> PPU  D7
       CPU A13 -> | 19  30 | ?? NC
       CPU A14 -> | 20  29 | -> PPU  D6
        /RESET -- | 21  28 | -> PPU  D5
            NC ?? | 22  27 | -> PPU  D4
       PPU  D0 <- | 23  26 | -> PPU  D3
       PPU  D1 <- | 24  25 | -> PPU  D2    
                  '--------'	 
```

Pins 31–35 and 37–40 are connected to the CPU Dx lines via 200-ohm resistors. Their function is to prevent a bus conflict.

CC M2 is pulled low by resistor-diode logic when Genie ROM /CE is low.

/RESET only detects power-on reset, not reset-button reset.

Pin 30 goes to an unpopulated location for a capacitor.

#### References

- [NESDev Forums – *Game Genie tracing/diagramming*](http://forums.nesdev.org/viewtopic.php?t=12777)

<!-- /item: hardware__nes-game-genie-ic-pinout -->

## NES cartridge dimensions

<!-- source: NESdev Wiki:NES cartridge dimensions -->
<!-- item: hardware__nes-cartridge-dimensions -->

**分類:** ハードウェア・ピンナウト

### 書式

`NES cartridge dimensions`

最終編集: 2023-02-11T16:44:00Z rev 20356。出典: https://www.nesdev.org/wiki/NES_cartridge_dimensions

### 説明

This page documents the dimensions of most licensed NES cartridges, including their cartridge shell and their corresponding PCB type. The source files are open-source and available on [Github](https://github.com/Gumball2415/NES-Famicom-Cartridge-Dimensions).

#### NES cartridge shell outline

*TODO: measure and publish dimensions*

#### NES Cartridge PCB Outline

This outline is based on measurements from a NES-EWROM-01 type cartridge PCB, segmented with cutouts of of other cartridge types. These measurements are measured with vernier calipers with 0.05 mm accuracy, Base measurements assume 0.05 mm grid. Note that this outline also details where the soldermask ends for the card edge.

［画像: [File:NES-EWROM-01.svg](https://www.nesdev.org/wiki/File:NES-EWROM-01.svg)] Technical drawing of the outlines of an NES-EWROM-01 type cartridge PCB.

| Dimensions |  |  |
|---|---|---|
| Designator | Dimensions in mm (±0.05 mm) | Description |
| A | 100 | Board width |
| A.1 | 97 | Notched width |
| A.2 | 90 | Notched width |
| A.3 | 93.5 | Card edge width |
| A.4 | 50 | Tab width for cutout 2 |
| A.5 | 50 | Hole center to PCB edge for cutout 4 / 5 |
| A.6 | 44.5 | Hole center to PCB edge for cutout 4 / 5 |
| A.7 | 3 | Hole diameter for cutout 4 / 5 |
| A.8 | 5 | Hole diameter for cutout 4 / 5 |
| A.9 | 3.5 | Notched width |
| B.1 | 25.5 | Board height for cutout 1 |
| B.2 | 40.5 | Board height for cutout 2 |
| B.3 | 44.5 | Board height for cutout 3 |
| B.4 | 65.5 | Board height for cutout 4 |
| B.5 | 95.5 | Board height for cutout 5 |
| B.6 | 14.5 | Card edge depth |
| B.7 | 6 | Notch height |
| B.8 | 2.5 | Notch height |
| B.9 | 9 | Hole center to PCB edge for cutout 4 / 5 |
| B.10 | 18.5 | Hole center to PCB edge for cutout 4 / 5 |
| C | 1.2 | Board thickness |
| D.1 | 6.5 | Card edge base to front soldermask keepout |
| D.2 | 3.5 | Card edge base to back soldermask keepout |
| D.3 | 1.5 | Card edge base to pad top |
| D.4 | 12 | Card edge pad height |
| E.1 | 1 | Card edge to edge pad side |
| E.2 | 3 | Edge pad width |
| E.3 | 0.5 | Distance between pads |
| E.4 | 2 | Pad width |
| E.5 | 2.5 | Pad spacing |

#### Label dimensions

An NES Game Pak label measures roughly 55x97 mm, with the top 7 mm of that in the fold-over. But actual printing will need a bit of extra space for the bleed area. Here's a [template](https://www.nesdev.org/wiki/File:NES_Game_Pak_label_template.png) showing the approximate size of a label for a standard NES cartridge.

acfrazier recommended printing cart labels on Avery 5164, Avery 5264, or Avery 8164 (4x3.33 in) labels.

<!-- /item: hardware__nes-cartridge-dimensions -->

## NTDEC TC-112 pinout

<!-- source: NESdev Wiki:NTDEC TC-112 pinout -->
<!-- item: hardware__ntdec-tc-112-pinout -->

**分類:** ハードウェア・ピンナウト

### 書式

`NTDEC TC-112 pinout`

最終編集: 2021-06-12T17:12:30Z rev 8883。出典: https://www.nesdev.org/wiki/NTDEC_TC-112_pinout

### 説明

NTDEC TC-112: 40-pin 0.6" PDIP. (Canonically [iNES Mapper 193](https://www.nesdev.org/wiki/INES_Mapper_193))

```
                .---\/---.
 (n)      M2 -> |1     40| -- VCC
 (nr) CPU D7 -> |2     39| -> PRG A16  (r)
 (nr) CPU D6 -> |3     38| -> PRG A15  (r)
 (nr) CPU D5 -> |4     37| -> PRG A14  (r)
 (nr) CPU D4 -> |5     36| -> PRG A13  (r)
 (nr) CPU D3 -> |6     35| -> PRG /CE  (r)
 (nr) CPU D2 -> |7     34| -> CHR A17  (r)
 (nr) CPU D1 -> |8     33| -> CHR A16  (r)
 (nr) CPU A1 -> |9     32| -> CHR A15  (r)
 (nr) CPU A0 -> |10    31| -> CHR A14  (r)
 (n) CPU R/W -> |11    30| -> CHR A13  (r)
 (n) CPU /CE -> |12    29| -> CHR A12  (r)
 (n) CPU A14 -> |13    28| -> CHR A11  (r)
 (n) CPU A13 -> |14    27| -> CHR1 /CE (r) = (PPU /RD) or (PPU A13) or (CHR A17)
 (n) PPU A13 -> |15    26| -> CHR2 /CE (r) = (PPU /RD) or (PPU A13) or (not CHR A17)
 (n) PPU A12 -> |16    25| <- CPU D0  (nr)
 (n) PPU A11 -> |17    24| -> /W6005
 (nr)PPU A10 -> |18    23| -> /W6006
  †  PPU /RD -> |19    22| <- CPU A2  (nr)
         GND -- |20    21| -> CIRAM A10 (n)
                `--------'
```

† On one board, connected to a seemingly-needlessly-complicated [7400](https://www.nesdev.org/wiki/7400) circuit. See the [thread on the forum](http://forums.nesdev.org/viewtopic.php?t=7106).

Sources:

- BootGod: <https://forums.nesdev.org/viewtopic.php?p=69275#p69275>
- Krzysiobal: <https://forums.nesdev.org/viewtopic.php?t=19751>

<!-- /item: hardware__ntdec-tc-112-pinout -->

## NTDEC8801 pinout

<!-- source: NESdev Wiki:NTDEC8801 pinout -->
<!-- item: hardware__ntdec8801-pinout -->

**分類:** ハードウェア・ピンナウト

### 書式

`NTDEC8801 pinout`

最終編集: 2020-02-22T13:30:47Z rev 8874。出典: https://www.nesdev.org/wiki/NTDEC8801_pinout

### 説明

```
            .---\/---.
     VCC -- | 01  16 | -- GND
 /WRA000 -> | 02  15 | ?? NC
      NC ?? | 03  14 | ?? NC
  /RESET -> | 04  13 | -> A13
 /WR8000 -> | 05  12 | <- CPU-/ROMSEL
 /WR8000 -> | 06  11 | <- CPU-A13
CNTRESET <- | 07  10 | ?? NC
      NC ?? | 08  09 | -- +5V
            '--------'
             NTDEC8801
```

This chip was used in at least one of SMB2J pirate ports (mapper 40)[[1]](https://forums.nesdev.org/viewtopic.php?f=9&t=17280&start=0#p217200). There exist exactly the same SMB2J port without this chip but with additional 74's IC [[2]](https://forums.nesdev.org/viewtopic.php?f=9&t=19744#p246867), so NTDEC8801 is aggregate the function of:

- flip flop with set/reset: CNTRESET <= 0 when /WRA000=0 else '1' when /WR8000=0
- multiplexer with negation: A13 <= CPU-A13 when CPU-!ROMSEL! = 0 else not CPU-A13
- and something more that is not used (not wired)

<!-- /item: hardware__ntdec8801-pinout -->

## Namcot 108 family pinout

<!-- source: NESdev Wiki:Namcot 108 family pinout -->
<!-- item: hardware__namcot-108-family-pinout -->

**分類:** ハードウェア・ピンナウト

### 書式

`Namcot 108 family pinout`

最終編集: 2025-06-11T09:59:18Z rev 22704。出典: https://www.nesdev.org/wiki/Namcot_108_family_pinout

### 説明

Namcot 108, 109, 118, 119: 28-pin shrink PDIP, also Tengen 337001 or MIMIC-1: 28-pin 0.6" PDIP (Canonically [mapper 206](https://www.nesdev.org/wiki/INES_Mapper_206)).

```
               .--\/--.
(f) CPU A14 -> |01  28| -> PRG A15 (r)
(fr) CPU A0 -> |02  27| -> PRG A14 (r)
(fr) CPU D5 -> |03  26| <- M2 (f)      
(fr) CPU D0 -> |04  25| -> PRG A13 (r)
(fr) CPU D4 -> |05  24| <- CPU A13 (f)
(fr) CPU D1 -> |06  23| -> PRG A16 (r)
        Gnd -- |07  22| -> PRG /CE (r)
(fr) CPU D3 -> |08  21| -- +5V
(fr) CPU D2 -> |09  20| -> CHR A13 (r)
(f) /ROMSEL*-> |10  19| -> CHR A11 (r)
    (f) R/W -> |11  18| -> CHR A10 (r)
(r) CHR A15 <- |12  17| <- PPU A10 (f)
(r) CHR A14 <- |13  16| <- PPU A11 (f)
(r) CHR A12 <- |14  15| <- PPU A12 (f)
               `------'

10: on the Vs. System daughterboards, this is instead CPU /A15
```

No behavioral differences are known between the five different part numbers; [several](http://bootgod.dyndns.org:7777/profile.php?id=3247) [games](http://bootgod.dyndns.org:7777/profile.php?id=3185) were released on the same board with identical code and different mapper ICs.

#### Functional Variations

Many boards (and thus iNES mappers) redefined parts of the pinout for various extensions, mostly to increase the amount of addressable CHR ROM.

###### 3446

[Mapper 76](https://www.nesdev.org/wiki/INES_Mapper_076): Rewires CHR banking to be able to address more total CHR with coarser CHR banks.

```
(fr) CPU D2 -> |09  20| -> CHR A14 (r)
(f) /ROMSEL -> |10  19| -> CHR A12 (r)
    (f) R/W -> |11  18| -> CHR A11 (r)
(r) CHR A16 <- |12  17| <- PPU A11 (f)
(r) CHR A15 <- |13  16| <- PPU A12 (f)
(r) CHR A13 <- |14  15| <- +5V
               `------'

      (f) PPU A10 -> CHR A10 (r)
```

###### 3433, 3443, 3453

Mappers [88](https://www.nesdev.org/wiki/INES_Mapper_088) and [154](https://www.nesdev.org/wiki/INES_Mapper_154) connect (f) PPU A12 -> CHR A16 (r), skipping the mapper IC altogether.

###### 3425

[Mapper 95](https://www.nesdev.org/wiki/INES_Mapper_095): Repurposes CHR A15 to control nametable banking

```
(f) CIRAM A10 <- |12  17| <- PPU A10 (f)
  (r) CHR A14 <- |13  16| <- PPU A11 (f)
  (r) CHR A12 <- |14  15| <- PPU A12 (f)
                 `------'
```

#### Pirate clones

AX-24G, NTDEC8701, NCT1024: 28-pin 0.6" PDIP

```
               .--\/--.                                 .--\/--.           
(r) PRG A13 <- |01  28| <- CPU A14 (f)            M2 -> |01  28| -- +5V    
(r) PRG A14 <- |02  27| <- CPU A13 (f)           R/W -> |02  27| <- RESET  
(r) PRG A16 <- |03  26| <- CPU A0 (fr) MODE/CPU A14* -> |03  26| <- CPU D3*
(r) PRG A15 <- |04  25| -- VCC              CPU A13* -> |04  25| -> CHR A15
(r) CHR A14 <- |05  24| <- /ROMSEL (f)       CPU D1* -> |05  24| -> CHR A14
(r) CHR A11 <- |06  23| -> PRG /OE (r)       CPU D0* -> |06  23| -> CHR A13
(r) CHR A13 <- |07  22| <- M2 (f)            /ROMSEL -> |07  22| -> CHR A12
(r) CHR A12 <- |08  21| <- R/W (f)           CPU D4* -> |08  21| -> CHR A11
(fr) CPU D2 -> |09  20| <- CPU-D0 (fr)        CPU A0 -> |09  20| -> CHR A10
(fr) CPU D3 -> |10  19| <- CPU-D5 (fr)       PRG A16 <- |10  19| <- CPU D5*
(fr) CPU D1 -> |11  18| <- CPU-D4 (fr)       PRG A15 <- |11  18| <- PPU A12
        Gnd -- |12  17| <- PPU-A12 (f)       PRG A14 <- |12  17| <- PPU A11
(r) CHR A15 <- |13  16| <- PPU-A11 (f)       PRG A13 <- |13  16| <- PPU A10
(r) CHR A10 <- |14  15| <- PPU-A10 (f)           GND -- |14  15| <- CPU D2*
               `------'                                 `------'           
       AX-24G, NTDEC8701, AX5604P                        KS 204		

               .-----v----.
     CPU D2 -> | 01    28 | -- VCC
     CPU D1 -> | 02    27 | <- CPU D3
     CPU D0 -> | 03    26 | <- CPU D4
     CPU M2 -> | 04    25 | <- CPU D5
CPU /ROMSEL -> | 05    24 | <- PPU A11
     CPU A0 -> | 06    23 | <- PPU A12
    CPU R/W -> | 07    22 | <- PPU A10
    CHR A10 <- | 08    21 | -> CHR A13
    CHR A11 <- | 09    20 | -> CHR A14
    CHR A12 <- | 10    19 | -> CHR A15
    CHR A13 <- | 11    18 | <- CPU A14
    PRG A13 <- | 12    17 | -> PRG A17
    PRG A14 <- | 13    16 | -> PRG A16
        GND -- | 14    15 | -> PRG A15
               `----------`
                 NCT1024 [1]
```

KS204:

- MODE: If pin 3 is low on a falling edge of RESET, it operates in N108 mode. If it's high, or before the first falling edge of RESET, it operates in VRC2 mode. [[2]](https://forums.nesdev.org/viewtopic.php?p=243166#p243166)
- Pins marked with * change behavior in VRC2 mode

##### Functional variations

###### KS7037

[Mapper 307](https://www.nesdev.org/wiki/NES_2.0_Mapper_307) (UNIF "KS7037"): repurpose CHR banking for nametable control. Moves second switchable bank.

```
             .--\/--.           
       M2 -> |01  28| -- +5V    
      R/W -> |02  27| <- RESET  
  CPU A13 -> |03  26| <- CPU D3
  CPU A14 -> |04  25| -> n/c
   CPU D1 -> |05  24| -> n/c
   CPU D0 -> |06  23| -> n/c
  /ROMSEL -> |07  22| -> n/c
   CPU D4 -> |08  21| -> n/c
   CPU A0 -> |09  20| -> CIRAM A10
 PRG A16* <- |10  19| <- CPU D5
  PRG A15 <- |11  18| <- +5V
  PRG A14 <- |12  17| <- PPU A11
  PRG A13 <- |13  16| <- PPU A10
      GND -- |14  15| <- CPU D2
             `------'           
              KS 204
```

External hardware further modifies the exact memory map.

###### Sachen 3009

Redundant variation of [mapper 133](https://www.nesdev.org/wiki/INES_Mapper_133): obfuscatory GNROM-style banking.

```
               .--\/--.                
        n/c <- |01  28| <- CPU A14 (f) 
        n/c <- |02  27| <- CPU A13 (f) 
        n/c <- |03  26| <- CPU A0 (fr) 
        n/c <- |04  25| -- VCC         
 feedback#1 <- |05  24| <- /ROMSEL (f) 
(r) PRG A15 <- |06  23| -> PRG /OE (r) 
(r) CHR A14 <- |07  22| <- M2 (f)      
(r) CHR A13 <- |08  21| <- R/W (f)     
(fr) CPU D0 -> |09  20| <- CPU D3 (fr) 
(fr) CPU D1 -> |10  19| <- CPU D4 (fr) 
(fr) CPU D2 -> |11  18| <- CPU D5 (fr) 
        Gnd -- |12  17| <- Vcc
 feedback#2 <- |13  16| <- feedback#2
        n/c <- |14  15| <- feedback#1
               `------'                
                AX-24G
```

#### Sources

- AX-24G or NTDEC8701 [[BBS](https://forums.nesdev.org/viewtopic.php?p=210278#p210278)]
- KS 204 [[BBS](http://forums.nesdev.org/viewtopic.php?f=9&t=19251)]

<!-- /item: hardware__namcot-108-family-pinout -->

## Namcot 163 family pinout

<!-- source: NESdev Wiki:Namcot 163 family pinout -->
<!-- item: hardware__namcot-163-family-pinout -->

**分類:** ハードウェア・ピンナウト

### 書式

`Namcot 163 family pinout`

最終編集: 2026-11-17T10:08:20Z rev 24684。出典: https://www.nesdev.org/wiki/Namcot_163_family_pinout

### 説明

The Namcot 129, 160, and 163 seem to have identical pinning. The Namcot 175 and 340 have minor but vital differences.

[Namcot 129, 160, and 163](https://www.nesdev.org/wiki/INES_Mapper_019): 48-pin QFP (canonically [iNES Mapper 019](https://www.nesdev.org/wiki/INES_Mapper_019))

```
                             _____
                            /     \
           (f) SOUND   <-  / 1  48 \ -> CHR A14 (r)
          (r) CHR A13 <-  / 2    47 \ -> CHR A15 (r)
         (r) CHR A12 <-  / 3   O  46 \ -> CHR A16 (r)
        (r) CHR A11 <-  / 4        45 \ -> CHR A17 (r)
      (fr)*CHR A10 <-  / 5          44 \ -> $F000.6,7
              GND --  / 6            43 \ -- +5Vcc
     (r) PRG A18 <-  / 7              42 \ -> CIRAM /CE (f)
    (r) PRG A17 <-  / 8                41 \ -> CHR ROM /CE (r)
   (r) PRG A16 <-  / 9                  40 \ -> WRAM /CE (w)
  (r) PRG A15 <-  / 10                   39 \ +> /IRQ (f)
 (r) PRG A14 <-  / 11        NAMCO        38 \ <- PPU A10 (f)
(r) PRG A13 <-  / 12    129/163/175/340    37 \ <- PPU A11 (f)
               /                               \
               \        Package QFP-48,        /
(fr)  CPU D7 <> \ 13      0.8mm pitch      36 / <- PPU A12 (f)
 (fr)  CPU D6 <> \ 14                     35 / <- PPU A13 (f)
  (fr)  CPU D5 <> \ 15                   34 / <- 1: apply pin 33 to pin 42 as well
   (fr)  CPU D4 <> \ 16                 33 / <- PPU /RD (f) or GND (see below)
    (fr)  CPU D3 <> \ 17               32 / <- /RESET
     (fr)  CPU D2 <> \ 18             31 / -- GND
             +5Vcc -- \ 19           30 / <- M2 (f)
       (fr)  CPU D1 <> \ 20         29 / <- R/W (fw)
        (fr)  CPU D0 <> \ 21       28 / <- /ROMSEL (f)
             /$E000.7 <> \ 22     27 / <- CPU A14 (f)
          (r) PRG /CE  <- \ 23   26 / <- CPU A13 (f)
          (fr) CPU A11  -> \ 24 25 / <- CPU A12 (fr)
                            \     /
                             \   /
                              \ /
                               V

01 Some Namcot 163 games use expansion audio, which uses a common mixing circuit:
           From N163------------------+
           (N163.1)                   |
                        R1            |
           From 2A03---/\/\/---+------+--------To RF
           (Cart.45)           |               (Cart.46)
                              --- C1
                              ---
                               |
                              GND
   R1 appears to be a set of values which may vary in each board (4.7k, 10k, 15k, 22k, 33k).
   C1 may or may not be present in each board. The boards that do have C1 present seem to be a set of values which may vary (1n, 1.6n).
   Note that caps in other games are only noted to be present, with its value not yet measured.

05 also connects to CIRAM A10.
19,32,43 Some boards connect a battery (through a standard diode switch) to this pin to make the waveform memory nonvolatile:
                                            VCC
                                            |E
                           +--330k--------|< PNP
                           |                |C
           GND---3.3VBAT---+--10k---|>|-+   +-- N163 pin 32
                                        |
           VCC----------------------|>|-+--VBB (N163 pins 19 & 43, WRAM pin 28)
   The role of transistor is to cut off the pin 32 from VCC when voltage is below battery level.

22 When register $E000 bit 7 is set, outputs GND; when clear, the state of this pin is reflected to $5800.7 read.
30 Pull-down resistor present on boards with battery for low-power mode.
32 /Reset when low configures the CHR and PRG banking outputs high-impedance and may have other effects
33 Ground this pin if CHR's /OE and /CS lines are separate - see pin 41
34 If this pin is high, pin 33 is applied to the CIRAM /CE output also. Unclear when this would be useful; if pin 33 is PPU /RD it would write-protect CIRAM.
41 pin 33 ORed with internal signal
42 pin 33 ANDed with pin 34, then ORed with internal signal
44 PPU A12, A13, and bits 6 and 7 in register $F000 control this pin. Unclear how to use this.

(r) - this pin connects to the ROM chips
(f) - this pin connects to the Famicom connector
(w) - this pin connects to the WRAM

Internal Vcc Connections:
19 ------- 43
32 --|>|-- 19/43 (0.7V diode drop)
Powering only 19/43 does not allow any digital operation.
```

Namcot 175: 48-pin QFP (canonically [iNES Mapper 210](https://www.nesdev.org/wiki/INES_Mapper_210))

```
01 sound was removed
05 CIRAM A10 is hardwired to PPU A10 or A11 as appropriate
39 does not provide IRQs
42 does not allow for ROM nametables
```

Namcot 340: 48-pin QFP (also [iNES Mapper 210](https://www.nesdev.org/wiki/INES_Mapper_210))

```
 42\ -> ?
  41\ -> ?
   40\ -> CHR /CE (r)
    39\ -> CIRAM A10 (f)
01 sound was also removed.
```

#### References

- [plgDavid's N163 cartridge details related to audio](https://docs.google.com/spreadsheets/d/12qGAqMeQFleSPEIZFlxrPzH3MTRKXEa1LIQPXSFD4tk) - a table which lists values of expansion audio circuit components in most N163 games.

<!-- /item: hardware__namcot-163-family-pinout -->

## Nantettatte!! Baseball pinout

<!-- source: NESdev Wiki:Nantettatte!! Baseball pinout -->
<!-- item: hardware__nantettatte-baseball-pinout -->

**分類:** ハードウェア・ピンナウト

### 書式

`Nantettatte!! Baseball pinout`

最終編集: 2022-08-16T17:31:57Z rev 19684。出典: https://www.nesdev.org/wiki/Nantettatte%21%21_Baseball_pinout

### 説明

```
                        Deck | CART | Deck
                             /------.
                       M2 -> |02  01| -- GND
SS4 PRG /CE | SS4 PRG A17 -> |04  03| <- SS4 WRAM /CE | CPU R/W | $F000.4
                   CPU D3 <> |06  05| <> CPU D2
                   CPU D4 <> |08  07| <> CPU D1
                   CPU D5 <> |10  09| <> CPU D0
                   CPU D6 <> |12  11| <- CPU A0
                   CPU D7 <> |14  13| <- CPU A1
                  CPU A10 -> |16  15| <- CPU A2
              SS4 PRG A16 -> |18  17| <- CPU A3
                  CPU A11 -> |20  19| <- CPU A4
                   CPU A9 -> |22  21| <- CPU A5
                   CPU A8 -> |24  23| <- CPU A6
                  CPU A13 -> |26  25| <- CPU A7
              SS4 PRG A14 -> |28  27| <- CPU A12 
                      +5V -- |30  29| <- SS4 PRG A15 
                             \------' 
                      2x15 pin 0.1" edge connector
              
```

- Pin numbers correspond to the markings on edge connctor
- Even pins are on the label side of external cartridge (02=leftmost)

Source: [[1]](https://nescartdb.com/profile/view/2265/nantettatte-baseball), [[2]](https://na6ko.hatenadiary.jp/entry/20130123/p1)

<!-- /item: hardware__nantettatte-baseball-pinout -->

## Open Source Cartridge Reader

<!-- source: NESdev Wiki:Open Source Cartridge Reader -->
<!-- item: hardware__open-source-cartridge-reader -->

**分類:** ハードウェア・ピンナウト

### 書式

`Open Source Cartridge Reader`

最終編集: 2026-03-13T14:37:16Z rev 23644。出典: https://www.nesdev.org/wiki/Open_Source_Cartridge_Reader

### 説明

［画像: [File:OSCR.jpg](https://www.nesdev.org/wiki/File:OSCR.jpg)] OSCR

Sanni Open Source Cartridge Reader (OSCR) is a multi-consoles cartridge dumper/flasher device appeared in 2022.

It is an easy to build and easy to modify cartridge device, licensed under the GNU General Public License v3.0.

A turnkey version can be found on Marketplaces like Aliexpress, or on the [store](https://www.cartreader.net/).

#### Hardware

The device is a shield for the Arduino Mega that can back up video game cartridges.

Its main purpose is to dump a video game's ROM and save file to an SD card without the need of a computer.

Supported cartridges :

- NES / Famicom / Family Basic
- Super Nintendo / Super Famicom (including SF Memory, Satellaview, Sufami Turbo, and Game Processor RAM Cassettes)
- Nintendo 64 (including Controller Pak, Gameshark, and Xplorer 64)
- Game Boy Color (including GB Memory, Codebreaker, and Gameshark)
- Game Boy Advance
- Sega Mega Drive / Genesis
- Sega Master System

#### Software

Even if the device isn't connected to a computer, it compounds an internal software which allow an automatic mapper configuration.

It works by calculating two CRC32 checksums over 512 bytes of data each found in the PRG ROM of the NES cartridge.

The first at offset 0x8000 and the second at 0xE000 as seen by the Cart Reader with no mapper selected. The Cart Reader calculates checksums of two areas because by default some games have the first bank and some games have the last bank mapped while the other is just random data. The OSCR then compares these checksums to the second number in the nes.txt database.

#### Related Links

- [OSCR's official repository](https://github.com/sanni/cartreader)

- [OSCR's Wiki](https://github.com/sanni/cartreader/wiki)

- [OSCR's store](https://www.cartreader.net/)

<!-- /item: hardware__open-source-cartridge-reader -->

## Open bus behavior

<!-- source: NESdev Wiki:Open bus behavior -->
<!-- item: hardware__open-bus-behavior -->

**分類:** ハードウェア・ピンナウト

### 書式

`Open bus behavior`

最終編集: 2026-05-15T21:55:34Z rev 23814。出典: https://www.nesdev.org/wiki/Open_bus_behavior

### 説明

When the CPU attempts to read from an address which has no devices active, the result is **open bus behavior**. The value that results from a read in such a region is undefined, but on specific hardware predictable results may appear.

Clone versions of the hardware, and flash cartridges like the [PowerPak](https://www.nesdev.org/wiki/PowerPak) or [Everdrive](https://www.nesdev.org/wiki/Everdrive_N8) may differ in their open bus behavior from a standard NES.<sup>[[1]](https://www.nesdev.org/wiki/Open_bus_behavior#cite_note-riding-1)</sup>

This commonly affects:

- The [controller read](https://www.nesdev.org/wiki/Controller_reading#Unconnected_data_lines_and_open_bus) ports at $4016 and $4017.
- Game bugs that read from $4020-7FFF when nothing is mapped in these ranges.
- [CNROM variant](https://www.nesdev.org/wiki/CNROM) games that can unmap PPU CHR memory to use the PPU open bus as a copy protection test.

#### CPU open bus

On a standard NES, reading open bus repeats the last value that was read from the bus before this read. Relevant cases:

- Absolute addressed instructions will read the high byte of the address (the last byte of the operand).
- Indexed addressing uses the high byte of the *base* address read from the instruction's operand; the index register does not yet apply when that value is read.
- Indirect addressing will fetch the high byte of the pointer last. The Y index does not yet apply. See below for an example.
- A [DMC](https://www.nesdev.org/wiki/APU_DMC) DMA may also alter the last value read if it interrupts an instruction.

Open bus can be limited to *part* of a byte. The controller ports ($4016, $4017) affect only bits 4-0. Bits 7-5 repeat the corresponding bits from the previous read, usually 010 from the high byte $40.<sup>[[1]](https://www.nesdev.org/wiki/Open_bus_behavior#cite_note-riding-1)</sup>

Few games rely on CPU open bus behavior. In most cases of commercial games that do, it seems to be unintentional due to a programming error.

A few games read the region $6000-7FFF but have no WRAM present here. This can be a problem for emulators, as the original [iNES](https://www.nesdev.org/wiki/INES) file format had no way to specify a lack of WRAM, leaving the emulator to provide WRAM behavior in that region by default. The [NES 2.0](https://www.nesdev.org/wiki/NES_2.0) format corrects this with a WRAM size field.

Some cartridges seem to have a weak non-deterministic effect on the values read from the open bus regions<sup>[[2]](https://www.nesdev.org/wiki/Open_bus_behavior#cite_note-2)</sup>. Where this has been observed, it seems to have an OR effect, overriding bits of the expected open-bus value (especially D7) as 1 instead of 0, and it tends to have greater frequency near the end of a 256-byte page.

##### Examples

- **Low G Man**: WRAM instead of open bus behavior may cause a crash in Chapter 1 Scene 3B a few seconds into the boss fight music, or graphical glitches when using the boomerang weapon.<sup>[[3]](https://www.nesdev.org/wiki/Open_bus_behavior#cite_note-3)</sup>
- **Battletoads & Double Dragon**: At the end of the first level, reads a values from ~$600X when the Abobo boss finished destroying the wall. A value of $00 read here will crash the game.<sup>[[4]](https://www.nesdev.org/wiki/Open_bus_behavior#cite_note-4)</sup>
- **Captain Planet**, **Dirty Harry**, **Infiltrator**, **Mad Max**, **Paperboy**, **The Last Starfighter**: Games by Mindscape that rely on the controller port being exactly $41 for a button press to be recognized.<sup>[[5]](https://www.nesdev.org/wiki/Open_bus_behavior#cite_note-5)</sup>
- **Castlevania**: Just after the introduction will read a few values from ~$7FFX before the first stage begins. (This is a benign bug: the value read appears to be inconsequential.)

##### Indirect indexed instruction example

This example will illustrate cycle by cycle<sup>[[6]](https://www.nesdev.org/wiki/Open_bus_behavior#cite_note-6)</sup> the values read by the *LDA (indirect), Y* instruction.

**LDA ($04), Y** $05,$04 = $73FA Y = $31

Keep in mind: $73FA + $31 = $742B

| Cycle | Operation | Read address | Value read |
|---|---|---|---|
| 1 | read opcode | PC | $B1 |
| 2 | read operand | PC | $04 |
| 3 | read low byte of indirection | $0004 | $FA |
| 4 | read high byte of indirection | $0005 | $73 |
| 5 | read indirect value before carry correction | $732B | $73 (open bus) |
| 6 | read carry-corrected indirect value | $742B | $73 (open bus) |

Note from this example that the open bus behavior always returns the last value read on the data bus. Note that the last byte read before the open bus is the high byte of the indirection pointer. Even though the address of both subsequent reads are affected by Y, both times the open bus will read back the *last* read value.

#### PPU open bus

The PPU has two data buses: the I/O bus, used to communicate with the CPU, and the video memory bus. Their open bus behavior differs.

Writes to any PPU port, including the nominally read-only status port at $2002, load a value onto the PPU's I/O bus. Reading a value from $2004 or $2007 loads a byte from OAM, video memory, or the palette onto this bus. Reading the PPU's status port loads a value onto bits 7-5 of the bus, leaving the rest unchanged. Reading any PPU port, including write-only ports $2000, $2001, $2003, $2005, $2006, returns the PPU I/O bus's value.<sup>[[1]](https://www.nesdev.org/wiki/Open_bus_behavior#cite_note-riding-1)</sup>

Open bus on the video memory bus behaves differently. Video memory's data bus is multiplexed with the low byte of the address bus on [pins 31 through 38](https://www.nesdev.org/wiki/PPU_pinout). Thus a read from an address with no memory connected will usually return the low byte of the address. This was used as a limited form of copy protection by a few games using [a configuration of CNROM](https://www.nesdev.org/wiki/CNROM).

#### Electrical basis

A data bus behaves as a dynamic latch. Once a low or high voltage is placed on each line of the bus, the capacitance of the long traces that make up the data bus allows it to "float" in place to be read again.

Each memory or I/O circuit has a set of pins for [enables](https://en.wikipedia.org/wiki/Chip_select), or input signals that cause the circuit to take an action when all are in the correct state. For example, a [RAM](https://www.nesdev.org/wiki/6264_static_RAM) may have /CE1, CE2, and /OE. The / means it is active when the input is low (close to ground voltage); otherwise, it is active high (close to power voltage). Normally, the circuit's [three-state outputs](https://en.wikipedia.org/wiki/Three-state_logic) are held in a [high impedance](https://en.wikipedia.org/wiki/high_impedance) (hi-Z) state, effectively disconnected from the data bus. Only when all enables are in the correct state (in this case 0, 1, and 0 respectively) does the circuit output a value as voltages to the data bus, erasing the voltages already there.

A circuit called a decoder generates enable signals based on other signals, especially address signals. The 74LS139 decoder in the Control Deck (U3 in the [Famicom schematic](https://www.nesdev.org/wiki/File:Neswires.jpg)) decodes the cartridge ROM at $8000-$FFFF, primary work RAM at $0000-$1FFF, and PPU I/O at $2000-$3FFF, based on the CPU's clock divider output (M2) and CPU address bits 15-13. The CPU itself decodes reads of $4015 (APU status) and $4016-$4017 (controller read). But no circuit in the Control Deck decodes reads from $4000-$4014 or $4018-$7FFF. Cartridges with WRAM at $6000-$7FFF contain an additional circuit to decode WRAM, whether [by itself](https://www.nesdev.org/wiki/PRG_RAM_circuit) or as part of an [MMC](https://www.nesdev.org/wiki/Mapper). But when the CPU reads an address that no circuit decodes, all it sees on its data inputs is whatever was left to float on the data bus.

#### See also

- [Bus conflict](https://www.nesdev.org/wiki/Bus_conflict)

#### References

1. ↑ <sup>[1.0](https://www.nesdev.org/wiki/Open_bus_behavior#cite_ref-riding_1-0)</sup> <sup>[1.1](https://www.nesdev.org/wiki/Open_bus_behavior#cite_ref-riding_1-1)</sup> <sup>[1.2](https://www.nesdev.org/wiki/Open_bus_behavior#cite_ref-riding_1-2)</sup> [Forum post](https://forums.nesdev.org/viewtopic.php?p=143759#p143759): Riding the open bus
2. [↑](https://www.nesdev.org/wiki/Open_bus_behavior#cite_ref-2) [Forum post](https://forums.nesdev.org/viewtopic.php?p=284555#p284555): *MMC5 exact timings* - An investigation of open-bus areas of several cartridges.
3. [↑](https://www.nesdev.org/wiki/Open_bus_behavior#cite_ref-3) [Forum post](https://forums.nesdev.org/viewtopic.php?f=2&t=13105): Low G Man "plays nice with emulators" patch
4. [↑](https://www.nesdev.org/wiki/Open_bus_behavior#cite_ref-4) [Forum post](https://forums.nesdev.org/viewtopic.php?f=9&t=15222): Battletoads Double Dragon Powerpak Freeze
5. [↑](https://www.nesdev.org/wiki/Open_bus_behavior#cite_ref-5) [Forum post](https://forums.nesdev.org/viewtopic.php?f=9&t=3698): PowerPAK, Games that don't register input
6. [↑](https://www.nesdev.org/wiki/Open_bus_behavior#cite_ref-6) [6502_cpu.txt](http://nesdev.org/6502_cpu.txt): includes cycle by cycle instruction reference

<!-- /item: hardware__open-bus-behavior -->

## PRG RAM circuit

<!-- source: NESdev Wiki:PRG RAM circuit -->
<!-- item: hardware__prg-ram-circuit -->

**分類:** ハードウェア・ピンナウト

### 書式

`PRG RAM circuit`

最終編集: 2026-09-15T07:30:02Z rev 24274。出典: https://www.nesdev.org/wiki/PRG_RAM_circuit

### 説明

The [iNES](https://www.nesdev.org/wiki/INES) format implies 8 KiB of PRG RAM at $6000–$7FFF, which may or may not be battery backed, even for [discrete boards](https://www.nesdev.org/wiki/Category:Discrete_logic_mappers) such as [NROM](https://www.nesdev.org/wiki/NROM) and [UxROM](https://www.nesdev.org/wiki/UxROM) that never actually had RAM there. This inspired some people on the nesdev.org BBS to come up with **circuits to add PRG RAM** to the original boards, so that games relying on it can run on an NES. The primary problem is in producing the enable signals for a [62256](https://www.nesdev.org/wiki/6264_static_RAM#6264_Pinout_(62256_in_parentheses)) or [6264 static RAM](https://www.nesdev.org/wiki/6264_static_RAM) or compatible PSRAM.

On the forum, kyuusaku and Bregalad discussed PRG RAM decoder circuits built from [7400 series parts](https://en.wikipedia.org/wiki/List_of_7400_series_integrated_circuits) to approximate this behavior in an NES cartridge board. The first tries took two chips[[1]](https://forums.nesdev.org/viewtopic.php?p=32389#p32389) or had possible timing problems.[[2]](https://forums.nesdev.org/viewtopic.php?p=32520#p32520)[[3]](https://forums.nesdev.org/viewtopic.php?p=32531#p32531) They settled on the following circuits:

#### Decoding

##### Using 7410

kyuusaku suggested a circuit based on a [74HC10](https://www.nesdev.org/wiki/7410) (triple three-input NAND) stick a pulldown on CE2 to take advantage of Phi2 going high-impedance during reset in order to "offer some write protection".[[4]](https://forums.nesdev.org/viewtopic.php?p=35231#p35231)

```
           ,-------------- ROM /CE
          |   ____
/ROMSEL --+--|    `-.
             |       \
A14 ---------|        )o-- RAM /CE
             |       /
A13 ---------|____,-'

              ____
+5V ------+--|    `-.
          |  |       \
          `--|        )o-- ROM /OE
             |       /
R/W ------+--|____,-'
          |
          `--------------- RAM /WE

Phi2 ---------+----------- RAM CE2
              |
              <
              < "big R"
              <
              |
GND ----------+----------- RAM /OE
```

##### Using 7420

He also suggested a circuit based on a 74HC20 (double 4-input NAND), which appears to be the same one in *Family BASIC*:

Or you could just use a NAND4 to decode any active low memory, also using the /WE priority method. If this is done with a two gate 7420, the second gate could be used to invert r/w to prevent bus conflicts as in the circuit above. This is probably the *final* best way unless you happen to need the extra AND3 from the 7410 and have a positive CE.

The [pinout](https://forums.nesdev.org/viewtopic.php?p=72181#p72181):

- A = Phi2
- B = /ROMSEL
- C = A14
- D = A13
- Y = PRG RAM /CE
- PRG RAM /OE = GND
- PRG RAM /WE = Vcc or R//W, depending on the Family BASIC cart's write-protect switch

Kevin Horton suggested [the same circuit](https://forums.nesdev.org/viewtopic.php?p=76149#p76149).

You could also use the other gate to invert R//W for /OE on the ROM to prevent bus conflicts.

##### Using 74139

If you don't need bus conflict prevention, you can use a [74HC139](https://www.nesdev.org/wiki/74139) (double 2-to-4 decoder), which may be cheaper or have better timing than a 74HC20. This circuit resembles the decoder in Jaleco's discrete mappers ([87](https://www.nesdev.org/wiki/INES_Mapper_087) and [140](https://www.nesdev.org/wiki/INES_Mapper_140)), which uses a 74139 to decode a single mapper register to $6000–$7FFF.

- 1/E = GND
- 1A0 = M2
- 1A1 = A14
- 2/E = 1/Y3
- 2A0 = A13
- 2A1 = /ROMSEL
- PRG RAM /CE = 2/Y3

Proof:

| 1A0 | 1A1 | 1/Y3 | 2A0 | 2A1 | 2/Y3 |
|---|---|---|---|---|---|
| 0 | x | 1 | x | x | 1 |
| 1 | 0 | 1 | x | x | 1 |
| 1 | 1 | 0 | 1 | x | 1 |
| 1 | 1 | 0 | 0 | 1 | 1 |
| 1 | 1 | 0 | 1 | 1 | 0 |

See [further suggestions from kyuusaku](https://forums.nesdev.org/viewtopic.php?p=75739#p75739).

The PlayChoice version of *Mike Tyson's Punch-Out!!* uses an extra IC to add battery-backed RAM. The digits in existing photos are hard to read, but it is believed to be [a 74HC139](https://forums.nesdev.org/viewtopic.php?p=101088#p101088). Its wiring has not been traced.

#### /ROMSEL delay

One thing that can complicate adding PRG RAM to a board is the fact that /ROMSEL and M2, used together to decode $6000–$7FFF, do not change at the same time. /ROMSEL is the logical NAND of M2 and PRG A15. This is accomplished by sending M2 and PRG A15 into a [74LS139](https://www.nesdev.org/wiki/74139) two-to-four line decoder on the NES main board. This introduces a small delay of up to 33 ns between the time M2 rises and the time /ROMSEL falls.

```
$6xxx / $7xxx access:

   M2   . ______/^^^^^^^^^^\___
/ROMSEL . ^^^^^^^^^^^^^^^^^^^^^
A13-A14 . ___/^^^^^^^^^^^^^^^^^

WRAM /CE. ^^^^^^\__________/^^^
```

If this delay is too long it can cause unintentional writes to PRG RAM when writing to mapper registers $E000-$FFFF.

```
$Exxx / $Fxxx access:

   M2   . ______/^^^^^^^^^^\___
/ROMSEL . ^^^^^^^^^\__________/
A13-A14 . ___/^^^^^^^^^^^^^^^^^

WRAM /CE. ^^^^^^\__/^^^^^^^^^^^
                 ^
                 |
      (Invalid enable strobe)
```

This is not a problem for the original cartridge hardware because the RAM chips used to require a /WE (Write Enable) pulse of at least 50ns to 70ns depending on the chip. This means that the spurious /WE signal generated by this delay (max. 33ns) will not be sufficient to trigger a write on the RAM chip. The circuits above give even more headroom as they tie PRG RAM /OE to ground and decode to /CE. The /CE to end of write timing is typically longer than the minimum /WE pulse width.

If your RAMs are faster than these timing specifications, your decoding logic must delay M2 by about 33 ns to match the /ROMSEL delay, as in the 74139-based circuit shown above. In [this post](https://forums.nesdev.org/viewtopic.php?p=176078#p176078), lidnariq suggested adding a resistor and capacitor:

```
card edge M2 --- 1k --- + --- 7420
                        |
                       33pF
                        |
                       GND
```

##### /ROMSEL delay issues

This delay is obtained by decreasing the voltage rise according to R·C. However, digital chips have minimum permissible rising speed, so the rise speed cannot be too slow because it might produce oscillation inside the digital input. Another option might be not to delay M2 but instead filter quick pulses on RAM /CE down by using capacitor connected to ground or a power supply:

```
                     .________________________________________________.
card edge M2 --------| combinatory circuit that outputs               |----+-----| /CE
card edge /ROMSEL ---| 0 when {M2, /ROMSEL, A14, A13} == {1, 1, 1, 1} |    |     |
card edge A14 -------| 1 otherwise                                    |    1nF   |     RAM 
card edge A13 -------|________________________________________________|    |     |_________
                                                                       GND or +5V
```

If you latch data/address on the *falling* edge of M2 of writes to $4020–$7FFF, you don't need to worry about this delay because /ROMSEL still has the correct logic level at this point.

#### Battery backup

Adding battery backup to RAM may be desired for maintaining data while the console is off. Most RAMs have a special low-power data retention mode, which decreases current consumption to few microamps, but the following need to be fulfilled:

- voltage supply in data retention mode "Vret" should be ≥ 2V (the "data retention voltage" in the datasheet)
- with this schematic, the voltage supply must be ≤ ordinary power supply voltage Vcc
- memory must become deselected before supply voltage drops from Vcc to Vret,
- memory must remain deselected for the whole time Vret is supplied.

```
                    D1           ___________
    5V -------------|>|--+      |       RAM
                         |---+--| VCC
    3.3V battery----|>|--+   |  |
                    D2       R1 |
                             |  |
   RAM /CE decoding logic----+--| /CE
                                |___________
```

D1 ensures that the 3.3 V battery only powers the RAM, not the whole cartridge when in standby mode. D2 keeps the 5 V from charging the battery (permissible if the battery is rechargeable). R1 (100k should be enough) ties /CE at high level when power is cut off.

Note that not all diodes are created equal. It is tempting to use Schottky diodes for their lower forward voltage drop. However, Schottky diodes generally have a high reverse leakage current. If D1 is a Schottky, the battery will drive some current backwards through this diode, attempting to power the ROMs and other chips on the cart. Though it isn't much current and it is hard to measure, it is still much more current than normal and the battery's life will be shortened. If D2 is a Schottky, the reverse leakage will attempt to charge the battery from the console's power. For a CR2032, the maximum charging current before damage is 1uA and the leakage may or may not exceed this. So, in general, you shouldn't use Schottky diodes. There are likely to be more exotic solutions or different diodes that are technically superior. Sticking to the ordinary 1N4148/1N914 may be the best advice though, especially if you are interested in maintaining the original spirit of simpler times in your design.

If your RAM /CE decoding logic does not become high impedance in power off mode, the voltage at RAM /CE might drop after power down (for example, the AX5202P DIL40 pirate MMC3 chip seems to have its RAM /CE output at very low resistance with respect to ground when not powered, and the above circuit after power loss makes RAM /CE voltage drop to 1 V which leads to data corruption). To protect against that situation, RAM /CE decoding logic path must become open circuit after powering off. The following transistor is essentially a switch that does the job:

```
                                 D1           ___________
    5V --------------------------|>|--+      |       RAM
                                      |---+--| VCC
    3.3V battery-----------------|>|--+   |  |
                                 D2       R1 |
                                          |  |
    RAM /CE decoding logic--- E   C ------+--| /CE
                              \___/          |___________
                                | B  NPN
    5V -----------------1k------+
```

When no 5V is present or 5V is present but RAM /CE decoding circuit outputs high level, transistor is open. When 5V is present and RAM /CE decoding circuit outputs low level, RAM /CE becomes low.

See also: [Battery circuit schematic](https://forums.nesdev.org/viewtopic.php?p=87107#87107)

#### References

- Loopy pointed out the /ROMSEL delay [here](https://forums.nesdev.org/viewtopic.php?p=70539#p70539).
- Further investigation performed in [this thread](https://forums.nesdev.org/viewtopic.php?t=7618).
- [6264P-12 8Kx8 SRAM Data Sheet](https://www.jameco.com/Jameco/Products/ProdDS/42930.pdf)
- PRG RAM decoding circuitry - problems [[5]](https://forums.nesdev.org/viewtopic.php?f=9&t=15868)

<!-- /item: hardware__prg-ram-circuit -->

## PT8154 pinout

<!-- source: NESdev Wiki:PT8154 pinout -->
<!-- item: hardware__pt8154-pinout -->

**分類:** ハードウェア・ピンナウト

### 書式

`PT8154 pinout`

最終編集: 2025-06-02T12:07:22Z rev 22676。出典: https://www.nesdev.org/wiki/PT8154_pinout

### 説明

PT8154, used on one version of [iNES Mapper 189](https://www.nesdev.org/wiki/INES_Mapper_189), 0.6" DIP-28. MMC3 clone without IRQ, PRG RAM, or PRG banking. Pin order matches MMC3.

```
             .--\/--.
  CHR A10 <- |01  28| -- VCC
  PPU A12 -> |02  27| -> CHR A16
  PPU A11 -> |03  26| -> CHR A11
  PPU A10 -> |04  25| <- CPU D3
  CHR A13 <- |05  24| <- CPU D2
  CHR A14 <- |06  23| <- CPU D4
  CHR A12 <- |07  22| <- CPU D1
CIRAM A10 <- |08  21| <- CPU D5
  CHR A15 <- |09  20| <- CPU D0
  /ROMSEL -> |10  19| <- CPU D6
      R/W -> |11  18| <- CPU A0
  CPU A14 -> |12  17| <- CPU D7
      GND -- |13  16| <- M2
  CPU A13 -> |14  15| -> PRG /CE
             '------'
             PT8154
```

Source: [[1]](http://forums.nesdev.org/viewtopic.php?f=9&t=20419&p=252538#p252538)

<!-- /item: hardware__pt8154-pinout -->

## PT8159 Pinout

<!-- source: NESdev Wiki:PT8159 Pinout -->
<!-- item: hardware__pt8159-pinout -->

**分類:** ハードウェア・ピンナウト

### 書式

`PT8159 Pinout`

最終編集: 2024-10-27T19:33:44Z rev 22159。出典: https://www.nesdev.org/wiki/PT8159_Pinout

### 説明

The PT8159 exists as a Apoxy Blob Present along with the [PT8154](https://www.nesdev.org/wiki/PT8154_pinout) (which generates IRQs and Mappes CHR ROM) in Street Fighter II by Yoko Soft

```
           .--\/--.
PRG A16 <- |01    |
PRG A15 <- |02  19| -- VCC
 CPU D4 -> |03  18| <- PPU A13
 CPU D5 -> |04  17| <- PPU /RD
 CPU D0 -> |05  16| -> CHR /CS
 CPU D1 -> |06  15| <- CPU R/W
 CPU D2 -> |07  14| -- GND
 CPU D3 -> |08  13| <- M2
/ROMSEL -> |09  12| -> CPU A8
CPU A14 -> |10  11| <- CPU A13
           `------'
```

See also:

- <https://forums.nesdev.org/viewtopic.php?t=20419>

<!-- /item: hardware__pt8159-pinout -->

## RP2C33 pinout

<!-- source: NESdev Wiki:RP2C33 pinout -->
<!-- item: hardware__rp2c33-pinout -->

**分類:** ハードウェア・ピンナウト

### 書式

`RP2C33 pinout`

最終編集: 2026-11-19T00:39:08Z rev 24691。出典: https://www.nesdev.org/wiki/RP2C33_pinout

### 説明

[Family Computer Disk System](https://www.nesdev.org/wiki/Family_Computer_Disk_System) ASIC RP2C33 or RP2C33A: 64-pin shrink DIP (FDS files)

```
                 .---\/---.
 (Rf) /ROMSEL -> | 01  64 | -- +5V
 (Rf) CPU A14 -> | 02  63 | <- XTAL2
 (Rf) CPU A13 -> | 03  62 | -> XTAL1
  (f) CPU A12 -> | 04  61 | <- /EnableRAS (gnd)
  (f) CPU A11 -> | 05  60 | -> /RAS (r)
  (f) CPU A10 -> | 06  59 | -> /CAS1 (r)
   (f) CPU A9 -> | 07  58 | -> /CAS0 (r)
   (f) CPU A8 -> | 08  57 | <- R/W (rf)
(r) PRG A6/13 <- | 09  56 | <- M2 (Rf)
(r) PRG A5/12 <- | 10  55 | +> /IRQ (f)
(r) PRG A4/11 <- | 11  54 | -> Audio (f)
(r) PRG A3/10 <- | 12  53 | <- +TestMode (gnd)
 (r) PRG A2/9 <- | 13  52 | +> SER OUT
 (r) PRG A1/8 <- | 14  51 | <- SER IN
   (r) PRG A0 <- | 15  50 | +> $4025W.2 (Disk 0=Write, 1=Read)
  (rf) CPU A7 -> | 16  49 | +> $4025W.1 (Motor 0=Start, 1=Stop)
   (f) CPU A6 -> | 17  48 | +> $4025W.0 (1=Reset transfer timing)
   (f) CPU A5 -> | 18  47 | <- $4032R.2 (1=Write protected)
   (f) CPU A4 -> | 19  46 | <- $4032R.1 (1=Disk not ready)
   (f) CPU A3 -> | 20  45 | <- $4032R.0 (1=Disk missing)
   (f) CPU A2 -> | 21  44 | <+> EXT0
   (f) CPU A1 -> | 22  43 | <+> EXT1
   (f) CPU A0 -> | 23  42 | <+> EXT2
      /CE4100 <- | 24  41 | <+> EXT3
  (rf) CPU D0 <> | 25  40 | <+> EXT4
  (rf) CPU D1 <> | 26  39 | <+> EXT5
  (rf) CPU D2 <> | 27  38 | <+> EXT6
  (rf) CPU D3 <> | 28  37 | <+> EXT7/BATT
  (rf) CPU D4 <> | 29  36 | <- PPU A10 (f)
  (rf) CPU D5 <> | 30  35 | <- PPU A11 (f)
  (rf) CPU D6 <> | 31  34 | -> CIRAM A10 (f)
          GND -- | 32  33 | <> CPU D7 (rf)
                 '--------'
R - connects to LH2833 DRAM in later PCB revisions
r - connects to DRAM (all revisions)
f - connects to Famicom
+ - output is open-drain, requires an external pull-up resistor

Expansion audio mixing circuit schematic:
                             1.2M
                         +---/\/---+
                +        |         |       56K
From RP2C33---||---/\/---+---|>o---+---+---/\/---+
(RP2C33.54)   1u    2M                 |         |
                                 0.1u ---        |
                                      ---        |
                                       |         |            100K
                                      GND        |        +---/\/---+
                                                 |     +  |         |
From 2A03----------------------------------/\/---+---||---+---|>o---+---To RF
(Cart.45)                                  56K      1u              (Cart.46)
```

Notes:

- PRG address bus is multiplexed, as is typical for DRAMs.
- EXT port can be written via $4026 and read via $4033

Setting pin 53 high appears to enable a test mode:

- The clock divided signals of /7 and /12 are replaced with the master clock signal (TODO: M2 or XTAL?)
- Audio is muted (TODO: is this related to $4023.D1?)
- Timer IRQ decrements the upper 8 bits of the counter (i.e. high byte reloaded from $4021 is also decremented on each CPU cycle)
- [DRAM refresh watchdog](https://www.nesdev.org/wiki/Family_Computer_Disk_System#DRAM_Refresh_Watchdog) decrements the upper 6 bits of the 12-bit cycle timer<sup>[[1]](https://www.nesdev.org/wiki/RP2C33_pinout#cite_note-1)</sup> (i.e. decrement by 65 instead of 1 on each CPU cycle)

#### References

Originally transcribed from <https://web.archive.org/web/20140920224500/green.ap.teacup.com/junker/119.html> ([PDF rehosted on forum](https://forums.nesdev.org/viewtopic.php?t=25219))

1. [↑](https://www.nesdev.org/wiki/RP2C33_pinout#cite_ref-1) <https://forums.nesdev.org/viewtopic.php?p=303790#p303790> (note: "increment" description is inaccurate for the 12-bit timer)

<!-- /item: hardware__rp2c33-pinout -->

## SHARP IX0043AE pinout

<!-- source: NESdev Wiki:SHARP IX0043AE pinout -->
<!-- item: hardware__sharp-ix0043ae-pinout -->

**分類:** ハードウェア・ピンナウト

### 書式

`SHARP IX0043AE pinout`

最終編集: 2023-02-13T05:03:31Z rev 20386。出典: https://www.nesdev.org/wiki/SHARP_IX0043AE_pinout

### 説明

SHARP IX0043AE: 16-pin DIP 0.3

```
         .---v---.
EYE2+ <- |01   16| -- +5V
EYE2- <- |02   15| <- /RESET
         |03   14| -> EYE1-
         |04   13| -> EYE1+
         |05   12|
XTAL1 -- |06   11|
XTAL2 -- |07   10|
  GND -- |08   09| -> V+-GEN
         '-------'
```

Source: [krzysiobal on the forums](http://forums.nesdev.org/viewtopic.php?f=9&t=20036)

<!-- /item: hardware__sharp-ix0043ae-pinout -->

## SMD133 (AA6023) pinout

<!-- source: NESdev Wiki:SMD133 (AA6023) pinout -->
<!-- item: hardware__smd133-aa6023-pinout -->

**分類:** ハードウェア・ピンナウト

### 書式

`SMD133 (AA6023) pinout`

最終編集: 2026-11-21T19:07:27Z rev 24703。出典: https://www.nesdev.org/wiki/SMD133_(AA6023)_pinout

### 説明

SMD133 (AA6023B): LQFP-48 0.5mm pitch (canonically [NES 2.0 Mapper 268](https://www.nesdev.org/wiki/NES_2.0_Mapper_268) submapper 2/3)

```
                                            ________
                                PPU A11 -> / 1   48 \ <- PPU A12
                               PPU A10 -> / 2     47 \ <- CPU A12
                                  VCC -- / 3       46 \ -> CHR A10
                                 GND -- / 4         45 \ -> CHR A16
                             CPU A1 -> / 5           44 \ -> CHR A11
(PRG A22, may vary) "PX0" $xxx1.1  <- / 6             43 \ -> $xxx0.5 (CHR A19 in submappers 2/3, varies in others)
                          CHR A13 <- / 7               42 \ -> $xxx0.4 (CHR A18, varies)
                         CHR A14 <- / 8                 41 \ <- CPU D3
                        CHR A12 <- / 9     SMD133        40 \ <- CPU D2
              ("HV") CIRAM A10 <- / 10     (AA6023)       39 \ <- CPU D4
                      CHR A15 <- / 11                      38 \ <- CPU D1
                     CHR A17 <- / 12                        37 \ <- CPU D5
                     PRG A20 <- \ 13                        36 / <- CPU D0
                         /IRQ <- \ 14                      35 / -> $xxx1.2 "PX1" (PRG A21, may vary)
                       /ROMSEL -> \ 15                    34 / <- CPU D6
                        CPU R/W -> \ 16                  33 / <- CPU A0
                         PRG A15 <- \ 17                32 / <- CPU D7
                          PRG A13 <- \ 18              31 / -> PRG RAM /CE ("EXT CSB")
                           CPU A14 -> \ 19            30 / <- M2 ("CK18")
                       K5K7 or K5K6 -> \ 20          29 / -> VFL
                             PRG A16 <- \ 21        28 / -- VDD
                              PRG A14 <- \ 22      27 / -> PRG A19
                               PRG A18 <- \ 23    26 / -> PRG /CE ("POEB")
                                CPU A13 -> \ 24  25 / -> PRG A17
                                            --------
Legend:
->[SMD]<- Input
<-[SMD]-> Output
--[SMD]-- Power
pin 20: 
    low / floating: supervisor registers at $7xxx or $6xxx depending on silicon revision
    high: supervisor registers at $5xxx
```

"VFL" is reportedly a diode from VDD, originally intended for powering 3V flash. (Don't do that, it's not a good enough voltage regulator).

Names in "" are from Mindkids's original documentation.

Source: [[1]](https://aliexpress.com/item/1005004245220736.html)

The AA6023 is also provided as in [DIP-40 package](https://ko.aliexpress.com/item/1005007598009710.html?), mostly compatible with original AX5202P but a few pins got different purpose.

```
               .--\/--.            
         M2 -> |01  40| -- VCC
PRG RAM /CE <- |02  39| <- CPU A1
     CPU D7 -> |03  38| -> PRG /CE
     CPU A0 -> |04  37| -> PRG A17
     CPU D6 -> |05  36| <- CPU A13
     CPU D0 -> |06  35| -> PRG A18
     CPU D5 -> |07  34| -> PRG A14
     CPU D1 -> |08  33| -> PRG A16
     CPU D4 -> |09  32| <- CPU A14
     CPU D2 -> |10  31| -> PRG A13
     CPU D3 -> |11  30| -> PRG A15
    CHR A18 <- |12  29| <- CPU R/W
    CHR A19 <- |13  28| <- /ROMSEL
    CHR A11 <- |14  27| -> /IRQ
    CHR A16 <- |15  26| -> CHR A17
    CHR A10 <- |16  25| -> CHR A15
    PPU A12 -> |17  24| -> CIRAM A10
    PPU A11 -> |18  23| -> CHR A12
    PPU A10 -> |19  22| -> CHR A14
        GND -- |20  21| -> CHR A13
               `------'
            AX5202P-AA6023pin 39 has internal pull-down
```

<!-- /item: hardware__smd133-aa6023-pinout -->

## SP-80 pinout

<!-- source: NESdev Wiki:SP-80 pinout -->
<!-- item: hardware__sp-80-pinout -->

**分類:** ハードウェア・ピンナウト

### 書式

`SP-80 pinout`

最終編集: 2020-10-14T21:05:12Z rev 11100。出典: https://www.nesdev.org/wiki/SP-80_pinout

### 説明

```
                                     _____________
                                    /             \
          PPU A0 <-     PPU A13 <- / 79 80   02 01 \ <> PPU D0      -- GND
         PPU A1 <-     PPU A12 <- / 77 78     04 03 \ <> PPU D1      <> PPU D7
        PPU A2 <-     PPU A11 <- / 75 76       06 05 \ <> PPU D2      <> PPU D6
       PPU A3 <-     PPU A10 <- / 73 74         08 07 \ <> PPU D3      <> PPU D5
         GND --      PPU A9 <- / 71 72           10 09 \ <- CLK         <> PPU D4
     PPU A8 <-      PPU A4 <- / 69 70             12 11 \ -> VIDEO       ?? ?
    PPU A7 <-      PPU A5 <- / 67 68               14 13 \ <- /RESET      -- VCC
 PPU /A13 <-      PPU A6 <- / 65 66                 16 15 \ <- $4017 D0    <- $4016 D2
 PPU /WE <-     PPU /RD <- / 63 64                   18 17 \ <- $4016 D0    <- AMP IN
   /IRQ <-          NC -- / 61 62                     20 19 \ -> $4016 CLK   <- $4017 D1
CPU R/W <-    CPU /RMS <- \ 59 60                     22 21 / -> AUDIO OUT   <- $4017 D2
  CPU A0 <-      CPU D0 <> \ 57 58                   24 23 / <- $4017 D3    <- $4016 D1
   CPU A1 <-      CPU D1 <> \ 55 56                 26 25 / <- $4017 D4    -> OUT0
    CPU A2 <-      CPU D2 <> \ 53 54               28 27 / -> OUT2        -> OUT1
     CPU D3 <>         VCC -- \ 51 52             30 29 / -- GND         -> AMP OUT
      CPU D4 <>      CPU A3 <- \ 49 50           32 31 / -- NC          -> $4017 CLK
       CPU D5 <>      CPU A4 <- \ 47 48         34 32 / -> CPU A11     -> CPU /RAM
        CPU D6 <>      CPU A5 <- \ 45 46       36 35 / -> CPU A10     -> CPU M2
         CPU D7 <>      CPU A6 <- \ 43 44     38 37 / -> CPU A9      -> CPU A12
         CPU A14 <-      CPU A7 <- \ 41 42   40 39 / -> CPU A8      -> CPU A13
                                    \_____________/
```

Applies also to TQFP80 version named 1818P [[1]](http://forums.nesdev.org/viewtopic.php?f=9&t=19805&p=256437#p256507)

Source: [[2]](http://forums.nesdev.org/viewtopic.php?f=9&t=19805)

<!-- /item: hardware__sp-80-pinout -->

## SPCN 2810 pinout

<!-- source: NESdev Wiki:SPCN 2810 pinout -->
<!-- item: hardware__spcn-2810-pinout -->

**分類:** ハードウェア・ピンナウト

### 書式

`SPCN 2810 pinout`

最終編集: 2020-02-09T18:41:10Z rev 11101。出典: https://www.nesdev.org/wiki/SPCN_2810_pinout

### 説明

```
SPCN 2810 (from 8752, DIL28-600)
          .---v--.
 !RESET-> |01  28| +5V
CPU A12-> |02  27| <- CPU A14
CPU A7 -> |03  26| <- CPU A13
CPU A6 -> |04  25| <- CPU A8
CPU A5 -> |05  24| <- CPU R/!W
CPU A4 -> |06  23| -> !IRQ
CPU A3 -> |07  22| <- !ROMSEL
CPU A2 -> |08  21| <- MODE
CPU A1 -> |09  20| -> ROM !CE
CPU A0 -> |10  19| <- M2
CPU D0 -> |11  18| -> PRG A16
CPU D1 -> |12  17| -> PRG A15
CPU D2 -> |13  16| -> PRG A14
   GND    |14  15| -> PRG A13
          '------'
		  
Registers:
                                               mask   power-up
$4022 [.... .BBB] - bank select (for mode 0)  $71ff   3 (when 4120.0 = 0) / 1 (when 4120.0 = 1)
$4120 [.... ...S] - bank swapping             $71ff   0
$4122 [.... ...I] - IRQ off/on                $f1ff   0
$8000 [.... .BBB] - bank select (for mode 1)  $8000   0
		  
MODE - sets the chip to two different modes:

WHen MODE = 0:
| $6000 | $8000 | $a000 | $c000 | $e000 |
    $2      $1     $0    {$4022}    $a      (when $4120.0 = 0)
    $0      $0     $0    {$4022}    $8      (when $4120.0 = 1)
Bank at $c000 is switchable and can be changed by writing to $4022
written value                           : 0 1 2 3 4 5 6 7
bank will be switched to when $4120.0=0 : 4 3 5 3 6 3 7 3
bank will be switched to when $4120.0=1 : 1 1 5 1 4 1 5 1

$4122.0: when 0, irqs are disabled (any pending irq is acknowledged), when 1 - irqs are enabled
When IRQs are enabled, after 4096 rising edges of M2, IRQ is triggered
(if it is not acknowledged, after another 4096 rising edges of M2,
it will be automatically acknowledged)

---------------
When MODE = 1
       
| $6000 |     $8000     |     $c000     |
   OPEN      {$8000}            $7       

Value written at $8000 is directly stored in the register (without any scrabling)
```

References: [[1]](http://forums.nesdev.org/viewtopic.php?f=9&t=17399)

<!-- /item: hardware__spcn-2810-pinout -->

## Sachen 74LS374N pinout

<!-- source: NESdev Wiki:Sachen 74LS374N pinout -->
<!-- item: hardware__sachen-74ls374n-pinout -->

**分類:** ハードウェア・ピンナウト

### 書式

`Sachen 74LS374N pinout`

最終編集: 2019-12-11T21:07:20Z rev 11127。出典: https://www.nesdev.org/wiki/Sachen_74LS374N_pinout

### 説明

Sachen fake-marked “74LS374N”: 20-pin 0.3" DIP or epoxy blob on daughterboard.

```
             .---V---.
     R5.0 <- | 01 20 | -- Vcc
CIRAM A10 <- | 02 19 | <- CPU A8
  PPU A11 -> | 03 18 | <- R/W
     R5.1 <- | 04 17 | <- M2
  CPU A14 -> | 05 16 | <- PPU A10
  CPU  A0 -> | 06 15 | <- /ROMSEL
  CPU  D0 <> | 07 14 | <> CPU  D2
  CPU  D1 <> | 08 13 | -> R6.1
     R2.0 <- | 09 12 | -> R6.0
      GND -- | 10 11 | -> R4.0
             '-------'
```

#### Sachen SA-015 PCB ([INES Mapper 150](https://www.nesdev.org/wiki/INES_Mapper_150))

```
             .---V---.
  PRG A15 <- | 01 20 | -- Vcc
CIRAM A10 <- | 02 19 | <- CPU A8
  PPU A11 -> | 03 18 | <- R/W
  PRG A16 <- | 04 17 | <- M2
  CPU A14 -> | 05 16 | <- PPU A10
  CPU  A0 -> | 06 15 | <- /ROMSEL
  CPU  D0 <> | 07 14 | <> CPU  D2 or Vcc, depending on solder pad setting
  CPU  D1 <> | 08 13 | -> CHR A14
      N/C <- | 09 12 | -> CHR A13
      GND -- | 10 11 | -> CHR A15
             '-------'
```

#### Sachen SA-020A PCB ([INES Mapper 243](https://www.nesdev.org/wiki/INES_Mapper_243))

```
             .---V---.
  PRG A15 <- | 01 20 | -- Vcc
CIRAM A10 <- | 02 19 | <- CPU A8
  PPU A11 -> | 03 18 | <- R/W
  PRG A16 <- | 04 17 | <- M2
  CPU A14 -> | 05 16 | <- PPU A10
  CPU  A0 -> | 06 15 | <- /ROMSEL
  CPU  D0 <> | 07 14 | <> CPU  D2
  CPU  D1 <> | 08 13 | -> CHR A16
  CHR A13 <- | 09 12 | -> CHR A15
      GND -- | 10 11 | -> CHR A14
             '-------'
```

<!-- /item: hardware__sachen-74ls374n-pinout -->

## Sachen SA8259A pinout

<!-- source: NESdev Wiki:Sachen SA8259A pinout -->
<!-- item: hardware__sachen-sa8259a-pinout -->

**分類:** ハードウェア・ピンナウト

### 書式

`Sachen SA8259A pinout`

最終編集: 2026-04-01T08:07:57Z rev 23710。出典: https://www.nesdev.org/wiki/Sachen_SA8259A_pinout

### 説明

[Sachen SA8259A](https://www.nesdev.org/wiki/Sachen_8259): 28-pin 0.6" DIP

Most of Sachen's mapper ICs have names that collide with other well-known ICs, presumably as an initial round of indirection to confuse would-be mass copiers. The 8259A is canonically the original IBM PC's [Programmable Interrupt Controller](https://en.wikipedia.org/wiki/Programmable_Interrupt_Controller).

```
              .---\/---.              
   PRG A15 <- | 01  28 | -- Vcc
 CIRAM A10 <- | 02  27 | -> r42
   PPU A11 -> | 03  26 | <- CPU A8 (+CE)
   PPU A13 -> | 04  25 | -> rX0
   PPU /RD -> | 05  24 | <- R/W
         ? ?? | 06  23 | <- M2
   PRG A16 <- | 07  22 | <- PPU A12
   CPU A14 -> | 08  21 | <- PPU A10
   CPU  A0 -> | 09  20 | <- /ROMSEL
       rX1 <- | 10  19 | -> r41
   CPU  D0 -> | 11  18 | <- CPU D2
   CPU  D1 -> | 12  17 | -> r60
   PRG A17 <- | 13  16 | -> rX2
       GND -- | 14  15 | -> r40
              '--------'
```

The exact connectivity of the pins labelled r?? depends on the corresponding mapper number or name allocated.

| pin \ mapper | [137](https://www.nesdev.org/wiki/INES_Mapper_137) | 138 | 139 | 141 |
|---|---|---|---|---|
| rX0 | CHR A10 | CHR A11 | CHR A13 | CHR A12 |
| rX1 | CHR A11 | CHR A12 | CHR A14 | CHR A13 |
| rX2 | CHR A12 | CHR A13 | CHR A15 | CHR A14 |
| r40 | CHR A14¹ | CHR A14 | CHR A16 | CHR A15 |
| r41 | CHR A14¹ | CHR A15 | CHR A17 | CHR A16 |
| r42 | CHR A14¹ | CHR A16 | CHR A18 | CHR A17 |
| r60 | CHR A13¹ | n/c | n/c | n/c |
| PPU A10 | PPU A11 | PPU A10 |  |  |
| PPU A11 | PPU A10 | PPU A11 |  |  |
| PPU A12 | PPU A11 | PPU A12 |  |  |

¹: r40, r41, r42, and r60 go through a 74LS253 dual 4 to 1 multiplexer and a 74LS257 quad 2 to 1 multiplexer to produce 4x1+4F CHR banking

Reference: Cah4e3 ( <http://cah4e3.shedevr.org.ru/%5Blst%5D-sachen-mappers.txt> )

- [Picture of box, cart, and PCB of *Super Pang II*](https://www.flickr.com/photos/153392699@N08/sets/72157679901951752)

<!-- /item: hardware__sachen-sa8259a-pinout -->

## Sunsoft 1 pinout

<!-- source: NESdev Wiki:Sunsoft 1 pinout -->
<!-- item: hardware__sunsoft-1-pinout -->

**分類:** ハードウェア・ピンナウト

### 書式

`Sunsoft 1 pinout`

最終編集: 2026-09-27T13:59:31Z rev 24321。出典: https://www.nesdev.org/wiki/Sunsoft_1_pinout

### 説明

Sunsoft-1: 16 pin 0.3" PDIP (canonically [mapper 184](https://www.nesdev.org/wiki/INES_Mapper_184))

```
                .---\/---.       
 (f) PPU A12 -> |01    16| -- +5V
      (f) M2 -> |02    15| -> CHR A12 (r)
(fr) /ROMSEL -> |03    14| -> CHR A14 (r)
(fr) CPU A13 -> |04    13| -> CHR A13 (r)
(fr) CPU A14 -> |05    12| <- CPU R/W (f)
 (fr) CPU D5 -> |06    11| <- CPU D0 (fr)
 (fr) CPU D4 -> |07    10| <- CPU D1 (fr)
         GND -- |08    09| <- CPU D2 (fr)
                `--------'
```

NOTE: D6 is NOT connected. Games simply always write to the mapper with D6 set. The wiring for *Fantasy Zone* implies the virtual D6 is treated as though it were connected to +5V always.

Alternative wiring for *Fantasy Zone*:

```
                .---\/---.       
 (f) CPU A14 -> |01    16| -- +5V
      (f) M2 -> |02    15| -> PRG A14 (r)
(fr) /ROMSEL -> |03    14| -> PRG A16 (r)
(fr) CPU A13 -> |04    13| -> PRG A15 (r)
 (f) CPU A14 -> |05    12| <- CPU R/W (f)
         +5V -> |06    11| <- CPU D0 (fr)
         +5V -> |07    10| <- CPU D1 (fr)
         GND -- |08    09| <- CPU D2 (fr)
                `--------'
```

<!-- /item: hardware__sunsoft-1-pinout -->

## Sunsoft 2 pinout

<!-- source: NESdev Wiki:Sunsoft 2 pinout -->
<!-- item: hardware__sunsoft-2-pinout -->

**分類:** ハードウェア・ピンナウト

### 書式

`Sunsoft 2 pinout`

最終編集: 2026-06-07T11:37:13Z rev 23880。出典: https://www.nesdev.org/wiki/Sunsoft_2_pinout

### 説明

Sunsoft-2: 24 pin shrink PDIP (mappers [89](https://www.nesdev.org/wiki/INES_Mapper_089) and [93](https://www.nesdev.org/wiki/INES_Mapper_093))

```
                .---\/---.       
 (r) PRG A15 <- | 01  24 | -- +5V
 (r) PRG A14 <- | 02  23 | <- CPU A14 (f)
 (r) PRG A16 <- | 03  22 | -> OR Y (CHR nCS) (r)
 (fr) CPU D7 -> | 04  21 | -> CHR A16 (r)
 (fr) CPU D6 -> | 05  20 | <- OR B (PPU nRD) (f, r?)
 (fr) CPU D5 -> | 06  19 | -> CHR A13 (r)
 (fr) CPU D4 -> | 07  18 | -> CHR A14 (r)
 (fr) CPU D3 -> | 08  17 | -> CHR A15 (r)
 (fr) CPU D2 -> | 09  16 | <- /ROMSEL (fr)
 (fr) CPU D1 -> | 10  15 | <- CPU RnW (f)
 (fr) CPU D0 -> | 11  14 | <- OR A (PPU A13) (f)
         GND -- | 12  13 | -> CIRAM A10 (f)
                `--------'

22 CHR nCS is the logical OR of PPU nRD and PPU A13, allowing them to use a 28-pin 128kB ROM
19 CHR A13 is connected to CHR RAM's positive chip enable, so games that use CHR RAM must write 1 to it
```

The Sunsoft-2 mapper was found on the [Sunsoft-3](https://www.nesdev.org/wiki/INES_Mapper_089) and [Sunsoft-3R](https://www.nesdev.org/wiki/INES_Mapper_093) boards, which are identical besides the default setting for the 9 configuration jumpers.

The Sunsoft-3R board was by default jumpered for 8kB of CHR RAM; the Sunsoft-3 board for 128kB of CHR ROM.

- J1, J2 - CHR's nWR/A14 input: J1=PPU nWR (support CHR-RAM), J2=SS2 A14 (CHR bank bits are contiguous)
- J3, J4 - SS2's pin 20 input: J3=PPU nRD (support 28 pin 128KiB CHR ROM), J4=ground (support CHR-RAM)
- J5, J6 - CHR's nOE/A16 input: J5=SS2 A16 (support 28 pin 128KiB CHR ROM), J6=PPU nRD (support CHR-RAM)
- J7, J8, J9 - mirroring: J7=horizontal, J8=vertical, J9=mapper-controlled one-screen

This IC could be replaced with a [74377](https://www.nesdev.org/wiki/74377) and a [7432](https://www.nesdev.org/wiki/7432):

```
                       74-377
                  .------\/------.       
  (fr) /ROMSEL -> | /E 01  24 +5 | -- +5V
   (r) CHR A13 <- | Q0 02  23 Q7 | -> CHR A16 (r)
   (fr) CPU D0 -> | D0 03  22 D7 | <- CPU D7 (fr)
   (fr) CPU D1 -> | D1 04  21 D6 | <- CPU D6 (fr)
   (r) CHR A14 <- | Q1 05  20 Q6 | -> Q6
   (r) CHR A15 <- | Q2 06  19 Q5 | -> Q5
   (fr) CPU D2 -> | D2 07  18 D5 | <- CPU D5 (fr)
   (fr) CPU D3 -> | D3 08  17 D4 | <- CPU D4 (fr)
 (f) CIRAM A10 <- | Q3 09  16 Q4 | -> Q4
           GND -- | gn 10  15 CP | <- CPU RnW (f)
                  `--------------'
 
                       74--32
                  .------\/------.       
            Q4 -> | A1 01  24 +5 | -- +5V
   (f) CPU A14 -> | B1 02  23 A4 | <- PPU nRD (f)
   (r) PRG A14 <- | Y1 03  22 B4 | <- PPU A13 (f)
            Q5 -> | A2 04  21 Y4 | -> CHR nCS (r)
   (f) CPU A14 -> | B2 05  20 A3 | <- Q6
   (r) PRG A15 <- | Y2 06  19 B3 | <- CPU A14 (f)
           GND -- | gn 07  18 Y3 | -> PRG A16 (r)
                  `--------------'
```

<!-- /item: hardware__sunsoft-2-pinout -->

## Sunsoft 3 pinout

<!-- source: NESdev Wiki:Sunsoft 3 pinout -->
<!-- item: hardware__sunsoft-3-pinout -->

**分類:** ハードウェア・ピンナウト

### 書式

`Sunsoft 3 pinout`

最終編集: 2026-09-21T08:09:17Z rev 24294。出典: https://www.nesdev.org/wiki/Sunsoft_3_pinout

### 説明

Sunsoft-3: 42-pin 0.6" shrink DIP (Canonically [mapper 67](https://www.nesdev.org/wiki/INES_Mapper_067))

```
                   .---\/---.
     delayed M2 -> | 01  42 | -- VCC                
   (f)       M2 -> | 02  41 | <- EXT /IRQ (n/c)
   (fr) CPU A11 -> | 03  40 | <- CPU D7  (fr)
   (fr) CPU A12 -> | 04  39 | <- CPU D6  (fr)
   (fr) CPU A13 -> | 05  38 | <- CPU D5  (fr)
   (f)  CPU A14 -> | 06  37 | <- CPU D4  (fr)
   (f)  /ROMSEL -> | 07  36 | <- CPU D3  (fr)
   (f)  CPU R/W -> | 08  35 | <- CPU D2  (fr)
(f) PRG ROM /CE <- | 09  34 | <- CPU D1  (fr)
   (f)CIRAM A10 <- | 10  33 | <- CPU D0  (fr)
   (r)  CHR /CE <- | 11  32 | -> PRG RAM /CE  (n/c)
   (fr) PPU A10 -> | 12  31 | -> PRG RAM +CE  (n/c)
   (f)  PPU A11 -> | 13  30 | <- PPU A13 (f)       
   (f)  PPU A12 -> | 14  29 | <- PPU /RD (f)          
   (r)  CHR A16 <- | 15  28 | -> /IRQ    (f)    
   (r)  CHR A15 <- | 16  27 | -> PRG A14 (r) 
   (r)  CHR A14 <- | 17  26 | -> PRG A15 (r) 
   (r)  CHR A13 <- | 18  25 | -> PRG A16 (r) 
   (r)  CHR A12 <- | 19  24 | -> PRG A17 (n/c) 
   (r)  CHR A11 <- | 20  23 | -> /PRG A17 (n/c)      
        GND     -- | 21  22 | -> $f800.4 (n/c)
                   '--------'
```

Notes:

- 1 is delayed by roughly 80ns by an external RC
- 1 and 2 must both be high to access registers or drive the RAM enables, and a rising edge of this combined signal clocks the IRQ counter.
- 7 is CPU /A15 in the Vs. System
- 28 combines (bitwise AND) the internal IRQ with pin 41; as far as we know 28 is still push-pull

Source: [[Krzysiobal](https://forums.nesdev.org/viewtopic.php?t=19759)]

<!-- /item: hardware__sunsoft-3-pinout -->

## Sunsoft 4 pinout

<!-- source: NESdev Wiki:Sunsoft 4 pinout -->
<!-- item: hardware__sunsoft-4-pinout -->

**分類:** ハードウェア・ピンナウト

### 書式

`Sunsoft 4 pinout`

最終編集: 2025-08-02T08:42:50Z rev 22856。出典: https://www.nesdev.org/wiki/Sunsoft_4_pinout

### 説明

[Sunsoft 4](https://www.nesdev.org/wiki/INES_Mapper_068): 40-pin 0.6" PDIP

```
             .---\/---.
       M2 -> | 01  40 | -- +5V
  /ROMSEL -> | 02  39 | <- R/W
  CPU A14 -> | 03  38 | <- CPU D6
  CPU A13 -> | 04  37 | <- CPU D5
  CPU A12 -> | 05  36 | <- CPU D4
 PPU /A13 -> | 06  35 | <- CPU D3
  PPU A12 -> | 07  34 | <- CPU D2
  PPU A11 -> | 08  33 | <- CPU D1
  PPU A10 -> | 09  32 | <- CPU D0
     ?GND -> | 10  31 | <- OR A (PPU /RD)
  PRG /CE <- | 11  30 | <- OR B (SS4 /CHRSEL)
  CHR A17 <- | 12  29 | -> OR Y (CHR /CS)
  CHR A16 <- | 13  28 | -> CIRAM /CS
  CHR A15 <- | 14  27 | -> SS4 /CHRSEL
  CHR A14 <- | 15  26 | -> WRAM /CE
  CHR A13 <- | 16  25 | -> PRG A14
  CHR A12 <- | 17  24 | -> PRG A15
  CHR A11 <- | 18  23 | -> PRG A16
  CHR A10 <- | 19  22 | -> PRG A17
      GND -- | 20  21 | -> WRAM +CE
             `--------'

10 probably actually some control, not a supply pin
19 also connects to CIRAM A10
29,30,31 actually just an OR gate; for use with a 28-pin 128KB CHR-ROM
```

Reference: [Naruko's notes](http://forums.nesdev.org/viewtopic.php?p=106818#p106818)

"NEC 65006-389" is legible on the die, indicating that this is a µPD65006 NEC CMOS-4A 1.5µ gate array with 504 pairs of 2P+2N MOSFETs.

Tengen's Sunsoft-4 seems to have a little modified pinout: [[1]](https://nescartdb.com/profile/view/326/after-burner)

```
.. |
31 | <- OR A (PPU /RD)
30 | <- OR B (PPU A13)
29 | -> (NC?)
28 | -> CIRAM /CS
27 | -> (NC?)
26 | -> goes to NOR gate CHR roms decoder
.. |
```

<!-- /item: hardware__sunsoft-4-pinout -->

## Sunsoft 5 pinout

<!-- source: NESdev Wiki:Sunsoft 5 pinout -->
<!-- item: hardware__sunsoft-5-pinout -->

**分類:** ハードウェア・ピンナウト

### 書式

`Sunsoft 5 pinout`

最終編集: 2026-08-29T21:12:26Z rev 24178。出典: https://www.nesdev.org/wiki/Sunsoft_5_pinout

### 説明

[Sunsoft FME-7](https://www.nesdev.org/wiki/Sunsoft_FME-7), 5A (and [5B](https://www.nesdev.org/wiki/Sunsoft_5B_audio)): 44-pin 0.8mm PQFP

```
                             ___
                            /   \
                           /     \
          (nrw) CPU D3 -> /01   44\ <- CPU D2 (nrw)
                  varies /02     43\ <- CPU D4 (nrw)
                 varies /03   O   42\ <- CPU D1 (nrw)
             (n) M2 -> /04         41\ <- CPU D5 (nrw)
       (n) CPU A13 -> /05           40\ <- CPU D0 (nrw)
              GND -- /06             39\ -- VCC                  Orientation:
     (n) CPU A14 -> /07               38\ <- CPU D6 (nrw)        ------------------
    (n) /ROMSEL -> /08                 37\ <- CPU D7 (nrw)          33        23
 (nrw) CPU R/W -> /09                   36\ -> PRG A13 (r)           |        |
     (n) /IRQ <- /10                     35\ -> PRG A16 (r)         .----------.
 (n) PPU /RD -> /11        Sunsoft        34\ -> PRG A14 (r)     34-|          |-22
               /       FME-7 / 5A / 5B       \                      | Sunsoft  |
               \       Package  QFP-44       /                      |FME7/5A/5B|
 (n) PPU A10 -> \12                       33/ -> PRG A15 (r)     44-|o         |-12
  (n) PPU A11 -> \13                     32/ -> PRG A17 (r)         \----------'
   (n) PPU A12 -> \14                   31/ -> PRG /CE (r)           |        |
    (n) PPU A13 -> \15                 30/ -> PRG RAM /CE (w)        1        11
     (r) CHR /CE <- \16               29/ -> PRG RAM +CE (w)
              VCC -- \17             28/ -- GND          Legend:
               varies \18           27/ varies          ------------------------------
 (nr) CHR/CIRAM A10 <- \19         26/ -> CHR A17 (r)    --[FME-7]-- Power
         (r) CHR A16 <- \20       25/ -> CHR A15 (r)     ->[FME-7]<- FME-7 input
          (r) CHR A11 <- \21     24/ -> CHR A14 (r)      <-[FME-7]-> FME-7 output
           (r) CHR A13 <- \22   23/ -> CHR A12 (r)            n      NES connection
                           \     /                            r      ROM chip connection
                            \   /                             w      RAM chip connection
                             \ /
                              V
pin 2: Amplifier in (5B), no connect (5A), or PRG A18 (FME-7)
pin 3: Amplifier out (5B), or no connect (5A and FME-7)
pin 18: Audio /disable (5B) [1], unknown input (5A), /EXT IRQ (FME-7) - all three chip variations have internal pull-up
pin 27: Audio out (5B), no connect (5A), or VCC (FME-7)
On FME-7, the two ground supplies and three VCC supplies are shorted internally. Boards (like GRM-E301) that were used with the 5A or 5B did not connect pin 27 to VCC
Expansion audio mixing circuit:[2]
                                     +                 +
           From S5B----/\/\/---+---||---+---/\/\/---+---||---To RF
           (S5B.27)    1K      |   1u   |   100K    |   1u   (Cart.46)
                               |        |           |
           From 2A03---/\/\/---+        |           |
           (Cart.45)   10K              |           |
                                        |           |
           Amp. In----------------------+           |
           (S5B.2)                                  |
                                                    |
           Amp. Out---------------------------------+
           (S5B.3)
```

<!-- /item: hardware__sunsoft-5-pinout -->

## Sunsoft 6 pinout

<!-- source: NESdev Wiki:Sunsoft 6 pinout -->
<!-- item: hardware__sunsoft-6-pinout -->

**分類:** ハードウェア・ピンナウト

### 書式

`Sunsoft 6 pinout`

最終編集: 2022-08-15T15:26:56Z rev 19678。出典: https://www.nesdev.org/wiki/Sunsoft_6_pinout

### 説明

```
   .---v---.
?? |01   20| ?? 
?? |02   19| ?? 
?? |03   18| ?? 
?? |04   17| ?? 
?? |05   16| ?? 
?? |06   15| ?? 
?? |07   14| ?? 
?? |08   13| ?? 
?? |09   12| ?? 
?? |10   11| ?? 
   '-------'
   SUNSOFT-6
Package SOP-20 300 mils, 0.05" pitch
```

Inputs: CPU-M2, CPU R/W, WRAM +CE, WRAM /CE

Outputs: PRG /CE

Source: [[1]](https://forums.nesdev.org/viewtopic.php?f=11&t=9744)

<!-- /item: hardware__sunsoft-6-pinout -->

## TXC 05-00002-010 pinout

<!-- source: NESdev Wiki:TXC 05-00002-010 pinout -->
<!-- item: hardware__txc-05-00002-010-pinout -->

**分類:** ハードウェア・ピンナウト

### 書式

`TXC 05-00002-010 pinout`

最終編集: 2018-09-05T20:53:46Z rev 11652。出典: https://www.nesdev.org/wiki/TXC_05-00002-010_pinout

### 説明

05-00002-010: 24-pin 0.3" DIP. (Mappers [036](https://www.nesdev.org/wiki/INES_Mapper_036), [132](https://www.nesdev.org/wiki/INES_Mapper_132), and [173](https://www.nesdev.org/wiki/INES_Mapper_173))

```
                .--\/--.
          Q2 <- |01  24| -> Q3
          Q1 <- |02  23| -> Q4
          Q0 <- |03  22| -> o3
          i1 -> |04  21| <- CPU A13 (rn)
          i0 -> |05  20| <- CPU A14 (rn)
         io2 <> |06  19| -- GND
          5V -- |07  18| <- CPU R/W (n)
          D5 <> |08  17| <- /ROMSEL (rn)
          D4 <> |09  16| <- M2 (n)
          D2 <> |10  15| <- CPU A8 (rn)
          D1 <> |11  14| <- CPU A1 (rn)
          D0 <> |12  13| <- CPU A0 (rn)
                '------'
```

There is a lot more functionality here than was used in any of the three mappers that used it.

```
Mask: $E103
  Write $4103: [.... ...C] - Set/Clear Increment Mode
  Write $4101: [.... ...V] - Set/Clear Invert Mode. Also affects io2 and o3.

                             When clear, io2 relays i0. When set, io2 relays i1.
                             o3 is io2 OR D5 continuously.

                             If something externally overpowers io2, then:
                             When V is clear, o3 is i0 OR D5.
                             When V is set, o3 is io2 OR D5.

  Write $4102: [..RR .PPP] - D[5,4] -> R[5,4]. D[2,1,0] -> P[2,1,0]
                             P3 XOR V -> P3.
  Write $4100: [.... ....] - If Increment Mode is set, R[3,2,1,0] += 1
                             Otherwise, P[3,2,1,0] XOR V -> R[3,2,1,0]
Mask: $E100
  Read $4100:  [..RR .RRR] - R[5,4] XOR V -> D[5,4]. R[2,1,0] -> D[2,1,0]
Mask: $8000
  Write $8000: [.... ....] - R[3,2,1,0] -> Q[3,2,1,0]. R4 XOR V -> Q4.
```

On [mapper 36](https://www.nesdev.org/wiki/INES_Mapper_036), this ASIC is connected as:

```
                .--\/--.
          NC <- |01  24| -> NC
 (r) PRG A16 <- |02  23| -> NC
 (r) PRG A15 <- |03  22| -> NC
         GND -> |04  21| <- CPU A13 (rn)
          5V -> |05  20| <- CPU A14 (rn)
          NC <> |06  19| -- GND
          5V -- |07  18| <- CPU R/W (n)
          NC <> |08  17| <- /ROMSEL (rn)
          NC <> |09  16| <- M2 (n)
          NC <> |10  15| <- CPU A8 (rn)
 (rn) CPU D5 <> |11  14| <- CPU A1 (rn)
 (rn) CPU D4 <> |12  13| <- CPU A0 (rn)
                '------'
```

On [mapper 132](https://www.nesdev.org/wiki/INES_Mapper_132):

```
                .--\/--.
 (r) PRG A15 <- |01  24| -> NC
 (r) CHR A14 <- |02  23| -> NC
 (r) CHR A13 <- |03  22| -> NC
         GND -> |04  21| <- CPU A13 (fr)
          5V -> |05  20| <- CPU A14 (fr)
          NC <> |06  19| -- GND
          5V -- |07  18| <- CPU R/W (f)
         GND <> |08  17| <- /ROMSEL (fr)
 (fr) CPU D3 <> |09  16| <- M2 (f)
 (fr) CPU D2 <> |10  15| <- CPU A8 (fr)
 (fr) CPU D1 <> |11  14| <- CPU A1 (fr)
 (fr) CPU D0 <> |12  13| <- CPU A0 (fr)
                '------'
```

On [mapper 173](https://www.nesdev.org/wiki/INES_Mapper_173), labeled "ITC20V8-10LP"

```
                .--\/--.
          NC <- |01  24| -> NC
*(r) CHR A15 <- |02  23| -> NC
 (r) CHR A13 <- |03  22| -> CHR A14
         GND -> |04  21| <- CPU A13 (fr)
          5V -> |05  20| <- CPU A14 (fr)
          NC <> |06  19| <- GND
          5V -- |07  18| <- CPU R/W (f)
         GND <> |08  17| <- /ROMSEL (fr)
 (fr) CPU D3 <> |09  16| <- M2 (f)
 (fr) CPU D2 <> |10  15| <- CPU A8 (fr)
 (fr) CPU D1 <> |11  14| <- CPU A1 (fr)
 (fr) CPU D0 <> |12  13| <- CPU A0 (fr)
                '------'
```

* TXC pin 2 was routed to CHR ROM pin 1 on a 28-pin package. On a UVEPROM, this is A15. However, no games were ever released using more than 32 KiB of CHR.

<!-- /item: hardware__txc-05-00002-010-pinout -->

## Taito TC0190 pinout

<!-- source: NESdev Wiki:Taito TC0190 pinout -->
<!-- item: hardware__taito-tc0190-pinout -->

**分類:** ハードウェア・ピンナウト

### 書式

`Taito TC0190 pinout`

最終編集: 2020-02-18T21:46:24Z rev 11662。出典: https://www.nesdev.org/wiki/Taito_TC0190_pinout

### 説明

Taito TC0190: 0.6" 40-pin high-density PDIP (Canonically [iNES Mapper 033](https://www.nesdev.org/wiki/INES_Mapper_033))

```
                 .--\/--.
  (fr) CPU D0 -> |01  40| -- Vcc
  (fr) CPU D1 -> |02  39| <- R/W (f)
  (fr) CPU D2 -> |03  38| <- /ROMSEL (f)
  (fr) CPU D3 -> |04  37| <- M2 (f)
  (fr) CPU D4 -> |05  36| -- n/c
  (fr) CPU D5 -> |06  35| -- n/c
  (fr) CPU D6 -> |07  34| <- PPU A10 (f)
  (fr) CPU D7 -> |08  33| <- PPU A11 (f)
  (r) PRG A13 <- |09  32| <- PPU A12 (f)
  (r) PRG A14 <- |10  31| -- GND
  (r) PRG A15 <- |11  30| -> CIRAM A10 (f)
  (r) PRG A16 <- |12  29| -> CHR A10 (r)
  (r) PRG A17 <- |13  28| -> CHR A11 (r)
  (r) PRG A18 <- |14  27| -> CHR A12 (r)
  (fr) CPU A0 -> |15  26| -> CHR A13 (r)
  (fr) CPU A1 -> |16  25| -> CHR A14 (r)
  (f) CPU A13 -> |17  24| -> CHR A15 (r)
  (f) CPU A14 -> |18  23| -> CHR A16 (r)
  (r) PRG /CE <- |19  22| -> CHR A17 (r)
          GND -- |20  21| -> CHR A18 (r)
                 '------'
```

Some boards added a PAL to the TC0190. As far as we can tell, the only purpose of the PAL was to move the mirroring control bit. This becomes a subset of [iNES Mapper 048](https://www.nesdev.org/wiki/INES_Mapper_048) instead:

```
TC0190 pin 30: (was CIRAM A10) now NC
TC0190 pin 38: (was /ROMSEL) now from PAL pin 12

                 PAL16R4
                  --\/--
  (f) /ROMSEL -> |01  20| -- Vcc
  (f) /ROMSEL -> |02  19| -> CIRAM A10 (f)
  (f)     R/W -> |03  18| ?? NC
  (f) CPU A14 -> |04  17| -> NC (latched value written to D6)
  (f) CPU A13 -> |05  16| -> NC
  (fr) CPU A1 -> |06  15| -> NC
  (fr) CPU A0 -> |07  14| -> NC
  (f) PPU A11 -> |08  13| <- CPU D6 (fr)
  (f) PPU A10 -> |09  12| -> to TC0190 pin 38
          GND -- |10  11| <- GND (PAL /OE signal)
                  ------
```

[PALs](https://en.wikipedia.org/wiki/Programmable_Array_Logic) allow the programming of arbitrary logic functions, but in the PAL16R4, pins 1 and 11 have fixed functionality. This is why /ROMSEL is connected to both pins 1 and pin 2: pin 1 can *only* be used as a clock input to latch the value of D6, but /ROMSEL is also connected to pin 2 so that the PAL can fail to pass through the write to the TC0190 when the CPU writes to $E000.

<!-- /item: hardware__taito-tc0190-pinout -->

## Taito TC0350 pinout

<!-- source: NESdev Wiki:Taito TC0350 pinout -->
<!-- item: hardware__taito-tc0350-pinout -->

**分類:** ハードウェア・ピンナウト

### 書式

`Taito TC0350 pinout`

最終編集: 2019-09-15T01:31:54Z rev 11666。出典: https://www.nesdev.org/wiki/Taito_TC0350_pinout

### 説明

Taito TC0350: 0.6" 48-pin PDIP (Canonically [iNES Mapper 033](https://www.nesdev.org/wiki/INES_Mapper_033))

```
           .--\/--.
    GND -- |01  48| -- VCC
?PRG A18?? |02  47| <- M2
PRG A16 <- |03  46| -> PRG A14
?PRG A17?? |04  45| -> PRG A13
PRG A15 <- |05  44| -> PRG /CE
CPU A13 -> |06  43| <- D7
CPU A14 -> |07  42| <- D6
 CPU A1 -> |08  41| <- D5
 CPU A0 -> |09  40| <- D4
     D0 -> |10  39| <- D3
     D1 -> |11  38| ?> ?CHR A18?
     D2 -> |12  37| -> CHR A17
/ROMSEL -> |13  36| -> CHR A14
CPU R/W -> |14  35| -> CHR A13
   /IRQ <- |15  34| <- PPU A8
PPU /RD -> |16  33| <- PPU A9
CHR A16 <- |17  32| <- PPU A10
CHR A15 <- |18  31| -> CHR A11
CHR A12 <- |19  30| <- PPU A11
 PPU A7 -> |20  29| -> CHR A10/CIRAM A10
 PPU A6 -> |21  28| <- PPU A12
 PPU A5 -> |22  27| -> CHR /OE
 PPU A4 -> |23  26| <- PPU A13
    GND -- |24  25| -- VCC
           .------.
```

<!-- /item: hardware__taito-tc0350-pinout -->

## Taito TC0690 pinout

<!-- source: NESdev Wiki:Taito TC0690 pinout -->
<!-- item: hardware__taito-tc0690-pinout -->

**分類:** ハードウェア・ピンナウト

### 書式

`Taito TC0690 pinout`

最終編集: 2019-08-02T07:11:41Z rev 11668。出典: https://www.nesdev.org/wiki/Taito_TC0690_pinout

### 説明

Taito TC0690: 64-pin 1.0mm pitch QFP (Canonically [iNES Mapper 048](https://www.nesdev.org/wiki/INES_Mapper_048))

```
                             _____
                     n/c -- /01 64\ -- n/c
                    n/c -- /02   63\ -- n/c
               CHR A15 <- /03 (o) 62\ -> CHR A16
              PPU /RD -> /04       61\ -> CHR A11
             CHR A18 <- /05         60\ -- n/c
            CHR A10 <- /06           59\ -- GND
          PPU A12* -> /07             58\ <- CPU D3
          PPU A11 -> /08               57\ -- VCC
             VCC -- /09                 56\ <- CPU D2
        PPU A10 -> /10                   55\ <- CPU D4
           GND -- /11                     54\ <- CPU D1
      CHR A13 <- /12                       53\ <- CPU D5
    PPU A13* -> /13    TAITO TC0690FMI      52\ -- n/c
    CHR A14 <- /14                          51/ -- n/c
   CHR A12 <- /15                          50/ -- n/c
CIRAM A10 <- /16                          49/ -- n/c
 CHR A17 <- /17                          48/ <- CPU D0
    n/c -- /18                          47/ <- CPU A1
   n/c -- /19                          46/ <- CPU D6
   n/c -- \20                         45/ <- CPU A0
   /IRQ <- \21                       44/ <- CPU D7
 /ROMSEL -> \22                     43/ -- GND
  PRG /CE <- \23                   42/ -> CHR /CE
   CPU R/W -> \24                 41/ -- VCC
        VCC -- \25               40/ <- M2
     PRG A15 <- \26             39/ -- n/c
          GND -- \27           38/ -> PRG A17
       PRG A13 <- \28         37/ <- CPU A13
        CPU A14 -> \29       36/ -> PRG A18
         PRG A16 <- \30     35/ -> PRG A14
              n/c -- \31   34/ -- n/c
               n/c -- \32 33/ -- n/c
                       \   /
                        \ / 
```

Pins marked n/c appear to have no internal connection.

PPU A12 and A13 go through a multiplexer serving as a transparent latch, only permitting changes while PPU /RD is high.

Source: [krzysiobal on the forum](https://forums.nesdev.org/viewtopic.php?p=241376#p241376)

<!-- /item: hardware__taito-tc0690-pinout -->

## Taito X1-005 pinout

<!-- source: NESdev Wiki:Taito X1-005 pinout -->
<!-- item: hardware__taito-x1-005-pinout -->

**分類:** ハードウェア・ピンナウト

### 書式

`Taito X1-005 pinout`

最終編集: 2026-12-05T13:53:07Z rev 24771。出典: https://www.nesdev.org/wiki/Taito_X1-005_pinout

### 説明

Taito X1-005: 48-pin 0.6" PDIP (Canonically [mapper 80](https://www.nesdev.org/wiki/Taito_X1-005)).

```
                .---\/---.
 (r) PRG A18 <- |01    48| -- VCC
 (f)      M2 -> |02    47| -> PRG A17 (r)
(fr) CPU A12 -> |03    46| -> PRG A15 (r)
 (f) CPU A13 -> |04    45| -> PRG A14 (r)
 (f) CPU A14 -> |05    44| -> PRG A13 (r)
 (fr) CPU A6 -> |06    43| <- CPU A8 (fr)
 (fr) CPU A5 -> |07    42| <- CPU A9 (fr)
 (fr) CPU A4 -> |08    41| <- CPU A11 (fr)
 (fr) CPU A3 -> |09    40| -> PRG A16 (r)
 (fr) CPU A2 -> |10    39| <- CPU A10 (fr)
 (fr) CPU A1 -> |11    38| <- /ROMSEL (fr)
 (fr) CPU A0 -> |12    37| <> CPU D7 (fr)
 (fr) CPU D0 <> |13    36| <> CPU D6 (fr)
 (fr) CPU D1 <> |14    35| <> CPU D5 (fr)
 (fr) CPU D2 <> |15    34| <> CPU D4 (fr)
 (f) CPU R/W -> |16    33| <> CPU D3 (fr)
 (r) CHR A17 <- |17    32| -> /RAMREGION
         GND -- |18    31| -> CIRAM A10 (f)
 (r) CHR A15 <- |19    30| -> CHR A14 (r)
 (r) CHR A12 <- |20    29| -> CHR A13 (r)
 (f) PPU A10 -> |21    28| -> CHR A11 (r)
 (f) PPU A11 -> |22    27| -> CHR A16 (r)
 (f) PPU A12 -> |23    26| -> CHR A10 (r)
        Vbat -- |24    25| -- internal RAM Vcc
                `--------'
```

Games with a battery add a diode from pin 24 to pin 25. It's not clear what pin 24 is for. Games never connect pin 25 straight to 5V.

Variant pinout for [mapper 207](https://www.nesdev.org/wiki/INES_Mapper_207):

```
(f) CIRAM A10 <- |17    32| -- NC
          GND -- |18    31| -> NC
```

pin 32 "goes low for the whole duration of read/write cycle when address in 0x6000 .. 0x7FFF", or if the X1-005's internal RAM is enabled, only the region of 0x6000-0x7EFF.

Sources:

- [BootGod](https://forums.nesdev.org/viewtopic.php?t=3834)
- [Krzysiobal](https://forums.nesdev.org/viewtopic.php?t=19760)

<!-- /item: hardware__taito-x1-005-pinout -->

## Taito X1-017 pinout

<!-- source: NESdev Wiki:Taito X1-017 pinout -->
<!-- item: hardware__taito-x1-017-pinout -->

**分類:** ハードウェア・ピンナウト

### 書式

`Taito X1-017 pinout`

最終編集: 2020-02-04T13:17:40Z rev 11701。出典: https://www.nesdev.org/wiki/Taito_X1-017_pinout

### 説明

Taito X1-017: 64-pin 0.6" shrink DIP (Canonically [mapper 82](https://www.nesdev.org/wiki/Taito_X1-017))

```
                   .---\/---.
$7EFA.5 (PRG A) <- |01    64| -- VCC
   (fw) CPU A13 -> |02    63| <- M2 (f)
   (frw) CPU A8 -> |03    62| -> $7EFA.0 (PRG A)
   (frw) CPU A7 -> |04    61| -> $7EFA.2 (PRG A)
   (frw) CPU A9 -> |05    60| -> $7EFA.1 (PRG A)
   (fw) CPU A14 -> |06    59| -> $7EFA.3 (PRG A)
  (frw) CPU A11 -> |07    58| -> $7EFA.4 (PRG A)
   (frw) CPU A6 -> |08    57| <- CPU A12 (frw)
   (frw) CPU A5 -> |09    56| -> delayed M2 by ~80ns, open collector
  (frw) CPU A10 -> |10    55| -> delayed M2 by ~80ns 
   (frw) CPU A4 -> |11    54| -> delayed M2 by ~40ns
   (frw) CPU A3 -> |12    53| <- PRG RAM +CE (jumpered to pin 55 by default)
   (frw) CPU D7 <> |13    52| -- VCC
   (frw) CPU A2 -> |14    51| -- GND
   (frw) CPU D6 <> |15    50| -- PAD2 (NC)
   (frw) CPU A1 -> |16    49| -- VBAT (direct connect to positive battery terminal)
   (frw) CPU D5 <> |17    48| -- RAM VCC 
   (frw) CPU A0 -> |18    47| -- GND
   (frw) CPU D4 <> |19    46| <- PRG RAM +WE (jumpered to pin 56 with C3+R2)
   (frw) CPU D0 <> |20    45| -> CHR0 /CE (lower 128KB ROM if two 128KB CHR ROMs)
   (frw) CPU D3 <> |21    44| -> CHR1 /CE (upper 128KB ROM if two 128KB CHR ROMs)
   (frw) CPU D1 <> |22    43| -- GND
   (frw) CPU D2 <> |23    42| -> CHR A11 (r)
    (f) CPU R/W -> |24    41| -> CIRAM A10 (f)
   (fr) /ROMSEL -> |25    40| -> CHR A17 (r) 
       (f) /IRQ <- |26    39| <- PPU A10 (f)
            GND -- |27    38| -> CHR A16 (r)
 (PPU /RD) OR A -> |28    37| <- PPU A11 (f)
    (r) CHR A15 <- |29    36| -> CHR A10 (r)
    (r) CHR A14 <- |30    35| <- PPU A12 (f)
    (r) CHR A13 <- |31    34| -> OR Y (CHR /CE)
    (r) CHR A12 <- |32    33| <- OR B (PPU A13)
                   '--------'
```

Wiring of PRG address pins:

- OEM PCBs wires: $7EFA.5 as PRG-A13, $7EFA.4 as PRG-A14, $7EFA.3 as PRG-A15, $7EFA.2 as PRG-A16 and skips $7EFA.1 and $7EFA.0. Mapper 552 should be used to descibe it.

- The inaccurate definition of mapper 82 and all ROM dumps that are assigned to it assumes: $7EFA.5 as PRG-A16, $7EFA.4 as PRG-A15, $7EFA.3 as PRG-A14 and $7EFA.2 as PRG-A13 [[1]](https://forums.nesdev.org/viewtopic.php?p=246418#p246418)

Sources:

- [Ice Man's forum post](https://forums.nesdev.org/viewtopic.php?p=246369#p246369)
- [Krzysiobal's forum post](https://forums.nesdev.org/viewtopic.php?f=9&t=19724)

<!-- /item: hardware__taito-x1-017-pinout -->

## Tengen RAMBO-1 pinout

<!-- source: NESdev Wiki:Tengen RAMBO-1 pinout -->
<!-- item: hardware__tengen-rambo-1-pinout -->

**分類:** ハードウェア・ピンナウト

### 書式

`Tengen RAMBO-1 pinout`

最終編集: 2026-11-16T14:25:21Z rev 24676。出典: https://www.nesdev.org/wiki/Tengen_RAMBO-1_pinout

### 説明

Tengen 337006 or [RAMBO-1](https://www.nesdev.org/wiki/RAMBO-1): 40-pin 0.6" PDIP (Canonically **mapper 64**)

```
                  .--\/--.
        (n) M2 -> |01  40| -- +5V
   (r) PRG A16 <- |02  39| -> PRG A17 (r)
   (r) PRG A15 <- |03  38| <- CPU A13 (n)
   (r) PRG A13 <- |04  37| -> PRG A14 (r)
   (r) PRG /CE <- |05  36| <- CPU A14 (n)
   (rn) CPU D6 -> |06  35| <- CPU D7 (rn)
   (rn) CPU A0 -> |07  34| <- CPU D5 (rn)
   (rn) CPU D4 -> |08  33| <- CPU D0 (rn)
   (rn) CPU D2 -> |09  32| <- CPU D1 (rn)
       (n) R/W -> |10  31| <- CPU D3 (rn)
   (n) /ROMSEL -> |11  30| -> /IRQ (n)
   (r) CHR A10 <- |12  29| -> CIRAM A10 (n)
   (n) PPU A10 -> |13  28| -> CHR A11 (r)
   (n) PPU A12 -> |14  27| <- PPU A11 (n)
 (n) CIC toPak -> |15  26| -> CHR A13 (r)
  (n) CIC toMB <- |16  25| -> CHR A12 (r)
  (n) CIC +RST -> |17  24| -> CHR A14 (r)
   (n) CIC CLK -> |18  23| -> CHR A15 (r)
(gnd) CIC TEST -> |19  22| -> CHR A17 (r)
           GND -- |20  21| -> CHR A16 (r)
                  '------'
```

Variant pinout for [iNES Mapper 158](https://www.nesdev.org/wiki/INES_Mapper_158):

```
   (n) /ROMSEL -> |11  30| -> /IRQ (n)
   (r) CHR A10 <- |12  29| -> n/c
   (n) PPU A10 -> |13  28| -> CHR A11 (r)
   (n) PPU A12 -> |14  27| <- PPU A11 (n)
 (n) CIC toPak -> |15  26| -> CHR A13 (r)
  (n) CIC toMB <- |16  25| -> CHR A12 (r)
  (n) CIC +RST -> |17  24| -> CHR A14 (r)
   (n) CIC CLK -> |18  23| -> CHR A15 (r)
(gnd) CIC TEST -> |19  22| -> CIRAM A10 (n)
           GND -- |20  21| -> CHR A16 (r)
                  '------'
```

On the PCB 800032, there are seven jumpers:

- R1 connects PRG ROM pin 22(28 pin IC)/24(32 pin IC) to ground, for use with ROMs that follow the standard EPROM pinout.
- R2 connects the same pin to RAMBO-1 PRG A16, for use with 28-pin 128 KiB JEDEC mask ROMs.

Exactly one of R1 and R2 should be populated.

- R3 connects CHR ROM pin 22(28 pin IC)/24(32 pin IC) to PPU /RD, for use with ROMs that follow the standard EPROM pinout.
- R4 connects the same pin to RAMBO-1 CHR A16, for use with 28-pin 128 KiB JEDEC mask ROMs.
- R5 (unlabeled, under the 74'32 socket) connects CHR ROM pin 20(28 pin IC)/22(32 pin IC) to PPU A13, for use with ROMs that follow the standard EPROM pinout.
- Populating the 74'32 in the upper right corner of the board connects CHR ROM pin 20(28 pin IC)/22(32 pin IC) to *PPU /RD OR PPU A13*, for use with 28-pin 128 KiB JEDEC mask ROMs.

If R4 is populated, the 74'32 should be populated. Exactly one of R3 and R4 should be populated. Exactly one of R5 and the 74'32 should be populated.

- R6 and R7 tie the RAMBO-1's pins 15 and 17 to ground, respectively.

Additionally, there are two cut & solder jumpers:

- P28 (on the underside of the board) controls whether PRG pin 28(28 pin IC)/30(32 pin IC) is connected to +5V or to RAMBO-1 PRG A17.
- C28 controls whether CHR pin 28(28 pin IC)/30(32 pin IC) is connected to +5V or to RAMBO-1 CHR A17.

Source:

- Kevtris [[1]](http://kevtris.org/mappers/tengen/800032.html) [[2]](http://kevtris.org/mappers/tengen/800037.html)
- [FrankWDoom's Hard Drivin' reproduction](http://forums.nesdev.org/viewtopic.php?p=125092#p125092)

<!-- /item: hardware__tengen-rambo-1-pinout -->

## UM6558 and UM6559 pinout

<!-- source: NESdev Wiki:UM6558 and UM6559 pinout -->
<!-- item: hardware__um6558-and-um6559-pinout -->

**分類:** ハードウェア・ピンナウト

### 書式

`UM6558 and UM6559 pinout`

最終編集: 2020-03-22T18:20:20Z rev 12111。出典: https://www.nesdev.org/wiki/UM6558_and_UM6559_pinout

### 説明

UM6558 is PPU with additional 8 pins (CD0..CD7) that are used to output currently rendered pixel color.

```
            .--\/--.
     R/W -> |01  48| -- +5V
  CPU D0 <> |02  47| -> ALE
  CPU D1 <> |03  46| <> PPU AD0
  CPU D2 <> |04  45| <> PPU AD1
  CPU D3 <> |05  44| <> PPU AD2
  CPU D4 <> |06  43| <> PPU AD3
  CPU D5 <> |07  42| <> PPU AD4
  CPU D6 <> |08  41| <> PPU AD5
  CPU D7 <> |09  40| <> PPU AD6
*    /CS -> |10  39| <> PPU AD7
* CPU A2 -> |11  38| -> PPU A8
* CPU A1 -> |12  37| -> PPU A9
* CPU A0 -> |13  36| -> PPU A10
     GND ?? |14  35| -> PPU A11
     GND ?? |15  34| -> PPU A12
     GND ?? |16  33| -> PPU A13
     GND ?? |17  32| -> /RD
*    VCC ?? |18  31| -> /WR
*    CLK -> |19  30| -> CD0   *
*   /INT <- |20  29| -> CD1   *
*   /RST -> |21  28| -> CD2   *
*    CD7 <- |22  27| -> CD3   *
*    CD6 <- |23  26| -> CD4   *
*    GND -- |24  25| -> CD5   *
            '------'
```

- = difference with respect to the common 40-pin PPU pinout

UM6559 is DAC that is capable of generating RED/GREEN/BLUE/SYNC/CHROMA/LUMA signals from of the CD0..CD7 values

```
            .--\/--.
     CD4 -> |01  24| <- CD3
     CD5 -> |02  23| <- CD2
     +5V -- |03  22| <- CD1
      A1 -> |04  21| <- CD0
      A2 -> |05  20| -- GND
    LUMA <- |06  19| <- BIAS
   ?? NC -> |07  18| -> BLUE
    SYNC <- |08  17| -> GREEN
     CD6 -> |09  16| -> RED
     CD7 -> |10  15| -- +5V
     CLK -> |11  14| -> CHROMA
     GND -- |12  13| -> NC ??
            '------'
```

Sources:

- [Emu-Land forum post with diagram showing difference between UM6558 vs UM6538](http://www.emu-land.net/forum/index.php/topic,27910.msg1252488.html#msg1252488)
- [Leaked short datasheet for UM6559](https://forums.nesdev.org/viewtopic.php?p=190185#p190185)
- [Krzysiobal's reverse-engineering of UM6559 in isolation](https://forums.nesdev.org/viewtopic.php?p=248118#p248118)

<!-- /item: hardware__um6558-and-um6559-pinout -->

## UM6561 pinout

<!-- source: NESdev Wiki:UM6561 pinout -->
<!-- item: hardware__um6561-pinout -->

**分類:** ハードウェア・ピンナウト

### 書式

`UM6561 pinout`

最終編集: 2020-12-18T23:03:29Z rev 12114。出典: https://www.nesdev.org/wiki/UM6561_pinout

### 説明

80-pin QFP

```
                                    _____
                         PPU D0 <> /01 80\ -> PPU A13
                        PPU D7 <> /02   79\ -> PPU A0
                       PPU D1 <> /03 (o) 78\ -> PPU A12
                      PPU D6 <> /04       77\ -> PPU A1 
                     PPU D2 <> /05         76\ -> PPU A11
                    PPU D5 <> /06           75\ -> PPU A2
                   PPU D3 <> /07             74\ -> PPU A10
                  PPU D4 <> /08               73\ -- GND
                  XTAL1 -> /09                 72\ -> PPU A3
                 XTAL2 -> /10                   71\ -> PPU A9
                  +5V -- /11                     70\ -> PPU A4
           VIDEO OUT <- /12                       69\ -> PPU A8	
      AUDIO AMP OUT <- /13                         68\ -> PPU A5
      AUDIO AMP IN -> /14                           67\ -> PPU A7
        AUDIO OUT <- /15                             66\ -> PPU A6
             GND -- /16                               65\ -> PPU /A13
         /RESET -> /17                                64/ <- CIRAM A10
            ?? -> /18                                63/ <- CIRAM /CS
     $4016 D2 -> /19         UM6561                 62/ -> PPU /RD
    $4016 D0 -> /20                                61/ -> PPU /WE
   $4017 D0 -> /21                                60/ -- GND
  $4017 D1 -> /22                                59/ <- /IRQ
$4016 CLK <- /23                                58/ -> CPU /ROMSEL
$4017 D2 -> /24                                57/ -> CPU R/W
$4016 D1 -> \25                               56/ <> CPU D0
 $4017 D3 -> \26                             55/ -> CPU A0
      OUT0 <- \27                           54/ <> CPU D1
   $4017 D4 -> \28                         53/ -> CPU A1
        OUT1 <- \29                       52/ <> CPU D2
         OUT2 <- \30                     51/ -> CPU A2
     $4017 CLK -> \31                   50/ <> CPU D3
            +5V -- \32                 49/ -> CPU A3
         CPU A11 <- \33               48/ <> CPU D4
           CPU M2 <- \34             47/ -> CPU A4
           CPU A10 <- \35           46/ <> CPU D5  
            CPU A12 <- \36         45/ -> CPU A5
              CPU A9 <- \37       44/ <> CPU D6   
              CPU A13 <- \38     43/ -> CPU A6
                CPU A8 <- \39   42/ <> CPU D7
                CPU A14 <- \40 41/ -> CPU A7  
                            \   /
                             \ /
```

Notes:

- UM6561AF-2: Dendy (50 Hz)
- UM6561F-1: NTSC [[1]](https://forums.nesdev.org/viewtopic.php?f=9&t=18984)
- UM6561F-2: Dendy (50Hz) [[2]](https://forums.nesdev.org/viewtopic.php?f=9&t=15342#p187941)

<!-- /item: hardware__um6561-pinout -->

## UM6582 pinout

<!-- source: NESdev Wiki:UM6582 pinout -->
<!-- item: hardware__um6582-pinout -->

**分類:** ハードウェア・ピンナウト

### 書式

`UM6582 pinout`

最終編集: 2020-03-05T23:14:08Z rev 12119。出典: https://www.nesdev.org/wiki/UM6582_pinout

### 説明

United Microelectronics UM6582: 16-pin 0.3" PDIP (Used in the Stylandia's IQ-502 joypads)

```
           .---v---.
  TURBO <- |01   16| -> TURBO/2
     /B -> |02   15| -> TURBO/4
 /START -> |03   14| <- /A
/SELECT -> |04   13| -- VCC
  /DOWN -> |05   12| -- GND
 /RIGHT -> |06   11| <- STROBE
    /UP -> |07   10| <- CLK
  /LEFT -> |08   09| -> D0
           '-------'
```

Notes:

- TURBO, TURBO/2, TURBO/4 can be used as turbo input for button A/B (on the tested pad, TURBO was used and other pins were NC),
- They toggle on the every / every second / every fourth rising edge of the (CLK and not STROBE) signal respectively and there is around 82ns delay between the transition
- After 8 edges of CLK signal, D0 goes low (on most pads, it goes high)

［画像: [File:UM6582 waveforms.png](https://www.nesdev.org/wiki/File:UM6582_waveforms.png)] Waveforms

Source: [[1]](https://maciejewski.com/pl/pegasus-stylandia-iq-502-z-gniazdem-sluchawkowym/)

<!-- /item: hardware__um6582-pinout -->

## V7021 pinout

<!-- source: NESdev Wiki:V7021 pinout -->
<!-- item: hardware__v7021-pinout -->

**分類:** ハードウェア・ピンナウト

### 書式

`V7021 pinout`

最終編集: 2020-02-24T20:41:22Z rev 12298。出典: https://www.nesdev.org/wiki/V7021_pinout

### 説明

Sony/ASCII V7021: 28-pin 0.4" PDIP (Used in the French NES)

```
              .--\/--.
       Gnd -- |01  28| <- Feedback clamp time constant
      Sync <- |02  27| <- Video
     Burst <- |03  26| <> Pedestal clamp time constant
    ACK TC <> |04  25| <> Chroma normalization time constant
    TP adj -> |05  24| <- Chroma
       Vcc -- |06  23| <- Chroma adj
   V phase <- |07  22| -- Vcc
       Vcc -- |08  21| -> Chroma
    APC TC <> |09  20| <- Delay Line Amplifier bias
   Hue Adj -> |10  19| <- Delay Line Amplifier
        X2 -> |11  18| -> Blue
        X1 <- |12  17| -> Green
       Gnd -- |13  16| -> Red
subcarrier <- |14  15| -- Gnd
              '------'
```

- ACK TC: "Auto Color Killer Time Constant"
- V phase: indicates whether PAL colorburst V component is inverted
- APC TC: "Auto Phase Control Time Constant"

See also:

- [Reverse-engineered schematic as used in French NES](https://forums.nesdev.org/viewtopic.php?t=18861)

<!-- /item: hardware__v7021-pinout -->

## VT01 Pinout

<!-- source: NESdev Wiki:VT01 Pinout -->
<!-- item: hardware__vt01-pinout -->

**分類:** ハードウェア・ピンナウト

### 書式

`VT01 Pinout`

最終編集: 2024-10-27T19:07:31Z rev 22157。出典: https://www.nesdev.org/wiki/VT01_Pinout

### 説明

```
                                        _____
                                       / 103 \ -> CPU A6
                               GND -- / 1 102 \ <> CPU D7
                                     /     101 \ -> CPU A7
                          CPU D6 <> / 2     100 \ -> CPU A11
                         CPU A5 <- / 3        99 \ -> CPU A8
                        CPU D5 <> / 4          98 \ -> CPU A13
                       CPU A4 <- / 5            97 \ -> CPU A9
                      CPU D4 <> / 6              96 \ -> CPU A12
                     CPU A3 <- / 7                95 \ -> CPU A10
                    CPU D3 <> / 8                  94 \ <- CPU Clock (1.8MHz)
                   CPU A2 <- / 9                    93 \ -> CPU A11
                  CPU D2 <> / 10                     92 \ ?? DIVF
                    GND -- / 11                       91 \ -- VCC
                   VCC -- / 12                         90 \ -> Audio
                  VCC -- / 13                           89 \ <- TFT LCD Select
              CPU A1 <- / 14                             88 \ -> Toggle Enable for LCD source driver
             CPU D1 <> / 15                               87 \ -> LCD Blue
            CPU A0 <- / 16                                 86 \ -> LCD Green
           CPU D0 <> / 17                                   85 \ -> LCD Vertical Start Pulse
         CPU R/W <- / 18                                     84 \ -> LCD /OE
        /ROMSEL <- / 19                                       83 \ -> LCD Red
          /IRQ -> / 20                                         82 \ -> STH
      PPU R/W <- / 21                                           81 \ -> CPH1
                /                                                80 \ -> CPH2
        GND -- / 22                                               79 \ -> CPH3
              /                                                    78 \ -- VCC
 Video /OE -> \ 23                                                  77 \ -- GND
    CPU A15 <- \ 24                                                  76 \ -- GND
    IVAB A10 -> \ 25                                                     \
        Power <- \ 26                                                 75 / <- JOYAM
        PPU A6 <- \ 27                                               74 / ?? CPU47 
         PPU A7 <- \ 28                                             73 / <- JOYRTA
          PPU A5 <- \ 29                                           72 / -> IO1
           PPU A8 <- \ 30                                         71 / <- JOYDNA
               GND -- \ 31                                       70 / <- JOYLFA
             PPU A4 <- \ 32                                     69 / <- JOYUPA
              PPU A9 <- \ 33                                   68 / <- $4016.1
               PPU A3 <- \ 34                                 67 / <- JOYST
               PPU A10 <- \ 35                               66 / ?? CUP46
                 PPU A2 <- \ 36                             65 / <- JOYSE
                 PPU A11 <- \ 37                           64 / <- JOYBM
                   PPU A1 <- \ 38                         63 / -> Clock Crystal Output
                   PPU A12 <- \ 39                       62 / <- Clock Crystal Input
                     PPU A0 <- \ 40                     61 / <- /RST
                         VCC -- \ 41                   60 / <- TEST
                    EXROM /CS -> \ 42                 59 / -- VCC
                        PPU D0 <> \ 43               58 / -> Video
                         PPU D7 <> \ 44             57 / <- REG1
                          PPU D1 <> \ 45           56 / <- REG0
                           PPU D6 <> \ 46         55 / <> PPU D4
                            JOYSEL -> \ 47       54 / <> PPU D3
                              LCDGD -> \ 48     53 / <> PPU D5
                                VCOM -> \ 49   52 / <> PPU D2
                                  Q2H -> \ 50 51 / -- GND
                                          -------
```

- IVAB A10: Internal Video Address A10
- Power: Power On signal, default high, low if $2001(D6)=1 or no any pushed for 5 minutes
- LCDGD: Clock input for gate driver of TFT LCD Driver.
- VCOM: Common electrode voltage control of TFT LCD Driver
- Q2H: Video input rotation control of TFT LCD Driver
- REGx: Region Selector. All 0 = NTSC; All 1 = PAL
- CPHx: Sampling and shift clock for source driver of TFT LCD Driver
- STH: Start pulse for source driver of TFT LCD Driver

Based on <http://www.vrt.com.tw/old_site/admin/upload/datasheet/VT01%20Data%20Sheet%20RevisionA2_ENG_.pdf>

<!-- /item: hardware__vt01-pinout -->

## VT02 / VT03 pinout

<!-- source: NESdev Wiki:VT02 / VT03 pinout -->
<!-- item: hardware__vt02-vt03-pinout -->

**分類:** ハードウェア・ピンナウト

### 書式

`VT02 / VT03 pinout`

最終編集: 2024-10-27T19:52:09Z rev 22163。出典: https://www.nesdev.org/wiki/VT02_/_VT03_pinout

### 説明

```
                             _______
                            /    91 \ -- GND
                   /CS0 <- / 1    90 \ -> CPU A5
                  /CS1 <- / 2      89 \ <> CPU D6
               CPU D5 <> / 3        88 \ -> CPU A6
             CPU A14 <- / 4          87 \ <> CPU D7
             CPU D3 <> / 7            86 \ -> CPU A7
            CPU A2 <- / 8              85 \ -> CPU A14
           CPU D2 <> / 9                84 \ -> CPU A8
          CPU A1 <- / 10                 83 \ -> CPU A13
            GND -- / 11                   82 \ -> CPU A9
        CPU D1 <> / 12                     81 \ -> CPU A12
       CPU A0 <- / 13                       80 \ -> CPU A10
      CPU D0 <> / 14                         79 \ <- CPU CLK (1.8MHz)
        R/W <- / 15                           78 \ -- VCC
   /ROMSEL <- / 16                             77 \ -> CPU A11
     /IRQ -> / 17                               76 \ <- $4016.0
 PPU R/W <- / 18                                 75 \ <> IOCLK1
    VDE <- / 19                                   74 \ <> IO2
    VCC -- \ 20                                    73 \ -> IO1
     ERS <- \ 21                                    72 \ <- $4017.4
CIRAM A10 -> \ 22                                    71 \ -> IO0
    PPU A6 <- \ 23                                    70 \ <- $4017.3
     PPU A7 <- \ 24                                    69 \ <- $4016.1
      PPU A5 <- \ 25                                    68 \ <- $4017.2
       PPU A8 <- \ 26                                    67 \ <> IOCLK0
        PPU A4 <- \ 27                                    66 \ <- $4017.1
         PPU A9 <- \ 28                                    65 \ <- /FH
          PPU A3 <- \ 29                                   64 / -- VCC
          PPU A10 <- \ 30                                 63 / <- /BTS
            PPU A2 <- \ 31                               62 / <- $4017.0
            PPU A11 <- \ 32                             61 / -> Crystal Out
                 VCC -- \ 33                           60 / <- Crystal In
               PPU A1 <- \ 34                         59 / <- /IJSE
               PPU A12 <- \ 35                       58 / <- /16B
                 PPU A0 <- \ 36                     57 / <- OBS
                    /ERS -- \ 37                   56 / -- GND
                   /SFCCS -- \ 38                 55 / -> Audio Out 1
                    PPU D0 <> \ 39               54 / -> Audio Out 0
                     PPU D7 <> \ 40             53 / <- /RST
                      PPU D1 <> \ 41           52 / <- Test Pin
                       PPU D6 <> \ 42         51 / -> VOUT
                        PPU D2 <> \ 43       50 / <- REG0
                         PPU D5 <> \ 44     49 / <- REG1
                          PPU D3 <> \ 45   48 / <- /LCDEN
                           PPU D4 <> \ 46 47 / -- GND
                                      \_____/
```

- /CS0: /CS for $6000 - $7FFF
- /CS1: /CS for $8000 - $FFFF
- VDE: Video Data Output Enable; I/O in OneBus Mode
- ERS: External ROM chip selector / Power on Indicator / I/O in OneBus Mode
- /SFCCS: Swap the function of /CS0 and /CS1 when low
- /LCDEN: Enable LCD Output for Testing
- REGx: Region Selector. All 0 = NTSC, All 1 = PAL
- OBS: OneBus Mode Enable
- /16B: 16 bits data bus selector in OneBus Mode. A0 will decide the low byte or high byte of data on CPU D0-7
- /IJSE: Internal Joystick Enable when XJOYSEL = 0
- /BTS: Bus tristate enable
- /FH: Force /CS0 and /CS1 High
- IOCLKx: Clock of I/O or XCUP47, can be video extention address
- IOx: I/O interface Output pins or Video extention address

##### Sources

- VT02 Datasheet: <http://www.vrt.com.tw/old_site/admin/upload/datasheet/VT02%20Data%20Sheet%20RevisionA5_ENG__1.pdf>
- VT03 Datasheet: <http://www.vrt.com.tw/old_site/admin/upload/datasheet/VT03%20Data%20Sheet%20RevisionA6_ENG.pdf>

<!-- /item: hardware__vt02-vt03-pinout -->

## Vs. System

<!-- source: NESdev Wiki:Vs. System -->
<!-- item: hardware__vs-system -->

**分類:** ハードウェア・ピンナウト

### 書式

`Vs. System`

最終編集: 2022-08-28T10:28:03Z rev 19696。出典: https://www.nesdev.org/wiki/Vs._System

### 説明

The **Vs. UniSystem** and **Vs. DualSystem** are two different cabinet variations that use same "MDS-01-CPU" through "MDS-05-CPU" arcade boards. They are closely related to the NES.

Like two NESes, both CPUs have 2 KiB of RAM from $0000-$1FFF and a PPU at $2000-$3FFF. The PPUs are [RGB ones](https://www.nesdev.org/wiki/PPU_palettes#2C03_and_2C05), so colors and some registers may behave differently.

The CPUs are always the letterless revision, and the arcade board is incompatible with a 2A03G, so tonal noise is not supported. There are other resulting differences, but they do not seem to be relevant.

Registers to operate coin counters were added. The upper seven bits read from $4016 and $4017 have changed meaning.

2 KiB of shared RAM mapped from $6000-$7FFF was added. In the DualSystem it can be swapped between CPUs; in the UniSystem it is either ignored or a special jumper "2A04" was installed to give dedicated access. There's a holder for two AA batteries to provide battery backup for this RAM only. *Vs. Ice Climber* uses this RAM to count coins inserted into the coin slots on the main and sub systems.[[1]](https://forums.nesdev.org/viewtopic.php?p=233038#p233038)

Unlike the NES, the Vs. System always provides 4 KiB of RAM for nametables, and all games always use 4-screen layout instead of horizontal or vertical mirroring

#### Synchronization

The Vs. System manual refers to the two sides as the "main" and "sub" sides, as does *Vs. Ice Climber*.<sup>[[1]](https://www.nesdev.org/wiki/Vs._System#cite_note-1)</sup> (Other video game concepts that use the "main" and "sub" terminology include Super NES color math, Sega CD CPUs, and Nintendo DS CPUs.)

The Vs. DualSystem has a main CPU, main PPU, sub CPU, and sub PPU. All four are fed by the same clock, and all four are released from reset by the watchdog at the same time. The RGB PPUs used in the Vs. System never have the missing dot that the 2C02 does, and so it is never possible for the two PPUs to not be anything but perfectly synchronized: on every PPU cycle, the exact same name table and attribute table fetches will happen at the same time. NMI, if enabled, will be asserted at the same time.

#### Palette

There are several different RGB PPUs used in Vs. games. To determine which PPU is used, read the PPU type byte of the [NES 2.0](https://www.nesdev.org/wiki/NES_2.0) header if available; otherwise, use the hash of the PRG and CHR ROM data.

2C03 This PPU is used in *Duck Hunt* and *Tennis*, as well as the PlayChoice, Famicom Titler, and Famicom TVs. Its colors closely resemble those of the 2C02 in the standard NTSC NES. 2C04 There are four versions of this PPU with different permutations of the same (but different from the 2C03) [60-color master palette](https://www.nesdev.org/wiki/PPU_palettes#2C04). This was used as a form of copy protection, so that games would have wrong colors if someone were to burn a new PRG ROM and CHR ROM and put them on the game PCB. Fading requires lookup tables with these PPUs. 2C05 This PPU has the same colors as the 2C03, but it swaps the meanings of $2000 and $2001 and returns a constant identifying value in bits 4-0 of $2002. This is also for copy protection, causing games to write 1 to bit 7 of the wrong register, never receive [NMI](https://www.nesdev.org/wiki/NMI), and lock up. However, there exist circuits to adapt 2C05 for boards that expect 2C03.

#### Registers

Registers $4016 and $4017 have additional bits related to coin insertion and difficulty switches, and $4020 is a new register. All stick-controlled Vs. System games are wired to connect the left stick to $4017 and the right stick to $4016, but some games expect the first player to use the right stick, while others expect the first player to use the left stick.<sup>[[2]](https://www.nesdev.org/wiki/Vs._System#cite_note-2)</sup><sup>[[3]](https://www.nesdev.org/wiki/Vs._System#cite_note-3)</sup> The 2C05 swaps [PPUCTRL and PPUMASK](https://www.nesdev.org/wiki/PPU_registers). Otherwise, all registers have the same meanings as on the NES or PlayChoice.

##### Controller and CHR ROM bank ($4016 write)

```
7  bit  0
---- ----
xxxx xCRS
      |||
      ||+- 1 then 0: Request a report from the joysticks or Zapper
      |+-- In the DualSystem, does two things:
      |    #1: Used to request an IRQ on the other CPU (if its interrupts are enabled).
      |        When 0: asserts an IRQ request.
      |        When 1: releases the IRQ request.
      |    #2: On the primary CPU only, controls which CPU can access 2 KiB of shared RAM mapped in the $6000-$7FFF region.
      |        When 1: the primary CPU has access and the secondary CPU sees open bus.
      |        When 0: the secondary CPU has access and the primary CPU sees open bus.
      |        The secondary CPU has no direct control over access.
      +--- Select 8 KiB CHR ROM bank for PPU $0000-$1FFF (mapper 99 games only)
           Note: In case of games with 40KiB PRG-ROM (as found in VS Gumshoe),
                 the above bit additionally changes 8KiB PRG-ROM at $8000-$9FFF.
```

VS Super Mario Bros. requires dedicated exclusive access to the shared memory. The bundled RP2A04 is nothing but a jumper that ties the primary socket's OUT1 pin to ground. This means that Vs. SMB can't use IRQs, because its CPU's /IRQ pin is always asserted.

##### Right stick data, coins, and DIP switches ($4016 read)

```
7  bit  0
---- ----
PCCD DS0B
|||| ||||
|||| |||+- Buttons for right stick (A, B, 1, 3, Up, Down, Left, Right)
|||| ||+-- always 0 (from floating input on 74LS240)
|||| |+--- Service button (commonly inserts a credit)
|||+-+---- DIP switches "2" and "1", respectively
|++------- Coin inserted (read below)
+--------- 0: Game is running on the primary CPU (it controls which CPU has access to shared RAM)
           1: Game is running on the secondary CPU (it must prevent watchdog timer timeout)
```

The "coin inserted" signals are the contact switches in the coin acceptors. The default UniSystem harness wiring connects both coin acceptors in parallel, and only to the $20s bit, so that bit is the only one of the two that goes high when a coin is inserted in either acceptor. However, games MUST check both bits because the coin acceptors could have been connected independently. Some games refuse to grant a credit if the "coin inserted" signal is true for too long, to protect against malicious arcade-goers.

The coin collectors will read as true for approximately 40 to 70ms. A game should check the registers at least every other NMI to be assured of not eating the player's coins.

The service button is debounced with an RC network: after the button is released, it should take somewhere between 3 to 6 milliseconds until it reads as false. After the capacitor has been fully charged, it should take between 1 and 1.4 milliseconds until it reads as true. The game need not poll the service button with any frequency, since the button can be held by the arcade operator for an arbitrary amount of time.

Games may, and even probably should, parse the two "coin inserted" bits independently: emulators should NOT set both bits high when a single virtual coin has been inserted. For example, VS Super Mario Bros. gives 2 credits if both coin bits are set.

Unlike previous advice, it is not *necessary* to acknowledge a coin insert by driving the coin counter, but the arcade operator would be cross if the game didn't!

##### Left stick data, DIP switches, and [watchdog timer](https://en.wikipedia.org/wiki/watchdog_timer) ($4017 read)

```
7  bit  0
---- ----
DDDD DD0B
|||| ||||
|||| |||+- Buttons for left stick (A, B, 2, 4, Up, Down, Left, Right)
|||| ||+-- always 0 (from floating input on 74LS240)
++++-++--- More DIP switches ("8" down to "3")
```

The secondary CPU must be present in socket 8J and it must be instructed to read from $4017 at least every 1.2 seconds, or else the watchdog timer will reset both CPUs, both PPUs, and both CPUs' bit at $4020.

##### Coin counter ($4020-$403F, &c)

The game is expected to keep track of the total number of coins inserted by toggling this line every time a coin is seen while reading $4016.

```
15   address 4    0  7  bit  0
---- ---- ---- ----  ---- ----
010x xxxA xx1x xxxx  xxxx xxxC
        |                    |
        |                    +- (write) 1, delay, 0: Increment coin counter
        +---------------------- (read) Same as write, but see below
```

The port is mirrored across the entire range of $4020-$5FFF and may interfere with mappers that put [ports, ROM, or RAM in this range](https://www.nesdev.org/wiki/Category:Mappers_using_$4020-$5FFF). When the latched value is 1, it drives an electromagnet in the coin counter. Writing 1 then 0 will increment the counter. The electromagnetic counter can vary from machine to machine, but the least common denominator is a 10Hz DC coin counter: driving the signal high for 50ms (3 vblanks) and then low for 50ms is guaranteed to work. Some counters may be able to be driven faster: one requires as little [as 16ms high and 22ms low](http://forums.nesdev.org/viewtopic.php?p=127442#p127442). This register is explicitly cleared on powerup and reset.

Reading from the register effectively writes the value of [open bus](https://www.nesdev.org/wiki/Open_bus_behavior). No games use any of this bit's mirrors, or try to read from it.

##### Copy Protection

The games released for the Vs. System mostly relied on the variety of PPUs to prevent copyright infringement. A few third-party games added an extra IC as well; the three known games with this additional protection were used with Namco's [108](https://www.nesdev.org/wiki/INES_Mapper_206).

#### Supported mappers

The hardware used by games released during the Vs. System's commercial life is equivalent to the following mappers:

- [iNES Mapper 099](https://www.nesdev.org/wiki/INES_Mapper_099) (games provided without a daughterboard, erroneously [NROM](https://www.nesdev.org/wiki/NROM)/iNES Mapper 000)
- iNES Mapper 001 ([MMC1](https://www.nesdev.org/wiki/MMC1))
- iNES Mapper 002 ([UxROM](https://www.nesdev.org/wiki/UxROM))
- [iNES Mapper 067](https://www.nesdev.org/wiki/INES_Mapper_067) (SUNSOFT-3)
- iNES Mapper 075 ([VRC1](https://www.nesdev.org/wiki/VRC1), erroneously [iNES Mapper 151](https://www.nesdev.org/wiki/INES_Mapper_151))
- [iNES Mapper 206](https://www.nesdev.org/wiki/INES_Mapper_206) (Namco 108, erroneously [MMC3](https://www.nesdev.org/wiki/MMC3)/[iNES Mapper 004](https://www.nesdev.org/wiki/MMC3))

#### References

1. [↑](https://www.nesdev.org/wiki/Vs._System#cite_ref-1) [Forum post by zeroone, January 2019](https://forums.nesdev.org/viewtopic.php?p=233038#p233038)
2. [↑](https://www.nesdev.org/wiki/Vs._System#cite_ref-2) [NewRisingSun's summary of which games are NES-like (left controller=$4016) and which are reversed](https://forums.nesdev.org/viewtopic.php?p=220654#p220654)
3. [↑](https://www.nesdev.org/wiki/Vs._System#cite_ref-3) [Further discussion based on kmg's study of schematics](https://forums.nesdev.org/viewtopic.php?p=282689)

#### See also

- [VS System mainboard schematic](https://nesdev.org/VSSCHEM.pdf)
- [VS UniSystem cabinet harness hookup diagram](https://nesdev.org/VS_Wiring.pdf)
- [VS UniSystem conversion kit installation guide](https://nesdev.org/VS_UniSystem.pdf) for converting an older single-game Nintendo arcade machine to a VS UniSystem
- [Lidnariq's Vs. System's characterization test ROM](https://forums.nesdev.org/viewtopic.php?p=127592#p127592), [Memblers's](https://forums.nesdev.org/viewtopic.php?p=127442#p127442) results, and [lupin3rd's](https://forums.nesdev.org/viewtopic.php?p=179196#p179196) test results.
- [Lidnariq's Vs. System, N108, and N127 characterization test ROM](https://forums.nesdev.org/viewtopic.php?p=179718#p179718), and [lupin3rd's](https://forums.nesdev.org/viewtopic.php?p=179696#p179696) test results.
- [Nocash's comments](https://problemkaputt.de/everynes.htm#vssystemprotections) on Vs. System copy protection mechanisms

<!-- /item: hardware__vs-system -->

## X0858CE

<!-- source: NESdev Wiki:X0858CE -->
<!-- item: hardware__x0858ce -->

**分類:** ハードウェア・ピンナウト

### 書式

`X0858CE`

最終編集: 2025-10-14T05:51:13Z rev 23133。出典: https://www.nesdev.org/wiki/X0858CE

### 説明

［画像: [File:X0858CE.jpg](https://www.nesdev.org/wiki/File:X0858CE.jpg)]

The X0858CE is a video transcoder chip used in the Sharp Famicom Titler (AN-510) and Sharp X1 Turbo III systems<sup>[[1]](https://www.nesdev.org/wiki/X0858CE#cite_note-1)</sup>. It is responsible for taking the 2C05-99 chip's RGB output, and transcoding it into composite and S-Video, with adjustments to saturation using external components, specifically a 0.5 gain on the R-Y and B-Y color difference channels on pin 11 and pin 12 (`U = U * 0.5; V = V * 0.5`). This results in a [desaturated color output](https://www.nesdev.org/wiki/PPU_palettes#2C05-99) for the internal Famicom. The chip is also accompanied by a 3.579545 MHz crystal and supporting components such as a variable capacitor on pins VA, VB and VC (pins 7, 8, and 9 respectively), alongside other components for adjusting other aspects of the video output.

This chip is also responsible for the "superimposing" video feature that the Titler is built for. The YIV and CIV pins (pins 24 and 3 respectively) are inputs for external video, and the YS pin (pin 26) switches between external video and internal video source from the YIC/B-YI/R-YI pins (pins 21, 14, and 13 respectively).

```
          .--\/--.
   COM <- |01  30| <- CIM
  ACCF -- |02  29| -> VO
   CIV -> |03  28| <- YIM
BIPASS -- |04  27| -> YOM
  /BEP -- |05  26| <- YS
TINT_C -> |06  25| <- YM
    VC ?- |07  24| <- YIV
    VB ?- |08  23| -? /PCP
    VA ?- |09  22| -- VCC
   PDO -- |10  21| <- YIC
  R-YO <- |11  20| -> YOC
  B-YO <- |12  19| <- RI
  R-YI -> |13  18| <- GI
  B-YI -> |14  17| <- BI
   GND -- |15  16| <- COLOR-C
          `------'
```

1. [↑](https://www.nesdev.org/wiki/X0858CE#cite_ref-1) [Sharp CZ-880 service manual schematic, which uses the same X0858CE transcoder chip](https://eaw.app/Downloads/Manuals/Sharp/CZ-880_Service_Manual.pdf#page=52)

<!-- /item: hardware__x0858ce -->

## ΜPD7755C/µPD7756C pinout

<!-- source: NESdev Wiki:ΜPD7755C/µPD7756C pinout -->
<!-- item: hardware__μpd7755c-µpd7756c-pinout -->

**分類:** ハードウェア・ピンナウト

### 書式

`ΜPD7755C/µPD7756C pinout`

最終編集: 2020-02-10T20:31:06Z rev 13117。出典: https://www.nesdev.org/wiki/%CE%9CPD7755C/%C2%B5PD7756C_pinout

### 説明

NEC µPD7755, µPD7756: 18-pin 0.3" DIP (used with mappers [18](https://www.nesdev.org/wiki/INES_Mapper_018), [72](https://www.nesdev.org/wiki/INES_Mapper_072), [86](https://www.nesdev.org/wiki/INES_Mapper_086), and [92](https://www.nesdev.org/wiki/INES_Mapper_092))

```
         .--V--.
  I4  -> |01 18| <- I3
  I5  -> |02 17| <- I2
  I6  -> |03 16| <- I1
  I7  -> |04 15| <- I0
 Iref -> |05 14| <- /START
SOUND <- |06 13| <- /CS
/BUSY <- |07 12| <- X1
 /RST -> |08 11| -> X2
  Gnd -- |09 10| -- Vdd
         '-----'
```

The amount of current flowing into Iref specifies the amount of current flowing into the SOUND output when the DAC is set to 16 (1/32nd full scale). This is usually configured with an external resistor.

X1 and X2 should be hooked up to a 640kHz ceramic resonator.

<!-- /item: hardware__μpd7755c-µpd7756c-pinout -->

