# PPU

出典: NESdev Wiki https://www.nesdev.org/wiki/ (MediaWiki API 経由で取得し項目ごとに再構成)。Wiki の免責ページは投稿情報はパブリックドメインとみなす旨を宣言していますが、既定ライセンスの設定はなく、投稿者によっては個別のライセンス表明があります。権利関係はこの一式の LICENSES.md を参照してください。

出典: NESdev Wiki の記事ページ（22 項目）。項目は題名順です。各項目の冒頭に出典ページと項目スラッグを示します。生成日: 2026-12-13。取得日: 2026-12-12。

## Colour emphasis

<!-- source: NESdev Wiki:Colour emphasis -->
<!-- item: ppu__colour-emphasis -->

**分類:** PPU

### 書式

`Colour emphasis`

最終編集: 2025-11-03T00:20:48Z rev 23220。出典: https://www.nesdev.org/wiki/Colour_emphasis

### 説明

Colour emphasis on the NES is accomplished via bits 5, 6, and 7 of [PPUMASK](https://www.nesdev.org/wiki/PPU_registers), for red, green, and blue respectively. These bits enable/disable an "emphasis" or "tint" effect visually on screen.

- Bit 5 emphasizes red on the NTSC PPU, and green on the PAL & Dendy PPUs.
- Bit 6 emphasizes green on the NTSC PPU, and red on the PAL & Dendy PPUs.
- Bit 7 emphasizes blue on the NTSC, PAL, & Dendy PPUs.
- Each bit emphasizes 1 color while darkening the other two. Setting all three emphasis bits will darken colors $00-$0D, $10-$1D, $20-$2D, and $30-$3D (see [PPU palettes](https://www.nesdev.org/wiki/PPU_palettes)). Note that $1D black is affected by color emphasis, but $0F black is not.
- The emphasis bits are applied independently of greyscale (bit 0 of [PPUMASK](https://www.nesdev.org/wiki/PPU_registers)), so they will still tint the color of the grey image.

On Dendy and PAL PPUs, the purpose of bits 5 and 6 are reversed (red for green, and green for red).<sup>[[1]](https://www.nesdev.org/wiki/Colour_emphasis#cite_note-1)</sup><sup>[[2]](https://www.nesdev.org/wiki/Colour_emphasis#cite_note-2)</sup>

See [NTSC video](https://www.nesdev.org/wiki/NTSC_video) for a description of how bits 5-7 work on NTSC and PAL PPUs.

The [RGB PPU](https://www.nesdev.org/wiki/PPU_palettes#2C03_and_2C05) used by the [Vs. System](https://www.nesdev.org/wiki/Vs._System), PlayChoice-10, and some other systems treat the emphasis bits differently. Instead of darkening other RGB components, it forces one component to maximum brightness. [A few games](https://www.nesdev.org/wiki/Colour-emphasis_games), which set all three tint bits to darken all colors, are unplayable on these PPUs because they instead turn the entire screen white.

#### See also

- [NTSC video](https://www.nesdev.org/wiki/NTSC_video)
- [PPU palettes](https://www.nesdev.org/wiki/PPU_palettes)
- [PPU registers](https://www.nesdev.org/wiki/PPU_registers)
- [Colour-emphasis games](https://www.nesdev.org/wiki/Colour-emphasis_games)
- [Color $0D games](https://www.nesdev.org/wiki/Color_%240D_games)
- [Talk:Myths#All_three_color_emphasis_bits_with_color_0D](https://www.nesdev.org/wiki/Talk:Myths#All_three_color_emphasis_bits_with_color_0D)

#### References

1. [↑](https://www.nesdev.org/wiki/Colour_emphasis#cite_ref-1) PAL PPU swaps green and red emphasis bits: <http://forums.nesdev.org/viewtopic.php?p=131889#p13188>
2. [↑](https://www.nesdev.org/wiki/Colour_emphasis#cite_ref-2) Dendy PPU swaps green and red emphasis bits: <http://forums.nesdev.org/viewtopic.php?p=155513#p155513>

<!-- /item: ppu__colour-emphasis -->

## Mirroring

<!-- source: NESdev Wiki:Mirroring -->
<!-- item: ppu__mirroring -->

**分類:** PPU

### 書式

`Mirroring`

最終編集: 2026-08-05T09:36:17Z rev 24072。出典: https://www.nesdev.org/wiki/Mirroring

### 説明

There are two types of **mirroring** on the NES:

- **[Memory Mirroring](https://www.nesdev.org/wiki/Mirroring#Memory_Mirroring)** is when the same memory may be accessed at multiple addresses, causing an apparent duplication.
- **[Nametable Mirroring](https://www.nesdev.org/wiki/Mirroring#Nametable_Mirroring)** describes the layout of the NES' 2x2 [background nametable](https://www.nesdev.org/wiki/PPU_nametables) graphics, usually achieved by mirrored memory.

#### Memory Mirroring

Memory mirroring refers to the appearance of memory or I/O registers at more than one range of addresses, with the same byte being accessible at more than one address. This occurs when the full address isn't completely *decoded*, that is, when a chip ignores one or more address lines. Because completely decoding an address usually takes a lot more pins on a chip, incomplete decoding is used to reduce the hardware required; if the mirror occupies otherwise unused address space, it poses no problems.

Within the NES, many things are mirrored:

- System memory at $0000-$07FF is mirrored at $0800-$0FFF, $1000-$17FF, and $1800-$1FFF - attempting to access memory at, for example, $0173 is the same as accessing memory at $0973, $1173, or $1973.
- PPU I/O registers at $2000-$2007 are mirrored at $2008-$200F, $2010-$2017, $2018-$201F, and so forth, all the way up to $3FF8-$3FFF.
- The single registers on most [simple mappers](https://www.nesdev.org/wiki/Category:Discrete_logic_mappers) are mirrored throughout $8000-$FFFF.
- Registers on many common ASIC mappers (such as the MMC1 and MMC3) are also mirrored, in groups, throughout $8000-$FFFF.
- Nametable mirroring, as described below, happens due to memory mirroring within PPU $2000-$2FFF (hence its name). However, in this case the memory mirroring is intentional and necessary.
- In [NROM](https://www.nesdev.org/wiki/NROM)-128, the 16k PRG ROM is mirrored into both $8000-$BFFF and $C000-$FFFF.
- In most [mappers](https://www.nesdev.org/wiki/Mapper), banks past the end of PRG or CHR ROM show up as mirrors of earlier banks. For example, [UNROM](https://www.nesdev.org/wiki/UxROM) PRG banks 8-15 are duplicates of banks 0-7 respectively. [Non-power-of-two ROM size](https://www.nesdev.org/wiki/Non-power-of-two_ROM_size) may imply more complicated mirroring.

#### Nametable Mirroring

Nametable mirroring affects what is shown past the right and bottom edges of the current nametable. When mirroring is enabled for a particular axis (horizontal and/or vertical), the coordinates simply wrap around on the current nametable. A background "mirrored" in this way is repeated, *not* flipped. When mirroring is disabled, a second nametable is used. There are four common combinations of mirroring outlined below. **A**, **B**, **C**, and **D** in the diagrams refer to screens of 1024 bytes each.

##### Horizontal

［画像: [File:Horizontal mirroring diagram.png](https://www.nesdev.org/wiki/File:Horizontal_mirroring_diagram.png)]

A **vertical arrangement** of the nametables results in **horizontal mirroring**, which makes a **32x60 tilemap**.

This is most commonly used for games which only scroll vertically or in all directions.

Doing any horizontal scrolling using horizontal mirroring is hard to do smoothly because the data on the right of the screen is immediately show on the left due to mirroring. Clever use of hardware left-side screen clipping will hide all name table glitches, but because the attribute tables have a resolution of 2x2 tiles, there will always be attribute glitches on the left and/or the right side of the screen. The best possible way to hide it is to have 4 pixels with potentially wrong attributes on both sides, but most commercial games did worse than that having usually 8 or even more glitchy pixels, so that is why so many NES games have color glitches on the border of the screen.

Some televisions [overscan](https://www.nesdev.org/wiki/Overscan) up to 8 pixels on both left and right border, but most don't. Perfectionist programmers could use solid black sprites on the right border to hide attribute glitches and make the screen look symmetrical and hide absolutely all attribute glitches, as in the game *Alfred Chicken*, but very few games do this because it reduces the number of sprites per scanline to 7 and wastes a lot of [OAM](https://www.nesdev.org/wiki/PPU_OAM) space (roughly 1/4 in 8x16 pixel sprite mode).

To configure a cartridge board for horizontal mirroring, connect PPU A11 to CIRAM A10. On cartridge boards made by Nintendo, this is selected by shorting the "V" solder pad (for "vertical arrangement").

##### Vertical

［画像: [File:Vertical mirroring diagram.png](https://www.nesdev.org/wiki/File:Vertical_mirroring_diagram.png)]

A **horizontal arrangement** of the nametables results in **vertical mirroring**, which makes a **64x30 tilemap**.

This is most commonly used for games which only scroll horizontally. Games that scroll vertically (by any amount and without status bar) and that never scroll horizontally by more than one screen would use this mirroring (e.g. Lode Runner, Bomberman, Fire Emblem, Crystal Mines), so that they don't have to load anything when scrolling horizontally.

Of course it is also used for games which scroll in both directions without a status bar. Because data that is on the top/bottom of the screen will immediately show up on the other side, a clever use of NTSC [overscan](https://www.nesdev.org/wiki/Overscan) can make it glitch-less multidirectional scrolling, but glitches will appear on PAL televisions (and NTSC televisions with a overscan range which is a little off). The best possible way to hide glitches is to make 4 pixels with wrong tiles and 4 additional pixels with wrong color on both sides, but most commercial games did much worse than this, that's why they look so bad if overscan is disabled.

Perfectionist programmers could use raster split to hide glitches (and possibly also provide more blanking time to update VRAM) as in the games *Jurassic Park* and *M.C. Kids*, but it was rarely done because it complicates the code a lot for little benefits.

To configure a cartridge board for vertical mirroring, connect PPU A10 to CIRAM A10. On cartridge boards made by Nintendo, this is selected by shorting the "H" solder pad (for "horizontal arrangement").

##### Single-Screen

［画像: [File:Single screen mirroring diagram overlaid.png](https://www.nesdev.org/wiki/File:Single_screen_mirroring_diagram_overlaid.png)]

Single-screen arrangement/mirroring is only available with certain mappers, such as the [AxROM](https://www.nesdev.org/wiki/AxROM), [SxROM](https://www.nesdev.org/wiki/MMC1), and [TLSROM](https://www.nesdev.org/wiki/TLSROM) boards, resulting in **two 32x30 tilemaps**. Some references may refer to this arrangement as a lower bank or upper bank being mirrored across all 4 nametables - this corresponds to screen A and the hidden screen B in the diagram, respectively.

Popular mappers with single-screen arrangements allow switching between the two screens. The main advantage is that this allows using a status bar at the top or bottom of the screen while also allowing the playfield to extend equally in any direction - this can be done by storing the status bar in one nametable, rendering the playfield in the other nametable, and switching mirroring (and scrolling parameters) at the appropriate screen location during rendering.

There are many other things that can be drastically simplified when using 1-screen mirroring: The formulas used to calculate PPU addresses for data to be updated are significantly simpler, and if the status bar has a variable size or is scrolling, all this would be a headache without 1-screen mirroring.

When this mirroring is used to scroll horizontally, similar glitches and scrolling problems that those of horizontal mirroring will happen. However, as long as there is a status bar, no glitches will happen vertically since the data that falls off the bottom (or the top) of the screen will come in the area that is "hidden" by the status bar, regardless of overscan factors.

There are several different ways to configure a cartridge board for single-screen mirroring. Some boards have single screen mirroring which is mapper controlled, like MMC1 and AxROM. For AxROM connect the output of a register (e.g. [74HC161](https://www.nesdev.org/wiki/74161)) to CIRAM A10 (AxROM latches PRG D4). A simpler way to create one screen mirroring that's fixed (non-changable by software) is to simply connect CIRAM A10 to Gnd or Vcc. The board that implements [iNES Mapper 218](https://www.nesdev.org/wiki/INES_Mapper_218) wires CIRAM A10 to PPU A10, A11, A12, or A13, so that the game can store tiles in CIRAM without having any CHR ROM or CHR RAM in the cartridge.

##### 4-Screen

［画像: [File:Four nametables diagram.png](https://www.nesdev.org/wiki/File:Four_nametables_diagram.png)]

With additional RAM and/or PPU address mapping present on the cartridge, 4 unique nametables can be addressed through the PPU bus, creating a **64x60 tilemap**, allowing for more flexible screen layouts. Very few games made use of this lack of mirroring.

Games known to use 4-screen RAM nametables:

- *Rad Racer II*
- *Gauntlet*
- *Napoleon Senki*
- *Rocman X (Sachen)*
- Every [Vs. System](https://www.nesdev.org/wiki/Vs._System) game

Example games using 4-screen with [ROM nametables](https://www.nesdev.org/wiki/Category:Mappers_with_ROM_nametables):

- *Final Lap*
- *King of Kings*

Mappers known to be used with 4 screens of nametables:

- [MMC3](https://www.nesdev.org/wiki/MMC3) (*Rad Racer II*).
- [iNES 206](https://www.nesdev.org/wiki/INES_Mapper_206) implements a subset of MMC3 features, and can use 4-screen RAM (*Gauntlet*).
- [iNES 77](https://www.nesdev.org/wiki/INES_Mapper_077) maps RAM across the PPU memory space, combining with internal VRAM to provide 4 RAM nametables, and a combination of CHR-RAM and ROM for pattern tables (*Napoleon Senki*).
- [Vs. System](https://www.nesdev.org/wiki/Vs._System) had twice as much VRAM as the NES, giving a permanent 4-screen setup. This is most visible as [iNES 99](https://www.nesdev.org/wiki/INES_Mapper_099), but [several other mappers](https://www.nesdev.org/wiki/Vs._System#See_also) were also used on this hardware.
- [Namco 163](https://www.nesdev.org/wiki/INES_Mapper_019) allows 1k CHR-ROM pages to be arbitrarily mapped into the 4 nametable screens (*Final Lap*, *King of Kings*).
- The [JY Company](https://www.nesdev.org/wiki/J.Y._Company_ASIC) mapper allows 1k CHR-ROM pages to be arbitrarily mapped into the 4 nametable screens.
- [UNROM 512](https://www.nesdev.org/wiki/UNROM_512) and [GTROM](https://www.nesdev.org/wiki/GTROM) are homebrew mappers with 4-screen configurations.

Other mappers capable of uncommon 4-screen layouts:

- [VRC6](https://www.nesdev.org/wiki/VRC6) allows 1k CHR-ROM pages to be arbitrarily mapped into the 4 nametable screens.
- [MMC5](https://www.nesdev.org/wiki/MMC5) can use its internal RAM to create a 3rd nametable, while procedurally generating a blank data page for a 4th, allowing (just barely) 4 different screens to be mapped at once.

The [iNES](https://www.nesdev.org/wiki/INES) format can specify 4 nametables in the header, allowing 4-screen RAM nametables to be applied to any mapper that doesn't structurally conflict with this (if supported by the emulator).

There are several ways to implement extra nametable RAM on a cartridge board:

- Add an extra 2 KiB of RAM on the board and combine it with the CIRAM already present in the console with a decoder chip in order to create linear accessible 4k block of RAM at $2000-$2FFF.
- Add a [6264](https://www.nesdev.org/wiki/6264_static_RAM) 8 KiB RAM on the board, replacing the CIRAM present in the console. This effectively "wastes" the CIRAM chip as a whole, 4 KB of (normally unused) extra memory at $3000-$3EFF. However this leads to a simpler, single-chip solution (in addition, 8 KiB RAM chips are today more common and less expensive than 2 KiB ones).
- Add a larger RAM on the board and map it to the entire PPU address space. This allows 8 KiB of pattern tables at $0000-$1FFF and 4 KiB of nametables at $2000-$2FFF sharing the same RAM chip.

##### Other

- ［画像: [File:Diagonal](https://www.nesdev.org/wiki/File:Diagonal)] Diagonal
- ［画像: [File:L-shaped](https://www.nesdev.org/wiki/File:L-shaped)] L-shaped
- ［画像: [File:3-screen vertical](https://www.nesdev.org/wiki/File:3-screen_vertical)] 3-screen vertical
- ［画像: [File:3-screen horizontal](https://www.nesdev.org/wiki/File:3-screen_horizontal)] 3-screen horizontal
- ［画像: [File:3-screen diagonal](https://www.nesdev.org/wiki/File:3-screen_diagonal)] 3-screen diagonal
- ［画像: [File:1-screen fixed](https://www.nesdev.org/wiki/File:1-screen_fixed)] 1-screen fixed

Other uncommon types of mirroring are available in other boards, such as [TxSROM](https://www.nesdev.org/wiki/INES_Mapper_119) variations of the MMC3, extended techniques available to the [MMC5](https://www.nesdev.org/wiki/MMC5), arbitrary VRAM mirroring arrangements by the [Namco 163](https://www.nesdev.org/wiki/INES_Mapper_019), or ROM mirroring arrangements using mappers that allow [ROM nametables](https://www.nesdev.org/wiki/Category:Mappers_with_ROM_nametables).

**Diagonal mirroring** (CIRAM A10 = PA11 XOR PA10) would facilitate changes in scrolling direction without having to flip between Horizontal and Vertical mirroring.

**L-shaped mirroring** (CIRAM A10 = PA11 OR PA10), seen in Sachen's [374N](https://www.nesdev.org/wiki/INES_Mapper_243) and [8259 family](https://www.nesdev.org/wiki/Sachen_8259), allows scrolling in four directions as long as scrolling changes directions only at screen boundaries.

Unusual cases:

- *Castlevania 3* uses the third nametable RAM available on the [MMC5](https://www.nesdev.org/wiki/MMC5) ([illustration](https://www.nesdev.org/wiki/File:Castlevania_III_3-Screen_Mirroring.png))
- *Laser Invasion* uses the third nametable RAM available on the [MMC5](https://www.nesdev.org/wiki/MMC5)
- *After Burner* uses the ROM nametables available on the [Sunsoft-4](https://www.nesdev.org/wiki/INES_Mapper_068) (iNES 68), but it only supports 1/H/V arrangements.
- *Mighty Morphin Power Rangers III, IV (JY Company)* uses ROM nametables in a 3-Screen horizontal configuration, with the lower screen being used in the status bar.

##### Mirroring chart

This table lists the more simple and easy to understand mirroring and scrolling techniques. There are a huge variety of more complicated techniques. For a more comprehensive survey, see: [List of games by mirroring technique](https://www.nesdev.org/wiki/List_of_games_by_mirroring_technique)

| Scrolling Type | Mirroring | Example Games | Comment |
|---|---|---|---|
| None | Any | *Donkey Kong*, *Tennis* | With only a single fixed screen, any mirroring type can be used. |
| Horizontal Only | Vertical | *Super Mario Bros.*, *Gimmick!* | A [status bar](https://www.nesdev.org/w/index.php?title=Status_bar&action=edit&redlink=1) at the top is easy to accomplish with a [sprite-0 hit](https://www.nesdev.org/wiki/PPU_OAM) (see *Super Mario Bros.*). |
| Vertical Only | Horizontal | *Ice Climber*, *Gun.Smoke* | Without a status bar, horizontal mirroring is the best choice for vertical-only scrolling. With a status bar, vertical or single-screen mirroring give you a place in the nametable to render the status bar, and the scrolling seam should be hidden under the bar. |
| Alternating Horizontal/Vertical | Mapper switches H/V | *Metroid*, *Air Fortress* | Motion is limited to a single axis at any given time, and the direction can only change when a new screen is reached. |
| Limited Bidirectional | Horizontal/Vertical | *Super Mario Bros. 3*, *Fire Emblem* | By limiting one of the scrolling axes to only 2-screens wide, this makes unlimited scrolling in the other axis simple. With unlimited horizontal scrolling there will be unavoidable attribute glitches at one side of the screen (see *Super Mario Bros. 3*), but with unlimited vertical scrolling this can be hidden by [overscan](https://www.nesdev.org/wiki/Overscan) in NTSC regions (see *Fire Emblem*). |
| Unlimited Bidirectional | Various | *Castlevania II*, *Battletoads*, *Crystalis*, *Final Fantasy* | Unlimited scrolling in both axes at once is an advanced technique requiring a game-specific solution. |

The best way to understand the mirroring techniques used in a game, use a debugging emulator to look at the nametables. [Status bars](https://www.nesdev.org/w/index.php?title=Status_bar&action=edit&redlink=1) typically require a scrolling split at a timed location on the screen. This can be done most easily with a mapper based [IRQ](https://www.nesdev.org/wiki/IRQ), but can also be accomplished with a [sprite-0 hit](https://www.nesdev.org/wiki/PPU_OAM) or other techniques.

#### See also

- [PPU scrolling](https://www.nesdev.org/wiki/PPU_scrolling)

<!-- /item: ppu__mirroring -->

## PPU

<!-- source: NESdev Wiki:PPU -->
<!-- item: ppu__ppu -->

**分類:** PPU

### 書式

`PPU`

最終編集: 2026-03-06T08:25:59Z rev 23576。出典: https://www.nesdev.org/wiki/PPU

### 説明

The NES PPU, or Picture Processing Unit, generates a composite video signal with 240 lines of pixels, designed to be received by a television. When the Famicom chipset was designed in the early 1980s, it was considered quite an advanced 2D picture generator for video games.

It has its own address space, which typically contains 10 kilobytes of memory: 8 kilobytes of ROM or RAM on the Game Pak (possibly more with one of the common [mappers](https://www.nesdev.org/wiki/Mapper)) to store the shapes of background and sprite tiles, plus 2 kilobytes of RAM in the console to store a map or two. Two separate, smaller address spaces hold a palette, which controls which colors are associated to various indices, and OAM (Object Attribute Memory), which stores the position, orientation, shape, and color of the sprites, or independent moving objects. These are internal to the PPU itself, and while the palette is made of static memory, OAM uses dynamic memory (which will slowly decay if the PPU is not rendering).

##### Programmer's reference

- [Registers](https://www.nesdev.org/wiki/PPU_registers)
- [Pattern tables](https://www.nesdev.org/wiki/PPU_pattern_tables) (tile graphics for background and sprites)
- Background graphics
  - [Nametables](https://www.nesdev.org/wiki/PPU_nametables)
  - [Attribute tables](https://www.nesdev.org/wiki/PPU_attribute_tables)
- [OAM](https://www.nesdev.org/wiki/PPU_OAM) (sprites)
- [Palettes](https://www.nesdev.org/wiki/PPU_palettes)
- [Memory map](https://www.nesdev.org/wiki/PPU_memory_map)

- **[All PPU documentation on one page](https://www.nesdev.org/wiki/PPU_programmer_reference)** (printer-friendly)

##### Hardware behaviors

- [Frame timing](https://www.nesdev.org/wiki/PPU_frame_timing)
- [Power up state](https://www.nesdev.org/wiki/PPU_power_up_state)
- [NMI](https://www.nesdev.org/wiki/NMI)
- [Clock rate](https://www.nesdev.org/wiki/Cycle_reference_chart#Clock_rates) and other NTSC/PAL/Dendy differences
- [NTSC video](https://www.nesdev.org/wiki/NTSC_video)
- [Scrolling](https://www.nesdev.org/wiki/PPU_scrolling)
- [Rendering](https://www.nesdev.org/wiki/PPU_rendering)
- [Sprite evaluation](https://www.nesdev.org/wiki/PPU_sprite_evaluation)
- [Sprite priority](https://www.nesdev.org/wiki/PPU_sprite_priority)
- [PPU signals](https://www.nesdev.org/wiki/PPU_signals)
- [Overscan](https://www.nesdev.org/wiki/Overscan)
- [PPU pinout](https://www.nesdev.org/wiki/PPU_pinout)
- [NTSC PPU frame timing diagram](https://www.nesdev.org/wiki/File:Ppu.svg)
- [Visual 2C02](https://www.nesdev.org/wiki/Visual_2C02): A hardware-level PPU simulator
- [List of known PPU versions and variants](https://www.nesdev.org/wiki/PPU_variants)

##### Notes

- The [NTSC video](https://www.nesdev.org/wiki/NTSC_video) signal is made up of 262 scanlines, and 20 of those are spent in vblank state. After the program has received an NMI, it has about 2270 cycles to update the palette, sprites, and nametables as necessary before rendering begins.
- On NTSC systems, the PPU divides the master clock by 4 while the CPU uses the master clock divided by 12. Since both clocks are fed off the same master clock, this means that there are **exactly** three PPU ticks per CPU cycle, with no drifting over time (though the clock alignment might vary depending on when you press the Reset button).
- On PAL systems, the PPU divides the master clock by 5 while the CPU uses the master clock divided by 16. As a result, there are exactly 3.2 PPU ticks per CPU cycle.

##### See also

- [2C02 technical reference](http://nesdev.org/2C02%20technical%20reference.TXT) by Brad Taylor. (Pretty old at this point; information on the wiki might be more up-to-date.)

<!-- /item: ppu__ppu -->

## PPU OAM

<!-- source: NESdev Wiki:PPU OAM -->
<!-- item: ppu__ppu-oam -->

**分類:** PPU

### 書式

`PPU OAM`

最終編集: 2025-10-22T04:58:03Z rev 23161。出典: https://www.nesdev.org/wiki/PPU_OAM

### 説明

The OAM (Object Attribute Memory) is internal memory inside the PPU that contains a display list of up to 64 sprites, where each sprite's information occupies 4 bytes.

#### OAM (Sprite) Data

##### Byte 0 - Y position

Y position of top of sprite

Sprite data is delayed by one scanline; you must subtract 1 from the sprite's Y coordinate before writing it here. Hide a sprite by moving it down offscreen, by writing any values between #$EF-#$FF here. Sprites are never displayed on the first line of the picture, and it is impossible to place a sprite partially off the top of the screen.

##### Byte 1 - Tile/index

Tile index number

For 8x8 sprites, this is the tile number of this sprite within the pattern table selected in bit 3 of [PPUCTRL](https://www.nesdev.org/wiki/PPU_registers) ($2000).

For 8x16 sprites (bit 5 of [PPUCTRL](https://www.nesdev.org/wiki/PPU_registers) set), the PPU ignores the pattern table selection and selects a pattern table from bit 0 of this number.

```
76543210
||||||||
|||||||+- Bank ($0000 or $1000) of tiles
+++++++-- Tile number of top of sprite (0 to 254; bottom half gets the next tile)
```

Thus, the pattern table memory map for 8x16 sprites looks like this:

- $00: $0000-$001F
- $01: $1000-$101F
- $02: $0020-$003F
- $03: $1020-$103F
- $04: $0040-$005F [...]
- $FE: $0FE0-$0FFF
- $FF: $1FE0-$1FFF

##### Byte 2 - Attributes

Attributes

```
76543210
||||||||
||||||++- Palette (4 to 7) of sprite
|||+++--- Unimplemented (read 0)
||+------ Priority (0: in front of background; 1: behind background)
|+------- Flip sprite horizontally
+-------- Flip sprite vertically
```

Flipping does not change the position of the sprite's bounding box, just the position of pixels within the sprite. If, for example, a sprite covers (120, 130) through (127, 137), it'll still cover the same area when flipped. In 8x16 mode, vertical flip flips each of the subtiles and also exchanges their position; the odd-numbered tile of a vertically flipped sprite is drawn on top. This behavior differs from the behavior of the [unofficial 16x32 and 32x64 pixel sprite sizes on the Super NES](https://wiki.superfamicom.org/registers#toc-8), which [will only vertically flip each square sub-region](https://wiki.superfamicom.org/sprites).

The three unimplemented bits of each sprite's byte 2 do not exist in the PPU and always read back as 0 on PPU revisions that allow reading PPU OAM through [OAMDATA](https://www.nesdev.org/wiki/PPU_registers) ($2004). This can be emulated by ANDing byte 2 with $E3 either when writing to or when reading from OAM. Bits that have decayed also read back as 0 through OAMDATA. These are side effects of the DRAM controller precharging an internal data bus with 0 to prevent writing high-impedance values to OAM DRAM cells.<sup>[[1]](https://www.nesdev.org/wiki/PPU_OAM#cite_note-1)</sup>

##### Byte 3 - X position

X position of left side of sprite.

X-scroll values of $F9-FF results in parts of the sprite to be past the right edge of the screen, thus invisible. It is not possible to have a sprite partially visible on the left edge. Instead, left-clipping through [PPUMASK ($2001)](https://www.nesdev.org/wiki/PPU_registers) can be used to simulate this effect.

#### Details

##### DMA

Most programs write to a copy of OAM somewhere in CPU addressable RAM (often $0200-$02FF) and then copy it to OAM each frame using the [OAMDMA](https://www.nesdev.org/wiki/PPU_registers) ($4014) register. Writing N to this register causes the DMA circuitry inside the 2A03/07 to fully initialize the OAM by writing [OAMDATA](https://www.nesdev.org/wiki/PPU_registers) 256 times using successive bytes from starting at address $100*N). The CPU is suspended while the transfer is taking place.

The address range to copy from could lie outside RAM, though this is only useful for static screens with no animation.

Not counting the [OAMDMA](https://www.nesdev.org/wiki/PPU_registers) write tick, the above procedure takes 513 CPU cycles (+1 on odd CPU cycles): first one (or two) idle cycles, and then 256 pairs of alternating read/write cycles. (For comparison, an unrolled LDA/STA loop would usually take four times as long.)

##### Sprite 0 hits

Sprites are conventionally numbered 0 to 63. Sprite 0 is the sprite controlled by OAM addresses $00-$03, sprite 1 is controlled by $04-$07, ..., and sprite 63 is controlled by $FC-$FF.

While the PPU is drawing the picture, when an opaque pixel of sprite 0 overlaps an opaque pixel of the background, this is a **sprite 0 hit**. The PPU detects this condition and sets bit 6 of [PPUSTATUS](https://www.nesdev.org/wiki/PPU_registers) ($2002) to 1 starting at this pixel, letting the CPU know how far along the PPU is in drawing the picture.

Sprite 0 hit does not happen:

- If background or sprite rendering is disabled in [PPUMASK](https://www.nesdev.org/wiki/PPU_registers) ($2001)
- At x=0 to x=7 if the left-side clipping window is enabled (if bit 2 or bit 1 of PPUMASK is 0).
- At x=255, for an obscure reason related to the pixel pipeline.
- At any pixel where the background or sprite pixel is transparent (2-bit color index from the CHR pattern is %00).
- If sprite 0 hit has already occurred this frame. Bit 6 of PPUSTATUS ($2002) is cleared to 0 at dot 1 of the pre-render line. This means only the first sprite 0 hit in a frame can be detected.

Sprite 0 hit happens regardless of the following:

- Sprite priority. Sprite 0 can still hit the background from behind.
- The pixel colors. Only the CHR pattern bits are relevant, not the actual rendered colors, and *any* CHR color index except %00 is considered opaque.
- The palette. The contents of the palette are irrelevant to sprite 0 hits. For example: a black ($0F) sprite pixel can hit a black ($0F) background as long as neither is the transparent color index %00.
- The PAL PPU blanking on the left and right edges at x=0, x=1, and x=254 (see [Overscan](https://www.nesdev.org/wiki/Overscan#PAL)).

##### Sprite overlapping

[Priority between sprites](https://www.nesdev.org/wiki/PPU_sprite_priority) is determined by their address inside OAM. So to have a sprite displayed in front of another sprite in a scanline, the sprite data that occurs first will overlap any other sprites after it. For example, when sprites at OAM $0C and $28 overlap, the sprite at $0C will appear in front.

##### Internal operation

In addition to the primary OAM memory, the PPU contains 32 bytes (enough for 8 sprites) of secondary OAM memory that is not directly accessible by the program. During each visible scanline this secondary OAM is first cleared (set to all $FF), and then a linear search of the entire primary OAM is carried out to find sprites that are within y range for the **next** scanline (the *sprite evaluation* phase). The OAM data for each sprite found to be within range is copied into the secondary OAM, which is then used to initialize eight internal sprite output units.

See [PPU rendering](https://www.nesdev.org/wiki/PPU_rendering) for information on precise timing.

The reason sprites at lower addresses in OAM overlap sprites at higher addresses is that sprites at lower addresses also get assigned a lower address in the secondary OAM, and hence get assigned a lower-numbered sprite output unit during the loading phase. Output from lower-numbered sprite output units is wired inside the PPU to take priority over output from higher-numbered sprite output units.

Sprite 0 hit detection relies on the fact that sprite 0, when it is within y range for the next scanline, always gets assigned the first sprite output unit. The hit condition is basically *sprite 0 is in range* **AND** *the first sprite output unit is outputting a non-zero pixel* **AND** *the background drawing unit is outputting a non-zero pixel*. (Internally the PPU actually uses **two** flags: one to keep track of whether sprite 0 occurs on the *next* scanline, and another one—initialized from the first—to keep track of whether sprite 0 occurs on the *current* scanline. This is to avoid sprite evaluation, which takes place concurrently with potential sprite 0 hits, trampling on the second flag.)

##### Dynamic RAM decay

Because OAM is implemented with dynamic RAM instead of static RAM, the data stored in OAM memory will quickly begin to decay into random bits if it is not being refreshed. The OAM memory is refreshed once per scanline while rendering is enabled (if either the sprite or background bit is enabled via the [register at $2001](https://www.nesdev.org/wiki/PPU_registers)), but on an NTSC PPU this refresh is prevented whenever rendering is disabled.

When rendering is turned off, or during vertical blanking between frames, the OAM memory will hold stable values for a short period before it begins to decay. It will last at least as long as an NTSC vertical blank interval (~1.3ms), but not much longer than this.<sup>[[2]](https://www.nesdev.org/wiki/PPU_OAM#cite_note-2)</sup> Because of this, it is not normally useful to write to OAM outside of vertical blank, where rendering is expected to start refreshing its data soon after the write. Writes to [$4014](https://www.nesdev.org/wiki/PPU_registers) or [$2004](https://www.nesdev.org/wiki/PPU_registers) should usually be done in an NMI routine, or otherwise within vertical blanking.

If using an advanced technique like forced blanking to manually extend the vertical blank time, it may be necessary to do the OAM DMA last, before enabling rendering mid-frame, to avoid decay.

Because OAM decay is more or less random, and with timing that is sensitive to temperature or other environmental factors, it is not something a game could normally rely on. Most emulators do not simulate the decay, and suffer no compatibility problems as a result. Software developers targeting the NES hardware should be careful not to rely on this.

Because PAL machines have a much longer vertical blanking interval, the 2C07 (PAL PPU) forcibly refreshes OAM during scanlines 265 through 310 (starting 24 scanlines after the start of NMI<sup>[[3]](https://www.nesdev.org/wiki/PPU_OAM#cite_note-3)</sup><sup>[[4]](https://www.nesdev.org/wiki/PPU_OAM#cite_note-4)</sup><sup>[[5]](https://www.nesdev.org/wiki/PPU_OAM#cite_note-5)</sup>), incrementing the OAM address once every 2 pixels (except at pixel 0). This prevents the values in DRAM from decaying in the remaining 46 scanlines before the picture starts and is long enough to allow unmodified NTSC vblank code to run correctly on PAL. As a result of this, software taking advantage of PAL's longer vblank must do OAM DMA early in vblank. In exchange, OAM decay does not occur at all on the PAL NES *provided that rendering remains enabled* - if rendering is turned off, then OAM can still decay during scanlines 311 and 0-264 (and mid-frame DMA can still be performed if necessary).

#### See also

- [PPU sprite evaluation](https://www.nesdev.org/wiki/PPU_sprite_evaluation)
- [PPU sprite priority](https://www.nesdev.org/wiki/PPU_sprite_priority)
- [Sprite overflow games](https://www.nesdev.org/wiki/Sprite_overflow_games)

#### References

1. [↑](https://www.nesdev.org/wiki/PPU_OAM#cite_ref-1) ["OAM"](https://github.com/emu-russia/breaks/blob/master/BreakingNESWiki_DeepL/PPU/oam.md#oam-buffer-ob) on Breaking NES Wiki. Accessed 2022-04-19.
2. [↑](https://www.nesdev.org/wiki/PPU_OAM#cite_ref-2) [Forum post:](https://forums.nesdev.org/viewtopic.php?p=109548#p109548) Re: Just how cranky is the PPU OAM?
3. [↑](https://www.nesdev.org/wiki/PPU_OAM#cite_ref-3) [Forum post:](https://forums.nesdev.org/viewtopic.php?t=11041) OAM reading on PAL NES
4. [↑](https://www.nesdev.org/wiki/PPU_OAM#cite_ref-4) [Forum post:](https://forums.nesdev.org/viewtopic.php?t=15763) PAL NES, sprite evaluation and $2004 reads/writes
5. [↑](https://www.nesdev.org/wiki/PPU_OAM#cite_ref-5) [BreakingNESWiki:](https://github.com/ogamespec/breaks/blob/master/BreakingNESWiki_DeepL/PPU/pal.md) PAL circuit analysis

<!-- /item: ppu__ppu-oam -->

## PPU attribute tables

<!-- source: NESdev Wiki:PPU attribute tables -->
<!-- item: ppu__ppu-attribute-tables -->

**分類:** PPU

### 書式

`PPU attribute tables`

最終編集: 2024-01-16T14:13:54Z rev 21522。出典: https://www.nesdev.org/wiki/PPU_attribute_tables

### 説明

An **attribute table** is a 64-byte array at the end of each [nametable](https://www.nesdev.org/wiki/PPU_nametables) that controls which palette is assigned to each part of the background.

Each attribute table, starting at $23C0, $27C0, $2BC0, or $2FC0, is arranged as an 8x8 byte array:

```
       2xx0    2xx1    2xx2    2xx3    2xx4    2xx5    2xx6    2xx7
     ,-------+-------+-------+-------+-------+-------+-------+-------.
     |   .   |   .   |   .   |   .   |   .   |   .   |   .   |   .   |
2xC0:| - + - | - + - | - + - | - + - | - + - | - + - | - + - | - + - |
     |   .   |   .   |   .   |   .   |   .   |   .   |   .   |   .   |
     +-------+-------+-------+-------+-------+-------+-------+-------+
     |   .   |   .   |   .   |   .   |   .   |   .   |   .   |   .   |
2xC8:| - + - | - + - | - + - | - + - | - + - | - + - | - + - | - + - |
     |   .   |   .   |   .   |   .   |   .   |   .   |   .   |   .   |
     +-------+-------+-------+-------+-------+-------+-------+-------+
     |   .   |   .   |   .   |   .   |   .   |   .   |   .   |   .   |
2xD0:| - + - | - + - | - + - | - + - | - + - | - + - | - + - | - + - |
     |   .   |   .   |   .   |   .   |   .   |   .   |   .   |   .   |
     +-------+-------+-------+-------+-------+-------+-------+-------+
     |   .   |   .   |   .   |   .   |   .   |   .   |   .   |   .   |
2xD8:| - + - | - + - | - + - | - + - | - + - | - + - | - + - | - + - |
     |   .   |   .   |   .   |   .   |   .   |   .   |   .   |   .   |
     +-------+-------+-------+-------+-------+-------+-------+-------+
     |   .   |   .   |   .   |   .   |   .   |   .   |   .   |   .   |
2xE0:| - + - | - + - | - + - | - + - | - + - | - + - | - + - | - + - |
     |   .   |   .   |   .   |   .   |   .   |   .   |   .   |   .   |
     +-------+-------+-------+-------+-------+-------+-------+-------+
     |   .   |   .   |   .   |   .   |   .   |   .   |   .   |   .   |
2xE8:| - + - | - + - | - + - | - + - | - + - | - + - | - + - | - + - |
     |   .   |   .   |   .   |   .   |   .   |   .   |   .   |   .   |
     +-------+-------+-------+-------+-------+-------+-------+-------+
     |   .   |   .   |   .   |   .   |   .   |   .   |   .   |   .   |
2xF0:| - + - | - + - | - + - | - + - | - + - | - + - | - + - | - + - |
     |   .   |   .   |   .   |   .   |   .   |   .   |   .   |   .   |
     +-------+-------+-------+-------+-------+-------+-------+-------+
2xF8:|   .   |   .   |   .   |   .   |   .   |   .   |   .   |   .   |
     `-------+-------+-------+-------+-------+-------+-------+-------'
```

```
,---+---+---+---.
|   |   |   |   |
+ D1-D0 + D3-D2 +
|   |   |   |   |
+---+---+---+---+
|   |   |   |   |
+ D5-D4 + D7-D6 +
|   |   |   |   |
`---+---+---+---'
```

Each byte controls the palette of a 32×32 pixel or 4×4 tile part of the nametable and is divided into four 2-bit areas. Each area covers 16×16 pixels or 2×2 tiles, the size of a [?] block in *Super Mario Bros.* Given palette numbers topleft, topright, bottomleft, bottomright, each in the range 0 to 3, the value of the byte is

```
value = (bottomright << 6) | (bottomleft << 4) | (topright << 2) | (topleft << 0)
```

Or equivalently:

```
7654 3210
|||| ||++- Color bits 3-2 for top left quadrant of this byte
|||| ++--- Color bits 3-2 for top right quadrant of this byte
||++------ Color bits 3-2 for bottom left quadrant of this byte
++-------- Color bits 3-2 for bottom right quadrant of this byte
```

Most games for the NES use 16×16 pixel [metatiles](https://www.nesdev.org/w/index.php?title=Metatile&action=edit&redlink=1) (size of *Super Mario Bros.* ? block) or 32x32 pixel metatiles (width of **SMB** pipe) in order to align the map with the attribute areas.

#### Worked example

［画像: [File:Thwaite bg with attr grid.png](https://www.nesdev.org/wiki/File:Thwaite_bg_with_attr_grid.png)] The background in the game Thwaite, with an overlaid attribute grid.

［画像: [File:Thwaite attrs.png](https://www.nesdev.org/wiki/File:Thwaite_attrs.png)] Each 16x16 pixel color area has one of four subpalettes assigned to it, and one byte controls four color areas.

［画像: [File:Thwaite palette color sets.png](https://www.nesdev.org/wiki/File:Thwaite_palette_color_sets.png)] The background palette has one backdrop color and four three-color subpalettes.

Consider the byte at $23F2:

```
 ,---- Top left
 3 1 - Top right
 2 2 - Bottom right
 `---- Bottom left
```

The byte has color set 2 at bottom right, 2 at bottom left, 1 at top right, and 3 at top left. Thus its attribute is calculated as follows:

```
value = (bottomright << 6) | (bottomleft << 4) | (topright << 2) | (topleft << 0)
      = (2           << 6) | (2          << 4) | (1        << 2) | (3       << 0)
      = $80                | $20               | $04             | $03
      = $A7
```

To find the address of an attribute byte corresponding to a nametable address, see: [PPU scrolling: Tile and attribute fetching](https://www.nesdev.org/wiki/PPU_scrolling#Tile_and_attribute_fetching)

#### Glitches

There are some well-known glitches when rendering attributes in NES and Famicom games.

While an attribute table specifies one of four three-color palettes for each 16x16 pixel region, the left-side clipping window in [PPUMASK ($2001)](https://www.nesdev.org/wiki/PPU_registers) is only 8 pixels wide.

This is the reason why games that use either horizontal or vertical [mirroring](https://www.nesdev.org/wiki/Mirroring) modes for arbitrary-direction [scrolling](https://www.nesdev.org/wiki/PPU_scrolling) often have color artifacts on one side of the screen (on the right side in *Super Mario Bros. 3*; on the trailing side of the scroll in *Kirby's Adventure*; and at the top and bottom in *Super C*).

The game *Alfred Chicken* hides glitches on the left and right sides by using both left clipping and hiding the right side of the screen under solid-colored sprites. To mask the entire 240-scanline height, this approach would occupy 15 entries of 64 in the sprite table in 8x16 sprite mode, or 30 entries in the 8x8 mode.

#### Expansion

There are two bits of memory in the attribute table that control the palette selection for each 16x16 pixel area on the screen. Because the PPU actually fetches that memory redundantly for each 8x1 pixel area as it draws the display, it is possible for a mapper to control this memory and supply different data for each read. The [MMC5](https://www.nesdev.org/wiki/MMC5) mapper does this for its 8x8 extended attribute mode.

<!-- /item: ppu__ppu-attribute-tables -->

## PPU frame timing

<!-- source: NESdev Wiki:PPU frame timing -->
<!-- item: ppu__ppu-frame-timing -->

**分類:** PPU

### 書式

`PPU frame timing`

最終編集: 2026-10-09T07:51:10Z rev 24376。出典: https://www.nesdev.org/wiki/PPU_frame_timing

### 説明

The following behavior is tested by the [ppu_vbl_nmi_timing test ROMs](https://www.nesdev.org/wiki/Emulator_tests). Only the NTSC PPU is covered, though most probably applies to the PAL PPU.

#### Even/Odd Frames

- The PPU has an even/odd flag that is toggled every frame, regardless of whether rendering is enabled or disabled.
- With rendering disabled (background and sprites disabled in [PPUMASK ($2001)](https://www.nesdev.org/wiki/PPU_registers)), each PPU frame is 341*262=89342 PPU clocks long. There is no skipped clock every other frame.
- With rendering enabled, each odd PPU frame is one PPU clock shorter than normal. This is done by skipping the first idle tick on the first visible scanline (by jumping directly from (339,261) on the pre-render scanline to (0,0) on the first visible scanline and doing the last cycle of the last dummy nametable fetch there instead; see [this diagram](https://www.nesdev.org/wiki/File:Ppu.svg)).
- By keeping rendering disabled until after the time when the clock is skipped on odd frames, you can get a different color dot crawl pattern than normal (it looks more like that of interlace, where colors flicker between two states rather than the normal three). Presumably Battletoads (and others) encounter this, since it keeps the BG disabled until well after this time each frame.

#### CPU-PPU Clock Alignment

The NTSC PPU runs at 3 times the CPU [clock rate](https://www.nesdev.org/wiki/Cycle_reference_chart#Clock_rates), so *for a given power-up* PPU events can occur on one of three relative alignments with the CPU clock they fall within. Since the PPU divides the master clock by four, there are actually more than just three alignments possible: The beginning of a CPU tick could be offset by 0-3 master clock ticks from the nearest following PPU tick. The results below only cover one particular set of alignments, namely the one which gives the fewest number of special cases, where a read will see a change to a flag if and only if it starts at or after the PPU tick where the flag changes. (Other alignments might cause the change to be visible 1 PPU tick earlier or later; see [this thread](http://forums.nesdev.org/viewtopic.php?p=62253).)

##### Synchronizing the CPU and PPU clocks

If rendering is off, each frame will be 341*262/3 = 29780 2/3 CPU clocks long. If the CPU checks the VBL flag in a loop every 29781 clocks, the read will occur one PPU tick later relative to the start of the frame each frame, until at some point the CPU "catches up" to the location where the flag gets set. At this point, the CPU and PPU synchronization is known down the PPU tick.

```
During frame 5 below, the CPU will read the VBL flag as set, and the loop will stop.

Frame 1: ...-C---V-...
Frame 2: ...--C--V-...
Frame 3: ...---C-V-...
Frame 4: ...----CV-...
Frame 5: ...-----*-...

-: PPU tick
C: Location where the CPU starts reading $2002
V: Location where the VBL flag is set in $2002
*: Beginning of $2002 read synched with VBL flag setting

(This assumes the alignment with the fewest number of special cases as mentioned above.)
```

#### VBL Flag Timing

*See also: [NMI](https://www.nesdev.org/wiki/NMI)*

- Reading $2002 within a few PPU clocks of when VBL is set results in special-case behaviour. If $2002 is read as clear one PPU clock before a VBL, the flag is not set and the NMI is not generated for that frame. If $2002 is read as set on the same PPU clock or one after a VBL, The flag is then cleared, but the NMI for that frame is still not generated. Reading two or more PPU clocks before/after the flag is set behaves normally (reads flag's value, clears it, and doesn't affect NMI operation). This suppression behaviour is due to the $2002 read pulling the NMI line back up too quickly after it drops (NMI is active low) for the CPU to see it. (CPU inputs (like NMI) are sampled each clock.)
- On an NTSC machine, the VBL flag is cleared 6820 PPU clocks (exactly 20 scanlines) after it is set. In other words, it's cleared at the start of the pre-render scanline. (*TO DO: confirmation on [PAL NES and common PAL famiclone](https://www.nesdev.org/wiki/Cycle_reference_chart#Clock_rates)*)

#### See Also

- [PPU rendering](https://www.nesdev.org/wiki/PPU_rendering)
- [Cycle reference chart](https://www.nesdev.org/wiki/Cycle_reference_chart)

<!-- /item: ppu__ppu-frame-timing -->

## PPU glitches

<!-- source: NESdev Wiki:PPU glitches -->
<!-- item: ppu__ppu-glitches -->

**分類:** PPU

### 書式

`PPU glitches`

最終編集: 2026-05-22T19:40:19Z rev 23827。出典: https://www.nesdev.org/wiki/PPU_glitches

### 説明

### Early Writes

When the CPU writes a value, it signals that a write is happening before driving data onto the bus, leaving a brief window at the start of the write where the bus contents are [open bus](https://www.nesdev.org/wiki/Open_bus_behavior). Unfortunately, the PPU assumes the data is valid for the entire write, and for many of its registers the PPU will briefly use this open bus value. This can cause visible glitches.

In most cases, the early write value seen by the PPU is the high byte of the PPU register address, because the CPU normally fetches the high byte of the address from the instruction operand on the cycle before doing the write. Therefore, the early write value is normally $20.

#### Mitigations

Early write bugs are usually inconsequential because most PPU writes occur outside of rendering, preventing them from causing visible artifacts. Even writes that occur during rendering may only matter during specific vulnerable dots. However, for writes that may be affected, there are mitigations that work by ensuring the open bus value at the start of the write matches the value being written.

Note that the early write issue mostly matters in the case where the old and new value of a register are the same. When they are the same, an early write can cause a brief window where the value is different. However, when the two values are different, early writes only change the timing of the value transition, making it either slightly earlier or later depending on whether the early write matches the old value or new value. This means, though, that bits within the write may change at different times because different bits may match one or the other.

##### PPU open bus

The most general solution is to prime the bus using [PPU open bus](https://www.nesdev.org/wiki/Open_bus_behavior#PPU_open_bus). When a write-only PPU register is read, it will return the last value present on the PPU's internal bus, which is the last value that the CPU read from or wrote to it. This value eventually decays over long time scales of at least 1 ms, but is reliable on shorter timescales. By putting the intended value into PPU open bus and then reading this on the cycle before the write, the CPU open bus value at the start of the write will match the actual write value, preventing the PPU from briefly seeing a different value.

A PPU open bus read can be inserted between the operand read and value write by using an indexed write. These 5-cycle instructions perform a read from the target address on the 4th cycle before writing to it on the 5th cycle, in order to handle page crossings that may result in the address being off by 1 page on the 4th cycle. When writing to a write-only PPU register, this 4th cycle read will read PPU open bus. For example, to avoid the early write issue when writing to [PPUMASK](https://www.nesdev.org/wiki/PPU_registers):

```
LDA ppu_mask_value
LDX #$00
STA PPUSTATUS  ; Set the PPU open bus value by writing to a read-only register.
STA PPUMASK,X  ; Read PPU open bus from the target register before writing it.
```

or more generally:

```
; A = your value
LDX #$00
STA PPUSTATUS
STA write_only_ppu_register,X  ; Any of PPUCTRL, PPUMASK, OAMADDR, PPUSCROLL, PPUADDR
```

Note that this should not be done when writing to [PPUDATA](https://www.nesdev.org/wiki/PPU_registers), which does not have early write issues, because this register is both readable and writable, has side effects on read, and takes longer than 1 CPU cycle to handle CPU accesses.

##### Register mirrors

Because the value on the bus is normally the high byte of the PPU register address, the bus can also be primed by writing to a PPU register mirror that matches the value being written. Because mirrors only exist in the range $2000-$3FFF, this only mitigates the issue for the low 5 bits; the upper 3 bits will always be %001. However, if those bits are unaffected or inconsequential, this approach can be sufficient. For example, to safely enable rendering mid-screen:

```
LDA #$1E   ; Fully enables rendering
STA $3E01  ; Mirror of PPUMASK: (PPUMASK | ($1E << 8)) 
```

For code where the value is not fixed, all 8 bits matter, or certain register bits must change at the same time, the PPU open bus approach is likely superior.

#### Hardware explanation

The 6502, and thus also the 2A03, guarantee that R/W and address bus are stable while φ2 (or M2) are high, but do **not** guarantee the data bus is stable.

Here is a timing diagram for the 2A03G:

```
 (10ns) 0  40  80 120 160 200 240 280 320 360 400 440 480 520 560 600 640
     M2 \____________________/¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯\______
/ROMSEL __/¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯\__________________________________/¯¯¯¯ (when relevant)
/PPUSEL ____/¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯\__________________________________/¯¯ (when relevant)
    R/W ¯¯¯¯¯\_________________________________________________________ (read to write cycle)
     D0 ======ZZZZZZZZZZZZZZZZZZZZZZZZZZZ=============================Z
    R/W ____________/¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯ (write to read cycle)
```

(TODO: Add relative timing of address bus, if different from R/W)

#### Affected registers

##### [PPUCTRL](https://www.nesdev.org/wiki/PPU_registers)

In the 2C02G, the $C3 bits are processed in an asynchronous manner, and this can cause various problems:

- $01s bit: On every active scanline, a write to PPUCTRL at the exact wrong time ([write starting on dot 257](https://www.nesdev.org/wiki/PPU_scrolling#At_dot_257_of_each_scanline), ending on dot 258) can cause the left nametable to be drawn for the upcoming scanline. [[1]](https://forums.nesdev.org/viewtopic.php?t=10104) This is because the contents of [open bus](https://www.nesdev.org/wiki/Open_bus_behavior) - $20 - are used by the PPU on dot 257, setting the "base nametable" to the left one instead of the intended one. As a work-around, write to the PPU address mirror where the bottom 2 bits of the upper byte of the address match the data that will be written. [[2]](https://forums.nesdev.org/viewtopic.php?p=230450#p230450)
- $02s bit: On every active field, a write to PPUCTRL at the exact wrong time ([starting on prerender scanline dot 304](https://www.nesdev.org/wiki/PPU_scrolling#During_dots_280_to_304_of_the_pre-render_scanline_(end_of_vblank)), ending on dot 305) can cause the top nametable to be drawn for the upcoming field. Workaround is same as above.
- $40s bit: Any write to PPUCTRL during the active field can temporarily disable "output colors on EXT pins" for one pixel. This is believed to be the cause of certain bugs reported in the HDNES.
- $80s bit: Any write to PPUCTRL during the vertical blanking interval can cause the NMI output to be asserted, or deasserted, for about 80ns. However, this glitch is invisible, because the 6502 ignores its NMI input during this time.

In the 2C02A, it's known that the $18 bits in PPUMASK are also processed in an asynchronous manner, and suspected that all the other bits do also:

- $04s bit: On the 2C02A, it's believed that this will have no effect, because the write to PPUCTRL would have to occur right in the middle of incrementing the PPU address while rendering is disabled.
- $08s bit: On the 2C02A, it's believed that a write during horizontal blanking could cause exactly one bitplane of one sliver of one sprite to be fetched from the wrong pattern table.
- $10s bit: On the 2C02A, it's believed that a write during active redraw could cause exactly one bitplane of one sliver of one background tile to be fetched from the wrong pattern table.
- $20s bit: On the 2C02A, it's believed that a write at any time could cause one sprite sliver could be drawn incorrectly, specifics are unclear.

##### [PPUMASK](https://www.nesdev.org/wiki/PPU_registers)

On the 2C02G, the $81 bits are processed in an asynchronous manner and this can cause unimportant glitches:

- $01s bit: Any write to PPUMASK can, at any time, turn off the "monochrome" flag for one pixel. [[3]](https://forums.nesdev.org/viewtopic.php?p=256431#p256431)
- $80s bit: Any write to PPUMASK can, regardless of subpixel phase, turn off "blue emphasis" for **half** of one pixel. [[4]](https://forums.nesdev.org/viewtopic.php?p=256737#p256737)

In the 2C02A and 2C03B, it's known that the $38 bits in PPUMASK are also processed in an asynchronous manner, and suspected that all the other bits do also:

- $18 bits: On the 2C02A, it's known that any write to PPUMASK during active redraw can turn off rendering for one pixel, causing all the documented hazards with disabling rendering.
- $06 bits: on the 2C02A, the effects of this will be invisible under the above disabling.
- $20 bit: on the 2C03B, it's known that any write to PPUMASK can turn on "red" emphasis off for one whole pixel (a whole pixel due to how the RGB PPU works)
- $60 bits: on the 2C02A and 2C02B, it's believed to be able to turn on red emphasis and green emphasis off for one half pixel

##### [OAMADDR](https://www.nesdev.org/wiki/PPU_registers)

On the 2C02G, changes to the OAM address can cause a copy from the first address' row of memory to the second address'. Writing OAMADDR can trigger this in multiple ways, one of which is through early writes. Unfortunately, while mitigating the early write issue can make OAMADDR writes work reliably on some CPU/PPU alignments, it is not sufficient to make them work correctly in all CPU/PPU alignments.

##### [PPUADDR](https://www.nesdev.org/wiki/PPU_registers), [PPUSCROLL](https://www.nesdev.org/wiki/PPU_registers)

On the 2C02G, any write starting on dot 257 and ending on dot 258 that updates coarse X in "t" can cause the same symptoms as writes to PPUCTRL. [[5]](https://forums.nesdev.org/viewtopic.php?p=230503#p230503)

##### [PPUADDR](https://www.nesdev.org/wiki/PPU_registers)

Any second write to PPUADDR will immediately change update the lower three bits of coarse X and five bits of coarse Y to the value of open bus, and will then (on the next pixel, except as covered by the dot 257/258 glitch mentioned above) write the correct value. This is usually invisible but can cause an incorrect sliver.

##### [PPUSCROLL](https://www.nesdev.org/wiki/PPU_registers)

Any first write to PPUSCROLL will immediately change fine X to the value of open bus, and will then (on the next pixel) correct fine X.

### PPU-internal bus conflicts

Any time the PPU both increments v and reloads v from t on the same dot, a bus conflict occurs that sets both v and t to the bitwise AND of the two v inputs. This bus conflict affects just the components that were being incremented (X and/or Y).

This can happen (at least) two different ways:

- A [second write of PPUADDR](https://www.nesdev.org/wiki/PPU_scrolling) (loading a new scroll location) so that the t to v copy occurs at the same time that the [Y bits are incremented](https://www.nesdev.org/wiki/PPU_scrolling#At_dot_256_of_each_scanline) (dot 256) or the [coarse X bits are incremented](https://www.nesdev.org/wiki/PPU_scrolling#Between_dot_328_of_a_scanline,_and_256_of_the_next_scanline) (the last dot of every set of 4 background memory fetches). [[6]](https://forums.nesdev.org/viewtopic.php?t=18092)
- A [read or write of PPUDATA](https://www.nesdev.org/wiki/PPU_scrolling) so that the resulting fine Y and coarse X increments occur at the same time the PPU naturally reloads v from t (dot 257 on each rendering scanline, or dot 304 of the prerender scanline).

<!-- /item: ppu__ppu-glitches -->

## PPU memory map

<!-- source: NESdev Wiki:PPU memory map -->
<!-- item: ppu__ppu-memory-map -->

**分類:** PPU

### 書式

`PPU memory map`

最終編集: 2025-06-20T02:13:58Z rev 22765。出典: https://www.nesdev.org/wiki/PPU_memory_map

### 説明

##### PPU memory map

The [PPU](https://www.nesdev.org/wiki/PPU) addresses a 14-bit (16kB) address space, $0000-$3FFF, completely separate from the CPU's address bus. It is either directly accessed by the PPU itself, or via the CPU with [memory mapped registers](https://www.nesdev.org/wiki/PPU_registers) at $2006 and $2007.

| Address range | Size | Description | Mapped by |
|---|---|---|---|
| $0000-$0FFF | $1000 | [Pattern table](https://www.nesdev.org/wiki/PPU_pattern_tables) 0 | Cartridge |
| $1000-$1FFF | $1000 | Pattern table 1 | Cartridge |
| $2000-$23BF | $03c0 | [Nametable](https://www.nesdev.org/wiki/PPU_nametables) 0 | Cartridge |
| $23C0-$23FF | $0040 | [Attribute table](https://www.nesdev.org/wiki/PPU_attribute_tables) 0 | Cartridge |
| $2400-$27BF | $03c0 | Nametable 1 | Cartridge |
| $27C0-$27FF | $0040 | Attribute table 1 | Cartridge |
| $2800-$2BBF | $03c0 | Nametable 2 | Cartridge |
| $2BC0-$2BFF | $0040 | Attribute table 2 | Cartridge |
| $2C00-$2FBF | $03c0 | Nametable 3 | Cartridge |
| $2FC0-$2FFF | $0040 | Attribute table 3 | Cartridge |
| $3000-$3EFF | $0F00 | Unused | Cartridge |
| $3F00-$3F1F | $0020 | [Palette RAM](https://www.nesdev.org/wiki/PPU_palettes) indexes | Internal to PPU |
| $3F20-$3FFF | $00E0 | Mirrors of $3F00-$3F1F | Internal to PPU |

#### Hardware mapping

The NES has 2kB of RAM dedicated to the PPU, usually mapped to the nametable address space from $2000-$2FFF, but this can be rerouted through custom cartridge wiring. The mappings above are the addresses from which the PPU uses to fetch data during rendering. The actual devices that the PPU fetches pattern, name table and attribute table data from is configured by the cartridge.

- $0000-1FFF is normally mapped by the cartridge to a [CHR-ROM or CHR-RAM](https://www.nesdev.org/wiki/CHR_ROM_vs._CHR_RAM), often with a bank switching mechanism.

- $2000-2FFF is normally mapped to the 2kB NES internal VRAM, providing 2 nametables with a [mirroring](https://www.nesdev.org/wiki/Mirroring#Nametable_Mirroring) configuration controlled by the cartridge, but it can be partly or fully remapped to ROM or RAM on the cartridge, allowing up to 4 simultaneous nametables.

- $3000-3EFF is usually a mirror of the 2kB region from $2000-2EFF. The PPU does not render from this address range, so this space has negligible utility.

- $3F00-3FFF is not configurable, always mapped to the internal palette control.

#### OAM

In addition, the PPU internally contains 256 bytes of memory known as [Object Attribute Memory](https://www.nesdev.org/wiki/PPU_OAM) which determines how sprites are rendered. The CPU can manipulate this memory through [memory mapped registers](https://www.nesdev.org/wiki/PPU_registers) at [OAMADDR](https://www.nesdev.org/wiki/PPU_registers) ($2003), [OAMDATA](https://www.nesdev.org/wiki/PPU_registers) ($2004), and [OAMDMA](https://www.nesdev.org/wiki/PPU_registers) ($4014). OAM can be viewed as an array with 64 entries. Each entry has 4 bytes: the sprite Y coordinate, the sprite tile number, the sprite attribute, and the sprite X coordinate.

| Address Low Nibble | Description |
|---|---|
| $0, $4, $8, $C | Sprite Y coordinate |
| $1, $5, $9, $D | Sprite tile # |
| $2, $6, $A, $E | Sprite attribute |
| $3, $7, $B, $F | Sprite X coordinate |

<!-- /item: ppu__ppu-memory-map -->

## PPU nametables

<!-- source: NESdev Wiki:PPU nametables -->
<!-- item: ppu__ppu-nametables -->

**分類:** PPU

### 書式

`PPU nametables`

最終編集: 2025-05-14T00:51:07Z rev 22659。出典: https://www.nesdev.org/wiki/PPU_nametables

### 説明

A **nametable** is a 1024 byte area of memory used by the PPU to lay out backgrounds. Each byte in the nametable controls one 8x8 pixel character cell, and each nametable has 30 rows of 32 tiles each, for 960 ($3C0) bytes; the 64 ($40) remaining bytes are used by each nametable's [attribute table](https://www.nesdev.org/wiki/PPU_attribute_tables). With each tile being 8x8 pixels, this makes a total of 256x240 pixels in one map, the same size as one full screen.

```
     (0,0)     (256,0)     (511,0)
       +-----------+-----------+
       |           |           |
       |           |           |
       |   $2000   |   $2400   |
       |           |           |
       |           |           |
(0,240)+-----------+-----------+(511,240)
       |           |           |
       |           |           |
       |   $2800   |   $2C00   |
       |           |           |
       |           |           |
       +-----------+-----------+
     (0,479)   (256,479)   (511,479)
```

*See also: [PPU memory map](https://www.nesdev.org/wiki/PPU_memory_map)*

#### Mirroring

*Main article: [Mirroring](https://www.nesdev.org/wiki/Mirroring)*

The NES has four logical nametables, arranged in a 2x2 pattern. Each occupies a 1 KiB chunk of PPU address space, starting at $2000 at the top left, $2400 at the top right, $2800 at the bottom left, and $2C00 at the bottom right.

But the NES system board itself has only 2 KiB of VRAM (called CIRAM, stored in a separate SRAM chip), enough for two physical nametables; hardware on the cartridge controls address bit 10 of CIRAM to map one nametable on top of another.

- Horizontal arrangement: $2000 and $2800 contain the first nametable, and $2400 and $2C00 contain the second nametable (e.g. *Super Mario Bros.*), accomplished by connecting CIRAM A10 to PPU A10
- Vertical arrangement: $2000 and $2400 contain the first nametable, and $2800 and $2C00 contain the second nametable (e.g. *Kid Icarus*), accomplished by connecting CIRAM A10 to PPU A11
- Single-screen: All nametables refer to the same memory at any given time, and the mapper directly manipulates CIRAM A10 (e.g. many [Rare](https://www.nesdev.org/wiki/Rare) games using [AxROM](https://www.nesdev.org/wiki/AxROM))
- Four-screen nametables: The cartridge contains additional VRAM used for all nametables (e.g. *Gauntlet*, *Rad Racer 2*)
- Other: Some advanced mappers can present arbitrary combinations of CIRAM, VRAM, or even CHR ROM in the nametable area. Such exotic setups are rarely used.

#### Background evaluation

*Main article: [PPU rendering](https://www.nesdev.org/wiki/PPU_rendering)*

Conceptually, the PPU does this 33 times for each scanline:

1. Fetch a nametable entry from $2000-$2FFF.
2. Fetch the corresponding attribute table entry from $23C0-$2FFF and increment the current VRAM address within the same row.
3. Fetch the low-order byte of an 8x1 pixel sliver of pattern table from $0000-$0FF7 or $1000-$1FF7.
4. Fetch the high-order byte of this sliver from an address 8 bytes higher.
5. Turn the attribute data and the pattern table data into palette indices, and combine them with data from [sprite data](https://www.nesdev.org/wiki/PPU_sprite_evaluation) using [priority](https://www.nesdev.org/wiki/PPU_sprite_priority).

It also does a fetch of a 34th (nametable, attribute, pattern) tuple that is never used, but some [mappers](https://www.nesdev.org/wiki/Mapper) rely on this fetch for timing purposes.

#### See also

- [PPU attribute tables](https://www.nesdev.org/wiki/PPU_attribute_tables)

<!-- /item: ppu__ppu-nametables -->

## PPU palettes

<!-- source: NESdev Wiki:PPU palettes -->
<!-- item: ppu__ppu-palettes -->

**分類:** PPU

### 書式

`PPU palettes`

最終編集: 2026-09-13T13:03:03Z rev 24257。出典: https://www.nesdev.org/wiki/PPU_palettes

### 説明

The NES has a limited selection of color outputs. A 6-bit value in the palette memory area corresponds to one of 64 outputs. The [emphasis](https://www.nesdev.org/wiki/Colour_emphasis) bits of the [PPUMASK](https://www.nesdev.org/wiki/PPU_registers) register ($2001) provide an additional color modifier.

For more information on how the colors are generated on an NTSC NES, see: [NTSC video](https://www.nesdev.org/wiki/NTSC_video). For additional information on how the colors are generated on a PAL NES, see: [PAL video](https://www.nesdev.org/wiki/PAL_video).

#### Palette RAM

|  | Palette 0 | Palette 1 | Palette 2 | Palette 3 |  |  |  |  |  |  |  |  |  |  |  |  |  |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $x0 | $x1 | $x2 | $x3 | $x4 | $x5 | $x6 | $x7 | $x8 | $x9 | $xA | $xB | $xC | $xD | $xE | $xF |  |  |
| Background | $3F0x | *0** | 1 | 2 | 3 | *0* | 1 | 2 | 3 | *0* | 1 | 2 | 3 | *0* | 1 | 2 | 3 |
| Sprite | $3F1x | 1 | 2 | 3 | 1 | 2 | 3 | 1 | 2 | 3 | 1 | 2 | 3 |  |  |  |  |

*** Note: Entry 0 of palette 0 is used as the backdrop color.**

Backgrounds and sprites each have 4 palettes of 4 colors, located at $3F00-$3F1F in VRAM. Each byte in this palette RAM contains a 6-bit color value referencing one of the PPU's [64 colors](https://www.nesdev.org/wiki/PPU_palettes#Palettes). Entry 0 of each palette is unique in that it is transparent, so its color value is [normally unused](https://www.nesdev.org/wiki/PPU_palettes#Backdrop_override). However, because of the PPU's [EXT functionality](https://www.nesdev.org/wiki/PPU_rendering#Drawing_overview), entry 0 of palette 0 has the unique behavior of being the *[backdrop color](https://www.nesdev.org/wiki/PPU_palettes#Backdrop_color)*. The backdrop color is the single color shown behind both the background and sprites, wherever both layers are transparent. Artistically, the backdrop color is usually considered a fourth color of the background and is sometimes called the *universal background color*.

A single element on the screen can only use a single palette. For backgrounds, this is usually a [16x16 pixel region](https://www.nesdev.org/wiki/PPU_attribute_tables), but may be as small as an 8x1 pixel *sliver* with assistance from a cartridge mapper. For sprites, this is a single sprite object, which is [8x8 or 8x16 pixels](https://www.nesdev.org/wiki/PPU_OAM), depending on the current sprite size. The palette is selected with a 2-bit value referred to as *attributes*.

Ultimately, the color of a pixel is determined by background vs sprite (which selects the set of 4 palettes), the 2 bits of attributes (which select 1 of those 4 palettes), and the 2 bits of graphics or tile *pattern* data (which select the color from that palette). These create a 5-bit index into palette RAM:

```
4bit0
-----
SAAPP
|||||
|||++- Pixel value from tile pattern data
|++--- Palette number from attributes
+----- Background/Sprite select
```

Note that entry 0 of each palette is also unique in that its color value is shared between the background and sprite palettes, so writing to either one updates the same internal storage. This means that the backdrop color can be written through both $3F00 and $3F10. Palette RAM as a whole is also [mirrored](https://www.nesdev.org/wiki/Mirroring#Memory_Mirroring) through the entire $3F00-$3FFF region.

#### Color Value Significance (Hue / Value)

As in some second-generation game consoles, values in the NES palette are based on [hue and brightness](https://en.wikipedia.org/wiki/HSL_and_HSV):

```
5 bit 0
-------
VV HHHH
|| ||||
|| ++++- Hue (phase, determines NTSC/PAL chroma)
++------ Value (voltage, determines NTSC/PAL luma)
```

Hue $0 is light gray, $1-$C are blue to red to green to cyan, $D is dark gray, and $E-$F are mirrors of $1D (black).

It works this way because of the way colors are represented in a composite NTSC or PAL signal, with the phase of a color subcarrier controlling the hue. For details regarding signal generation and color decoding, see [NTSC video](https://www.nesdev.org/wiki/NTSC_video).

The canonical code for "black" is $0F.

The 2C03 RGB PPU used in the PlayChoice-10 and 2C05-99 in the Famicom Titler renders hue $D as black, not dark gray. The 2C04 PPUs used in many [Vs. System](https://www.nesdev.org/wiki/Vs._System) arcade games have completely different palettes as a copy protection measure.

#### Palettes

The 2C02 (NTSC) and 2C07 (PAL) PPU is used to generate an analog composite video signal. These were used in most home consoles.

The 2C03, 2C04, and 2C05, on the other hand, all output analog red, green, blue, and sync (RGBS) signals. The sync signal contains horizontal and vertical sync pulses in the same format as an all-black composite signal. Each of the three video channels uses a 3-bit DAC driven by a look-up table in a 64x9-bit ROM inside the PPU. The look-up tables (one digit for each of red, green, and blue, in order) are given below.

RGB PPUs were used mostly in arcade machines (e.g. [Vs. System](https://www.nesdev.org/wiki/Vs._System), Playchoice 10), as well as the Sharp Famicom Titler.

##### 2C02

The RF Famicom, AV Famicom, NES (both front- and top-loading), and the North American version of the Sharp Nintendo TV use the 2C02 PPU. Unlike some other consoles' video circuits, the 2C02 does not generate RGB video and then encode that to composite. Instead it generates [NTSC video](https://www.nesdev.org/wiki/NTSC_video) directly in the composite domain, decoded by the television receiver into RGB to drive its picture tube.

| ［画像: [File:画像](https://www.nesdev.org/wiki/File:%E7%94%BB%E5%83%8F)] | Do not use color $0D. It results in a "blacker than black" signal that may cause problems for some TVs. Further details on $0D and its effects can be found [here.](https://www.nesdev.org/wiki/Color_%240D_games) |
|---|---|

Most emulators can use a predefined palette, such as one commonly stored in common [.pal](https://www.nesdev.org/wiki/.pal) format, in which each triplet represents the 8bpc sRGB color that results from decoding a large flat area with a given palette value.

The palette seen on real hardware connected to a real television set has at least four sources of variation:

- variation in impedance mismatch between console and television set; this variance leads to different signal reflections with different [differential phase distortion](https://www.nesdev.org/wiki/NTSC_video#Differential_Phase_Distortion), which manifests itself in brighter colors losing saturation and shifting in hue.
- variation in user-adjustable settings of the television set (in particular, hue and saturation);
- variation in how television sets decode composite video into their native RGB display colorspace;
- variation in the native RGB colorspaces of television sets (red/green/blue phosphor chromaticities, color temperature).

The combined effect is that no single composite palette can match the intended display of every possible game title. Nintendo never specified a reference monitor to licensed developers, either. Emulators reproducing a palette or a signal decoding chain must decide on parameters for differential phase distortion, user-adjustable hue and saturation, composite decoding and assumed monitor colorimetry. For composite decoding and assumed monitor colorimetry, the coefficients from published standards such as SMPTE 170M can serve as reasonable defaults.

See [this page](https://www.nesdev.org/wiki/NTSC_video#Composite_decoding) for more details on a general algorithm to decode a PPU composite signal to color RGB.

Some tools for generating a palette include [one by Bisqwit](http://bisqwit.iki.fi/utils/nespalette.php) and [one by Drag](http://drag.wootest.net/misc/palgen.html). These simulate generating a large area of one flat color and then decoding that with the adjustment knobs set to various settings.

The following palette was generated using [pally v0.23.0](https://github.com/Gumball2415/pally) with the following arguments:

```
pally.py --skip-plot -cld -phd 4 -blp 7.5 -e -o docs/NESDev/2C02G_U_wiki.pal
```

Download: [File:2C02G U wiki.pal](https://www.nesdev.org/wiki/File:2C02G_U_wiki.pal)

| $00 | $01 | $02 | $03 | $04 | $05 | $06 | $07 | $08 | $09 | $0A | $0B | $0C | [$0D](https://www.nesdev.org/wiki/Color_%240D_games#Effects) | $0E | $0F |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $10 | $11 | $12 | $13 | $14 | $15 | $16 | $17 | $18 | $19 | $1A | $1B | $1C | $1D | $1E | $1F |
| $20 | $21 | $22 | $23 | $24 | $25 | $26 | $27 | $28 | $29 | $2A | $2B | $2C | $2D | $2E | $2F |
| $30 | $31 | $32 | $33 | $34 | $35 | $36 | $37 | $38 | $39 | $3A | $3B | $3C | $3D | $3E | $3F |

The 2C02 composite output does not output a 7.5 IRE black setup, instead having 0 IRE for black (`$0F`).

Some TVs or NTSC regions (such as NTSC in Japan) also do not use the 7.5 IRE setup black level, instead directly using the blank level. This results in colors that may appear brighter near the dark row colors.

The following palette was generated using [pally v0.23.0](https://github.com/Gumball2415/pally) with the following arguments:

```
pally.py --skip-plot -cld -phd 4 -e -o docs/NESDev/2C02G_J_wiki.pal
```

Download: [File:2C02G J wiki.pal](https://www.nesdev.org/wiki/File:2C02G_J_wiki.pal)

| $00 | $01 | $02 | $03 | $04 | $05 | $06 | $07 | $08 | $09 | $0A | $0B | $0C | [$0D](https://www.nesdev.org/wiki/Color_%240D_games#Effects) | $0E | $0F |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $10 | $11 | $12 | $13 | $14 | $15 | $16 | $17 | $18 | $19 | $1A | $1B | $1C | $1D | $1E | $1F |
| $20 | $21 | $22 | $23 | $24 | $25 | $26 | $27 | $28 | $29 | $2A | $2B | $2C | $2D | $2E | $2F |
| $30 | $31 | $32 | $33 | $34 | $35 | $36 | $37 | $38 | $39 | $3A | $3B | $3C | $3D | $3E | $3F |

##### 2C07

The PAL PPU (2C07) generates a composite [PAL video](https://www.nesdev.org/wiki/PAL_video) signal, which has a -15 degree hue shift relative to the 2C02 due to a different colorburst reference phase generated by the PPU ($x7 rather than $x8), in addition to the PAL colorburst phase being defined as -U ± 45 degrees.

Like NTSC, the PAL composite signal is affected by differential phase distortion to the same degree, if not slightly worse. Unlike NTSC, PAL composite has a mechanism to correct hue errors by shifting the phase of the colorburst reference on every line; thus on average, the colors on the 2C07 will remain consistent on most PAL sets at the cost of slight further saturation loss.

The following palette was generated using [pally v0.24.1](https://github.com/Gumball2415/pally) with the following arguments:

```
python3 pally.py --skip-plot -cld -ppu "2C07" -phd 4 --delay-line-filter -e -o docs/NESDev/2C07_wiki.pal
```

Download: [File:2C07 wiki.pal](https://www.nesdev.org/wiki/File:2C07_wiki.pal)

| $00 | $01 | $02 | $03 | $04 | $05 | $06 | $07 | $08 | $09 | $0A | $0B | $0C | [$0D](https://www.nesdev.org/wiki/Color_%240D_games#Effects) | $0E | $0F |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $10 | $11 | $12 | $13 | $14 | $15 | $16 | $17 | $18 | $19 | $1A | $1B | $1C | $1D | $1E | $1F |
| $20 | $21 | $22 | $23 | $24 | $25 | $26 | $27 | $28 | $29 | $2A | $2B | $2C | $2D | $2E | $2F |
| $30 | $31 | $32 | $33 | $34 | $35 | $36 | $37 | $38 | $39 | $3A | $3B | $3C | $3D | $3E | $3F |

##### 2C03 and 2C05

This palette is intentionally similar to the NES's standard palette, but notably is missing the greys in entries $2D and $3D. The 2C03 is used in *Vs. Duck Hunt*, *Vs. Tennis*, all PlayChoice games, and the [Sharp C1](https://www.nesdev.org/wiki/Sharp_C1) (Famicom TV). The 2C05 is used in some later Vs. games as a copy protection measure. A variant of the 2C05 without copy protection measures is present in the Sharp Famicom Titler, albeit with adjustments to the output (see below). Both have historically been used in RGB mods for the NES, as a circuit implementing `A0' = A0 xor (A1 nor A2)` can swap PPUCTRL and PPUMASK to make a 2C05 behave as a 2C03.

The formula for mapping the DAC integer channel value to 8-bit per channel color is `C = 255 * DAC / 7`.

Download: [File:2C03 wiki.pal](https://www.nesdev.org/wiki/File:2C03_wiki.pal)

|  | $x0 | $x1 | $x2 | $x3 | $x4 | $x5 | $x6 | $x7 | $x8 | $x9 | $xA | $xB | $xC | $xD | $xE | $xF |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $0x | 333 | 014 | 006 | 326 | 403 | 503 | 510 | 420 | 320 | 120 | 031 | 040 | 022 | 000 | 000 | 000 |
| $1x | 555 | 036 | 027 | 407 | 507 | 704 | 700 | 630 | 430 | 140 | 040 | 053 | 044 | 000 | 000 | 000 |
| $2x | 777 | 357 | 447 | 637 | 707 | 737 | 740 | 750 | 660 | 360 | 070 | 276 | 077 | 000 | 000 | 000 |
| $3x | 777 | 567 | 657 | 757 | 747 | 755 | 764 | 772 | 773 | 572 | 473 | 276 | 467 | 000 | 000 | 000 |

Note that some of the colors are duplicates: $0B and $1A = 040, $2B and $3B = 276.

Monochrome works the same as the 2C02 (consistent across **all** RGB PPUs), but unlike the 2C02, emphasis on the RGB chips works differently; rather than "darkening" the specific color chosen, it sets the corresponding channel to full brightness instead.

##### 2C05-99

The Sharp Famicom Titler (AN-510) contains a RC2C05-99 PPU, whose RGB output is fed into a [X0858CE](https://www.nesdev.org/wiki/X0858CE) transcoder chip. This chip handles the conversion from RGBS into Composite, and S-Video. The additional components outside the chip reduce the saturation of the output palette by half with the use of a voltage divider<sup>[[1]](https://www.nesdev.org/wiki/PPU_palettes#cite_note-1)</sup>, specifically both the R-Y and B-Y color difference channels on pin 11 and pin 12 (`U = U * 0.5; V = V * 0.5`). This was likely done due to the highly saturated colors of RGB video, especially the 2C05-99's raw RGBS output, which may cause excessive color bleed on composite video.

Otherwise, the raw internal palette of the 2C05-99 PPU itself is believed to be identical to that of the 2C03.

| $00 | $01 | $02 | $03 | $04 | $05 | $06 | $07 | $08 | $09 | $0A | $0B | $0C | $0D | $0E | $0F |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $10 | $11 | $12 | $13 | $14 | $15 | $16 | $17 | $18 | $19 | $1A | $1B | $1C | $1D | $1E | $1F |
| $20 | $21 | $22 | $23 | $24 | $25 | $26 | $27 | $28 | $29 | $2A | $2B | $2C | $2D | $2E | $2F |
| $30 | $31 | $32 | $33 | $34 | $35 | $36 | $37 | $38 | $39 | $3A | $3B | $3C | $3D | $3E | $3F |

##### 2C04

All four 2C04 PPUs contain the same master palette, but in different permutations. It's almost a superset of the 2C03/5 palette, adding four greys, six other colors, and making the bright yellow more pure.

Much like the 2C03 and 2C02, using the greyscale bit in [PPUMASK](https://www.nesdev.org/wiki/PPU_registers) will remap the palette by index, not by color. This means that with the scrambled palettes, each row will remap to the colors in the $0X column for that 2C04 version.

Visualization tool: [RGB PPU Palette Converter](https://www.nesdev.org/rgbppu/)

**No version of the 2C04 was ever made with the below ordering**, but it shows the similarity to the 2C03:

| 333 | 014 | 006 | 326 | 403 | 503 | 510 | 420 | 320 | 120 | 031 | 040 | 022 | 111 | 003 | 020 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 555 | 036 | 027 | 407 | 507 | 704 | 700 | 630 | 430 | 140 | 040 | 053 | 044 | 222 | 200 | 310 |
| 777 | 357 | 447 | 637 | 707 | 737 | 740 | 750 | 660 | 360 | 070 | 276 | 077 | 444 | 000 | 000 |
| 777 | 567 | 657 | 757 | 747 | 755 | 764 | 770 | 773 | 572 | 473 | 276 | 467 | 666 | 653 | 760 |

The [PPUMASK](https://www.nesdev.org/wiki/PPU_registers) monochrome bit has the same implementation as on the 2C02, and so it has an unintuitive effect on the 2C04 PPUs; rather than forcing colors to grayscale, it instead forces them to the first column.

###### RP2C04-0001

MAME's source claims that *Baseball*, *Freedom Force*, *Gradius*, *Hogan's Alley*, *Mach Rider*, *Pinball*, and *Platoon* require this palette.

```
755,637,700,447,044,120,222,704,777,333,750,503,403,660,320,777
357,653,310,360,467,657,764,027,760,276,000,200,666,444,707,014
003,567,757,070,077,022,053,507,000,420,747,510,407,006,740,000
000,140,555,031,572,326,770,630,020,036,040,111,773,737,430,473
```

Palette colors

|  | $x0 | $x1 | $x2 | $x3 | $x4 | $x5 | $x6 | $x7 | $x8 | $x9 | $xA | $xB | $xC | $xD | $xE | $xF |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $0x | 755 | 637 | 700 | 447 | 044 | 120 | 222 | 704 | 777 | 333 | 750 | 503 | 403 | 660 | 320 | 777 |
| $1x | 357 | 653 | 310 | 360 | 467 | 657 | 764 | 027 | 760 | 276 | 000 | 200 | 666 | 444 | 707 | 014 |
| $2x | 003 | 567 | 757 | 070 | 077 | 022 | 053 | 507 | 000 | 420 | 747 | 510 | 407 | 006 | 740 | 000 |
| $3x | 000 | 140 | 555 | 031 | 572 | 326 | 770 | 630 | 020 | 036 | 040 | 111 | 773 | 737 | 430 | 473 |

###### RP2C04-0002

MAME's source claims that *Castlevania*, *Mach Rider (Endurance Course)*, *Raid on Bungeling Bay*, *Slalom*, *Soccer*, *Stroke & Match Golf* (both versions), and *Wrecking Crew* require this palette.

```
000,750,430,572,473,737,044,567,700,407,773,747,777,637,467,040
020,357,510,666,053,360,200,447,222,707,003,276,657,320,000,326
403,764,740,757,036,310,555,006,507,760,333,120,027,000,660,777
653,111,070,630,022,014,704,140,000,077,420,770,755,503,031,444
```

Palette colors

|  | $x0 | $x1 | $x2 | $x3 | $x4 | $x5 | $x6 | $x7 | $x8 | $x9 | $xA | $xB | $xC | $xD | $xE | $xF |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $0x | 000 | 750 | 430 | 572 | 473 | 737 | 044 | 567 | 700 | 407 | 773 | 747 | 777 | 637 | 467 | 040 |
| $1x | 020 | 357 | 510 | 666 | 053 | 360 | 200 | 447 | 222 | 707 | 003 | 276 | 657 | 320 | 000 | 326 |
| $2x | 403 | 764 | 740 | 757 | 036 | 310 | 555 | 006 | 507 | 760 | 333 | 120 | 027 | 000 | 660 | 777 |
| $3x | 653 | 111 | 070 | 630 | 022 | 014 | 704 | 140 | 000 | 077 | 420 | 770 | 755 | 503 | 031 | 444 |

###### RP2C04-0003

MAME's source claims that *Balloon Fight*, *Dr. Mario*, *Excitebike* (US), *Goonies*, and *Soccer* require this palette.

```
507,737,473,555,040,777,567,120,014,000,764,320,704,666,653,467
447,044,503,027,140,430,630,053,333,326,000,006,700,510,747,755
637,020,003,770,111,750,740,777,360,403,357,707,036,444,000,310
077,200,572,757,420,070,660,222,031,000,657,773,407,276,760,022
```

Palette colors

|  | $x0 | $x1 | $x2 | $x3 | $x4 | $x5 | $x6 | $x7 | $x8 | $x9 | $xA | $xB | $xC | $xD | $xE | $xF |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $0x | 507 | 737 | 473 | 555 | 040 | 777 | 567 | 120 | 014 | 000 | 764 | 320 | 704 | 666 | 653 | 467 |
| $1x | 447 | 044 | 503 | 027 | 140 | 430 | 630 | 053 | 333 | 326 | 000 | 006 | 700 | 510 | 747 | 755 |
| $2x | 637 | 020 | 003 | 770 | 111 | 750 | 740 | 777 | 360 | 403 | 357 | 707 | 036 | 444 | 000 | 310 |
| $3x | 077 | 200 | 572 | 757 | 420 | 070 | 660 | 222 | 031 | 000 | 657 | 773 | 407 | 276 | 760 | 022 |

###### RP2C04-0004

MAME's source claims that *Clu Clu Land*, *Excitebike* (Japan), *Ice Climber* (both versions), and *Super Mario Bros.* require this palette.

```
430,326,044,660,000,755,014,630,555,310,070,003,764,770,040,572
737,200,027,747,000,222,510,740,653,053,447,140,403,000,473,357
503,031,420,006,407,507,333,704,022,666,036,020,111,773,444,707
757,777,320,700,760,276,777,467,000,750,637,567,360,657,077,120
```

Palette colors

|  | $x0 | $x1 | $x2 | $x3 | $x4 | $x5 | $x6 | $x7 | $x8 | $x9 | $xA | $xB | $xC | $xD | $xE | $xF |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $0x | 430 | 326 | 044 | 660 | 000 | 755 | 014 | 630 | 555 | 310 | 070 | 003 | 764 | 770 | 040 | 572 |
| $1x | 737 | 200 | 027 | 747 | 000 | 222 | 510 | 740 | 653 | 053 | 447 | 140 | 403 | 000 | 473 | 357 |
| $2x | 503 | 031 | 420 | 006 | 407 | 507 | 333 | 704 | 022 | 666 | 036 | 020 | 111 | 773 | 444 | 707 |
| $3x | 757 | 777 | 320 | 700 | 760 | 276 | 777 | 467 | 000 | 750 | 637 | 567 | 360 | 657 | 077 | 120 |

###### Games compatible with multiple different PPUs

Some games don't require that arcade owners have the correct physical PPU.

At the very least, the following games use some of the DIP switches to support multiple different PPUs:

- Atari RBI Baseball
- Battle City
- Star Luster
- Super Sky Kid
- Super Xevious
- Tetris (Tengen)
- TKO Boxing

###### LUT approach

Emulator authors may implement the 2C04 variants as a LUT indexing the "ordered" palette. This has the added advantage of being able to use preexisting .pal files if the end user wishes to do so.

Repeating colors such as 000 and 777 may index into the same entry of the "ordered" palette, as this is functionally identical.

```
 const unsigned char PaletteLUT_2C04_0001 [64] ={
    0x35,0x23,0x16,0x22,0x1C,0x09,0x1D,0x15,0x20,0x00,0x27,0x05,0x04,0x28,0x08,0x20,
    0x21,0x3E,0x1F,0x29,0x3C,0x32,0x36,0x12,0x3F,0x2B,0x2E,0x1E,0x3D,0x2D,0x24,0x01,
    0x0E,0x31,0x33,0x2A,0x2C,0x0C,0x1B,0x14,0x2E,0x07,0x34,0x06,0x13,0x02,0x26,0x2E,
    0x2E,0x19,0x10,0x0A,0x39,0x03,0x37,0x17,0x0F,0x11,0x0B,0x0D,0x38,0x25,0x18,0x3A
};

const unsigned char PaletteLUT_2C04_0002 [64] ={
    0x2E,0x27,0x18,0x39,0x3A,0x25,0x1C,0x31,0x16,0x13,0x38,0x34,0x20,0x23,0x3C,0x0B,
    0x0F,0x21,0x06,0x3D,0x1B,0x29,0x1E,0x22,0x1D,0x24,0x0E,0x2B,0x32,0x08,0x2E,0x03,
    0x04,0x36,0x26,0x33,0x11,0x1F,0x10,0x02,0x14,0x3F,0x00,0x09,0x12,0x2E,0x28,0x20,
    0x3E,0x0D,0x2A,0x17,0x0C,0x01,0x15,0x19,0x2E,0x2C,0x07,0x37,0x35,0x05,0x0A,0x2D
};

const unsigned char PaletteLUT_2C04_0003 [64] ={
    0x14,0x25,0x3A,0x10,0x0B,0x20,0x31,0x09,0x01,0x2E,0x36,0x08,0x15,0x3D,0x3E,0x3C,
    0x22,0x1C,0x05,0x12,0x19,0x18,0x17,0x1B,0x00,0x03,0x2E,0x02,0x16,0x06,0x34,0x35,
    0x23,0x0F,0x0E,0x37,0x0D,0x27,0x26,0x20,0x29,0x04,0x21,0x24,0x11,0x2D,0x2E,0x1F,
    0x2C,0x1E,0x39,0x33,0x07,0x2A,0x28,0x1D,0x0A,0x2E,0x32,0x38,0x13,0x2B,0x3F,0x0C
};

const unsigned char PaletteLUT_2C04_0004 [64] ={
    0x18,0x03,0x1C,0x28,0x2E,0x35,0x01,0x17,0x10,0x1F,0x2A,0x0E,0x36,0x37,0x0B,0x39,
    0x25,0x1E,0x12,0x34,0x2E,0x1D,0x06,0x26,0x3E,0x1B,0x22,0x19,0x04,0x2E,0x3A,0x21,
    0x05,0x0A,0x07,0x02,0x13,0x14,0x00,0x15,0x0C,0x3D,0x11,0x0F,0x0D,0x38,0x2D,0x24,
    0x33,0x20,0x08,0x16,0x3F,0x2B,0x20,0x3C,0x2E,0x27,0x23,0x31,0x29,0x32,0x2C,0x09
};
```

#### Backdrop color

The backdrop color ($3F00) is shown wherever backgrounds and sprites are both transparent, as well as in the [border region](https://www.nesdev.org/wiki/PPU_rendering#Drawing_overview) on NTSC and RGB PPUs. When only one of background or sprite rendering is disabled, the disabled component is treated as transparent. Disabling components in the left column via [PPUMASK](https://www.nesdev.org/wiki/PPU_registers#PPUMASK) also treats them as transparent there.

##### Backdrop override

When both background and sprite rendering are disabled, this is called forced blank. During forced blank, the PPU normally draws the backdrop color. However, if the current VRAM address in [v](https://www.nesdev.org/wiki/PPU_registers#Internal_registers) points into palette RAM ($3F00-$3FFF), then the color at that address will be drawn, instead, overriding the backdrop color. This can allow the CPU to deliberately select colors to draw to the screen, including in the border region, for effects such as color bars or to draw more colors on the screen than is possible during rendering. It can also be used to show the normally-unused transparent colors in $3Fx4/$3Fx8/$3FxC.

More commonly, though, backdrop override results in a glitch where updating palettes outside of vblank causes the palette to be briefly drawn on the screen. Because of this, palette updates should be timed to occur during [vblank](https://www.nesdev.org/wiki/The_frame_and_NMIs). Backdrop override can also occur naturally based on scroll position if v points into palette RAM when rendering disables, usually resulting in colors flashing in the 2 scanlines of border at the bottom of the screen. Fortunately, this border flashing is normally hidden by [overscan](https://www.nesdev.org/wiki/Overscan).

Backdrop override is not a deliberate PPU feature, but rather a side effect of how palette RAM is addressed. Palette RAM has just one address input, which is normally the address produced by the rendering hardware. However, when palettes are written by the CPU, it instead needs to use the CPU's target address. The PPU draws whatever color is output from palette RAM, so changing the address to allow CPU access also changes the color drawn to the screen. This is similar to color RAM dots on some Sega consoles, but occurs continuously rather than just during the CPU access.

#### Color names

When programmers and artists are communicating, it's often useful to have human-readable names for colors. Many graphic designers who have done web or game work will be familiar with [HTML color names](https://en.wikipedia.org/wiki/Web_colors#HTML_color_names).

##### Luma

- $0F: Black
- $00: Dark gray
- $10: Light gray or silver
- $20: White
- $01-$0C: Dark colors, medium mixed with black
- $11-$1C: Medium colors, similar brightness to dark gray
- $21-$2C: Light colors, similar brightness to light gray
- $31-$3C: Pale colors, light mixed with white

##### Chroma

Names for hues:

- $x0: Gray
- $x1: Azure
- $x2: Blue
- $x3: Violet
- $x4: Magenta
- $x5: Rose
- $x6: Red or maroon
- $x7: Orange
- $x8: Yellow or olive
- $x9: Chartreuse
- $xA: Green
- $xB: Spring
- $xC: Cyan

##### RGBI

These NES colors approximate colors in 16-color RGBI palettes, such as the CGA, EGA, or classic Windows palette, though the NES doesn't really have particularly good approximations:

- $0F: 0/Black
- $02: 1/Navy
- $1A: 2/Green
- $1C: 3/Teal
- $06: 4/Maroon
- $14: 5/Purple
- $18: 6/Olive ($17 for the brown in CGA/EGA in RGB)
- $10: 7/Silver
- $00: 8/Gray
- $12: 9/Blue
- $2A: 10/Lime
- $2C: 11/Aqua/Cyan
- $16: 12/Red
- $24: 13/Fuchsia/Magenta
- $28: 14/Yellow
- $30: 15/White

#### See also

- [NTSC video](https://www.nesdev.org/wiki/NTSC_video) - details of the NTSC signal generation and how it produces the palette
- [PAL video](https://www.nesdev.org/wiki/PAL_video)
- [Palettes (gallery)](https://www.nesdev.org/wiki/Category:Palettes) - a few different visualizations of PPU palettes.
- [Another palette test](https://forums.nesdev.org/viewtopic.php?t=13264) - Simple test ROM to display the palette.
- [Full palette demo](https://www.nesdev.org/wiki/Full_palette_demo) - Demo that displays the entire palette with all emphasis settings at once.
- [RGB PPU Palette Converter](https://www.nesdev.org/rgbppu/) - RGB PPU palette conversion and visualization tool, [written by WhoaMan](https://forums.nesdev.org/viewtopic.php?p=104217).

#### References

- [Re: Various questions about the color palette and emulators](https://forums.nesdev.org/viewtopic.php?p=98955#p98955) - 2012 collection of 2C03, 2C04, 2C05 palettes.

1. [↑](https://www.nesdev.org/wiki/PPU_palettes#cite_ref-1) [Sharp CZ-880 service manual schematic, which uses the same X0858CE transcoder chip and voltage divider resistors on the color-difference I/O pins](https://eaw.app/Downloads/Manuals/Sharp/CZ-880_Service_Manual.pdf#page=52)

<!-- /item: ppu__ppu-palettes -->

## PPU pattern tables

<!-- source: NESdev Wiki:PPU pattern tables -->
<!-- item: ppu__ppu-pattern-tables -->

**分類:** PPU

### 書式

`PPU pattern tables`

最終編集: 2026-06-22T16:47:31Z rev 23925。出典: https://www.nesdev.org/wiki/PPU_pattern_tables

### 説明

The **pattern table** is an area of memory connected to the PPU that defines the shapes of tiles that make up backgrounds and sprites. This data is also known as **CHR**, and the memory attached to the PPU which contains it may either be [CHR-ROM or CHR-RAM](https://www.nesdev.org/wiki/CHR_ROM_vs._CHR_RAM). *CHR* comes from "character", as related to computer text displays where each tile might represent a single letter character.

［画像: [File:One half fraction CHR.png](https://www.nesdev.org/wiki/File:One_half_fraction_CHR.png)] Example encoding of the ½ symbol

Each tile in the pattern table is 16 bytes, made of two planes. Each bit in the first plane controls bit 0 of a pixel's color index; the corresponding bit in the second plane controls bit 1.

- If neither bit is set to 1: The pixel is background/transparent.
- If only the bit in the first plane is set to 1: The pixel's color index is 1.
- If only the bit in the second plane is set to 1: The pixel's color index is 2.
- If both bits are set to 1: The pixel's color index is 3.

This diagram depicts how a tile for the ½ (one-half fraction) symbol is encoded, with `.` representing a transparent pixel.

```
Bit Planes            Pixel Pattern
$0xx0=$41  01000001
$0xx1=$C2  11000010
$0xx2=$44  01000100
$0xx3=$48  01001000
$0xx4=$10  00010000
$0xx5=$20  00100000         .1.....3
$0xx6=$40  01000000         11....3.
$0xx7=$80  10000000  =====  .1...3..
                            .1..3...
$0xx8=$01  00000001  =====  ...3.22.
$0xx9=$02  00000010         ..3....2
$0xxA=$04  00000100         .3....2.
$0xxB=$08  00001000         3....222
$0xxC=$16  00010110
$0xxD=$21  00100001
$0xxE=$42  01000010
$0xxF=$87  10000111
```

The pattern table is divided into two 256-tile sections: a first pattern table at $0000-$0FFF and a second pattern table at $1000-$1FFF. Occasionally, these are nicknamed the "left" and "right" pattern tables based on how emulators with a debugger display them. (See [#Display convention](https://www.nesdev.org/wiki/PPU_pattern_tables#Display_convention) below.)

An important aspect of a [mapper](https://www.nesdev.org/wiki/Mapper)'s capability is how finely it allows bank switching parts of the pattern table.

#### Addressing

PPU addresses within the pattern tables can be decoded as follows:

```
DCBA98 76543210
---------------
0HNNNN NNNNPyyy
|||||| |||||+++- T: Fine Y offset, the row number within a tile
|||||| ||||+---- P: Bit plane (0: less significant bit; 1: more significant bit)
||++++-++++----- N: Tile number from name table
|+-------------- H: Half of pattern table (0: "left"; 1: "right")
+--------------- 0: Pattern table is at $0000-$1FFF
```

The value written to [PPUCTRL](https://www.nesdev.org/wiki/PPU_registers) ($2000) controls whether the background and sprites use the first pattern table ($0000-$0FFF) or the second pattern table ($1000-$1FFF). PPUCTRL bit 4 applies to backgrounds, bit 3 applies to 8x8 sprites, and bit 0 of each OAM entry's tile number applies to 8x16 sprites.

For example, if rows of a tile are numbered 0 through 7, row 1 of tile $69 in the left pattern table is stored with plane 0 in $0691 and plane 1 in $0699.

#### Display convention

［画像: [File:Thwaite pattern tables.png](https://www.nesdev.org/wiki/File:Thwaite_pattern_tables.png)] Thwaite CHR ROM in a pattern table viewer

It is conventional for debugging emulators' video memory viewers to display the pattern tables as either two 16x16 tile grids or one 16x32 tile grid, encompassing the range $0000-$1FFF. Each pattern table is commonly represented as a 128 by 128 pixel square, with 16 rows of 16 tiles.

Usually the tiles are shown left to right, top to bottom, in Western reading order: $00 in the top left, $01 to the right of that, through $0F at the top right, then $10 through $1F on the second row, all the way through $FF at the bottom right, covering $000-$FFF bytes of a given table.

Some emulators have an option to rearrange the view for 8x16 sprites, where the first two rows are $00, $02, $04, ..., $1E, and $01, $03, $05, ..., $1F, and then each pair of rows below that shows another 16 pairs of tiles.

<!-- /item: ppu__ppu-pattern-tables -->

## PPU pinout

<!-- source: NESdev Wiki:PPU pinout -->
<!-- item: ppu__ppu-pinout -->

**分類:** PPU

### 書式

`PPU pinout`

最終編集: 2024-05-24T05:20:38Z rev 21822。出典: https://www.nesdev.org/wiki/PPU_pinout

### 説明

##### Pinout

###### Composite PPU

Composite PPUs (2C02, 2C07) are the standard PPU in consumer consoles.

```
          .--\/--.
   R/W -> |01  40| -- +5V
CPU D0 <> |02  39| -> ALE
CPU D1 <> |03  38| <> PPU AD0
CPU D2 <> |04  37| <> PPU AD1
CPU D3 <> |05  36| <> PPU AD2
CPU D4 <> |06  35| <> PPU AD3
CPU D5 <> |07  34| <> PPU AD4
CPU D6 <> |08  33| <> PPU AD5
CPU D7 <> |09  32| <> PPU AD6
CPU A2 -> |10  31| <> PPU AD7
CPU A1 -> |11  30| -> PPU A8
CPU A0 -> |12  29| -> PPU A9
   /CS -> |13  28| -> PPU A10
  EXT0 <> |14  27| -> PPU A11
  EXT1 <> |15  26| -> PPU A12
  EXT2 <> |16  25| -> PPU A13
  EXT3 <> |17  24| -> /RD
   CLK -> |18  23| -> /WR
  /INT <+ |19  22| <- /RST
   GND -- |20  21| -> VOUT
          `------'
```

###### RGB PPU

RGB PPUs (2C03, 2C04, 2C05) are used mostly in arcade systems. They have the same pinout as composite except that they replace the EXT3..0 and VOUT signals with signals used for RGB video.

```
            ...
   /CS -> |13  28| -> PPU A10
     R <- |14  27| -> PPU A11
     G <- |15  26| -> PPU A12
     B <- |16  25| -> PPU A13
   GND -- |17  24| -> /RD
   CLK -> |18  23| -> /WR
  /INT <+ |19  22| <- /RST
   GND -- |20  21| -> CSYNC
          `------'
```

##### Signal descriptions

- **R/W**, **CPU D7..0**, and **CPU A2..0**, are signals from the [CPU](https://www.nesdev.org/wiki/CPU_pinout). CPU A2..0 are tied to the corresponding CPU address pins and select the PPU register (0-7).
- **/CS** is generated by the [74139](https://www.nesdev.org/wiki/74139) (address decoder) on the mainboard to map the PPU regs in the CPU memory range from $2000 to $3FFF.
  - This signal is sometimes referred to as /DBE.
- **EXT3..0** allows the combination of two PPUs - setting the "slave" bit in the [PPUCTRL](https://www.nesdev.org/wiki/PPU_registers) ($2000) register causes the PPU to output palette indices to these pins, and clearing said bit causes it to instead read indices from these pins (and use them to select the backdrop color). No official console uses the output mode, so these are normally grounded to set the backdrop to palette entry 0.
  - For RGB PPUs, EXT0..2 are replaced with **R**, **G**, and **B**, respectively. EXT3 is internally and externally tied to ground: perhaps it serves as an analog ground for the video DACs.
- **CLK** is the 21.47727 MHz (NTSC) or 26.6017 MHz (PAL) clock input. It is doubled for the color generator (and then divided by 12 to get the colorburst frequency) and also divided by 4 (NTSC) or 5 (PAL) for the pixel and memory clocks.
- **/INT** is an open-drain output, connected to the CPU's /NMI pin as well as a pull-up resistor.
- **ALE** (Address Latch Enable) goes high at the beginning of a PPU VRAM access and is used to latch the lower 8 bits of the PPU's address bus; see the PPU address bus section of [PPU rendering](https://www.nesdev.org/wiki/PPU_rendering). It stays high for one PPU cycle.
- **PPU AD7..0** (Address + Data) is the PPU's data bus, multiplexed with the lower 8 bits of the PPU's address bus.
- **PPU A13..8** are the top 6 bits of the PPU's address bus.
- **/RD** and **/WR** specify that the PPU is reading from or writing to VRAM. As an exception, writing to the internal palette range (3F00-3FFF) will not assert /WR.
- **/RST** resets certain parts of the chip to their initial power-on state: the clock divider, video phase generator, scanline/pixel counters, and the even/odd frame toggle. It also keeps several registers zeroed out for a full frame: [PPUCTRL](https://www.nesdev.org/wiki/PPU_registers), [PPUMASK](https://www.nesdev.org/wiki/PPU_registers) ($2001), [PPUSCROLL](https://www.nesdev.org/wiki/PPU_registers) ($2005; the VRAM address latch "T", fine X scroll, and the H/V toggle), and the VRAM read buffer. See [PPU power up state](https://www.nesdev.org/wiki/PPU_power_up_state).
  - This signal is used in the NES to clear the screen when the console is reset either by the button or the [CIC](https://www.nesdev.org/wiki/CIC_lockout_chip).
  - Famicom ties this signal directly to the +5V rail, which is why the screen does not clear as you hold down the reset button.
  - In a dual-PPU system, it can be used to synchronize the "foreground" and "background" PPUs, or it could also be used to [genlock](https://en.wikipedia.org/wiki/Genlock) multiple independent PPUs together. In either case, care would need to be taken to ensure that the "even/odd frame" state stays consistent between them.
- **VOUT** is the [shifted analog video](https://www.nesdev.org/wiki/NTSC_video#Brightness_Levels) output.
  - For RGB PPUs, this is instead only **CSYNC**, the composite sync signal.

##### Composite Video Output

The non-RGB PPUs used in home consoles directly output a shifted analog composite video signal from pin 21. Because of this, it is possible to modify models that only have an RF output to add a composite video output. This is the best-known composite video amplifier circuit<sup>[[1]](https://www.nesdev.org/wiki/PPU_pinout#cite_note-1)</sup>:

```
[+5V]---------/\/\/-----+
 |            300Ω      |
 |+                     |       +
--- Tantalum            +---------|(---------/\/\/-------+--------+
--- 4.7-47uF           /     Electrolytic    110Ω        |        |   Pin
 |               (b) |L (e)      220uF                   |        +----O } Composite
 |  [PPU.21]---------| PNP                      Ceramic ---              }   Video
 |                   |\ (c) 2SA937                560pF ---       +----O }
 |                     \    (sub: 2N3906)                |        |  Ring
[PPU.20]----------------+--------------------------------+--------+
[GND]
```

The tantalum capacitor reduces a repeating 4 or 8 pixel wide vertical bar artifact. It is best to specifically use a tantalum centered in the stated range (ex. 10uF), connected *directly* from PPU pin 20(-) to 22(+) on the Famicom, or from pin 20(-) to 40(+) on the front-loading NES. Since this cap is targeting a specific frequency, bigger is not better for this cap -- centered in the range is better. The existing 2SA937 transistor should be removed to disconnect the RF modulator from the PPU, then reused into this circuit.

On the HVC-CPU(01) through HVC-CPU-08, the NES-CPU-01 through -11, and the NESN-CPU-01, there is no benefit from cutting any of the PPU's pins nor wrapping the PPU in foil.

However, on the HVC-CPU-GPM-01 and -02 boards, isolating pin 21 from its original trace provides a visibly significant improvement.

If your original 2SA937 is damaged or lost, you can substitute a common 2N3906, but note that its pinout is different.

```
 2SA937        2N3906
                ___
__ ______      /___\
| V     |      |   |
|_______|      |___|
 |  |  |        /|\
 |  |  |       | | |
 E  C  B       E B C
```

##### See also

- [Wiring diagram of RF Famicom](https://www.nesdev.org/wiki/File:Neswires.jpg)
- [Archive of 電子機器(Electronics) Junker's redrawn schematic of the HVC-001](https://archive.is/glr4o) (formerly at green.ap.teacup.com/junker/116.html )
- [Electronix Corp's redrawn schematic of the NES-001](http://console5.com/wiki/Nintendo_NES-001#Schematics)
  - [Fixed errata from page 3 of above schematic](https://forums.nesdev.org/viewtopic.php?p=203383#p203383)

#### References

1. [↑](https://www.nesdev.org/wiki/PPU_pinout#cite_ref-1) <https://forums.nesdev.org/viewtopic.php?f=9&t=18508>

<!-- /item: ppu__ppu-pinout -->

## PPU power up state

<!-- source: NESdev Wiki:PPU power up state -->
<!-- item: ppu__ppu-power-up-state -->

**分類:** PPU

### 書式

`PPU power up state`

最終編集: 2023-01-07T19:11:38Z rev 20192。出典: https://www.nesdev.org/wiki/PPU_power_up_state

### 説明

In March 2008, Blargg reverse-engineered the power-up/reset state and behavior of the NES [PPU](https://www.nesdev.org/wiki/PPU), NTSC version.

| Register | At Power | After Reset |
|---|---|---|
| [PPUCTRL](https://www.nesdev.org/wiki/PPU_registers) ($2000) | 0000 0000 | 0000 0000 |
| [PPUMASK](https://www.nesdev.org/wiki/PPU_registers) ($2001) | 0000 0000 | 0000 0000 |
| [PPUSTATUS](https://www.nesdev.org/wiki/PPU_registers) ($2002) | +0+x xxxx | U??x xxxx |
| [OAMADDR](https://www.nesdev.org/wiki/PPU_registers) ($2003) | $00 | unchanged<sup>1</sup> |
| $2005 / $2006 latch | cleared | cleared |
| [PPUSCROLL](https://www.nesdev.org/wiki/PPU_registers) ($2005) | $0000 | $0000 |
| [PPUADDR](https://www.nesdev.org/wiki/PPU_registers) ($2006) | $0000 | unchanged |
| [PPUDATA](https://www.nesdev.org/wiki/PPU_registers) ($2007) read buffer | $00 | $00 |
| odd frame | no | no |
| [OAM](https://www.nesdev.org/wiki/PPU_OAM) | unspecified | unspecified |
| Palette | unspecified | unchanged |
| NT RAM (external, in Control Deck) | unspecified | unchanged |
| CHR RAM (external, in Game Pak) | unspecified | unchanged |

? = unknown, x = irrelevant, + = often set, U = unchanged

- The PPU comes out of power and reset at the top of the picture. See: [PPU rendering](https://www.nesdev.org/wiki/PPU_rendering#Frame_timing_diagram).
- Writes to the following registers are ignored if earlier than ~29658 CPU clocks after reset: [PPUCTRL](https://www.nesdev.org/wiki/PPU_registers), [PPUMASK](https://www.nesdev.org/wiki/PPU_registers), [PPUSCROLL](https://www.nesdev.org/wiki/PPU_registers), [PPUADDR](https://www.nesdev.org/wiki/PPU_registers). This also means that the [PPUSCROLL](https://www.nesdev.org/wiki/PPU_registers)/[PPUADDR](https://www.nesdev.org/wiki/PPU_registers) latch will not toggle. The other registers work immediately: [PPUSTATUS](https://www.nesdev.org/wiki/PPU_registers), [OAMADDR](https://www.nesdev.org/wiki/PPU_registers), [OAMDATA](https://www.nesdev.org/wiki/PPU_registers) ($2004), [PPUDATA](https://www.nesdev.org/wiki/PPU_registers), and [OAMDMA](https://www.nesdev.org/wiki/PPU_registers) ($4014).
  - There is an internal reset signal that clears [PPUCTRL](https://www.nesdev.org/wiki/PPU_registers), [PPUMASK](https://www.nesdev.org/wiki/PPU_registers), [PPUSCROLL](https://www.nesdev.org/wiki/PPU_registers), [PPUADDR](https://www.nesdev.org/wiki/PPU_registers), the [PPUSCROLL](https://www.nesdev.org/wiki/PPU_registers)/[PPUADDR](https://www.nesdev.org/wiki/PPU_registers) latch, and the [PPUDATA](https://www.nesdev.org/wiki/PPU_registers) read buffer. (Clearing [PPUSCROLL](https://www.nesdev.org/wiki/PPU_registers) and [PPUADDR](https://www.nesdev.org/wiki/PPU_registers) corresponds to clearing the [VRAM address latch (T)](https://www.nesdev.org/wiki/PPU_scrolling) and the fine X scroll. Note that the VRAM address itself (V) is *not* cleared.) This reset signal is set on reset and cleared at the end of VBlank, by the same signal that clears the VBlank, sprite 0, and overflow flags. Attempting to write to a register while it is being cleared has no effect, which explains why writes are "ignored" after reset.
- If the NES is powered on after having been off for less than 20 seconds, register writes are ignored as if it were a reset, and register starting values differ: [PPUSTATUS](https://www.nesdev.org/wiki/PPU_registers) = $80 (VBlank flag set), [OAMADDR](https://www.nesdev.org/wiki/PPU_registers) = $2F or $01, and [PPUADDR](https://www.nesdev.org/wiki/PPU_registers) = $0001.
- The VBL flag ([PPUSTATUS](https://www.nesdev.org/wiki/PPU_registers) bit 7) is random at power, and unchanged by reset. It is next set around 27384, then around 57165.
- Preliminary testing on a PAL NES shows that writes are ignored until ~33132 CPU clocks after power and reset, 9 clocks less than 311 scanlines. It is conjectured that the first VBL flag setting will be close to 241 * 341/3.2 cycles (241 PAL scanlines); further testing by nocash has confirmed this.
- It is known that after power and reset, it is as if the APU's $4017 were written 10 clocks before the first code starts executing. This delay is probably the same source of the 9 clock difference in the times for PPU writes being ignored. The cause is likely the reset sequence of the 2A03, when it reads the reset vector.
- <sup>1</sup>: Although [OAMADDR](https://www.nesdev.org/wiki/PPU_registers) is unchanged by reset, it is changed during rendering and cleared at the end of normal rendering, so you should assume its contents will be random.
- On front-loading consoles (NES-001), the Reset button on the Control Deck resets both the CPU and PPU. On top-loaders (Famicom, NES-101), only the CPU is reset.

Some of the initial state has [unspecified values](https://en.wikipedia.org/wiki/Unspecified_behavior). Different lots of chips have different initial values due to the relative strengths of pull-down and pull-up elements in each bit cell, and the exact values of some bits may vary from one power-on to the next with ambient temperature or electromagnetic noise.

- The contents of OAM are unspecified both at power on and at reset due to DRAM decay.
- The contents of the palette are unspecified at power on and unchanged at reset. During the warmup state, the PPU outputs a solid color screen based on the value at $3F00.
- The contents of nametable RAM (in the Control Deck) and CHR RAM (in the Game Pak) are unspecified at power on and unchanged at reset.
- In almost all [mappers](https://www.nesdev.org/wiki/Mapper), CHR bank values are unspecified at power on and unchanged at reset. The few exceptions, if any, are described on each mapper's page.

#### Best practice

The easiest way to make sure that 29658 cycles have passed, and the way used by commercial NES games, involves a pair of loops like this in your [init code](https://www.nesdev.org/wiki/Init_code):

```
  bit PPUSTATUS  ; clear the VBL flag if it was set at reset time
vwait1:
  bit PPUSTATUS
  bpl vwait1     ; at this point, about 27384 cycles have passed
vwait2:
  bit PPUSTATUS
  bpl vwait2     ; at this point, about 57165 cycles have passed
```

Due to the [$2002 race condition](https://www.nesdev.org/wiki/NMI#Race_condition), alignment between the CPU and PPU clocks at reset may cause the NES to miss an occasional VBL flag setting, but the only consequence of this is that your program will take one frame longer to start up. You might want to do various other initialization, such as getting the mapper and RAM into a known state, between the two loops.

#### Famicom

On the NTSC NES, the PPU and CPU are reset at the exact same time. On the Famicom, the PPU does not respond to the reset button, only the CPU is reset.

At power-on, on the Famicom, the PPU initialization begins approximately one frame before the CPU reset, because PPU /reset is tied to 5V, and CPU /reset is connected to a 0.47µF capacitor. The exact timing has not been measured, and may vary.

In particular, the Famicom game *Magic John* only waits 9217 CPU cycles before trying to enable NMI. This is before the required 29658 cycles required by the NTSC NES, so the game will not boot on that system, but using a Game Genie will allow the game to boot. This was corrected for the international release of the game, retitled as *Totally Rad*. This also affected *The Lord of King*, internationally known as *Astyanax*<sup>[[1]](https://www.nesdev.org/wiki/PPU_power_up_state#cite_note-1)</sup>. Both of these games were developed by Aicom for Jaleco.

#### Dendy

Reading $2002 at the exact start of vblank clears the flag to 0 without reading back a 1. On most consoles and with most wait loops, an alignment is eventually reached such that the flag is read other than on at the exact start of vblank. However, Dendy-style PAL famiclones have a frame of exactly 113.667 by 312 = 35464 cycles, and 35464 is a multiple of 8. A `bit`/`bpl` loop that crosses a page boundary, such as that found in the game *Eliminator Boat Duel*, lasts 8 cycles. On some alignments, it hits the start of vblank every time and thus always fails to advance.

So for the $2002 wait loop, do not make a wait loop whose length in cycles evenly divides the frame length.

#### See also

- [CPU power up state](https://www.nesdev.org/wiki/CPU_power_up_state)

#### References

- [Confirmation by nocash](http://forums.nesdev.org/viewtopic.php?p=99837#p99837)
- [Notes on reset color](http://forums.nesdev.org/viewtopic.php?f=9&t=4279)
- [PPU warmup testing by Blargg](http://forums.nesdev.org/viewtopic.php?f=2&t=3958)
- [Famicom CPU/PPU reset capacitor notes by lidnariq](https://forums.nesdev.org/viewtopic.php?f=3&p=247550#p247512)

1. [↑](https://www.nesdev.org/wiki/PPU_power_up_state#cite_ref-1) [Forum thread](https://forums.nesdev.org/viewtopic.php?p=247896#p247896): *Re: PPU wait for ready in Donkey Kong* - Test reports of *Magic John* and *The Lord of King* on different consoles.

<!-- /item: ppu__ppu-power-up-state -->

## PPU programmer reference

<!-- source: NESdev Wiki:PPU programmer reference -->
<!-- item: ppu__ppu-programmer-reference -->

**分類:** PPU

### 書式

`PPU programmer reference`

最終編集: 2010-03-29T05:23:08Z rev 9986。出典: https://www.nesdev.org/wiki/PPU_programmer_reference

### 説明

#### PPU Registers

The [PPU](https://www.nesdev.org/wiki/PPU) exposes eight memory-mapped registers to the CPU. These nominally sit at $2000 through $2007 in the CPU's address space, but because their addresses are incompletely decoded, they're [mirrored](https://www.nesdev.org/wiki/Mirroring#Memory_Mirroring) in every 8 bytes from $2008 through $3FFF. For example, a write to $3456 is the same as a write to $2006.

The PPU starts rendering immediately after power-on or reset, but ignores writes to most registers (specifically $2000, $2001, $2005 and $2006) until reaching the pre-render scanline of the next frame; more specifically, for around 29658 NTSC CPU cycles or 33132 PAL CPU cycles, assuming the CPU and PPU are reset at the same time. See [PPU power up state](https://www.nesdev.org/wiki/PPU_power_up_state) and [Init code](https://www.nesdev.org/wiki/Init_code) for details.

#### Summary

| Common Name | Address | Bits | Type | Notes |
|---|---|---|---|---|
| [PPUCTRL](https://www.nesdev.org/wiki/PPU_programmer_reference#PPUCTRL) | $2000 | VPHB SINN | W | [NMI](https://www.nesdev.org/wiki/NMI) enable (V), PPU master/slave (P), sprite height (H), background tile select (B), sprite tile select (S), increment mode (I), nametable select / X and Y scroll bit 8 (NN) |
| [PPUMASK](https://www.nesdev.org/wiki/PPU_programmer_reference#PPUMASK) | $2001 | BGRs bMmG | W | color emphasis (BGR), sprite enable (s), background enable (b), sprite left column enable (M), background left column enable (m), greyscale (G) |
| [PPUSTATUS](https://www.nesdev.org/wiki/PPU_programmer_reference#PPUSTATUS) | $2002 | VSO- ---- | R | vblank (V), sprite 0 hit (S), sprite overflow (O); read resets write pair for $2005/$2006 |
| [OAMADDR](https://www.nesdev.org/wiki/PPU_programmer_reference#OAMADDR) | $2003 | AAAA AAAA | W | [OAM](https://www.nesdev.org/wiki/PPU_OAM) read/write address |
| [OAMDATA](https://www.nesdev.org/wiki/PPU_programmer_reference#OAMDATA) | $2004 | DDDD DDDD | RW | OAM data read/write |
| [PPUSCROLL](https://www.nesdev.org/wiki/PPU_programmer_reference#PPUSCROLL) | $2005 | XXXX XXXX YYYY YYYY | Wx2 | X and Y scroll bits 7-0 (two writes: X scroll, then Y scroll) |
| [PPUADDR](https://www.nesdev.org/wiki/PPU_programmer_reference#PPUADDR) | $2006 | ..AA AAAA AAAA AAAA | Wx2 | VRAM address (two writes: most significant byte, then least significant byte) |
| [PPUDATA](https://www.nesdev.org/wiki/PPU_programmer_reference#PPUDATA) | $2007 | DDDD DDDD | RW | VRAM data read/write |
| [OAMDMA](https://www.nesdev.org/wiki/PPU_programmer_reference#OAMDMA) | $4014 | AAAA AAAA | W | OAM DMA high address |

Register types:

- **R** - Readable
- **W** - Writeable
- **x2** - Internal 2-byte state accessed by two 1-byte accesses

#### MMIO registers

The PPU has an internal data bus that it uses for communication with the CPU. This bus, called `_io_db` in [Visual 2C02](https://www.nesdev.org/wiki/Visual_2C02) and `PPUGenLatch` in FCEUX,<sup>[[1]](https://www.nesdev.org/wiki/PPU_programmer_reference#cite_note-1)</sup> behaves as an 8-bit dynamic latch due to capacitance of very long traces that run to various parts of the PPU. Writing any value to any PPU port, even to the nominally read-only PPUSTATUS, will fill this latch. Reading any readable port (PPUSTATUS, OAMDATA, or PPUDATA) also fills the latch with the bits read. Reading a nominally "write-only" register returns the latch's current value, as do the unused bits of PPUSTATUS. At least one bit in this value decays after 3ms to 30ms, faster when the PPU is warm. <sup>[[2]](https://www.nesdev.org/wiki/PPU_programmer_reference#cite_note-2)</sup>

##### PPUCTRL - Miscellaneous settings ($2000 write)

---

```
7  bit  0
---- ----
VPHB SINN
|||| ||||
|||| ||++- Base nametable address
|||| ||    (0 = $2000; 1 = $2400; 2 = $2800; 3 = $2C00)
|||| |+--- VRAM address increment per CPU read/write of PPUDATA
|||| |     (0: add 1, going across; 1: add 32, going down)
|||| +---- Sprite pattern table address for 8x8 sprites
||||       (0: $0000; 1: $1000; ignored in 8x16 mode)
|||+------ Background pattern table address (0: $0000; 1: $1000)
||+------- Sprite size (0: 8x8 pixels; 1: 8x16 pixels – see PPU OAM#Byte 1)
|+-------- PPU master/slave select
|          (0: read backdrop from EXT pins; 1: output color on EXT pins)
+--------- Vblank NMI enable (0: off, 1: on)
```

PPUCTRL (the "control" or "controller" register) contains a mix of settings related to rendering, scroll position, vblank NMI, and dual-PPU configurations. [After power/reset](https://www.nesdev.org/wiki/PPU_power_up_state), writes to this register are ignored until the first pre-render scanline.

###### Vblank NMI

Enabling NMI in PPUCTRL causes the NMI handler to be called at the start of vblank (scanline 241, dot 1). This provides a reliable time source for software so it can run at the display's frame rate, and it signals vblank to the software. Vblank is the only time with rendering enabled that the software can send data to VRAM and OAM, and this NMI is the *only* reliable way to detect vblank; polling the vblank flag in [PPUSTATUS](https://www.nesdev.org/wiki/PPU_programmer_reference#PPUSTATUS) can miss vblank entirely.

Changing NMI enable from 0 to 1 while the vblank flag in [PPUSTATUS](https://www.nesdev.org/wiki/PPU_programmer_reference#PPUSTATUS) is 1 will immediately trigger an NMI. This happens during vblank if the PPUSTATUS register has not yet been read. It can result in graphical glitches by making the NMI routine execute too late in vblank to finish on time, or cause the game to handle more frames than have actually occurred. To avoid this problem, it is prudent to read PPUSTATUS first to clear the vblank flag before enabling NMI in PPUCTRL.

###### Scrolling

The current nametable bits in PPUCTRL bits 0 and 1 can equivalently be considered the most significant bit of the scroll coordinates, which are 9 bits wide (see [Nametables](https://www.nesdev.org/wiki/PPU_nametables) and [PPUSCROLL](https://www.nesdev.org/wiki/PPU_programmer_reference#PPUSCROLL)):

```
7  bit  0
---- ----
.... ..YX
       ||
       |+- X scroll position bit 8 (i.e. add 256 to X)
       +-- Y scroll position bit 8 (i.e. add 240 to Y)
```

These two bits go to the same [internal t register](https://www.nesdev.org/wiki/PPU_programmer_reference#Internal_registers) as the values written to [PPUSCROLL](https://www.nesdev.org/wiki/PPU_registers), and they must be written alongside [PPUSCROLL](https://www.nesdev.org/wiki/PPU_programmer_reference#PPUSCROLL) in order to fully specify the scroll position.

###### Master/slave mode and the EXT pins

Bit 6 of PPUCTRL should never be set on stock consoles because it may damage the PPU.

When this bit is clear (the usual case), the PPU gets the [palette index](https://www.nesdev.org/wiki/PPU_palettes) for the backdrop color from the EXT pins. The stock NES grounds these pins, making palette index 0 the backdrop color as expected. A secondary picture generator connected to the EXT pins would be able to replace the backdrop with a different image using colors from the background palette, which could be used for features such as parallax scrolling.

Setting bit 6 causes the PPU to output the lower four bits of the palette memory index on the EXT pins for each pixel. Since only four bits are output, background and sprite pixels can't normally be distinguished this way. Setting this bit does not affect the image in the PPU's composite video output. As the EXT pins are grounded on an unmodified NES, setting bit 6 is discouraged as it could potentially damage the chip whenever it outputs a non-zero pixel value (due to it effectively shorting Vcc and GND together). Note that EXT output for transparent pixels is not a backdrop color as normal, but rather entry 0 of that background sliver's palette. When rendering is disabled, EXT output is always index 0 regardless of [backdrop override](https://www.nesdev.org/wiki/PPU_palettes).

###### Bit 0 race condition

Be careful when writing to this register outside vblank if using a horizontal nametable arrangement (a.k.a. vertical mirroring) or 4-screen VRAM. For specific CPU-PPU alignments, [a write that starts](https://forums.nesdev.org/viewtopic.php?p=112424#p112424) on [dot 257](https://www.nesdev.org/wiki/PPU_scrolling#At_dot_257_of_each_scanline) will cause only the next scanline to be erroneously drawn from the left nametable. This can cause a visible glitch, and it can also interfere with sprite 0 hit for that scanline (by being drawn with the wrong background).

The glitch has no effect in horizontal or one-screen mirroring because the left and right nametables are identical. Only writes that start on dot 257 and continue through dot 258 can cause this glitch: any other horizontal timing is safe. The glitch specifically writes the value of open bus to the register, which will almost always be the upper byte of the address. Writing to this register or the mirror of this register at $2100 according to the desired nametable appears to be a [functional workaround](https://forums.nesdev.org/viewtopic.php?p=230434#p230434).

This produces an occasionally [visible glitch](https://www.nesdev.org/wiki/Game_bugs) in *Super Mario Bros.* when the program writes to PPUCTRL at the end of game logic. It appears to be turning NMI off during game logic and then turning NMI back on once the game logic has finished in order to prevent the NMI handler from being called again before the game logic finishes. Another workaround is to use a software flag to prevent NMI reentry, instead of using the PPU's NMI enable.

##### PPUMASK - Rendering settings ($2001 write)

---

```
7  bit  0
---- ----
BGRs bMmG
|||| ||||
|||| |||+- Greyscale (0: normal color, 1: greyscale)
|||| ||+-- 1: Show background in leftmost 8 pixels of screen, 0: Hide
|||| |+--- 1: Show sprites in leftmost 8 pixels of screen, 0: Hide
|||| +---- 1: Enable background rendering
|||+------ 1: Enable sprite rendering
||+------- Emphasize red (green on PAL/Dendy)
|+-------- Emphasize green (red on PAL/Dendy)
+--------- Emphasize blue
```

PPUMASK (the "mask" register) controls the rendering of sprites and backgrounds, as well as color effects. [After power/reset](https://www.nesdev.org/wiki/PPU_power_up_state), writes to this register are ignored until the first pre-render scanline.

Most commonly, PPUMASK is set to $00 outside of gameplay to allow transferring a large amount of data to VRAM, and $1E during gameplay to enable all rendering with no color effects.

###### Rendering control

Rendering is the PPU's process of actively fetching memory and drawing an image to the screen. Rendering as a whole is enabled as long as one or both of sprite and background rendering is enabled in PPUMASK. If one component is enabled and the other is not, the disabled component is simply treated as transparent; the rendering process is otherwise unaffected. When both components are disabled via bits 3 and 4, the rendering process stops and the PPU displays the backdrop color.

During rendering, the PPU is actively using VRAM and OAM. This prevents the CPU from being able to access VRAM via [PPUDATA](https://www.nesdev.org/wiki/PPU_programmer_reference#PPUDATA) or OAM via [OAMDATA](https://www.nesdev.org/wiki/PPU_programmer_reference#OAMDATA), so these accesses must be done outside of rendering: either during vblank (for data transfers during gameplay) or with rendering turned off (for large data transfers, such as when loading a level). To avoid numerous hardware bugs and limitations, it is generally recommended that rendering be turned on or off only during vblank. This can be done by writing the desired PPUMASK value to a variable rather than the register itself and then only copying that variable to PPUMASK during vblank in the NMI handler.

The PPU can optionally hide sprites and backgrounds in just the leftmost 8 pixels of the screen, making them transparent and thus drawing the backdrop color there. For sprites, this can be useful to avoid sprite pop-in, a limitation where sprites cannot partially hang off the left edge of the screen like they can off the right edge. For backgrounds, this can eliminate tile artifacts and reduce attribute artifacts when scrolling horizontally with either a vertical or one-screen nametable arrangement, as these arrangements do not allow hiding the scroll seam off-screen. Note that the backdrop color may not match the color used by the art for the background, so disabling the left column may be more distracting than minor artifacts.

Notes:

- Writing to PPUDATA during rendering can corrupt VRAM, so writes must be done in vblank or with rendering disabled in PPUMASK bits 3 and 4.
- Sprite 0 hit does not trigger in any area where the background or sprites are disabled.
- Toggling rendering takes effect approximately 3-4 dots after the write. This delay is required by Battletoads to avoid a crash.
- Toggling rendering mid-screen often corrupts 1 row of OAM and draws incorrect sprites for the current and next scanline. (See: [Errata](https://www.nesdev.org/wiki/Errata))
- Turning rendering off mid-screen can corrupt palette RAM if the low 14 bits of the [internal v register](https://www.nesdev.org/wiki/PPU_programmer_reference#Internal_registers) have a value between $3C00-$3FFF.
- Turning rendering on late causes the dot at the end of pre-render to never be skipped, which can cause dot crawl on stationary screens.
- Turning rendering on late causes the PPU to have an incorrect scroll value unless it is [set manually with a complicated series of writes](https://www.nesdev.org/wiki/PPU_scrolling#Split_X/Y_scroll).

###### Color control

Greyscale mode forces all colors to be a shade of grey or white. This is done by bitwise ANDing the color with $30, causing all colors to come from the grey column ($00, $10, $20, $30), which notably lacks a black color. Note that this AND behavior means that RGB PPUs with scrambled colors (the 2C04 series) do not actually get shades of grey, but rather whatever colors are in the $x0 column. When reading from palette RAM, the returned value reflects this AND behavior, but the underlying data is preserved. Palette writes function normally regardless of greyscale mode.

[Color emphasis](https://www.nesdev.org/wiki/Colour_emphasis) causes a color tint effect that works by darkening the other two color components, making the selected component comparatively brighter and thus emphasized. Emphasizing all 3 components simply dims all colors. This works independently of greyscale, allowing greys to be tinted. Note that PAL and Dendy PPUs have a different emphasis bit order, so ports and dual-region games should reorder the bits. Furthermore, emphasis on RGB PPUs is completely different, instead maximizing the brightness of the emphasized component and producing a completely white screen when all components are emphasized. RGB emphasis is far less useful and generally best avoided.

##### PPUSTATUS - Rendering events ($2002 read)

---

```
7  bit  0
---- ----
VSOx xxxx
|||| ||||
|||+-++++- (PPU open bus or 2C05 PPU identifier)
||+------- Sprite overflow flag
|+-------- Sprite 0 hit flag
+--------- Vblank flag, cleared on read. Unreliable; see below.
```

PPUSTATUS (the "status" register) reflects the state of rendering-related events and is primarily used for timing. The three flags in this register are automatically cleared on dot 1 of the prerender scanline; see [PPU rendering](https://www.nesdev.org/wiki/PPU_rendering) for more information on the set and clear timing.

Reading this register has the side effect of clearing the PPU's [internal w register](https://www.nesdev.org/wiki/PPU_programmer_reference#Internal_registers). It is commonly read before writes to [PPUSCROLL](https://www.nesdev.org/wiki/PPU_programmer_reference#PPUSCROLL) and [PPUADDR](https://www.nesdev.org/wiki/PPU_programmer_reference#PPUADDR) to ensure the writes occur in the correct order.

###### Vblank flag

The vblank flag is set at the start of vblank (scanline 241, dot 1). Reading PPUSTATUS will return the current state of this flag and then clear it. If the vblank flag is not cleared by reading, it will be cleared automatically on dot 1 of the prerender scanline.

**Reading the vblank flag is not a reliable way to detect vblank. [NMI](https://www.nesdev.org/wiki/NMI_thread) should be used, instead.** Reading the flag on the dot before it is set (scanling 241, dot 0) causes it to read as 0 and be cleared, so polling PPUSTATUS for the vblank flag can miss vblank and cause games to stutter. NMI is also suppressed when this occurs, and may even be suppressed by reads landing on the following dot or two. On NTSC and PAL, it is guaranteed that the flag cannot be dropped two frames in a row, but on Dendy, it is possible for it to [happen every frame](https://www.nesdev.org/wiki/PPU_power_up_state#Dendy), crashing the game. Using NMI ensures that software correctly detects vblank every frame. It is also required by PlayChoice-10, which will reject the game if NMI is disabled for too long. Polling the vblank flag is still required while booting up the console, but timing at this point is not critical (see [Init code](https://www.nesdev.org/wiki/Init_code) for more information on booting safely).

The vblank flag is used in the generation of NMI, and enabling NMI while this flag is 1 will cause an immediate NMI (see [PPUCTRL](https://www.nesdev.org/wiki/PPU_registers#Vblank_NMI)).

###### Sprite 0 hit flag

[Sprite 0 hit](https://www.nesdev.org/wiki/PPU_OAM#Sprite_zero_hits) is a hardware collision detection feature that detects pixel-perfect collision between the first sprite in OAM (sprite 0) and the background. The sprite 0 hit flag is immediately set when any opaque pixel of sprite 0 overlaps any opaque pixel of background, regardless of sprite priority. 'Opaque' means that the pixel is not 'transparent' — that is, its [two pattern bits](https://www.nesdev.org/wiki/PPU_pattern_tables) are not %00. The flag stays set until dot 1 of the prerender scanline; thus, it can only detect one collision per frame.

Although this flag detects collision, it is primarily used for timing. Many games place sprite 0 at a fixed location on the screen and poll this flag until it becomes set. This allows the CPU to know its approximate location on the screen so it can time mid-screen writes to hardware registers. Commonly, this is used to change the scroll position mid-screen to allow for a background-based HUD, like in *Super Mario Bros.* However, some modern homebrew games use this for actual collision, such as [*Lunar Limit*](https://forums.nesdev.org/viewtopic.php?t=15850) and [*Irritating Ship*](https://fiskbit.itch.io/irritating-ship).

Sprite 0 hit cannot detect collision at X=255, nor anywhere where either sprites or backgrounds are disabled via [PPUMASK](https://www.nesdev.org/wiki/PPU_programmer_reference#PPUMASK). This includes X=0..7 when the leftmost 8 pixels are hidden. However, it is not affected by the cropping on the left and right edges on PAL.

There are some important considerations when using this flag for timing:

- Because sprite 0 hit is not cleared until the prerender scanline, software can potentially mistake the previous frame's hit as being from the current frame. Therefore, it may be necessary to poll the flag until it becomes clear before then polling for it to be set again.
- If a game expects sprite 0 hit to occur and it does not, this often results in a crash. If there is any risk that the hit may not occur (perhaps because an overlap may not happen when scrolling or because it relies on precise mid-screen timings that may vary across power cycles, consoles, or emulators), it can be critical to have another way to exit the poll loop. For example, this may be done by also polling the vblank flag or having the NMI handler check if the game is still polling for sprite 0 hit.
- Games often don't handle sprite 0 hit on lag frames, preventing the mid-screen event from occurring. A common result of this is HUD flickering during lag. Handling sprite 0 hit in the NMI handler, at least on lag frames, can work around this.

###### Sprite overflow flag

The sprite overflow flag was intended to be set any time there are more than 8 sprites on a scanline. Unfortunately, the logic for detecting this does not work correctly, resulting in the PPU checking incorrect indices in OAM when searching for a 9th sprite. This produces both false positives and false negatives. See [PPU sprite evalution](https://www.nesdev.org/wiki/PPU_sprite_evaluation#Sprite_overflow_bug) for details on its incorrect behavior. In practice, sprite overflow is usually used for timing like sprite 0 hit, but because of its buggy behavior and its cost of 9 sprite tiles, it is generally only used when more than one timing source is required. Like sprite 0 hit, this flag is cleared at the start of the prerender scanline and can only be set once per frame.

Using sprite overflow is often a last resort. When mapper IRQs are not available, the [DMC IRQ](https://www.nesdev.org/wiki/APU_DMC#Usage_of_DMC_for_syncing_to_video) can be an effective alternative for timing, albeit complicated to use.

###### 2C05 identifier

The 2C05 series of arcade PPUs returns an identifier in bits 4-0 instead of PPU open bus. This value is checked by games as a form of copy protection. Note that this does not apply to the consumer 2C05-99, which returns open bus as usual. While we haven't yet collected data directly from the PPUs, 2C05 games expect the following values:

| PPU | Mask | Value |
|---|---|---|
| 2C05-02 | $3F | $3D |
| 2C05-03 | $1F | $1C |
| 2C05-04 | $1F | $1B |

##### OAMADDR - Sprite RAM address ($2003 write)

---

```
7  bit  0
---- ----
AAAA AAAA
|||| ||||
++++-++++- OAM address
```

Write the address of [OAM](https://www.nesdev.org/wiki/PPU_OAM) you want to access here. Most games just write $00 here and then use [OAMDMA](https://www.nesdev.org/wiki/PPU_programmer_reference#OAMDMA). (DMA is implemented in the 2A03/7 chip and works by repeatedly writing to [OAMDATA](https://www.nesdev.org/wiki/PPU_programmer_reference#OAMDATA))

###### Values during rendering

OAMADDR is set to 0 during each of ticks 257–320 (the sprite tile loading interval) of the pre-render and visible scanlines. This also means that at the end of a normal complete rendered frame, OAMADDR will always have returned to 0.

If rendering is enabled mid-scanline<sup>[[3]](https://www.nesdev.org/wiki/PPU_programmer_reference#cite_note-OAMADDR_Clarification-3)</sup>, there are further consequences of an OAMADDR that was not set to 0 before OAM sprite evaluation begins at tick 65 of the visible scanline. The value of OAMADDR at this tick determines the starting address for sprite evaluation for this scanline, which can cause the sprite at OAMADDR to be treated as it was sprite 0, both for [sprite-0 hit](https://www.nesdev.org/wiki/PPU_OAM) and priority. If OAMADDR is unaligned and does not point to the Y position (first byte) of an OAM entry, then whatever it points to (tile index, attribute, or X coordinate) will be reinterpreted as a Y position, and the following bytes will be similarly reinterpreted. No more sprites will be found once the end of OAM is reached, effectively hiding any sprites before the starting OAMADDR.

###### OAMADDR precautions

On the 2C02G, writes to OAMADDR corrupt OAM. The exact corruption isn't fully described, but this usually seems to copy sprites 8 and 9 (address $20) over the 8-byte row at the target address. The source address for this copy seems to come from the previous value on the CPU BUS (most often $20 from the $2003 operand).<sup>[[3]](https://www.nesdev.org/wiki/PPU_programmer_reference#cite_note-OAMADDR_Clarification-3)</sup><sup>[[4]](https://www.nesdev.org/wiki/PPU_programmer_reference#cite_note-OAMglitch-4)</sup> There may be other possible behaviors as well. This can then be worked around by writing all 256 bytes of OAM, though due to the limited time before [OAM decay](https://www.nesdev.org/wiki/PPU_OAM#Dynamic_RAM_decay) will begin this should normally be done through OAMDMA.

It is also the case that if OAMADDR is not less than eight when rendering starts, the eight bytes starting at OAMADDR & 0xF8 are copied to the first eight bytes of OAM; it seems likely that this is related. On the Dendy, the latter bug is required for 2C02 compatibility.

It is known that in the 2C03, 2C04, 2C05<sup>[[5]](https://www.nesdev.org/wiki/PPU_programmer_reference#cite_note-noOAMglitch-5)</sup>, and 2C07, OAMADDR works as intended. It is not known whether this bug is present in all revisions of the 2C02.

##### OAMDATA - Sprite RAM data ($2004 read/write)

---

```
7  bit  0
---- ----
DDDD DDDD
|||| ||||
++++-++++- OAM data
```

Write OAM data here. Writes will increment [OAMADDR](https://www.nesdev.org/wiki/PPU_programmer_reference#OAMADDR) after the write; reads do not. Reads during vertical or forced blanking return the value from OAM at that address.

**Do not write directly to this register in most cases.** Because changes to OAM should normally be made only during vblank, writing through OAMDATA is only effective for partial updates, as it is too slow to update all of OAM within one vblank interval, and as described above, partial writes cause corruption. Most games use the DMA feature through [OAMDMA](https://www.nesdev.org/wiki/PPU_programmer_reference#OAMDMA) instead.

- Reading OAMDATA while the PPU is rendering will expose internal OAM accesses during sprite evaluation and loading; *Micro Machines* does this.
- Writes to OAMDATA during rendering (on the pre-render line and the visible lines 0–239, provided either sprite or background rendering is enabled) do not modify values in OAM, but do perform a glitchy increment of [OAMADDR](https://www.nesdev.org/wiki/PPU_programmer_reference#OAMADDR), bumping only the high 6 bits (i.e., it bumps the *[n]* value in [PPU sprite evaluation](https://www.nesdev.org/wiki/PPU_sprite_evaluation) – it's plausible that it could bump the low bits instead depending on the current status of sprite evaluation). This extends to DMA transfers via [OAMDMA](https://www.nesdev.org/wiki/PPU_programmer_reference#OAMDMA), since that uses writes to $2004. For emulation purposes, it is probably best to completely ignore writes during rendering.
- It used to be thought that reading from this register wasn't reliable<sup>[[6]](https://www.nesdev.org/wiki/PPU_programmer_reference#cite_note-6)</sup>, however more recent evidence seems to suggest that this is solely due to corruption by [OAMADDR](https://www.nesdev.org/wiki/PPU_programmer_reference#OAMADDR) writes.
- In the oldest instantiations of the PPU, as found on earlier Famicoms and NESes, this register is not readable<sup>[[7]](https://www.nesdev.org/wiki/PPU_programmer_reference#cite_note-7)</sup>. The readability was added on the RP2C02G, found on most NESes and later Famicoms.<sup>[[8]](https://www.nesdev.org/wiki/PPU_programmer_reference#cite_note-8)</sup>
- In the 2C07, sprite evaluation can *never* be fully disabled, and will always start 24 scanlines after the start of vblank<sup>[[9]](https://www.nesdev.org/wiki/PPU_programmer_reference#cite_note-9)</sup> (same as when the prerender scanline would have been on the 2C02). As such, any updates to OAM should be done within the first 24 scanlines after the 2C07 signals vertical blanking.

##### PPUSCROLL - X and Y scroll ($2005 write)

---

```
1st write
7  bit  0
---- ----
XXXX XXXX
|||| ||||
++++-++++- X scroll bits 7-0 (bit 8 in PPUCTRL bit 0)

2nd write
7  bit  0
---- ----
YYYY YYYY
|||| ||||
++++-++++- Y scroll bits 7-0 (bit 8 in PPUCTRL bit 1)
```

This register is used to change the [scroll position](https://www.nesdev.org/wiki/PPU_scrolling), telling the PPU which pixel of the nametable selected through [PPUCTRL](https://www.nesdev.org/wiki/PPU_programmer_reference#PPUCTRL) should be at the top left corner of the rendered screen. PPUSCROLL takes two writes: the first is the X scroll and the second is the Y scroll. Whether this is the first or second write is tracked internally by the [w register](https://www.nesdev.org/wiki/PPU_programmer_reference#Internal_registers), which is shared with [PPUADDR](https://www.nesdev.org/wiki/PPU_programmer_reference#PPUADDR). Typically, this register is written to during vertical blanking to make the next frame start rendering from the desired location, but it can also be modified during rendering in order to split the screen. Changes made to the vertical scroll during rendering will only take effect on the next frame. Together with the nametable bits in PPUCTRL, the scroll can be thought of as 9 bits per component, and PPUCTRL must be updated along with PPUSCROLL to fully specify the scroll position.

| ［画像: [File:画像](https://www.nesdev.org/wiki/File:%E7%94%BB%E5%83%8F)] | The PPU scroll registers [share internal state](https://www.nesdev.org/wiki/PPU_scrolling#PPU_internal_registers) with the PPU address registers. Because of this, PPUSCROLL and the nametable bits in PPUCTRL should be written *after* any writes to PPUADDR. |
|---|---|

After reading [PPUSTATUS](https://www.nesdev.org/wiki/PPU_programmer_reference#PPUSTATUS) to clear [w (the write latch)](https://www.nesdev.org/wiki/PPU_programmer_reference#Internal_registers), write the horizontal and vertical scroll offsets to PPUSCROLL just before turning on the screen:

```
 ; Set the high bit of X and Y scroll.
 lda ppuctrl_value
 ora current_nametable
 sta PPUCTRL

 ; Set the low 8 bits of X and Y scroll.
 bit PPUSTATUS
 lda cam_position_x
 sta PPUSCROLL
 lda cam_position_y
 sta PPUSCROLL
```

Horizontal offsets range from 0 to 255. "Normal" vertical offsets range from 0 to 239, while values of 240 to 255 cause the attributes data at the end of the current nametable to be used incorrectly as tile data. The PPU normally skips from 239 to 0 of the next nametable automatically, so these "invalid" scroll positions only occur if explicitly written.

By changing the scroll values here across several frames and writing tiles to newly revealed areas of the nametables, one can achieve the effect of a camera panning over a large background.

##### PPUADDR - VRAM address ($2006 write)

---

```
1st write  2nd write
15 bit  8  7  bit  0
---- ----  ---- ----
..AA AAAA  AAAA AAAA
  || ||||  |||| ||||
  ++-++++--++++-++++- VRAM address
```

Because the CPU and the PPU are on separate buses, neither has direct access to the other's memory. The CPU writes to VRAM through a pair of registers on the PPU by first loading an address into [PPUADDR](https://www.nesdev.org/wiki/PPU_programmer_reference#PPUADDR) and then writing data repeatedly to [PPUDATA](https://www.nesdev.org/wiki/PPU_programmer_reference#PPUDATA). The VRAM address only needs to be set once for every series of data writes because each PPUDATA access automatically increments the address by 1 or 32, as configured in [PPUCTRL](https://www.nesdev.org/wiki/PPU_programmer_reference#PPUCTRL).

The 16-bit address is written to PPUADDR one byte at a time, high byte first. Whether this is the first or second write is tracked by the PPU's [internal w register](https://www.nesdev.org/wiki/PPU_programmer_reference#Internal_registers), which is shared with [PPUSCROLL](https://www.nesdev.org/wiki/PPU_programmer_reference#PPUSCROLL). If w is not 0 or its state is not known, it must be cleared by reading [PPUSTATUS](https://www.nesdev.org/wiki/PPU_programmer_reference#PPUSTATUS) before writing the address. For example, to set the VRAM address to $2108 after w is known to be 0:

```
  lda #$21
  sta PPUADDR
  lda #$08
  sta PPUADDR
```

The [PPU address space](https://www.nesdev.org/wiki/PPU_memory_map) is 14-bit, spanning $0000–$3FFF. Bits 14 and 15 of the value written to this register are ignored. However, bit 14 of the [internal t register](https://www.nesdev.org/wiki/PPU_programmer_reference#Internal_registers) that holds the data written to PPUADDR is forced to 0 when writing the PPUADDR high byte. This detail doesn't matter when using PPUADDR to set a VRAM address, but is an important limitation when using it to control mid-screen scrolling (see [PPU scrolling](https://www.nesdev.org/wiki/PPU_scrolling) for more information).

###### Note

Access to [PPUSCROLL](https://www.nesdev.org/wiki/PPU_programmer_reference#PPUSCROLL) and [PPUADDR](https://www.nesdev.org/wiki/PPU_programmer_reference#PPUADDR) during screen refresh produces interesting raster effects; the starting position of each scanline can be set to any pixel position in nametable memory. For more information, see [PPU scrolling](https://www.nesdev.org/wiki/PPU_scrolling).

###### Palette corruption

In specific circumstances, entries of the PPU's palette can be corrupted. It's unclear exactly how or why this happens, but all revisions of the NTSC PPU seem to be at least somewhat susceptible.<sup>[[10]](https://www.nesdev.org/wiki/PPU_programmer_reference#cite_note-10)</sup>

When done writing to palette memory, the workaround is to always

1. Update the address, if necessary, so that it's pointing at $3F00, $3F10, $3F20, or any other mirror.
2. Only then change the address to point outside of palette memory.

A code fragment to implement this workaround is present in vast numbers of games:<sup>[[11]](https://www.nesdev.org/wiki/PPU_programmer_reference#cite_note-11)</sup>

```
  lda #$3F
  sta PPUADDR
  lda #0
  sta PPUADDR
  sta PPUADDR
  sta PPUADDR
```

###### Bus conflict

During raster effects, if the second write to PPUADDR happens at specific times, at most one axis of scrolling will be set to the bitwise AND of the written value and the current value. The only safe time to finish the second write is during blanking; see [PPU scrolling](https://www.nesdev.org/wiki/PPU_scrolling) for more specific timing. [[1]](https://forums.nesdev.org/viewtopic.php?p=230391#p230391)

##### PPUDATA - VRAM data ($2007 read/write)

---

```
7  bit  0
---- ----
DDDD DDDD
|||| ||||
++++-++++- VRAM data
```

VRAM read/write data register. After access, the video memory address will increment by an amount determined by bit 2 of $2000.

When the screen is turned off by disabling the background/sprite rendering flag with the [PPUMASK](https://www.nesdev.org/wiki/PPU_programmer_reference#PPUMASK) or during vertical blank, data can be read from or written to VRAM through this port. Since accessing this register increments the VRAM address, it should not be accessed outside vertical or forced blanking because it will cause graphical glitches, and if writing, write to an unpredictable address in VRAM. However, a handful of games are known to read from PPUDATA during rendering, causing scroll position changes. See [PPU scrolling](https://www.nesdev.org/wiki/PPU_scrolling) and [Tricky-to-emulate games](https://www.nesdev.org/wiki/Tricky-to-emulate_games).

VRAM reading and writing shares the same internal address register that rendering uses. Therefore, after loading data into video memory, the program should reload the scroll position afterwards with [PPUSCROLL](https://www.nesdev.org/wiki/PPU_programmer_reference#PPUSCROLL) and [PPUCTRL](https://www.nesdev.org/wiki/PPU_programmer_reference#PPUCTRL) (bits 1-0) writes in order to avoid wrong scrolling.

###### The PPUDATA read buffer

Reading from PPUDATA does not directly return the value at the current VRAM address, but instead returns the contents of an internal read buffer. This read buffer is updated on every PPUDATA read, but only **after** the previous contents have been returned to the CPU, effectively delaying PPUDATA reads by one. This is because PPU bus reads are too slow and cannot complete in time to service the CPU read. Because of this read buffer, after the VRAM address has been set through PPUADDR, one should first read PPUDATA to prime the read buffer (ignoring the result) before then reading the desired data from it.

Note that the read buffer is updated **only** on PPUDATA reads. It is not affected by writes or other PPU processes such as rendering, and it maintains its value indefinitely until the next read.

###### Reading palette RAM

Later PPUs added an unreliable feature for reading palette data from $3F00-$3FFF. These reads work differently than standard VRAM reads, as palette RAM is a separate memory space internal to the PPU that is overlaid onto the PPU address space. The referenced 6-bit palette data is returned immediately instead of going to the internal read buffer, and hence no priming read is required. Simultaneously, the PPU also performs a normal read from PPU memory at the specified address, "underneath" the palette data, and the result of this read goes into the read buffer as normal. The old contents of the read buffer are discarded when reading palettes, but by changing the address to point outside palette RAM and performing one read, the contents of this shadowed memory ([usually mirrored nametables](https://www.nesdev.org/wiki/PPU_memory_map)) can be accessed. On PPUs that do not support reading palette RAM, this memory range behaves the same as the rest of PPU memory.

This feature is supported by the 2C02G, 2C02H, and PAL PPUs. The byte returned when reading palettes contains [PPU open bus](https://www.nesdev.org/wiki/Open_bus_behavior#PPU_open_bus) in the top 2 bits, and the value is returned after it is modified by greyscale mode, which clears the bottom 4 bits if enabled. Unfortunately, on some consoles, palette reads can be corrupted on one of the 4 CPU/PPU alignments relative to the master clock. This corruption depends on when the [PPU /CS](https://www.nesdev.org/wiki/PPU_pinout) signal that indicates register access is deasserted, which varies by console. Combined with this feature not being present in all PPUs, developers should not rely on reading from palette RAM.

###### Read conflict with DPCM samples

If currently playing DPCM samples, there is a chance that an interruption from the APU's sample fetch will cause an extra read cycle if it happened at the same time as an instruction that reads $2007. This will cause an extra increment and a byte to be skipped over, resulting in the wrong data being read. See: [APU DMC](https://www.nesdev.org/wiki/APU_DMC#Conflict_with_controller_and_PPU_read)

##### OAMDMA - Sprite DMA ($4014 write)

---

```
7  bit  0
---- ----
AAAA AAAA
|||| ||||
++++-++++- Source page (high byte of source address)
```

OAMDMA is a CPU register that suspends the CPU so it can quickly copy a page of CPU memory to PPU OAM using [DMA](https://www.nesdev.org/wiki/DMA). It always copies 256 bytes and the source address always starts page-aligned (ending in $00). The value written to this register is the high byte of the source address, and the copy begins on the cycle immediately after the write. The copy takes 513 or 514 cycles and is implemented as 256 pairs of a read from CPU memory and a write to [OAMDATA](https://www.nesdev.org/wiki/PPU_programmer_reference#OAMDATA). Because vblank is so short and because changing [OAMADDR](https://www.nesdev.org/wiki/PPU_programmer_reference#OAMADDR) often corrupts OAM, OAM DMA is normally the only realistic option for updating sprites each frame. 0 should be written to OAMADDR before initiating DMA to ensure the data is properly aligned and [to avoid corruption](https://www.nesdev.org/wiki/Errata).<sup>[[4]](https://www.nesdev.org/wiki/PPU_programmer_reference#cite_note-OAMglitch-4)</sup> While OAM DMA is possible to do mid-frame while rendering is disabled, it is normally only done in vblank.

OAM consists of dynamic RAM (DRAM) which decays if not refreshed often enough, and this requires different considerations on NTSC and PAL. Refresh happens automatically any time a row of DRAM is read or written, so it is refreshed every scanline during rendering by the sprite evaluation process. On NTSC, vblank is short enough that OAM will not decay before rendering begins again, so OAM DMA can be done anytime in vblank. On PAL, vblank is much longer, so to avoid decay during that time, the PPU automatically performs a forced refresh starting 24 scanlines after NMI, during which OAM cannot be written. This means that OAM DMA is limited to the start of vblank on PAL. Note that NTSC vblank is shorter than 24 PAL scanlines, so NTSC-compatible NMI handlers will finish before the forced refresh and therefore should work on PAL regardless of their OAM DMA timing. In either case, OAM does not decay if it is not updated during vblank, and in fact it should generally not be updated on lag frames (frames where the CPU did not finish its work before vblank) to avoid copying incomplete sprite data to the PPU.

#### Internal registers

The PPU also has 4 internal registers, described in detail on [PPU scrolling](https://www.nesdev.org/wiki/PPU_scrolling#PPU_internal_registers):

- **v** (15 bits): During rendering, used for the scroll position. Outside of rendering, used as the current VRAM address.
- **t** (15 bits): During rendering, specifies the starting coarse-x scroll for the next scanline and the starting y scroll for the screen. Outside of rendering, holds the scroll or VRAM address before transferring it to v.
- **x** (3 bits): The fine-x position of the current scroll, used during rendering alongside v.
- **w** (1 bit): A flag that toggles on each write to either [PPUSCROLL](https://www.nesdev.org/wiki/PPU_programmer_reference#PPUSCROLL) or [PPUADDR](https://www.nesdev.org/wiki/PPU_programmer_reference#PPUADDR), indicating whether this is the first or second write. Clears on reads of [PPUSTATUS](https://www.nesdev.org/wiki/PPU_programmer_reference#PPUSTATUS). Sometimes called the 'write latch' or 'write toggle'.

#### References

1. [↑](https://www.nesdev.org/wiki/PPU_programmer_reference#cite_ref-1) [ppu.cpp](http://sourceforge.net/p/fceultra/code/HEAD/tree/fceu/trunk/src/ppu.cpp#l183) by Bero and Xodnizel
2. [↑](https://www.nesdev.org/wiki/PPU_programmer_reference#cite_ref-2) [replies to lidnariq's PPU decay test ROM](https://forums.nesdev.org/viewtopic.php?t=24639)
3. ↑ <sup>[3.0](https://www.nesdev.org/wiki/PPU_programmer_reference#cite_ref-OAMADDR_Clarification_3-0)</sup> <sup>[3.1](https://www.nesdev.org/wiki/PPU_programmer_reference#cite_ref-OAMADDR_Clarification_3-1)</sup> [OAMDATA $2003 corruption clarification?](https://forums.nesdev.org/viewtopic.php?p=285674#p285674) - forum thread
4. ↑ <sup>[4.0](https://www.nesdev.org/wiki/PPU_programmer_reference#cite_ref-OAMglitch_4-0)</sup> <sup>[4.1](https://www.nesdev.org/wiki/PPU_programmer_reference#cite_ref-OAMglitch_4-1)</sup> [Manual OAM write glitchyness](https://forums.nesdev.org/viewtopic.php?t=10189) thread by blargg
5. [↑](https://www.nesdev.org/wiki/PPU_programmer_reference#cite_ref-noOAMglitch_5-0) [Writes to $2003 appear to not cause OAM corruption](https://forums.nesdev.org/viewtopic.php?p=179676#p179676) post by lidnariq
6. [↑](https://www.nesdev.org/wiki/PPU_programmer_reference#cite_ref-6) [$2004 reading reliable?](https://forums.nesdev.org/viewtopic.php?t=6424) thread by blargg
7. [↑](https://www.nesdev.org/wiki/PPU_programmer_reference#cite_ref-7) [$2004 not readable on early revisions](https://forums.nesdev.org/viewtopic.php?p=62137#p62137) reply by jsr
8. [↑](https://www.nesdev.org/wiki/PPU_programmer_reference#cite_ref-8) [hardware revisions and $2004 reads](https://forums.nesdev.org/viewtopic.php?p=150926#p150926) reply by Great Hierophant
9. [↑](https://www.nesdev.org/wiki/PPU_programmer_reference#cite_ref-9) [2C07 PPU sprite evaluation notes](https://forums.nesdev.org/viewtopic.php?t=11041) thread by thefox
10. [↑](https://www.nesdev.org/wiki/PPU_programmer_reference#cite_ref-10) [Problem with palette discoloration when PPU is turned off during rendering](https://forums.nesdev.org/viewtopic.php?t=23209) thread by N·K
11. [↑](https://www.nesdev.org/wiki/PPU_programmer_reference#cite_ref-11) [Weird PPU writes](https://forums.nesdev.org/viewtopic.php?p=280899#p280899) thread by Fiskbit

#### Pattern tables

The **pattern table** is an area of memory connected to the PPU that defines the shapes of tiles that make up backgrounds and sprites. This data is also known as **CHR**, and the memory attached to the PPU which contains it may either be [CHR-ROM or CHR-RAM](https://www.nesdev.org/wiki/CHR_ROM_vs._CHR_RAM). *CHR* comes from "character", as related to computer text displays where each tile might represent a single letter character.

［画像: [File:One half fraction CHR.png](https://www.nesdev.org/wiki/File:One_half_fraction_CHR.png)] Example encoding of the ½ symbol

Each tile in the pattern table is 16 bytes, made of two planes. Each bit in the first plane controls bit 0 of a pixel's color index; the corresponding bit in the second plane controls bit 1.

- If neither bit is set to 1: The pixel is background/transparent.
- If only the bit in the first plane is set to 1: The pixel's color index is 1.
- If only the bit in the second plane is set to 1: The pixel's color index is 2.
- If both bits are set to 1: The pixel's color index is 3.

This diagram depicts how a tile for the ½ (one-half fraction) symbol is encoded, with `.` representing a transparent pixel.

```
Bit Planes            Pixel Pattern
$0xx0=$41  01000001
$0xx1=$C2  11000010
$0xx2=$44  01000100
$0xx3=$48  01001000
$0xx4=$10  00010000
$0xx5=$20  00100000         .1.....3
$0xx6=$40  01000000         11....3.
$0xx7=$80  10000000  =====  .1...3..
                            .1..3...
$0xx8=$01  00000001  =====  ...3.22.
$0xx9=$02  00000010         ..3....2
$0xxA=$04  00000100         .3....2.
$0xxB=$08  00001000         3....222
$0xxC=$16  00010110
$0xxD=$21  00100001
$0xxE=$42  01000010
$0xxF=$87  10000111
```

The pattern table is divided into two 256-tile sections: a first pattern table at $0000-$0FFF and a second pattern table at $1000-$1FFF. Occasionally, these are nicknamed the "left" and "right" pattern tables based on how emulators with a debugger display them. (See [#Display convention](https://www.nesdev.org/wiki/PPU_programmer_reference#Display_convention) below.)

An important aspect of a [mapper](https://www.nesdev.org/wiki/Mapper)'s capability is how finely it allows bank switching parts of the pattern table.

#### Addressing

PPU addresses within the pattern tables can be decoded as follows:

```
DCBA98 76543210
---------------
0HNNNN NNNNPyyy
|||||| |||||+++- T: Fine Y offset, the row number within a tile
|||||| ||||+---- P: Bit plane (0: less significant bit; 1: more significant bit)
||++++-++++----- N: Tile number from name table
|+-------------- H: Half of pattern table (0: "left"; 1: "right")
+--------------- 0: Pattern table is at $0000-$1FFF
```

The value written to [PPUCTRL](https://www.nesdev.org/wiki/PPU_registers) ($2000) controls whether the background and sprites use the first pattern table ($0000-$0FFF) or the second pattern table ($1000-$1FFF). PPUCTRL bit 4 applies to backgrounds, bit 3 applies to 8x8 sprites, and bit 0 of each OAM entry's tile number applies to 8x16 sprites.

For example, if rows of a tile are numbered 0 through 7, row 1 of tile $69 in the left pattern table is stored with plane 0 in $0691 and plane 1 in $0699.

#### Display convention

［画像: [File:Thwaite pattern tables.png](https://www.nesdev.org/wiki/File:Thwaite_pattern_tables.png)] Thwaite CHR ROM in a pattern table viewer

It is conventional for debugging emulators' video memory viewers to display the pattern tables as either two 16x16 tile grids or one 16x32 tile grid, encompassing the range $0000-$1FFF. Each pattern table is commonly represented as a 128 by 128 pixel square, with 16 rows of 16 tiles.

Usually the tiles are shown left to right, top to bottom, in Western reading order: $00 in the top left, $01 to the right of that, through $0F at the top right, then $10 through $1F on the second row, all the way through $FF at the bottom right, covering $000-$FFF bytes of a given table.

Some emulators have an option to rearrange the view for 8x16 sprites, where the first two rows are $00, $02, $04, ..., $1E, and $01, $03, $05, ..., $1F, and then each pair of rows below that shows another 16 pairs of tiles.

#### OAM

The OAM (Object Attribute Memory) is internal memory inside the PPU that contains a display list of up to 64 sprites, where each sprite's information occupies 4 bytes.

#### OAM (Sprite) Data

##### Byte 0 - Y position

Y position of top of sprite

Sprite data is delayed by one scanline; you must subtract 1 from the sprite's Y coordinate before writing it here. Hide a sprite by moving it down offscreen, by writing any values between #$EF-#$FF here. Sprites are never displayed on the first line of the picture, and it is impossible to place a sprite partially off the top of the screen.

##### Byte 1 - Tile/index

Tile index number

For 8x8 sprites, this is the tile number of this sprite within the pattern table selected in bit 3 of [PPUCTRL](https://www.nesdev.org/wiki/PPU_registers) ($2000).

For 8x16 sprites (bit 5 of [PPUCTRL](https://www.nesdev.org/wiki/PPU_registers) set), the PPU ignores the pattern table selection and selects a pattern table from bit 0 of this number.

```
76543210
||||||||
|||||||+- Bank ($0000 or $1000) of tiles
+++++++-- Tile number of top of sprite (0 to 254; bottom half gets the next tile)
```

Thus, the pattern table memory map for 8x16 sprites looks like this:

- $00: $0000-$001F
- $01: $1000-$101F
- $02: $0020-$003F
- $03: $1020-$103F
- $04: $0040-$005F [...]
- $FE: $0FE0-$0FFF
- $FF: $1FE0-$1FFF

##### Byte 2 - Attributes

Attributes

```
76543210
||||||||
||||||++- Palette (4 to 7) of sprite
|||+++--- Unimplemented (read 0)
||+------ Priority (0: in front of background; 1: behind background)
|+------- Flip sprite horizontally
+-------- Flip sprite vertically
```

Flipping does not change the position of the sprite's bounding box, just the position of pixels within the sprite. If, for example, a sprite covers (120, 130) through (127, 137), it'll still cover the same area when flipped. In 8x16 mode, vertical flip flips each of the subtiles and also exchanges their position; the odd-numbered tile of a vertically flipped sprite is drawn on top. This behavior differs from the behavior of the [unofficial 16x32 and 32x64 pixel sprite sizes on the Super NES](https://wiki.superfamicom.org/registers#toc-8), which [will only vertically flip each square sub-region](https://wiki.superfamicom.org/sprites).

The three unimplemented bits of each sprite's byte 2 do not exist in the PPU and always read back as 0 on PPU revisions that allow reading PPU OAM through [OAMDATA](https://www.nesdev.org/wiki/PPU_registers) ($2004). This can be emulated by ANDing byte 2 with $E3 either when writing to or when reading from OAM. Bits that have decayed also read back as 0 through OAMDATA. These are side effects of the DRAM controller precharging an internal data bus with 0 to prevent writing high-impedance values to OAM DRAM cells.<sup>[[1]](https://www.nesdev.org/wiki/PPU_programmer_reference#cite_note-12)</sup>

##### Byte 3 - X position

X position of left side of sprite.

X-scroll values of $F9-FF results in parts of the sprite to be past the right edge of the screen, thus invisible. It is not possible to have a sprite partially visible on the left edge. Instead, left-clipping through [PPUMASK ($2001)](https://www.nesdev.org/wiki/PPU_registers) can be used to simulate this effect.

#### Details

##### DMA

Most programs write to a copy of OAM somewhere in CPU addressable RAM (often $0200-$02FF) and then copy it to OAM each frame using the [OAMDMA](https://www.nesdev.org/wiki/PPU_registers) ($4014) register. Writing N to this register causes the DMA circuitry inside the 2A03/07 to fully initialize the OAM by writing [OAMDATA](https://www.nesdev.org/wiki/PPU_registers) 256 times using successive bytes from starting at address $100*N). The CPU is suspended while the transfer is taking place.

The address range to copy from could lie outside RAM, though this is only useful for static screens with no animation.

Not counting the [OAMDMA](https://www.nesdev.org/wiki/PPU_registers) write tick, the above procedure takes 513 CPU cycles (+1 on odd CPU cycles): first one (or two) idle cycles, and then 256 pairs of alternating read/write cycles. (For comparison, an unrolled LDA/STA loop would usually take four times as long.)

##### Sprite 0 hits

Sprites are conventionally numbered 0 to 63. Sprite 0 is the sprite controlled by OAM addresses $00-$03, sprite 1 is controlled by $04-$07, ..., and sprite 63 is controlled by $FC-$FF.

While the PPU is drawing the picture, when an opaque pixel of sprite 0 overlaps an opaque pixel of the background, this is a **sprite 0 hit**. The PPU detects this condition and sets bit 6 of [PPUSTATUS](https://www.nesdev.org/wiki/PPU_registers) ($2002) to 1 starting at this pixel, letting the CPU know how far along the PPU is in drawing the picture.

Sprite 0 hit does not happen:

- If background or sprite rendering is disabled in [PPUMASK](https://www.nesdev.org/wiki/PPU_registers) ($2001)
- At x=0 to x=7 if the left-side clipping window is enabled (if bit 2 or bit 1 of PPUMASK is 0).
- At x=255, for an obscure reason related to the pixel pipeline.
- At any pixel where the background or sprite pixel is transparent (2-bit color index from the CHR pattern is %00).
- If sprite 0 hit has already occurred this frame. Bit 6 of PPUSTATUS ($2002) is cleared to 0 at dot 1 of the pre-render line. This means only the first sprite 0 hit in a frame can be detected.

Sprite 0 hit happens regardless of the following:

- Sprite priority. Sprite 0 can still hit the background from behind.
- The pixel colors. Only the CHR pattern bits are relevant, not the actual rendered colors, and *any* CHR color index except %00 is considered opaque.
- The palette. The contents of the palette are irrelevant to sprite 0 hits. For example: a black ($0F) sprite pixel can hit a black ($0F) background as long as neither is the transparent color index %00.
- The PAL PPU blanking on the left and right edges at x=0, x=1, and x=254 (see [Overscan](https://www.nesdev.org/wiki/Overscan#PAL)).

##### Sprite overlapping

[Priority between sprites](https://www.nesdev.org/wiki/PPU_sprite_priority) is determined by their address inside OAM. So to have a sprite displayed in front of another sprite in a scanline, the sprite data that occurs first will overlap any other sprites after it. For example, when sprites at OAM $0C and $28 overlap, the sprite at $0C will appear in front.

##### Internal operation

In addition to the primary OAM memory, the PPU contains 32 bytes (enough for 8 sprites) of secondary OAM memory that is not directly accessible by the program. During each visible scanline this secondary OAM is first cleared (set to all $FF), and then a linear search of the entire primary OAM is carried out to find sprites that are within y range for the **next** scanline (the *sprite evaluation* phase). The OAM data for each sprite found to be within range is copied into the secondary OAM, which is then used to initialize eight internal sprite output units.

See [PPU rendering](https://www.nesdev.org/wiki/PPU_rendering) for information on precise timing.

The reason sprites at lower addresses in OAM overlap sprites at higher addresses is that sprites at lower addresses also get assigned a lower address in the secondary OAM, and hence get assigned a lower-numbered sprite output unit during the loading phase. Output from lower-numbered sprite output units is wired inside the PPU to take priority over output from higher-numbered sprite output units.

Sprite 0 hit detection relies on the fact that sprite 0, when it is within y range for the next scanline, always gets assigned the first sprite output unit. The hit condition is basically *sprite 0 is in range* **AND** *the first sprite output unit is outputting a non-zero pixel* **AND** *the background drawing unit is outputting a non-zero pixel*. (Internally the PPU actually uses **two** flags: one to keep track of whether sprite 0 occurs on the *next* scanline, and another one—initialized from the first—to keep track of whether sprite 0 occurs on the *current* scanline. This is to avoid sprite evaluation, which takes place concurrently with potential sprite 0 hits, trampling on the second flag.)

##### Dynamic RAM decay

Because OAM is implemented with dynamic RAM instead of static RAM, the data stored in OAM memory will quickly begin to decay into random bits if it is not being refreshed. The OAM memory is refreshed once per scanline while rendering is enabled (if either the sprite or background bit is enabled via the [register at $2001](https://www.nesdev.org/wiki/PPU_registers)), but on an NTSC PPU this refresh is prevented whenever rendering is disabled.

When rendering is turned off, or during vertical blanking between frames, the OAM memory will hold stable values for a short period before it begins to decay. It will last at least as long as an NTSC vertical blank interval (~1.3ms), but not much longer than this.<sup>[[2]](https://www.nesdev.org/wiki/PPU_programmer_reference#cite_note-13)</sup> Because of this, it is not normally useful to write to OAM outside of vertical blank, where rendering is expected to start refreshing its data soon after the write. Writes to [$4014](https://www.nesdev.org/wiki/PPU_registers) or [$2004](https://www.nesdev.org/wiki/PPU_registers) should usually be done in an NMI routine, or otherwise within vertical blanking.

If using an advanced technique like forced blanking to manually extend the vertical blank time, it may be necessary to do the OAM DMA last, before enabling rendering mid-frame, to avoid decay.

Because OAM decay is more or less random, and with timing that is sensitive to temperature or other environmental factors, it is not something a game could normally rely on. Most emulators do not simulate the decay, and suffer no compatibility problems as a result. Software developers targeting the NES hardware should be careful not to rely on this.

Because PAL machines have a much longer vertical blanking interval, the 2C07 (PAL PPU) forcibly refreshes OAM during scanlines 265 through 310 (starting 24 scanlines after the start of NMI<sup>[[3]](https://www.nesdev.org/wiki/PPU_programmer_reference#cite_note-14)</sup><sup>[[4]](https://www.nesdev.org/wiki/PPU_programmer_reference#cite_note-15)</sup><sup>[[5]](https://www.nesdev.org/wiki/PPU_programmer_reference#cite_note-16)</sup>), incrementing the OAM address once every 2 pixels (except at pixel 0). This prevents the values in DRAM from decaying in the remaining 46 scanlines before the picture starts and is long enough to allow unmodified NTSC vblank code to run correctly on PAL. As a result of this, software taking advantage of PAL's longer vblank must do OAM DMA early in vblank. In exchange, OAM decay does not occur at all on the PAL NES *provided that rendering remains enabled* - if rendering is turned off, then OAM can still decay during scanlines 311 and 0-264 (and mid-frame DMA can still be performed if necessary).

#### See also

- [PPU sprite evaluation](https://www.nesdev.org/wiki/PPU_sprite_evaluation)
- [PPU sprite priority](https://www.nesdev.org/wiki/PPU_sprite_priority)
- [Sprite overflow games](https://www.nesdev.org/wiki/Sprite_overflow_games)

#### References

1. [↑](https://www.nesdev.org/wiki/PPU_programmer_reference#cite_ref-12) ["OAM"](https://github.com/emu-russia/breaks/blob/master/BreakingNESWiki_DeepL/PPU/oam.md#oam-buffer-ob) on Breaking NES Wiki. Accessed 2022-04-19.
2. [↑](https://www.nesdev.org/wiki/PPU_programmer_reference#cite_ref-13) [Forum post:](https://forums.nesdev.org/viewtopic.php?p=109548#p109548) Re: Just how cranky is the PPU OAM?
3. [↑](https://www.nesdev.org/wiki/PPU_programmer_reference#cite_ref-14) [Forum post:](https://forums.nesdev.org/viewtopic.php?t=11041) OAM reading on PAL NES
4. [↑](https://www.nesdev.org/wiki/PPU_programmer_reference#cite_ref-15) [Forum post:](https://forums.nesdev.org/viewtopic.php?t=15763) PAL NES, sprite evaluation and $2004 reads/writes
5. [↑](https://www.nesdev.org/wiki/PPU_programmer_reference#cite_ref-16) [BreakingNESWiki:](https://github.com/ogamespec/breaks/blob/master/BreakingNESWiki_DeepL/PPU/pal.md) PAL circuit analysis

#### Nametables

A **nametable** is a 1024 byte area of memory used by the PPU to lay out backgrounds. Each byte in the nametable controls one 8x8 pixel character cell, and each nametable has 30 rows of 32 tiles each, for 960 ($3C0) bytes; the 64 ($40) remaining bytes are used by each nametable's [attribute table](https://www.nesdev.org/wiki/PPU_attribute_tables). With each tile being 8x8 pixels, this makes a total of 256x240 pixels in one map, the same size as one full screen.

```
     (0,0)     (256,0)     (511,0)
       +-----------+-----------+
       |           |           |
       |           |           |
       |   $2000   |   $2400   |
       |           |           |
       |           |           |
(0,240)+-----------+-----------+(511,240)
       |           |           |
       |           |           |
       |   $2800   |   $2C00   |
       |           |           |
       |           |           |
       +-----------+-----------+
     (0,479)   (256,479)   (511,479)
```

*See also: [PPU memory map](https://www.nesdev.org/wiki/PPU_memory_map)*

#### Mirroring

*Main article: [Mirroring](https://www.nesdev.org/wiki/Mirroring)*

The NES has four logical nametables, arranged in a 2x2 pattern. Each occupies a 1 KiB chunk of PPU address space, starting at $2000 at the top left, $2400 at the top right, $2800 at the bottom left, and $2C00 at the bottom right.

But the NES system board itself has only 2 KiB of VRAM (called CIRAM, stored in a separate SRAM chip), enough for two physical nametables; hardware on the cartridge controls address bit 10 of CIRAM to map one nametable on top of another.

- Horizontal arrangement: $2000 and $2800 contain the first nametable, and $2400 and $2C00 contain the second nametable (e.g. *Super Mario Bros.*), accomplished by connecting CIRAM A10 to PPU A10
- Vertical arrangement: $2000 and $2400 contain the first nametable, and $2800 and $2C00 contain the second nametable (e.g. *Kid Icarus*), accomplished by connecting CIRAM A10 to PPU A11
- Single-screen: All nametables refer to the same memory at any given time, and the mapper directly manipulates CIRAM A10 (e.g. many [Rare](https://www.nesdev.org/wiki/Rare) games using [AxROM](https://www.nesdev.org/wiki/AxROM))
- Four-screen nametables: The cartridge contains additional VRAM used for all nametables (e.g. *Gauntlet*, *Rad Racer 2*)
- Other: Some advanced mappers can present arbitrary combinations of CIRAM, VRAM, or even CHR ROM in the nametable area. Such exotic setups are rarely used.

#### Background evaluation

*Main article: [PPU rendering](https://www.nesdev.org/wiki/PPU_rendering)*

Conceptually, the PPU does this 33 times for each scanline:

1. Fetch a nametable entry from $2000-$2FFF.
2. Fetch the corresponding attribute table entry from $23C0-$2FFF and increment the current VRAM address within the same row.
3. Fetch the low-order byte of an 8x1 pixel sliver of pattern table from $0000-$0FF7 or $1000-$1FF7.
4. Fetch the high-order byte of this sliver from an address 8 bytes higher.
5. Turn the attribute data and the pattern table data into palette indices, and combine them with data from [sprite data](https://www.nesdev.org/wiki/PPU_sprite_evaluation) using [priority](https://www.nesdev.org/wiki/PPU_sprite_priority).

It also does a fetch of a 34th (nametable, attribute, pattern) tuple that is never used, but some [mappers](https://www.nesdev.org/wiki/Mapper) rely on this fetch for timing purposes.

#### See also

- [PPU attribute tables](https://www.nesdev.org/wiki/PPU_attribute_tables)

#### Attribute tables

An **attribute table** is a 64-byte array at the end of each [nametable](https://www.nesdev.org/wiki/PPU_nametables) that controls which palette is assigned to each part of the background.

Each attribute table, starting at $23C0, $27C0, $2BC0, or $2FC0, is arranged as an 8x8 byte array:

```
       2xx0    2xx1    2xx2    2xx3    2xx4    2xx5    2xx6    2xx7
     ,-------+-------+-------+-------+-------+-------+-------+-------.
     |   .   |   .   |   .   |   .   |   .   |   .   |   .   |   .   |
2xC0:| - + - | - + - | - + - | - + - | - + - | - + - | - + - | - + - |
     |   .   |   .   |   .   |   .   |   .   |   .   |   .   |   .   |
     +-------+-------+-------+-------+-------+-------+-------+-------+
     |   .   |   .   |   .   |   .   |   .   |   .   |   .   |   .   |
2xC8:| - + - | - + - | - + - | - + - | - + - | - + - | - + - | - + - |
     |   .   |   .   |   .   |   .   |   .   |   .   |   .   |   .   |
     +-------+-------+-------+-------+-------+-------+-------+-------+
     |   .   |   .   |   .   |   .   |   .   |   .   |   .   |   .   |
2xD0:| - + - | - + - | - + - | - + - | - + - | - + - | - + - | - + - |
     |   .   |   .   |   .   |   .   |   .   |   .   |   .   |   .   |
     +-------+-------+-------+-------+-------+-------+-------+-------+
     |   .   |   .   |   .   |   .   |   .   |   .   |   .   |   .   |
2xD8:| - + - | - + - | - + - | - + - | - + - | - + - | - + - | - + - |
     |   .   |   .   |   .   |   .   |   .   |   .   |   .   |   .   |
     +-------+-------+-------+-------+-------+-------+-------+-------+
     |   .   |   .   |   .   |   .   |   .   |   .   |   .   |   .   |
2xE0:| - + - | - + - | - + - | - + - | - + - | - + - | - + - | - + - |
     |   .   |   .   |   .   |   .   |   .   |   .   |   .   |   .   |
     +-------+-------+-------+-------+-------+-------+-------+-------+
     |   .   |   .   |   .   |   .   |   .   |   .   |   .   |   .   |
2xE8:| - + - | - + - | - + - | - + - | - + - | - + - | - + - | - + - |
     |   .   |   .   |   .   |   .   |   .   |   .   |   .   |   .   |
     +-------+-------+-------+-------+-------+-------+-------+-------+
     |   .   |   .   |   .   |   .   |   .   |   .   |   .   |   .   |
2xF0:| - + - | - + - | - + - | - + - | - + - | - + - | - + - | - + - |
     |   .   |   .   |   .   |   .   |   .   |   .   |   .   |   .   |
     +-------+-------+-------+-------+-------+-------+-------+-------+
2xF8:|   .   |   .   |   .   |   .   |   .   |   .   |   .   |   .   |
     `-------+-------+-------+-------+-------+-------+-------+-------'
```

```
,---+---+---+---.
|   |   |   |   |
+ D1-D0 + D3-D2 +
|   |   |   |   |
+---+---+---+---+
|   |   |   |   |
+ D5-D4 + D7-D6 +
|   |   |   |   |
`---+---+---+---'
```

Each byte controls the palette of a 32×32 pixel or 4×4 tile part of the nametable and is divided into four 2-bit areas. Each area covers 16×16 pixels or 2×2 tiles, the size of a [?] block in *Super Mario Bros.* Given palette numbers topleft, topright, bottomleft, bottomright, each in the range 0 to 3, the value of the byte is

```
value = (bottomright << 6) | (bottomleft << 4) | (topright << 2) | (topleft << 0)
```

Or equivalently:

```
7654 3210
|||| ||++- Color bits 3-2 for top left quadrant of this byte
|||| ++--- Color bits 3-2 for top right quadrant of this byte
||++------ Color bits 3-2 for bottom left quadrant of this byte
++-------- Color bits 3-2 for bottom right quadrant of this byte
```

Most games for the NES use 16×16 pixel [metatiles](https://www.nesdev.org/w/index.php?title=Metatile&action=edit&redlink=1) (size of *Super Mario Bros.* ? block) or 32x32 pixel metatiles (width of **SMB** pipe) in order to align the map with the attribute areas.

#### Worked example

［画像: [File:Thwaite bg with attr grid.png](https://www.nesdev.org/wiki/File:Thwaite_bg_with_attr_grid.png)] The background in the game Thwaite, with an overlaid attribute grid.

［画像: [File:Thwaite attrs.png](https://www.nesdev.org/wiki/File:Thwaite_attrs.png)] Each 16x16 pixel color area has one of four subpalettes assigned to it, and one byte controls four color areas.

［画像: [File:Thwaite palette color sets.png](https://www.nesdev.org/wiki/File:Thwaite_palette_color_sets.png)] The background palette has one backdrop color and four three-color subpalettes.

Consider the byte at $23F2:

```
 ,---- Top left
 3 1 - Top right
 2 2 - Bottom right
 `---- Bottom left
```

The byte has color set 2 at bottom right, 2 at bottom left, 1 at top right, and 3 at top left. Thus its attribute is calculated as follows:

```
value = (bottomright << 6) | (bottomleft << 4) | (topright << 2) | (topleft << 0)
      = (2           << 6) | (2          << 4) | (1        << 2) | (3       << 0)
      = $80                | $20               | $04             | $03
      = $A7
```

To find the address of an attribute byte corresponding to a nametable address, see: [PPU scrolling: Tile and attribute fetching](https://www.nesdev.org/wiki/PPU_scrolling#Tile_and_attribute_fetching)

#### Glitches

There are some well-known glitches when rendering attributes in NES and Famicom games.

While an attribute table specifies one of four three-color palettes for each 16x16 pixel region, the left-side clipping window in [PPUMASK ($2001)](https://www.nesdev.org/wiki/PPU_registers) is only 8 pixels wide.

This is the reason why games that use either horizontal or vertical [mirroring](https://www.nesdev.org/wiki/Mirroring) modes for arbitrary-direction [scrolling](https://www.nesdev.org/wiki/PPU_scrolling) often have color artifacts on one side of the screen (on the right side in *Super Mario Bros. 3*; on the trailing side of the scroll in *Kirby's Adventure*; and at the top and bottom in *Super C*).

The game *Alfred Chicken* hides glitches on the left and right sides by using both left clipping and hiding the right side of the screen under solid-colored sprites. To mask the entire 240-scanline height, this approach would occupy 15 entries of 64 in the sprite table in 8x16 sprite mode, or 30 entries in the 8x8 mode.

#### Expansion

There are two bits of memory in the attribute table that control the palette selection for each 16x16 pixel area on the screen. Because the PPU actually fetches that memory redundantly for each 8x1 pixel area as it draws the display, it is possible for a mapper to control this memory and supply different data for each read. The [MMC5](https://www.nesdev.org/wiki/MMC5) mapper does this for its 8x8 extended attribute mode.

#### Palettes

The NES has a limited selection of color outputs. A 6-bit value in the palette memory area corresponds to one of 64 outputs. The [emphasis](https://www.nesdev.org/wiki/Colour_emphasis) bits of the [PPUMASK](https://www.nesdev.org/wiki/PPU_registers) register ($2001) provide an additional color modifier.

For more information on how the colors are generated on an NTSC NES, see: [NTSC video](https://www.nesdev.org/wiki/NTSC_video). For additional information on how the colors are generated on a PAL NES, see: [PAL video](https://www.nesdev.org/wiki/PAL_video).

#### Palette RAM

|  | Palette 0 | Palette 1 | Palette 2 | Palette 3 |  |  |  |  |  |  |  |  |  |  |  |  |  |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $x0 | $x1 | $x2 | $x3 | $x4 | $x5 | $x6 | $x7 | $x8 | $x9 | $xA | $xB | $xC | $xD | $xE | $xF |  |  |
| Background | $3F0x | *0** | 1 | 2 | 3 | *0* | 1 | 2 | 3 | *0* | 1 | 2 | 3 | *0* | 1 | 2 | 3 |
| Sprite | $3F1x | 1 | 2 | 3 | 1 | 2 | 3 | 1 | 2 | 3 | 1 | 2 | 3 |  |  |  |  |

*** Note: Entry 0 of palette 0 is used as the backdrop color.**

Backgrounds and sprites each have 4 palettes of 4 colors, located at $3F00-$3F1F in VRAM. Each byte in this palette RAM contains a 6-bit color value referencing one of the PPU's [64 colors](https://www.nesdev.org/wiki/PPU_programmer_reference#Palettes). Entry 0 of each palette is unique in that it is transparent, so its color value is [normally unused](https://www.nesdev.org/wiki/PPU_programmer_reference#Backdrop_override). However, because of the PPU's [EXT functionality](https://www.nesdev.org/wiki/PPU_rendering#Drawing_overview), entry 0 of palette 0 has the unique behavior of being the *[backdrop color](https://www.nesdev.org/wiki/PPU_programmer_reference#Backdrop_color)*. The backdrop color is the single color shown behind both the background and sprites, wherever both layers are transparent. Artistically, the backdrop color is usually considered a fourth color of the background and is sometimes called the *universal background color*.

A single element on the screen can only use a single palette. For backgrounds, this is usually a [16x16 pixel region](https://www.nesdev.org/wiki/PPU_attribute_tables), but may be as small as an 8x1 pixel *sliver* with assistance from a cartridge mapper. For sprites, this is a single sprite object, which is [8x8 or 8x16 pixels](https://www.nesdev.org/wiki/PPU_OAM), depending on the current sprite size. The palette is selected with a 2-bit value referred to as *attributes*.

Ultimately, the color of a pixel is determined by background vs sprite (which selects the set of 4 palettes), the 2 bits of attributes (which select 1 of those 4 palettes), and the 2 bits of graphics or tile *pattern* data (which select the color from that palette). These create a 5-bit index into palette RAM:

```
4bit0
-----
SAAPP
|||||
|||++- Pixel value from tile pattern data
|++--- Palette number from attributes
+----- Background/Sprite select
```

Note that entry 0 of each palette is also unique in that its color value is shared between the background and sprite palettes, so writing to either one updates the same internal storage. This means that the backdrop color can be written through both $3F00 and $3F10. Palette RAM as a whole is also [mirrored](https://www.nesdev.org/wiki/Mirroring#Memory_Mirroring) through the entire $3F00-$3FFF region.

#### Color Value Significance (Hue / Value)

As in some second-generation game consoles, values in the NES palette are based on [hue and brightness](https://en.wikipedia.org/wiki/HSL_and_HSV):

```
5 bit 0
-------
VV HHHH
|| ||||
|| ++++- Hue (phase, determines NTSC/PAL chroma)
++------ Value (voltage, determines NTSC/PAL luma)
```

Hue $0 is light gray, $1-$C are blue to red to green to cyan, $D is dark gray, and $E-$F are mirrors of $1D (black).

It works this way because of the way colors are represented in a composite NTSC or PAL signal, with the phase of a color subcarrier controlling the hue. For details regarding signal generation and color decoding, see [NTSC video](https://www.nesdev.org/wiki/NTSC_video).

The canonical code for "black" is $0F.

The 2C03 RGB PPU used in the PlayChoice-10 and 2C05-99 in the Famicom Titler renders hue $D as black, not dark gray. The 2C04 PPUs used in many [Vs. System](https://www.nesdev.org/wiki/Vs._System) arcade games have completely different palettes as a copy protection measure.

#### Palettes

The 2C02 (NTSC) and 2C07 (PAL) PPU is used to generate an analog composite video signal. These were used in most home consoles.

The 2C03, 2C04, and 2C05, on the other hand, all output analog red, green, blue, and sync (RGBS) signals. The sync signal contains horizontal and vertical sync pulses in the same format as an all-black composite signal. Each of the three video channels uses a 3-bit DAC driven by a look-up table in a 64x9-bit ROM inside the PPU. The look-up tables (one digit for each of red, green, and blue, in order) are given below.

RGB PPUs were used mostly in arcade machines (e.g. [Vs. System](https://www.nesdev.org/wiki/Vs._System), Playchoice 10), as well as the Sharp Famicom Titler.

##### 2C02

The RF Famicom, AV Famicom, NES (both front- and top-loading), and the North American version of the Sharp Nintendo TV use the 2C02 PPU. Unlike some other consoles' video circuits, the 2C02 does not generate RGB video and then encode that to composite. Instead it generates [NTSC video](https://www.nesdev.org/wiki/NTSC_video) directly in the composite domain, decoded by the television receiver into RGB to drive its picture tube.

| ［画像: [File:画像](https://www.nesdev.org/wiki/File:%E7%94%BB%E5%83%8F)] | Do not use color $0D. It results in a "blacker than black" signal that may cause problems for some TVs. Further details on $0D and its effects can be found [here.](https://www.nesdev.org/wiki/Color_%240D_games) |
|---|---|

Most emulators can use a predefined palette, such as one commonly stored in common [.pal](https://www.nesdev.org/wiki/.pal) format, in which each triplet represents the 8bpc sRGB color that results from decoding a large flat area with a given palette value.

The palette seen on real hardware connected to a real television set has at least four sources of variation:

- variation in impedance mismatch between console and television set; this variance leads to different signal reflections with different [differential phase distortion](https://www.nesdev.org/wiki/NTSC_video#Differential_Phase_Distortion), which manifests itself in brighter colors losing saturation and shifting in hue.
- variation in user-adjustable settings of the television set (in particular, hue and saturation);
- variation in how television sets decode composite video into their native RGB display colorspace;
- variation in the native RGB colorspaces of television sets (red/green/blue phosphor chromaticities, color temperature).

The combined effect is that no single composite palette can match the intended display of every possible game title. Nintendo never specified a reference monitor to licensed developers, either. Emulators reproducing a palette or a signal decoding chain must decide on parameters for differential phase distortion, user-adjustable hue and saturation, composite decoding and assumed monitor colorimetry. For composite decoding and assumed monitor colorimetry, the coefficients from published standards such as SMPTE 170M can serve as reasonable defaults.

See [this page](https://www.nesdev.org/wiki/NTSC_video#Composite_decoding) for more details on a general algorithm to decode a PPU composite signal to color RGB.

Some tools for generating a palette include [one by Bisqwit](http://bisqwit.iki.fi/utils/nespalette.php) and [one by Drag](http://drag.wootest.net/misc/palgen.html). These simulate generating a large area of one flat color and then decoding that with the adjustment knobs set to various settings.

The following palette was generated using [pally v0.23.0](https://github.com/Gumball2415/pally) with the following arguments:

```
pally.py --skip-plot -cld -phd 4 -blp 7.5 -e -o docs/NESDev/2C02G_U_wiki.pal
```

Download: [File:2C02G U wiki.pal](https://www.nesdev.org/wiki/File:2C02G_U_wiki.pal)

| $00 | $01 | $02 | $03 | $04 | $05 | $06 | $07 | $08 | $09 | $0A | $0B | $0C | [$0D](https://www.nesdev.org/wiki/Color_%240D_games#Effects) | $0E | $0F |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $10 | $11 | $12 | $13 | $14 | $15 | $16 | $17 | $18 | $19 | $1A | $1B | $1C | $1D | $1E | $1F |
| $20 | $21 | $22 | $23 | $24 | $25 | $26 | $27 | $28 | $29 | $2A | $2B | $2C | $2D | $2E | $2F |
| $30 | $31 | $32 | $33 | $34 | $35 | $36 | $37 | $38 | $39 | $3A | $3B | $3C | $3D | $3E | $3F |

The 2C02 composite output does not output a 7.5 IRE black setup, instead having 0 IRE for black (`$0F`).

Some TVs or NTSC regions (such as NTSC in Japan) also do not use the 7.5 IRE setup black level, instead directly using the blank level. This results in colors that may appear brighter near the dark row colors.

The following palette was generated using [pally v0.23.0](https://github.com/Gumball2415/pally) with the following arguments:

```
pally.py --skip-plot -cld -phd 4 -e -o docs/NESDev/2C02G_J_wiki.pal
```

Download: [File:2C02G J wiki.pal](https://www.nesdev.org/wiki/File:2C02G_J_wiki.pal)

| $00 | $01 | $02 | $03 | $04 | $05 | $06 | $07 | $08 | $09 | $0A | $0B | $0C | [$0D](https://www.nesdev.org/wiki/Color_%240D_games#Effects) | $0E | $0F |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $10 | $11 | $12 | $13 | $14 | $15 | $16 | $17 | $18 | $19 | $1A | $1B | $1C | $1D | $1E | $1F |
| $20 | $21 | $22 | $23 | $24 | $25 | $26 | $27 | $28 | $29 | $2A | $2B | $2C | $2D | $2E | $2F |
| $30 | $31 | $32 | $33 | $34 | $35 | $36 | $37 | $38 | $39 | $3A | $3B | $3C | $3D | $3E | $3F |

##### 2C07

The PAL PPU (2C07) generates a composite [PAL video](https://www.nesdev.org/wiki/PAL_video) signal, which has a -15 degree hue shift relative to the 2C02 due to a different colorburst reference phase generated by the PPU ($x7 rather than $x8), in addition to the PAL colorburst phase being defined as -U ± 45 degrees.

Like NTSC, the PAL composite signal is affected by differential phase distortion to the same degree, if not slightly worse. Unlike NTSC, PAL composite has a mechanism to correct hue errors by shifting the phase of the colorburst reference on every line; thus on average, the colors on the 2C07 will remain consistent on most PAL sets at the cost of slight further saturation loss.

The following palette was generated using [pally v0.24.1](https://github.com/Gumball2415/pally) with the following arguments:

```
python3 pally.py --skip-plot -cld -ppu "2C07" -phd 4 --delay-line-filter -e -o docs/NESDev/2C07_wiki.pal
```

Download: [File:2C07 wiki.pal](https://www.nesdev.org/wiki/File:2C07_wiki.pal)

| $00 | $01 | $02 | $03 | $04 | $05 | $06 | $07 | $08 | $09 | $0A | $0B | $0C | [$0D](https://www.nesdev.org/wiki/Color_%240D_games#Effects) | $0E | $0F |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $10 | $11 | $12 | $13 | $14 | $15 | $16 | $17 | $18 | $19 | $1A | $1B | $1C | $1D | $1E | $1F |
| $20 | $21 | $22 | $23 | $24 | $25 | $26 | $27 | $28 | $29 | $2A | $2B | $2C | $2D | $2E | $2F |
| $30 | $31 | $32 | $33 | $34 | $35 | $36 | $37 | $38 | $39 | $3A | $3B | $3C | $3D | $3E | $3F |

##### 2C03 and 2C05

This palette is intentionally similar to the NES's standard palette, but notably is missing the greys in entries $2D and $3D. The 2C03 is used in *Vs. Duck Hunt*, *Vs. Tennis*, all PlayChoice games, and the [Sharp C1](https://www.nesdev.org/wiki/Sharp_C1) (Famicom TV). The 2C05 is used in some later Vs. games as a copy protection measure. A variant of the 2C05 without copy protection measures is present in the Sharp Famicom Titler, albeit with adjustments to the output (see below). Both have historically been used in RGB mods for the NES, as a circuit implementing `A0' = A0 xor (A1 nor A2)` can swap PPUCTRL and PPUMASK to make a 2C05 behave as a 2C03.

The formula for mapping the DAC integer channel value to 8-bit per channel color is `C = 255 * DAC / 7`.

Download: [File:2C03 wiki.pal](https://www.nesdev.org/wiki/File:2C03_wiki.pal)

|  | $x0 | $x1 | $x2 | $x3 | $x4 | $x5 | $x6 | $x7 | $x8 | $x9 | $xA | $xB | $xC | $xD | $xE | $xF |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $0x | 333 | 014 | 006 | 326 | 403 | 503 | 510 | 420 | 320 | 120 | 031 | 040 | 022 | 000 | 000 | 000 |
| $1x | 555 | 036 | 027 | 407 | 507 | 704 | 700 | 630 | 430 | 140 | 040 | 053 | 044 | 000 | 000 | 000 |
| $2x | 777 | 357 | 447 | 637 | 707 | 737 | 740 | 750 | 660 | 360 | 070 | 276 | 077 | 000 | 000 | 000 |
| $3x | 777 | 567 | 657 | 757 | 747 | 755 | 764 | 772 | 773 | 572 | 473 | 276 | 467 | 000 | 000 | 000 |

Note that some of the colors are duplicates: $0B and $1A = 040, $2B and $3B = 276.

Monochrome works the same as the 2C02 (consistent across **all** RGB PPUs), but unlike the 2C02, emphasis on the RGB chips works differently; rather than "darkening" the specific color chosen, it sets the corresponding channel to full brightness instead.

##### 2C05-99

The Sharp Famicom Titler (AN-510) contains a RC2C05-99 PPU, whose RGB output is fed into a [X0858CE](https://www.nesdev.org/wiki/X0858CE) transcoder chip. This chip handles the conversion from RGBS into Composite, and S-Video. The additional components outside the chip reduce the saturation of the output palette by half with the use of a voltage divider<sup>[[1]](https://www.nesdev.org/wiki/PPU_programmer_reference#cite_note-17)</sup>, specifically both the R-Y and B-Y color difference channels on pin 11 and pin 12 (`U = U * 0.5; V = V * 0.5`). This was likely done due to the highly saturated colors of RGB video, especially the 2C05-99's raw RGBS output, which may cause excessive color bleed on composite video.

Otherwise, the raw internal palette of the 2C05-99 PPU itself is believed to be identical to that of the 2C03.

| $00 | $01 | $02 | $03 | $04 | $05 | $06 | $07 | $08 | $09 | $0A | $0B | $0C | $0D | $0E | $0F |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $10 | $11 | $12 | $13 | $14 | $15 | $16 | $17 | $18 | $19 | $1A | $1B | $1C | $1D | $1E | $1F |
| $20 | $21 | $22 | $23 | $24 | $25 | $26 | $27 | $28 | $29 | $2A | $2B | $2C | $2D | $2E | $2F |
| $30 | $31 | $32 | $33 | $34 | $35 | $36 | $37 | $38 | $39 | $3A | $3B | $3C | $3D | $3E | $3F |

##### 2C04

All four 2C04 PPUs contain the same master palette, but in different permutations. It's almost a superset of the 2C03/5 palette, adding four greys, six other colors, and making the bright yellow more pure.

Much like the 2C03 and 2C02, using the greyscale bit in [PPUMASK](https://www.nesdev.org/wiki/PPU_registers) will remap the palette by index, not by color. This means that with the scrambled palettes, each row will remap to the colors in the $0X column for that 2C04 version.

Visualization tool: [RGB PPU Palette Converter](https://www.nesdev.org/rgbppu/)

**No version of the 2C04 was ever made with the below ordering**, but it shows the similarity to the 2C03:

| 333 | 014 | 006 | 326 | 403 | 503 | 510 | 420 | 320 | 120 | 031 | 040 | 022 | 111 | 003 | 020 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 555 | 036 | 027 | 407 | 507 | 704 | 700 | 630 | 430 | 140 | 040 | 053 | 044 | 222 | 200 | 310 |
| 777 | 357 | 447 | 637 | 707 | 737 | 740 | 750 | 660 | 360 | 070 | 276 | 077 | 444 | 000 | 000 |
| 777 | 567 | 657 | 757 | 747 | 755 | 764 | 770 | 773 | 572 | 473 | 276 | 467 | 666 | 653 | 760 |

The [PPUMASK](https://www.nesdev.org/wiki/PPU_registers) monochrome bit has the same implementation as on the 2C02, and so it has an unintuitive effect on the 2C04 PPUs; rather than forcing colors to grayscale, it instead forces them to the first column.

###### RP2C04-0001

MAME's source claims that *Baseball*, *Freedom Force*, *Gradius*, *Hogan's Alley*, *Mach Rider*, *Pinball*, and *Platoon* require this palette.

```
755,637,700,447,044,120,222,704,777,333,750,503,403,660,320,777
357,653,310,360,467,657,764,027,760,276,000,200,666,444,707,014
003,567,757,070,077,022,053,507,000,420,747,510,407,006,740,000
000,140,555,031,572,326,770,630,020,036,040,111,773,737,430,473
```

Palette colors

|  | $x0 | $x1 | $x2 | $x3 | $x4 | $x5 | $x6 | $x7 | $x8 | $x9 | $xA | $xB | $xC | $xD | $xE | $xF |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $0x | 755 | 637 | 700 | 447 | 044 | 120 | 222 | 704 | 777 | 333 | 750 | 503 | 403 | 660 | 320 | 777 |
| $1x | 357 | 653 | 310 | 360 | 467 | 657 | 764 | 027 | 760 | 276 | 000 | 200 | 666 | 444 | 707 | 014 |
| $2x | 003 | 567 | 757 | 070 | 077 | 022 | 053 | 507 | 000 | 420 | 747 | 510 | 407 | 006 | 740 | 000 |
| $3x | 000 | 140 | 555 | 031 | 572 | 326 | 770 | 630 | 020 | 036 | 040 | 111 | 773 | 737 | 430 | 473 |

###### RP2C04-0002

MAME's source claims that *Castlevania*, *Mach Rider (Endurance Course)*, *Raid on Bungeling Bay*, *Slalom*, *Soccer*, *Stroke & Match Golf* (both versions), and *Wrecking Crew* require this palette.

```
000,750,430,572,473,737,044,567,700,407,773,747,777,637,467,040
020,357,510,666,053,360,200,447,222,707,003,276,657,320,000,326
403,764,740,757,036,310,555,006,507,760,333,120,027,000,660,777
653,111,070,630,022,014,704,140,000,077,420,770,755,503,031,444
```

Palette colors

|  | $x0 | $x1 | $x2 | $x3 | $x4 | $x5 | $x6 | $x7 | $x8 | $x9 | $xA | $xB | $xC | $xD | $xE | $xF |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $0x | 000 | 750 | 430 | 572 | 473 | 737 | 044 | 567 | 700 | 407 | 773 | 747 | 777 | 637 | 467 | 040 |
| $1x | 020 | 357 | 510 | 666 | 053 | 360 | 200 | 447 | 222 | 707 | 003 | 276 | 657 | 320 | 000 | 326 |
| $2x | 403 | 764 | 740 | 757 | 036 | 310 | 555 | 006 | 507 | 760 | 333 | 120 | 027 | 000 | 660 | 777 |
| $3x | 653 | 111 | 070 | 630 | 022 | 014 | 704 | 140 | 000 | 077 | 420 | 770 | 755 | 503 | 031 | 444 |

###### RP2C04-0003

MAME's source claims that *Balloon Fight*, *Dr. Mario*, *Excitebike* (US), *Goonies*, and *Soccer* require this palette.

```
507,737,473,555,040,777,567,120,014,000,764,320,704,666,653,467
447,044,503,027,140,430,630,053,333,326,000,006,700,510,747,755
637,020,003,770,111,750,740,777,360,403,357,707,036,444,000,310
077,200,572,757,420,070,660,222,031,000,657,773,407,276,760,022
```

Palette colors

|  | $x0 | $x1 | $x2 | $x3 | $x4 | $x5 | $x6 | $x7 | $x8 | $x9 | $xA | $xB | $xC | $xD | $xE | $xF |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $0x | 507 | 737 | 473 | 555 | 040 | 777 | 567 | 120 | 014 | 000 | 764 | 320 | 704 | 666 | 653 | 467 |
| $1x | 447 | 044 | 503 | 027 | 140 | 430 | 630 | 053 | 333 | 326 | 000 | 006 | 700 | 510 | 747 | 755 |
| $2x | 637 | 020 | 003 | 770 | 111 | 750 | 740 | 777 | 360 | 403 | 357 | 707 | 036 | 444 | 000 | 310 |
| $3x | 077 | 200 | 572 | 757 | 420 | 070 | 660 | 222 | 031 | 000 | 657 | 773 | 407 | 276 | 760 | 022 |

###### RP2C04-0004

MAME's source claims that *Clu Clu Land*, *Excitebike* (Japan), *Ice Climber* (both versions), and *Super Mario Bros.* require this palette.

```
430,326,044,660,000,755,014,630,555,310,070,003,764,770,040,572
737,200,027,747,000,222,510,740,653,053,447,140,403,000,473,357
503,031,420,006,407,507,333,704,022,666,036,020,111,773,444,707
757,777,320,700,760,276,777,467,000,750,637,567,360,657,077,120
```

Palette colors

|  | $x0 | $x1 | $x2 | $x3 | $x4 | $x5 | $x6 | $x7 | $x8 | $x9 | $xA | $xB | $xC | $xD | $xE | $xF |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $0x | 430 | 326 | 044 | 660 | 000 | 755 | 014 | 630 | 555 | 310 | 070 | 003 | 764 | 770 | 040 | 572 |
| $1x | 737 | 200 | 027 | 747 | 000 | 222 | 510 | 740 | 653 | 053 | 447 | 140 | 403 | 000 | 473 | 357 |
| $2x | 503 | 031 | 420 | 006 | 407 | 507 | 333 | 704 | 022 | 666 | 036 | 020 | 111 | 773 | 444 | 707 |
| $3x | 757 | 777 | 320 | 700 | 760 | 276 | 777 | 467 | 000 | 750 | 637 | 567 | 360 | 657 | 077 | 120 |

###### Games compatible with multiple different PPUs

Some games don't require that arcade owners have the correct physical PPU.

At the very least, the following games use some of the DIP switches to support multiple different PPUs:

- Atari RBI Baseball
- Battle City
- Star Luster
- Super Sky Kid
- Super Xevious
- Tetris (Tengen)
- TKO Boxing

###### LUT approach

Emulator authors may implement the 2C04 variants as a LUT indexing the "ordered" palette. This has the added advantage of being able to use preexisting .pal files if the end user wishes to do so.

Repeating colors such as 000 and 777 may index into the same entry of the "ordered" palette, as this is functionally identical.

```
 const unsigned char PaletteLUT_2C04_0001 [64] ={
    0x35,0x23,0x16,0x22,0x1C,0x09,0x1D,0x15,0x20,0x00,0x27,0x05,0x04,0x28,0x08,0x20,
    0x21,0x3E,0x1F,0x29,0x3C,0x32,0x36,0x12,0x3F,0x2B,0x2E,0x1E,0x3D,0x2D,0x24,0x01,
    0x0E,0x31,0x33,0x2A,0x2C,0x0C,0x1B,0x14,0x2E,0x07,0x34,0x06,0x13,0x02,0x26,0x2E,
    0x2E,0x19,0x10,0x0A,0x39,0x03,0x37,0x17,0x0F,0x11,0x0B,0x0D,0x38,0x25,0x18,0x3A
};

const unsigned char PaletteLUT_2C04_0002 [64] ={
    0x2E,0x27,0x18,0x39,0x3A,0x25,0x1C,0x31,0x16,0x13,0x38,0x34,0x20,0x23,0x3C,0x0B,
    0x0F,0x21,0x06,0x3D,0x1B,0x29,0x1E,0x22,0x1D,0x24,0x0E,0x2B,0x32,0x08,0x2E,0x03,
    0x04,0x36,0x26,0x33,0x11,0x1F,0x10,0x02,0x14,0x3F,0x00,0x09,0x12,0x2E,0x28,0x20,
    0x3E,0x0D,0x2A,0x17,0x0C,0x01,0x15,0x19,0x2E,0x2C,0x07,0x37,0x35,0x05,0x0A,0x2D
};

const unsigned char PaletteLUT_2C04_0003 [64] ={
    0x14,0x25,0x3A,0x10,0x0B,0x20,0x31,0x09,0x01,0x2E,0x36,0x08,0x15,0x3D,0x3E,0x3C,
    0x22,0x1C,0x05,0x12,0x19,0x18,0x17,0x1B,0x00,0x03,0x2E,0x02,0x16,0x06,0x34,0x35,
    0x23,0x0F,0x0E,0x37,0x0D,0x27,0x26,0x20,0x29,0x04,0x21,0x24,0x11,0x2D,0x2E,0x1F,
    0x2C,0x1E,0x39,0x33,0x07,0x2A,0x28,0x1D,0x0A,0x2E,0x32,0x38,0x13,0x2B,0x3F,0x0C
};

const unsigned char PaletteLUT_2C04_0004 [64] ={
    0x18,0x03,0x1C,0x28,0x2E,0x35,0x01,0x17,0x10,0x1F,0x2A,0x0E,0x36,0x37,0x0B,0x39,
    0x25,0x1E,0x12,0x34,0x2E,0x1D,0x06,0x26,0x3E,0x1B,0x22,0x19,0x04,0x2E,0x3A,0x21,
    0x05,0x0A,0x07,0x02,0x13,0x14,0x00,0x15,0x0C,0x3D,0x11,0x0F,0x0D,0x38,0x2D,0x24,
    0x33,0x20,0x08,0x16,0x3F,0x2B,0x20,0x3C,0x2E,0x27,0x23,0x31,0x29,0x32,0x2C,0x09
};
```

#### Backdrop color

The backdrop color ($3F00) is shown wherever backgrounds and sprites are both transparent, as well as in the [border region](https://www.nesdev.org/wiki/PPU_rendering#Drawing_overview) on NTSC and RGB PPUs. When only one of background or sprite rendering is disabled, the disabled component is treated as transparent. Disabling components in the left column via [PPUMASK](https://www.nesdev.org/wiki/PPU_registers#PPUMASK) also treats them as transparent there.

##### Backdrop override

When both background and sprite rendering are disabled, this is called forced blank. During forced blank, the PPU normally draws the backdrop color. However, if the current VRAM address in [v](https://www.nesdev.org/wiki/PPU_registers#Internal_registers) points into palette RAM ($3F00-$3FFF), then the color at that address will be drawn, instead, overriding the backdrop color. This can allow the CPU to deliberately select colors to draw to the screen, including in the border region, for effects such as color bars or to draw more colors on the screen than is possible during rendering. It can also be used to show the normally-unused transparent colors in $3Fx4/$3Fx8/$3FxC.

More commonly, though, backdrop override results in a glitch where updating palettes outside of vblank causes the palette to be briefly drawn on the screen. Because of this, palette updates should be timed to occur during [vblank](https://www.nesdev.org/wiki/The_frame_and_NMIs). Backdrop override can also occur naturally based on scroll position if v points into palette RAM when rendering disables, usually resulting in colors flashing in the 2 scanlines of border at the bottom of the screen. Fortunately, this border flashing is normally hidden by [overscan](https://www.nesdev.org/wiki/Overscan).

Backdrop override is not a deliberate PPU feature, but rather a side effect of how palette RAM is addressed. Palette RAM has just one address input, which is normally the address produced by the rendering hardware. However, when palettes are written by the CPU, it instead needs to use the CPU's target address. The PPU draws whatever color is output from palette RAM, so changing the address to allow CPU access also changes the color drawn to the screen. This is similar to color RAM dots on some Sega consoles, but occurs continuously rather than just during the CPU access.

#### Color names

When programmers and artists are communicating, it's often useful to have human-readable names for colors. Many graphic designers who have done web or game work will be familiar with [HTML color names](https://en.wikipedia.org/wiki/Web_colors#HTML_color_names).

##### Luma

- $0F: Black
- $00: Dark gray
- $10: Light gray or silver
- $20: White
- $01-$0C: Dark colors, medium mixed with black
- $11-$1C: Medium colors, similar brightness to dark gray
- $21-$2C: Light colors, similar brightness to light gray
- $31-$3C: Pale colors, light mixed with white

##### Chroma

Names for hues:

- $x0: Gray
- $x1: Azure
- $x2: Blue
- $x3: Violet
- $x4: Magenta
- $x5: Rose
- $x6: Red or maroon
- $x7: Orange
- $x8: Yellow or olive
- $x9: Chartreuse
- $xA: Green
- $xB: Spring
- $xC: Cyan

##### RGBI

These NES colors approximate colors in 16-color RGBI palettes, such as the CGA, EGA, or classic Windows palette, though the NES doesn't really have particularly good approximations:

- $0F: 0/Black
- $02: 1/Navy
- $1A: 2/Green
- $1C: 3/Teal
- $06: 4/Maroon
- $14: 5/Purple
- $18: 6/Olive ($17 for the brown in CGA/EGA in RGB)
- $10: 7/Silver
- $00: 8/Gray
- $12: 9/Blue
- $2A: 10/Lime
- $2C: 11/Aqua/Cyan
- $16: 12/Red
- $24: 13/Fuchsia/Magenta
- $28: 14/Yellow
- $30: 15/White

#### See also

- [NTSC video](https://www.nesdev.org/wiki/NTSC_video) - details of the NTSC signal generation and how it produces the palette
- [PAL video](https://www.nesdev.org/wiki/PAL_video)
- [Palettes (gallery)](https://www.nesdev.org/wiki/Category:Palettes) - a few different visualizations of PPU palettes.
- [Another palette test](https://forums.nesdev.org/viewtopic.php?t=13264) - Simple test ROM to display the palette.
- [Full palette demo](https://www.nesdev.org/wiki/Full_palette_demo) - Demo that displays the entire palette with all emphasis settings at once.
- [RGB PPU Palette Converter](https://www.nesdev.org/rgbppu/) - RGB PPU palette conversion and visualization tool, [written by WhoaMan](https://forums.nesdev.org/viewtopic.php?p=104217).

#### References

- [Re: Various questions about the color palette and emulators](https://forums.nesdev.org/viewtopic.php?p=98955#p98955) - 2012 collection of 2C03, 2C04, 2C05 palettes.

#### Memory map

##### PPU memory map

The [PPU](https://www.nesdev.org/wiki/PPU) addresses a 14-bit (16kB) address space, $0000-$3FFF, completely separate from the CPU's address bus. It is either directly accessed by the PPU itself, or via the CPU with [memory mapped registers](https://www.nesdev.org/wiki/PPU_registers) at $2006 and $2007.

| Address range | Size | Description | Mapped by |
|---|---|---|---|
| $0000-$0FFF | $1000 | [Pattern table](https://www.nesdev.org/wiki/PPU_pattern_tables) 0 | Cartridge |
| $1000-$1FFF | $1000 | Pattern table 1 | Cartridge |
| $2000-$23BF | $03c0 | [Nametable](https://www.nesdev.org/wiki/PPU_nametables) 0 | Cartridge |
| $23C0-$23FF | $0040 | [Attribute table](https://www.nesdev.org/wiki/PPU_attribute_tables) 0 | Cartridge |
| $2400-$27BF | $03c0 | Nametable 1 | Cartridge |
| $27C0-$27FF | $0040 | Attribute table 1 | Cartridge |
| $2800-$2BBF | $03c0 | Nametable 2 | Cartridge |
| $2BC0-$2BFF | $0040 | Attribute table 2 | Cartridge |
| $2C00-$2FBF | $03c0 | Nametable 3 | Cartridge |
| $2FC0-$2FFF | $0040 | Attribute table 3 | Cartridge |
| $3000-$3EFF | $0F00 | Unused | Cartridge |
| $3F00-$3F1F | $0020 | [Palette RAM](https://www.nesdev.org/wiki/PPU_palettes) indexes | Internal to PPU |
| $3F20-$3FFF | $00E0 | Mirrors of $3F00-$3F1F | Internal to PPU |

#### Hardware mapping

The NES has 2kB of RAM dedicated to the PPU, usually mapped to the nametable address space from $2000-$2FFF, but this can be rerouted through custom cartridge wiring. The mappings above are the addresses from which the PPU uses to fetch data during rendering. The actual devices that the PPU fetches pattern, name table and attribute table data from is configured by the cartridge.

- $0000-1FFF is normally mapped by the cartridge to a [CHR-ROM or CHR-RAM](https://www.nesdev.org/wiki/CHR_ROM_vs._CHR_RAM), often with a bank switching mechanism.

- $2000-2FFF is normally mapped to the 2kB NES internal VRAM, providing 2 nametables with a [mirroring](https://www.nesdev.org/wiki/Mirroring#Nametable_Mirroring) configuration controlled by the cartridge, but it can be partly or fully remapped to ROM or RAM on the cartridge, allowing up to 4 simultaneous nametables.

- $3000-3EFF is usually a mirror of the 2kB region from $2000-2EFF. The PPU does not render from this address range, so this space has negligible utility.

- $3F00-3FFF is not configurable, always mapped to the internal palette control.

#### OAM

In addition, the PPU internally contains 256 bytes of memory known as [Object Attribute Memory](https://www.nesdev.org/wiki/PPU_OAM) which determines how sprites are rendered. The CPU can manipulate this memory through [memory mapped registers](https://www.nesdev.org/wiki/PPU_registers) at [OAMADDR](https://www.nesdev.org/wiki/PPU_registers) ($2003), [OAMDATA](https://www.nesdev.org/wiki/PPU_registers) ($2004), and [OAMDMA](https://www.nesdev.org/wiki/PPU_registers) ($4014). OAM can be viewed as an array with 64 entries. Each entry has 4 bytes: the sprite Y coordinate, the sprite tile number, the sprite attribute, and the sprite X coordinate.

| Address Low Nibble | Description |
|---|---|
| $0, $4, $8, $C | Sprite Y coordinate |
| $1, $5, $9, $D | Sprite tile # |
| $2, $6, $A, $E | Sprite attribute |
| $3, $7, $B, $F | Sprite X coordinate |

1. [↑](https://www.nesdev.org/wiki/PPU_programmer_reference#cite_ref-17) [Sharp CZ-880 service manual schematic, which uses the same X0858CE transcoder chip and voltage divider resistors on the color-difference I/O pins](https://eaw.app/Downloads/Manuals/Sharp/CZ-880_Service_Manual.pdf#page=52)

<!-- /item: ppu__ppu-programmer-reference -->

## PPU registers

<!-- source: NESdev Wiki:PPU registers -->
<!-- item: ppu__ppu-registers -->

**分類:** PPU

### 書式

`PPU registers`

最終編集: 2026-11-02T08:16:16Z rev 24601。出典: https://www.nesdev.org/wiki/PPU_registers

### 説明

The [PPU](https://www.nesdev.org/wiki/PPU) exposes eight memory-mapped registers to the CPU. These nominally sit at $2000 through $2007 in the CPU's address space, but because their addresses are incompletely decoded, they're [mirrored](https://www.nesdev.org/wiki/Mirroring#Memory_Mirroring) in every 8 bytes from $2008 through $3FFF. For example, a write to $3456 is the same as a write to $2006.

The PPU starts rendering immediately after power-on or reset, but ignores writes to most registers (specifically $2000, $2001, $2005 and $2006) until reaching the pre-render scanline of the next frame; more specifically, for around 29658 NTSC CPU cycles or 33132 PAL CPU cycles, assuming the CPU and PPU are reset at the same time. See [PPU power up state](https://www.nesdev.org/wiki/PPU_power_up_state) and [Init code](https://www.nesdev.org/wiki/Init_code) for details.

#### Summary

| Common Name | Address | Bits | Type | Notes |
|---|---|---|---|---|
| [PPUCTRL](https://www.nesdev.org/wiki/PPU_registers#PPUCTRL) | $2000 | VPHB SINN | W | [NMI](https://www.nesdev.org/wiki/NMI) enable (V), PPU master/slave (P), sprite height (H), background tile select (B), sprite tile select (S), increment mode (I), nametable select / X and Y scroll bit 8 (NN) |
| [PPUMASK](https://www.nesdev.org/wiki/PPU_registers#PPUMASK) | $2001 | BGRs bMmG | W | color emphasis (BGR), sprite enable (s), background enable (b), sprite left column enable (M), background left column enable (m), greyscale (G) |
| [PPUSTATUS](https://www.nesdev.org/wiki/PPU_registers#PPUSTATUS) | $2002 | VSO- ---- | R | vblank (V), sprite 0 hit (S), sprite overflow (O); read resets write pair for $2005/$2006 |
| [OAMADDR](https://www.nesdev.org/wiki/PPU_registers#OAMADDR) | $2003 | AAAA AAAA | W | [OAM](https://www.nesdev.org/wiki/PPU_OAM) read/write address |
| [OAMDATA](https://www.nesdev.org/wiki/PPU_registers#OAMDATA) | $2004 | DDDD DDDD | RW | OAM data read/write |
| [PPUSCROLL](https://www.nesdev.org/wiki/PPU_registers#PPUSCROLL) | $2005 | XXXX XXXX YYYY YYYY | Wx2 | X and Y scroll bits 7-0 (two writes: X scroll, then Y scroll) |
| [PPUADDR](https://www.nesdev.org/wiki/PPU_registers#PPUADDR) | $2006 | ..AA AAAA AAAA AAAA | Wx2 | VRAM address (two writes: most significant byte, then least significant byte) |
| [PPUDATA](https://www.nesdev.org/wiki/PPU_registers#PPUDATA) | $2007 | DDDD DDDD | RW | VRAM data read/write |
| [OAMDMA](https://www.nesdev.org/wiki/PPU_registers#OAMDMA) | $4014 | AAAA AAAA | W | OAM DMA high address |

Register types:

- **R** - Readable
- **W** - Writeable
- **x2** - Internal 2-byte state accessed by two 1-byte accesses

#### MMIO registers

The PPU has an internal data bus that it uses for communication with the CPU. This bus, called `_io_db` in [Visual 2C02](https://www.nesdev.org/wiki/Visual_2C02) and `PPUGenLatch` in FCEUX,<sup>[[1]](https://www.nesdev.org/wiki/PPU_registers#cite_note-1)</sup> behaves as an 8-bit dynamic latch due to capacitance of very long traces that run to various parts of the PPU. Writing any value to any PPU port, even to the nominally read-only PPUSTATUS, will fill this latch. Reading any readable port (PPUSTATUS, OAMDATA, or PPUDATA) also fills the latch with the bits read. Reading a nominally "write-only" register returns the latch's current value, as do the unused bits of PPUSTATUS. At least one bit in this value decays after 3ms to 30ms, faster when the PPU is warm. <sup>[[2]](https://www.nesdev.org/wiki/PPU_registers#cite_note-2)</sup>

##### PPUCTRL - Miscellaneous settings ($2000 write)

---

```
7  bit  0
---- ----
VPHB SINN
|||| ||||
|||| ||++- Base nametable address
|||| ||    (0 = $2000; 1 = $2400; 2 = $2800; 3 = $2C00)
|||| |+--- VRAM address increment per CPU read/write of PPUDATA
|||| |     (0: add 1, going across; 1: add 32, going down)
|||| +---- Sprite pattern table address for 8x8 sprites
||||       (0: $0000; 1: $1000; ignored in 8x16 mode)
|||+------ Background pattern table address (0: $0000; 1: $1000)
||+------- Sprite size (0: 8x8 pixels; 1: 8x16 pixels – see PPU OAM#Byte 1)
|+-------- PPU master/slave select
|          (0: read backdrop from EXT pins; 1: output color on EXT pins)
+--------- Vblank NMI enable (0: off, 1: on)
```

PPUCTRL (the "control" or "controller" register) contains a mix of settings related to rendering, scroll position, vblank NMI, and dual-PPU configurations. [After power/reset](https://www.nesdev.org/wiki/PPU_power_up_state), writes to this register are ignored until the first pre-render scanline.

###### Vblank NMI

Enabling NMI in PPUCTRL causes the NMI handler to be called at the start of vblank (scanline 241, dot 1). This provides a reliable time source for software so it can run at the display's frame rate, and it signals vblank to the software. Vblank is the only time with rendering enabled that the software can send data to VRAM and OAM, and this NMI is the *only* reliable way to detect vblank; polling the vblank flag in [PPUSTATUS](https://www.nesdev.org/wiki/PPU_registers#PPUSTATUS) can miss vblank entirely.

Changing NMI enable from 0 to 1 while the vblank flag in [PPUSTATUS](https://www.nesdev.org/wiki/PPU_registers#PPUSTATUS) is 1 will immediately trigger an NMI. This happens during vblank if the PPUSTATUS register has not yet been read. It can result in graphical glitches by making the NMI routine execute too late in vblank to finish on time, or cause the game to handle more frames than have actually occurred. To avoid this problem, it is prudent to read PPUSTATUS first to clear the vblank flag before enabling NMI in PPUCTRL.

###### Scrolling

The current nametable bits in PPUCTRL bits 0 and 1 can equivalently be considered the most significant bit of the scroll coordinates, which are 9 bits wide (see [Nametables](https://www.nesdev.org/wiki/PPU_nametables) and [PPUSCROLL](https://www.nesdev.org/wiki/PPU_registers#PPUSCROLL)):

```
7  bit  0
---- ----
.... ..YX
       ||
       |+- X scroll position bit 8 (i.e. add 256 to X)
       +-- Y scroll position bit 8 (i.e. add 240 to Y)
```

These two bits go to the same [internal t register](https://www.nesdev.org/wiki/PPU_registers#Internal_registers) as the values written to [PPUSCROLL](https://www.nesdev.org/wiki/PPU_registers), and they must be written alongside [PPUSCROLL](https://www.nesdev.org/wiki/PPU_registers#PPUSCROLL) in order to fully specify the scroll position.

###### Master/slave mode and the EXT pins

Bit 6 of PPUCTRL should never be set on stock consoles because it may damage the PPU.

When this bit is clear (the usual case), the PPU gets the [palette index](https://www.nesdev.org/wiki/PPU_palettes) for the backdrop color from the EXT pins. The stock NES grounds these pins, making palette index 0 the backdrop color as expected. A secondary picture generator connected to the EXT pins would be able to replace the backdrop with a different image using colors from the background palette, which could be used for features such as parallax scrolling.

Setting bit 6 causes the PPU to output the lower four bits of the palette memory index on the EXT pins for each pixel. Since only four bits are output, background and sprite pixels can't normally be distinguished this way. Setting this bit does not affect the image in the PPU's composite video output. As the EXT pins are grounded on an unmodified NES, setting bit 6 is discouraged as it could potentially damage the chip whenever it outputs a non-zero pixel value (due to it effectively shorting Vcc and GND together). Note that EXT output for transparent pixels is not a backdrop color as normal, but rather entry 0 of that background sliver's palette. When rendering is disabled, EXT output is always index 0 regardless of [backdrop override](https://www.nesdev.org/wiki/PPU_palettes).

###### Bit 0 race condition

Be careful when writing to this register outside vblank if using a horizontal nametable arrangement (a.k.a. vertical mirroring) or 4-screen VRAM. For specific CPU-PPU alignments, [a write that starts](https://forums.nesdev.org/viewtopic.php?p=112424#p112424) on [dot 257](https://www.nesdev.org/wiki/PPU_scrolling#At_dot_257_of_each_scanline) will cause only the next scanline to be erroneously drawn from the left nametable. This can cause a visible glitch, and it can also interfere with sprite 0 hit for that scanline (by being drawn with the wrong background).

The glitch has no effect in horizontal or one-screen mirroring because the left and right nametables are identical. Only writes that start on dot 257 and continue through dot 258 can cause this glitch: any other horizontal timing is safe. The glitch specifically writes the value of open bus to the register, which will almost always be the upper byte of the address. Writing to this register or the mirror of this register at $2100 according to the desired nametable appears to be a [functional workaround](https://forums.nesdev.org/viewtopic.php?p=230434#p230434).

This produces an occasionally [visible glitch](https://www.nesdev.org/wiki/Game_bugs) in *Super Mario Bros.* when the program writes to PPUCTRL at the end of game logic. It appears to be turning NMI off during game logic and then turning NMI back on once the game logic has finished in order to prevent the NMI handler from being called again before the game logic finishes. Another workaround is to use a software flag to prevent NMI reentry, instead of using the PPU's NMI enable.

##### PPUMASK - Rendering settings ($2001 write)

---

```
7  bit  0
---- ----
BGRs bMmG
|||| ||||
|||| |||+- Greyscale (0: normal color, 1: greyscale)
|||| ||+-- 1: Show background in leftmost 8 pixels of screen, 0: Hide
|||| |+--- 1: Show sprites in leftmost 8 pixels of screen, 0: Hide
|||| +---- 1: Enable background rendering
|||+------ 1: Enable sprite rendering
||+------- Emphasize red (green on PAL/Dendy)
|+-------- Emphasize green (red on PAL/Dendy)
+--------- Emphasize blue
```

PPUMASK (the "mask" register) controls the rendering of sprites and backgrounds, as well as color effects. [After power/reset](https://www.nesdev.org/wiki/PPU_power_up_state), writes to this register are ignored until the first pre-render scanline.

Most commonly, PPUMASK is set to $00 outside of gameplay to allow transferring a large amount of data to VRAM, and $1E during gameplay to enable all rendering with no color effects.

###### Rendering control

Rendering is the PPU's process of actively fetching memory and drawing an image to the screen. Rendering as a whole is enabled as long as one or both of sprite and background rendering is enabled in PPUMASK. If one component is enabled and the other is not, the disabled component is simply treated as transparent; the rendering process is otherwise unaffected. When both components are disabled via bits 3 and 4, the rendering process stops and the PPU displays the backdrop color.

During rendering, the PPU is actively using VRAM and OAM. This prevents the CPU from being able to access VRAM via [PPUDATA](https://www.nesdev.org/wiki/PPU_registers#PPUDATA) or OAM via [OAMDATA](https://www.nesdev.org/wiki/PPU_registers#OAMDATA), so these accesses must be done outside of rendering: either during vblank (for data transfers during gameplay) or with rendering turned off (for large data transfers, such as when loading a level). To avoid numerous hardware bugs and limitations, it is generally recommended that rendering be turned on or off only during vblank. This can be done by writing the desired PPUMASK value to a variable rather than the register itself and then only copying that variable to PPUMASK during vblank in the NMI handler.

The PPU can optionally hide sprites and backgrounds in just the leftmost 8 pixels of the screen, making them transparent and thus drawing the backdrop color there. For sprites, this can be useful to avoid sprite pop-in, a limitation where sprites cannot partially hang off the left edge of the screen like they can off the right edge. For backgrounds, this can eliminate tile artifacts and reduce attribute artifacts when scrolling horizontally with either a vertical or one-screen nametable arrangement, as these arrangements do not allow hiding the scroll seam off-screen. Note that the backdrop color may not match the color used by the art for the background, so disabling the left column may be more distracting than minor artifacts.

Notes:

- Writing to PPUDATA during rendering can corrupt VRAM, so writes must be done in vblank or with rendering disabled in PPUMASK bits 3 and 4.
- Sprite 0 hit does not trigger in any area where the background or sprites are disabled.
- Toggling rendering takes effect approximately 3-4 dots after the write. This delay is required by Battletoads to avoid a crash.
- Toggling rendering mid-screen often corrupts 1 row of OAM and draws incorrect sprites for the current and next scanline. (See: [Errata](https://www.nesdev.org/wiki/Errata))
- Turning rendering off mid-screen can corrupt palette RAM if the low 14 bits of the [internal v register](https://www.nesdev.org/wiki/PPU_registers#Internal_registers) have a value between $3C00-$3FFF.
- Turning rendering on late causes the dot at the end of pre-render to never be skipped, which can cause dot crawl on stationary screens.
- Turning rendering on late causes the PPU to have an incorrect scroll value unless it is [set manually with a complicated series of writes](https://www.nesdev.org/wiki/PPU_scrolling#Split_X/Y_scroll).

###### Color control

Greyscale mode forces all colors to be a shade of grey or white. This is done by bitwise ANDing the color with $30, causing all colors to come from the grey column ($00, $10, $20, $30), which notably lacks a black color. Note that this AND behavior means that RGB PPUs with scrambled colors (the 2C04 series) do not actually get shades of grey, but rather whatever colors are in the $x0 column. When reading from palette RAM, the returned value reflects this AND behavior, but the underlying data is preserved. Palette writes function normally regardless of greyscale mode.

[Color emphasis](https://www.nesdev.org/wiki/Colour_emphasis) causes a color tint effect that works by darkening the other two color components, making the selected component comparatively brighter and thus emphasized. Emphasizing all 3 components simply dims all colors. This works independently of greyscale, allowing greys to be tinted. Note that PAL and Dendy PPUs have a different emphasis bit order, so ports and dual-region games should reorder the bits. Furthermore, emphasis on RGB PPUs is completely different, instead maximizing the brightness of the emphasized component and producing a completely white screen when all components are emphasized. RGB emphasis is far less useful and generally best avoided.

##### PPUSTATUS - Rendering events ($2002 read)

---

```
7  bit  0
---- ----
VSOx xxxx
|||| ||||
|||+-++++- (PPU open bus or 2C05 PPU identifier)
||+------- Sprite overflow flag
|+-------- Sprite 0 hit flag
+--------- Vblank flag, cleared on read. Unreliable; see below.
```

PPUSTATUS (the "status" register) reflects the state of rendering-related events and is primarily used for timing. The three flags in this register are automatically cleared on dot 1 of the prerender scanline; see [PPU rendering](https://www.nesdev.org/wiki/PPU_rendering) for more information on the set and clear timing.

Reading this register has the side effect of clearing the PPU's [internal w register](https://www.nesdev.org/wiki/PPU_registers#Internal_registers). It is commonly read before writes to [PPUSCROLL](https://www.nesdev.org/wiki/PPU_registers#PPUSCROLL) and [PPUADDR](https://www.nesdev.org/wiki/PPU_registers#PPUADDR) to ensure the writes occur in the correct order.

###### Vblank flag

The vblank flag is set at the start of vblank (scanline 241, dot 1). Reading PPUSTATUS will return the current state of this flag and then clear it. If the vblank flag is not cleared by reading, it will be cleared automatically on dot 1 of the prerender scanline.

**Reading the vblank flag is not a reliable way to detect vblank. [NMI](https://www.nesdev.org/wiki/NMI_thread) should be used, instead.** Reading the flag on the dot before it is set (scanling 241, dot 0) causes it to read as 0 and be cleared, so polling PPUSTATUS for the vblank flag can miss vblank and cause games to stutter. NMI is also suppressed when this occurs, and may even be suppressed by reads landing on the following dot or two. On NTSC and PAL, it is guaranteed that the flag cannot be dropped two frames in a row, but on Dendy, it is possible for it to [happen every frame](https://www.nesdev.org/wiki/PPU_power_up_state#Dendy), crashing the game. Using NMI ensures that software correctly detects vblank every frame. It is also required by PlayChoice-10, which will reject the game if NMI is disabled for too long. Polling the vblank flag is still required while booting up the console, but timing at this point is not critical (see [Init code](https://www.nesdev.org/wiki/Init_code) for more information on booting safely).

The vblank flag is used in the generation of NMI, and enabling NMI while this flag is 1 will cause an immediate NMI (see [PPUCTRL](https://www.nesdev.org/wiki/PPU_registers#Vblank_NMI)).

###### Sprite 0 hit flag

[Sprite 0 hit](https://www.nesdev.org/wiki/PPU_OAM#Sprite_zero_hits) is a hardware collision detection feature that detects pixel-perfect collision between the first sprite in OAM (sprite 0) and the background. The sprite 0 hit flag is immediately set when any opaque pixel of sprite 0 overlaps any opaque pixel of background, regardless of sprite priority. 'Opaque' means that the pixel is not 'transparent' — that is, its [two pattern bits](https://www.nesdev.org/wiki/PPU_pattern_tables) are not %00. The flag stays set until dot 1 of the prerender scanline; thus, it can only detect one collision per frame.

Although this flag detects collision, it is primarily used for timing. Many games place sprite 0 at a fixed location on the screen and poll this flag until it becomes set. This allows the CPU to know its approximate location on the screen so it can time mid-screen writes to hardware registers. Commonly, this is used to change the scroll position mid-screen to allow for a background-based HUD, like in *Super Mario Bros.* However, some modern homebrew games use this for actual collision, such as [*Lunar Limit*](https://forums.nesdev.org/viewtopic.php?t=15850) and [*Irritating Ship*](https://fiskbit.itch.io/irritating-ship).

Sprite 0 hit cannot detect collision at X=255, nor anywhere where either sprites or backgrounds are disabled via [PPUMASK](https://www.nesdev.org/wiki/PPU_registers#PPUMASK). This includes X=0..7 when the leftmost 8 pixels are hidden. However, it is not affected by the cropping on the left and right edges on PAL.

There are some important considerations when using this flag for timing:

- Because sprite 0 hit is not cleared until the prerender scanline, software can potentially mistake the previous frame's hit as being from the current frame. Therefore, it may be necessary to poll the flag until it becomes clear before then polling for it to be set again.
- If a game expects sprite 0 hit to occur and it does not, this often results in a crash. If there is any risk that the hit may not occur (perhaps because an overlap may not happen when scrolling or because it relies on precise mid-screen timings that may vary across power cycles, consoles, or emulators), it can be critical to have another way to exit the poll loop. For example, this may be done by also polling the vblank flag or having the NMI handler check if the game is still polling for sprite 0 hit.
- Games often don't handle sprite 0 hit on lag frames, preventing the mid-screen event from occurring. A common result of this is HUD flickering during lag. Handling sprite 0 hit in the NMI handler, at least on lag frames, can work around this.

###### Sprite overflow flag

The sprite overflow flag was intended to be set any time there are more than 8 sprites on a scanline. Unfortunately, the logic for detecting this does not work correctly, resulting in the PPU checking incorrect indices in OAM when searching for a 9th sprite. This produces both false positives and false negatives. See [PPU sprite evalution](https://www.nesdev.org/wiki/PPU_sprite_evaluation#Sprite_overflow_bug) for details on its incorrect behavior. In practice, sprite overflow is usually used for timing like sprite 0 hit, but because of its buggy behavior and its cost of 9 sprite tiles, it is generally only used when more than one timing source is required. Like sprite 0 hit, this flag is cleared at the start of the prerender scanline and can only be set once per frame.

Using sprite overflow is often a last resort. When mapper IRQs are not available, the [DMC IRQ](https://www.nesdev.org/wiki/APU_DMC#Usage_of_DMC_for_syncing_to_video) can be an effective alternative for timing, albeit complicated to use.

###### 2C05 identifier

The 2C05 series of arcade PPUs returns an identifier in bits 4-0 instead of PPU open bus. This value is checked by games as a form of copy protection. Note that this does not apply to the consumer 2C05-99, which returns open bus as usual. While we haven't yet collected data directly from the PPUs, 2C05 games expect the following values:

| PPU | Mask | Value |
|---|---|---|
| 2C05-02 | $3F | $3D |
| 2C05-03 | $1F | $1C |
| 2C05-04 | $1F | $1B |

##### OAMADDR - Sprite RAM address ($2003 write)

---

```
7  bit  0
---- ----
AAAA AAAA
|||| ||||
++++-++++- OAM address
```

Write the address of [OAM](https://www.nesdev.org/wiki/PPU_OAM) you want to access here. Most games just write $00 here and then use [OAMDMA](https://www.nesdev.org/wiki/PPU_registers#OAMDMA). (DMA is implemented in the 2A03/7 chip and works by repeatedly writing to [OAMDATA](https://www.nesdev.org/wiki/PPU_registers#OAMDATA))

###### Values during rendering

OAMADDR is set to 0 during each of ticks 257–320 (the sprite tile loading interval) of the pre-render and visible scanlines. This also means that at the end of a normal complete rendered frame, OAMADDR will always have returned to 0.

If rendering is enabled mid-scanline<sup>[[3]](https://www.nesdev.org/wiki/PPU_registers#cite_note-OAMADDR_Clarification-3)</sup>, there are further consequences of an OAMADDR that was not set to 0 before OAM sprite evaluation begins at tick 65 of the visible scanline. The value of OAMADDR at this tick determines the starting address for sprite evaluation for this scanline, which can cause the sprite at OAMADDR to be treated as it was sprite 0, both for [sprite-0 hit](https://www.nesdev.org/wiki/PPU_OAM) and priority. If OAMADDR is unaligned and does not point to the Y position (first byte) of an OAM entry, then whatever it points to (tile index, attribute, or X coordinate) will be reinterpreted as a Y position, and the following bytes will be similarly reinterpreted. No more sprites will be found once the end of OAM is reached, effectively hiding any sprites before the starting OAMADDR.

###### OAMADDR precautions

On the 2C02G, writes to OAMADDR corrupt OAM. The exact corruption isn't fully described, but this usually seems to copy sprites 8 and 9 (address $20) over the 8-byte row at the target address. The source address for this copy seems to come from the previous value on the CPU BUS (most often $20 from the $2003 operand).<sup>[[3]](https://www.nesdev.org/wiki/PPU_registers#cite_note-OAMADDR_Clarification-3)</sup><sup>[[4]](https://www.nesdev.org/wiki/PPU_registers#cite_note-OAMglitch-4)</sup> There may be other possible behaviors as well. This can then be worked around by writing all 256 bytes of OAM, though due to the limited time before [OAM decay](https://www.nesdev.org/wiki/PPU_OAM#Dynamic_RAM_decay) will begin this should normally be done through OAMDMA.

It is also the case that if OAMADDR is not less than eight when rendering starts, the eight bytes starting at OAMADDR & 0xF8 are copied to the first eight bytes of OAM; it seems likely that this is related. On the Dendy, the latter bug is required for 2C02 compatibility.

It is known that in the 2C03, 2C04, 2C05<sup>[[5]](https://www.nesdev.org/wiki/PPU_registers#cite_note-noOAMglitch-5)</sup>, and 2C07, OAMADDR works as intended. It is not known whether this bug is present in all revisions of the 2C02.

##### OAMDATA - Sprite RAM data ($2004 read/write)

---

```
7  bit  0
---- ----
DDDD DDDD
|||| ||||
++++-++++- OAM data
```

Write OAM data here. Writes will increment [OAMADDR](https://www.nesdev.org/wiki/PPU_registers#OAMADDR) after the write; reads do not. Reads during vertical or forced blanking return the value from OAM at that address.

**Do not write directly to this register in most cases.** Because changes to OAM should normally be made only during vblank, writing through OAMDATA is only effective for partial updates, as it is too slow to update all of OAM within one vblank interval, and as described above, partial writes cause corruption. Most games use the DMA feature through [OAMDMA](https://www.nesdev.org/wiki/PPU_registers#OAMDMA) instead.

- Reading OAMDATA while the PPU is rendering will expose internal OAM accesses during sprite evaluation and loading; *Micro Machines* does this.
- Writes to OAMDATA during rendering (on the pre-render line and the visible lines 0–239, provided either sprite or background rendering is enabled) do not modify values in OAM, but do perform a glitchy increment of [OAMADDR](https://www.nesdev.org/wiki/PPU_registers#OAMADDR), bumping only the high 6 bits (i.e., it bumps the *[n]* value in [PPU sprite evaluation](https://www.nesdev.org/wiki/PPU_sprite_evaluation) – it's plausible that it could bump the low bits instead depending on the current status of sprite evaluation). This extends to DMA transfers via [OAMDMA](https://www.nesdev.org/wiki/PPU_registers#OAMDMA), since that uses writes to $2004. For emulation purposes, it is probably best to completely ignore writes during rendering.
- It used to be thought that reading from this register wasn't reliable<sup>[[6]](https://www.nesdev.org/wiki/PPU_registers#cite_note-6)</sup>, however more recent evidence seems to suggest that this is solely due to corruption by [OAMADDR](https://www.nesdev.org/wiki/PPU_registers#OAMADDR) writes.
- In the oldest instantiations of the PPU, as found on earlier Famicoms and NESes, this register is not readable<sup>[[7]](https://www.nesdev.org/wiki/PPU_registers#cite_note-7)</sup>. The readability was added on the RP2C02G, found on most NESes and later Famicoms.<sup>[[8]](https://www.nesdev.org/wiki/PPU_registers#cite_note-8)</sup>
- In the 2C07, sprite evaluation can *never* be fully disabled, and will always start 24 scanlines after the start of vblank<sup>[[9]](https://www.nesdev.org/wiki/PPU_registers#cite_note-9)</sup> (same as when the prerender scanline would have been on the 2C02). As such, any updates to OAM should be done within the first 24 scanlines after the 2C07 signals vertical blanking.

##### PPUSCROLL - X and Y scroll ($2005 write)

---

```
1st write
7  bit  0
---- ----
XXXX XXXX
|||| ||||
++++-++++- X scroll bits 7-0 (bit 8 in PPUCTRL bit 0)

2nd write
7  bit  0
---- ----
YYYY YYYY
|||| ||||
++++-++++- Y scroll bits 7-0 (bit 8 in PPUCTRL bit 1)
```

This register is used to change the [scroll position](https://www.nesdev.org/wiki/PPU_scrolling), telling the PPU which pixel of the nametable selected through [PPUCTRL](https://www.nesdev.org/wiki/PPU_registers#PPUCTRL) should be at the top left corner of the rendered screen. PPUSCROLL takes two writes: the first is the X scroll and the second is the Y scroll. Whether this is the first or second write is tracked internally by the [w register](https://www.nesdev.org/wiki/PPU_registers#Internal_registers), which is shared with [PPUADDR](https://www.nesdev.org/wiki/PPU_registers#PPUADDR). Typically, this register is written to during vertical blanking to make the next frame start rendering from the desired location, but it can also be modified during rendering in order to split the screen. Changes made to the vertical scroll during rendering will only take effect on the next frame. Together with the nametable bits in PPUCTRL, the scroll can be thought of as 9 bits per component, and PPUCTRL must be updated along with PPUSCROLL to fully specify the scroll position.

| ［画像: [File:画像](https://www.nesdev.org/wiki/File:%E7%94%BB%E5%83%8F)] | The PPU scroll registers [share internal state](https://www.nesdev.org/wiki/PPU_scrolling#PPU_internal_registers) with the PPU address registers. Because of this, PPUSCROLL and the nametable bits in PPUCTRL should be written *after* any writes to PPUADDR. |
|---|---|

After reading [PPUSTATUS](https://www.nesdev.org/wiki/PPU_registers#PPUSTATUS) to clear [w (the write latch)](https://www.nesdev.org/wiki/PPU_registers#Internal_registers), write the horizontal and vertical scroll offsets to PPUSCROLL just before turning on the screen:

```
 ; Set the high bit of X and Y scroll.
 lda ppuctrl_value
 ora current_nametable
 sta PPUCTRL

 ; Set the low 8 bits of X and Y scroll.
 bit PPUSTATUS
 lda cam_position_x
 sta PPUSCROLL
 lda cam_position_y
 sta PPUSCROLL
```

Horizontal offsets range from 0 to 255. "Normal" vertical offsets range from 0 to 239, while values of 240 to 255 cause the attributes data at the end of the current nametable to be used incorrectly as tile data. The PPU normally skips from 239 to 0 of the next nametable automatically, so these "invalid" scroll positions only occur if explicitly written.

By changing the scroll values here across several frames and writing tiles to newly revealed areas of the nametables, one can achieve the effect of a camera panning over a large background.

##### PPUADDR - VRAM address ($2006 write)

---

```
1st write  2nd write
15 bit  8  7  bit  0
---- ----  ---- ----
..AA AAAA  AAAA AAAA
  || ||||  |||| ||||
  ++-++++--++++-++++- VRAM address
```

Because the CPU and the PPU are on separate buses, neither has direct access to the other's memory. The CPU writes to VRAM through a pair of registers on the PPU by first loading an address into [PPUADDR](https://www.nesdev.org/wiki/PPU_registers#PPUADDR) and then writing data repeatedly to [PPUDATA](https://www.nesdev.org/wiki/PPU_registers#PPUDATA). The VRAM address only needs to be set once for every series of data writes because each PPUDATA access automatically increments the address by 1 or 32, as configured in [PPUCTRL](https://www.nesdev.org/wiki/PPU_registers#PPUCTRL).

The 16-bit address is written to PPUADDR one byte at a time, high byte first. Whether this is the first or second write is tracked by the PPU's [internal w register](https://www.nesdev.org/wiki/PPU_registers#Internal_registers), which is shared with [PPUSCROLL](https://www.nesdev.org/wiki/PPU_registers#PPUSCROLL). If w is not 0 or its state is not known, it must be cleared by reading [PPUSTATUS](https://www.nesdev.org/wiki/PPU_registers#PPUSTATUS) before writing the address. For example, to set the VRAM address to $2108 after w is known to be 0:

```
  lda #$21
  sta PPUADDR
  lda #$08
  sta PPUADDR
```

The [PPU address space](https://www.nesdev.org/wiki/PPU_memory_map) is 14-bit, spanning $0000–$3FFF. Bits 14 and 15 of the value written to this register are ignored. However, bit 14 of the [internal t register](https://www.nesdev.org/wiki/PPU_registers#Internal_registers) that holds the data written to PPUADDR is forced to 0 when writing the PPUADDR high byte. This detail doesn't matter when using PPUADDR to set a VRAM address, but is an important limitation when using it to control mid-screen scrolling (see [PPU scrolling](https://www.nesdev.org/wiki/PPU_scrolling) for more information).

###### Note

Access to [PPUSCROLL](https://www.nesdev.org/wiki/PPU_registers#PPUSCROLL) and [PPUADDR](https://www.nesdev.org/wiki/PPU_registers#PPUADDR) during screen refresh produces interesting raster effects; the starting position of each scanline can be set to any pixel position in nametable memory. For more information, see [PPU scrolling](https://www.nesdev.org/wiki/PPU_scrolling).

###### Palette corruption

In specific circumstances, entries of the PPU's palette can be corrupted. It's unclear exactly how or why this happens, but all revisions of the NTSC PPU seem to be at least somewhat susceptible.<sup>[[10]](https://www.nesdev.org/wiki/PPU_registers#cite_note-10)</sup>

When done writing to palette memory, the workaround is to always

1. Update the address, if necessary, so that it's pointing at $3F00, $3F10, $3F20, or any other mirror.
2. Only then change the address to point outside of palette memory.

A code fragment to implement this workaround is present in vast numbers of games:<sup>[[11]](https://www.nesdev.org/wiki/PPU_registers#cite_note-11)</sup>

```
  lda #$3F
  sta PPUADDR
  lda #0
  sta PPUADDR
  sta PPUADDR
  sta PPUADDR
```

###### Bus conflict

During raster effects, if the second write to PPUADDR happens at specific times, at most one axis of scrolling will be set to the bitwise AND of the written value and the current value. The only safe time to finish the second write is during blanking; see [PPU scrolling](https://www.nesdev.org/wiki/PPU_scrolling) for more specific timing. [[1]](https://forums.nesdev.org/viewtopic.php?p=230391#p230391)

##### PPUDATA - VRAM data ($2007 read/write)

---

```
7  bit  0
---- ----
DDDD DDDD
|||| ||||
++++-++++- VRAM data
```

VRAM read/write data register. After access, the video memory address will increment by an amount determined by bit 2 of $2000.

When the screen is turned off by disabling the background/sprite rendering flag with the [PPUMASK](https://www.nesdev.org/wiki/PPU_registers#PPUMASK) or during vertical blank, data can be read from or written to VRAM through this port. Since accessing this register increments the VRAM address, it should not be accessed outside vertical or forced blanking because it will cause graphical glitches, and if writing, write to an unpredictable address in VRAM. However, a handful of games are known to read from PPUDATA during rendering, causing scroll position changes. See [PPU scrolling](https://www.nesdev.org/wiki/PPU_scrolling) and [Tricky-to-emulate games](https://www.nesdev.org/wiki/Tricky-to-emulate_games).

VRAM reading and writing shares the same internal address register that rendering uses. Therefore, after loading data into video memory, the program should reload the scroll position afterwards with [PPUSCROLL](https://www.nesdev.org/wiki/PPU_registers#PPUSCROLL) and [PPUCTRL](https://www.nesdev.org/wiki/PPU_registers#PPUCTRL) (bits 1-0) writes in order to avoid wrong scrolling.

###### The PPUDATA read buffer

Reading from PPUDATA does not directly return the value at the current VRAM address, but instead returns the contents of an internal read buffer. This read buffer is updated on every PPUDATA read, but only **after** the previous contents have been returned to the CPU, effectively delaying PPUDATA reads by one. This is because PPU bus reads are too slow and cannot complete in time to service the CPU read. Because of this read buffer, after the VRAM address has been set through PPUADDR, one should first read PPUDATA to prime the read buffer (ignoring the result) before then reading the desired data from it.

Note that the read buffer is updated **only** on PPUDATA reads. It is not affected by writes or other PPU processes such as rendering, and it maintains its value indefinitely until the next read.

###### Reading palette RAM

Later PPUs added an unreliable feature for reading palette data from $3F00-$3FFF. These reads work differently than standard VRAM reads, as palette RAM is a separate memory space internal to the PPU that is overlaid onto the PPU address space. The referenced 6-bit palette data is returned immediately instead of going to the internal read buffer, and hence no priming read is required. Simultaneously, the PPU also performs a normal read from PPU memory at the specified address, "underneath" the palette data, and the result of this read goes into the read buffer as normal. The old contents of the read buffer are discarded when reading palettes, but by changing the address to point outside palette RAM and performing one read, the contents of this shadowed memory ([usually mirrored nametables](https://www.nesdev.org/wiki/PPU_memory_map)) can be accessed. On PPUs that do not support reading palette RAM, this memory range behaves the same as the rest of PPU memory.

This feature is supported by the 2C02G, 2C02H, and PAL PPUs. The byte returned when reading palettes contains [PPU open bus](https://www.nesdev.org/wiki/Open_bus_behavior#PPU_open_bus) in the top 2 bits, and the value is returned after it is modified by greyscale mode, which clears the bottom 4 bits if enabled. Unfortunately, on some consoles, palette reads can be corrupted on one of the 4 CPU/PPU alignments relative to the master clock. This corruption depends on when the [PPU /CS](https://www.nesdev.org/wiki/PPU_pinout) signal that indicates register access is deasserted, which varies by console. Combined with this feature not being present in all PPUs, developers should not rely on reading from palette RAM.

###### Read conflict with DPCM samples

If currently playing DPCM samples, there is a chance that an interruption from the APU's sample fetch will cause an extra read cycle if it happened at the same time as an instruction that reads $2007. This will cause an extra increment and a byte to be skipped over, resulting in the wrong data being read. See: [APU DMC](https://www.nesdev.org/wiki/APU_DMC#Conflict_with_controller_and_PPU_read)

##### OAMDMA - Sprite DMA ($4014 write)

---

```
7  bit  0
---- ----
AAAA AAAA
|||| ||||
++++-++++- Source page (high byte of source address)
```

OAMDMA is a CPU register that suspends the CPU so it can quickly copy a page of CPU memory to PPU OAM using [DMA](https://www.nesdev.org/wiki/DMA). It always copies 256 bytes and the source address always starts page-aligned (ending in $00). The value written to this register is the high byte of the source address, and the copy begins on the cycle immediately after the write. The copy takes 513 or 514 cycles and is implemented as 256 pairs of a read from CPU memory and a write to [OAMDATA](https://www.nesdev.org/wiki/PPU_registers#OAMDATA). Because vblank is so short and because changing [OAMADDR](https://www.nesdev.org/wiki/PPU_registers#OAMADDR) often corrupts OAM, OAM DMA is normally the only realistic option for updating sprites each frame. 0 should be written to OAMADDR before initiating DMA to ensure the data is properly aligned and [to avoid corruption](https://www.nesdev.org/wiki/Errata).<sup>[[4]](https://www.nesdev.org/wiki/PPU_registers#cite_note-OAMglitch-4)</sup> While OAM DMA is possible to do mid-frame while rendering is disabled, it is normally only done in vblank.

OAM consists of dynamic RAM (DRAM) which decays if not refreshed often enough, and this requires different considerations on NTSC and PAL. Refresh happens automatically any time a row of DRAM is read or written, so it is refreshed every scanline during rendering by the sprite evaluation process. On NTSC, vblank is short enough that OAM will not decay before rendering begins again, so OAM DMA can be done anytime in vblank. On PAL, vblank is much longer, so to avoid decay during that time, the PPU automatically performs a forced refresh starting 24 scanlines after NMI, during which OAM cannot be written. This means that OAM DMA is limited to the start of vblank on PAL. Note that NTSC vblank is shorter than 24 PAL scanlines, so NTSC-compatible NMI handlers will finish before the forced refresh and therefore should work on PAL regardless of their OAM DMA timing. In either case, OAM does not decay if it is not updated during vblank, and in fact it should generally not be updated on lag frames (frames where the CPU did not finish its work before vblank) to avoid copying incomplete sprite data to the PPU.

#### Internal registers

The PPU also has 4 internal registers, described in detail on [PPU scrolling](https://www.nesdev.org/wiki/PPU_scrolling#PPU_internal_registers):

- **v** (15 bits): During rendering, used for the scroll position. Outside of rendering, used as the current VRAM address.
- **t** (15 bits): During rendering, specifies the starting coarse-x scroll for the next scanline and the starting y scroll for the screen. Outside of rendering, holds the scroll or VRAM address before transferring it to v.
- **x** (3 bits): The fine-x position of the current scroll, used during rendering alongside v.
- **w** (1 bit): A flag that toggles on each write to either [PPUSCROLL](https://www.nesdev.org/wiki/PPU_registers#PPUSCROLL) or [PPUADDR](https://www.nesdev.org/wiki/PPU_registers#PPUADDR), indicating whether this is the first or second write. Clears on reads of [PPUSTATUS](https://www.nesdev.org/wiki/PPU_registers#PPUSTATUS). Sometimes called the 'write latch' or 'write toggle'.

#### References

1. [↑](https://www.nesdev.org/wiki/PPU_registers#cite_ref-1) [ppu.cpp](http://sourceforge.net/p/fceultra/code/HEAD/tree/fceu/trunk/src/ppu.cpp#l183) by Bero and Xodnizel
2. [↑](https://www.nesdev.org/wiki/PPU_registers#cite_ref-2) [replies to lidnariq's PPU decay test ROM](https://forums.nesdev.org/viewtopic.php?t=24639)
3. ↑ <sup>[3.0](https://www.nesdev.org/wiki/PPU_registers#cite_ref-OAMADDR_Clarification_3-0)</sup> <sup>[3.1](https://www.nesdev.org/wiki/PPU_registers#cite_ref-OAMADDR_Clarification_3-1)</sup> [OAMDATA $2003 corruption clarification?](https://forums.nesdev.org/viewtopic.php?p=285674#p285674) - forum thread
4. ↑ <sup>[4.0](https://www.nesdev.org/wiki/PPU_registers#cite_ref-OAMglitch_4-0)</sup> <sup>[4.1](https://www.nesdev.org/wiki/PPU_registers#cite_ref-OAMglitch_4-1)</sup> [Manual OAM write glitchyness](https://forums.nesdev.org/viewtopic.php?t=10189) thread by blargg
5. [↑](https://www.nesdev.org/wiki/PPU_registers#cite_ref-noOAMglitch_5-0) [Writes to $2003 appear to not cause OAM corruption](https://forums.nesdev.org/viewtopic.php?p=179676#p179676) post by lidnariq
6. [↑](https://www.nesdev.org/wiki/PPU_registers#cite_ref-6) [$2004 reading reliable?](https://forums.nesdev.org/viewtopic.php?t=6424) thread by blargg
7. [↑](https://www.nesdev.org/wiki/PPU_registers#cite_ref-7) [$2004 not readable on early revisions](https://forums.nesdev.org/viewtopic.php?p=62137#p62137) reply by jsr
8. [↑](https://www.nesdev.org/wiki/PPU_registers#cite_ref-8) [hardware revisions and $2004 reads](https://forums.nesdev.org/viewtopic.php?p=150926#p150926) reply by Great Hierophant
9. [↑](https://www.nesdev.org/wiki/PPU_registers#cite_ref-9) [2C07 PPU sprite evaluation notes](https://forums.nesdev.org/viewtopic.php?t=11041) thread by thefox
10. [↑](https://www.nesdev.org/wiki/PPU_registers#cite_ref-10) [Problem with palette discoloration when PPU is turned off during rendering](https://forums.nesdev.org/viewtopic.php?t=23209) thread by N·K
11. [↑](https://www.nesdev.org/wiki/PPU_registers#cite_ref-11) [Weird PPU writes](https://forums.nesdev.org/viewtopic.php?p=280899#p280899) thread by Fiskbit

<!-- /item: ppu__ppu-registers -->

## PPU rendering

<!-- source: NESdev Wiki:PPU rendering -->
<!-- item: ppu__ppu-rendering -->

**分類:** PPU

### 書式

`PPU rendering`

最終編集: 2025-12-01T23:10:52Z rev 23300。出典: https://www.nesdev.org/wiki/PPU_rendering

### 説明

#### Drawing overview

The PPU outputs a picture region of 256x240 pixels and a border region extending 16 pixels left, 11 pixels right, and 2 pixels down (283x242). The picture region is generated by doing memory fetches that fill shift registers, from which a pixel is selected. It is composed of a background region filling the entire screen and smaller sprites that may be placed nearly anywhere on it. In the border and any transparent pixel, the PPU displays the palette index selected by the PPU's EXT input, which is grounded to index 0 in stock consoles.

##### Picture region

```
                                         [BBBBBBBB] - Next tile's pattern data,
                                         [BBBBBBBB] - 2 bits per pixel
                                          ||||||||<----[Transfers every inc hori(v)]
                                          vvvvvvvv
      Serial-to-parallel - [AAAAAAAA] <- [BBBBBBBB] <- [0...] - Parallel-to-serial  (low plane)
         shift registers - [AAAAAAAA] <- [BBBBBBBB] <- [1...] - shift registers     (high plane)
                            vvvvvvvv
                            ||||||||   [Sprites 0..7]----+  [EXT in]----+
                            ||||||||                     |              |
[fine_x selects a bit]---->[  Mux   ]------------>[Priority mux]----->[Mux]---->[Pixel]
                            ||||||||                              |
                            ^^^^^^^^                              +------------>[EXT out]
      Serial-to-parallel - [PPPPPPPP] <- [P] - 1-bit latch
         shift registers - [PPPPPPPP] <- [P] - 1-bit latch
                                          ^
                                          |<--------[Transfers every inc hori(v)]
                                     [  Mux   ]<----[coarse_x bit 1 and coarse_y bit 1 select 2 bits]
                                      ||||||||
                                      ^^^^^^^^
                                     [PPPPPPPP] - Next tile's attributes data
```

To generate the background in the picture region, the PPU performs memory fetches on dots 321-336 and 1-256 of scanlines 0-239 and 261. Each memory fetch takes 2 dots: on the 1st, the full address is placed onto the PPU's address bus and the low 8 bits are stored into an external address latch, and on the 2nd, the read is performed. Fetches require 2 dots because the same physical pins are used for the data bus and low 8 bits of address, so the address must be latched externally before a read can be done.

In each 8-dot window, the PPU performs the 4 memory fetches required to produce 8 pixels, fully occupying the PPU bus. Using the current scroll register, v, to produce the target addresses, the PPU fetches a tile ID from the nametable, attributes data from the attributes table, and the low and then high bitplane of the pattern data for that tile ID. The fetched bytes are stored in internal registers.

On every 8th dot in these background fetch regions (the same dot on which the coarse x component of v is incremented), the pattern and attributes data are transferred into registers used for producing pixel data. For the pattern data, these transfers are into the high 8 bits of two 16-bit shift registers. For the attributes data, only 2 bits are transferred and into two 1-bit latches that feed 8-bit shift registers. The concept for both is the same, differing merely because the attributes data is the same for all 8 pixels, negating the need to store 8 copies of it.

On every dot in these background fetch regions, a 4-bit pixel is selected by the fine x register from the low 8 bits of the pattern and attributes shift registers, which are then shifted.

The PPU then selects between this background pixel and the 4-bit sprite pixel produced by the OAM process. This selection depends on whether each pixel is transparent (low 2 bits are both 0) and the sprite's priority (whether it appears in front of (0) or behind (1) the background). If both are transparent, the background pixel is selected. After the selection, the pixel is now 5-bit, with the new top bit determined by whether background (0) or sprites (1) was selected. If the PPU is configured to output on its EXT pins, it outputs the low 4 bits of the selected pixel.

If the selected pixel is transparent, it is replaced with the EXT input: bit 4 is always 0, and bits 3-0 take the values of EXT3-0. The PPU's 4 EXT pins are grounded in all known console variations, so this input is normally 0. If the PPU is configured for EXT output, then the input value is always 0. (However, because these pins are grounded, EXT should never be in output mode because it could cause physical damage.)

The result of all of this is a 5-bit index used to look up a value from palette RAM. This value is a color, which can be modified by the emphasis and greyscale features of the [PPUMASK](https://www.nesdev.org/wiki/PPU_registers) register and is then drawn as a pixel.

As-used, EXT input always produces an all-0 value, so transparent pixels always display the color at $3F00 in palette RAM, referred to as the 'backdrop' color.

| BG pixel | Sprite pixel | Priority | Output |
|---|---|---|---|
| 0 | 0 | X | EXT in ($3F00) |
| 0 | 1-3 | X | Sprite |
| 1-3 | 0 | X | BG |
| 1-3 | 1-3 | 0 | Sprite |
| 1-3 | 1-3 | 1 | BG |

Notes:

- Sprite have a 1-bit priority relative to backgrounds, but they also have a priority relative to each other depending on their order in OAM. Lower sprite indices are higher priority than higher indices, and the highest priority sprite pixel is selected before background priority is handled. Because of this, a high priority sprite in the background takes precedence over a lower priority sprite even in the foreground, which can cause the background to appear in front of that foreground sprite, referred to as the [sprite priority quirk](https://www.nesdev.org/wiki/PPU_sprite_priority).
- Reads come from an address composed of the latched low 8 bits and the current high 6 bits. If rendering is toggled, these can become desynced, producing a hybrid address sourced from two different addresses and reading from an address the PPU itself never actually outputted.
- The two 16-bit pattern shift registers each shift in a constant value. Because the first 8 bits of the shift registers are reloaded every 8 dots, these constants are normally overwritten with fresh pattern data, but toggling rendering mid-frame may cause more than 8 shifts between loads, allowing these constants to be rendered. The logical value of these constants is 1 for the high bitplane and 0 for the low bitplane. In the circuit, the input for both is 1, but the two bitplanes undergo a different number of inversions, making the constant logically 0 for the low one.
- The storage registers, shift registers, and 1-bit latches described here decay to 0 on a time scale of probably around 2 frames. The results of this decay may be visible when turning rendering on mid-frame. Note that any decay to 0 that occurs in registers holding inverted data will produce a 1 in the resulting pixel data. Shift registers and 1-bit latches for the low bitplane and both attributes bits have the same inversion behavior.

##### Border region

The border region displays the palette RAM entry selected by EXT input, either the data on the EXT pins if in input mode or 0 if in output mode. The first pixel on the left border is displayed with greyscale mode enabled. The border is affected by [PPUMASK](https://www.nesdev.org/wiki/PPU_registers) emphasis and greyscale effects.

##### Rendering disabled

With rendering disabled, both the picture and border regions display only EXT input. On PPUs that support CPU reads from palette RAM (RP2C02G, RP2C02H), the automatic greyscale effect on the first border pixel is disabled if a CPU palette read occurs at the exact same time.<sup>[[1]](https://www.nesdev.org/wiki/PPU_rendering#cite_note-1)</sup>

When the PPU isn't rendering, its v register specifies the current VRAM address (and is output on the PPU's address pins). Whenever the low 14 bits of v point into palette RAM ($3F00-$3FFF), the PPU will continuously draw the color at that address instead of the EXT input, overriding the backdrop color. This is because the only way to access palette RAM is with this drawing mechanism, and is akin to color RAM dots on consoles such as the Master System and Mega Drive / Genesis. Backdrop override is used intentionally by some software.

[PPUMASK](https://www.nesdev.org/wiki/PPU_registers) emphasis and greyscale effects apply even with rendering disabled.

##### PAL

PAL PPUs have the same rendering behavior as NTSC PPUs except for the border. The border is always black and extends 1 pixel into the top and 2 pixels into each of the left and right edges of the picture region, whether rendering is enabled or not. Emphasis and greyscale effects do not apply to this border. Note that this border does not change the behavior of sprite 0 hit compared to NTSC.

#### Line-by-line timing

The PPU renders 262 scanlines per frame. Each scanline lasts for 341 PPU clock cycles (113.667 CPU clock cycles; 1 CPU cycle = 3 PPU cycles), with each clock cycle producing one pixel. The line numbers given here correspond to how the internal PPU frame counters count lines.

The information in this section is summarized in the diagram in the next section.

The timing below is for NTSC PPUs. PPUs for 50 Hz TV systems [differ](https://www.nesdev.org/wiki/Cycle_reference_chart#Clock_rates):

- Dendy PPUs render 51 post-render scanlines instead of 1
- PAL NES PPUs render 70 vblank scanlines instead of 20, and they additionally run **3.2** PPU cycles per CPU cycle, or 106.5625 CPU clock cycles per scanline.

##### Pre-render scanline (-1 or 261)

This is a dummy scanline, whose sole purpose is to fill the shift registers with the data for the first two tiles of the next scanline. Although no pixels are rendered for this scanline, the PPU *still* makes the same memory accesses it would for a regular scanline, using whatever the current value of the PPU's [V register](https://www.nesdev.org/wiki/PPU_scrolling#PPU_internal_registers) is, and for the sprite fetches, whatever data is currently in secondary OAM (e.g., the results from scanline 239's [sprite evaluation](https://www.nesdev.org/wiki/PPU_sprite_evaluation) from the previous frame).

This scanline varies in length, depending on whether an even or an odd frame is being rendered. For odd frames, the cycle at the end of the scanline is skipped (this is done internally by jumping directly from (339,261) to (0,0), replacing the idle tick at the beginning of the first visible scanline with the last tick of the last dummy nametable fetch). For even frames, the last cycle occurs normally. This is done to compensate for some shortcomings with the way the PPU physically outputs its video signal, the end result being a crisper image when the screen isn't scrolling. However, this behavior can be bypassed by keeping rendering disabled until after this scanline has passed, which results in an image with a "dot crawl" effect similar to, but not exactly like, what's seen in interlaced video.

During pixels 280 through 304 of this scanline, the vertical scroll bits are reloaded if rendering is enabled.

##### Visible scanlines (0-239)

These are the visible scanlines, which contain the graphics to be displayed on the screen. This includes the rendering of both the background and the sprites. During these scanlines, the PPU is busy fetching data, so the program should *not* access PPU memory during this time, [unless rendering is turned off](https://www.nesdev.org/wiki/PPU_registers).

###### Cycle 0

This is an idle cycle. The value on the PPU address bus during this cycle appears to be the same CHR address that is later used to fetch the low background tile byte starting at dot 5 (possibly calculated during the two unused NT fetches at the end of the previous scanline).

###### Cycles 1-256

The data for each tile is fetched during this phase. Each memory access takes 2 PPU cycles to complete, and 4 must be performed per tile:

1. Nametable byte
2. Attribute table byte
3. Pattern table tile low
4. Pattern table tile high (8 bytes above pattern table tile low address)

The data fetched from these accesses is placed into internal latches, and then fed to the appropriate shift registers when it's time to do so (every 8 cycles). Because the PPU can only fetch an attribute byte every 8 cycles, each sequential string of 8 pixels is forced to have the same palette attribute.

Sprite 0 hit acts as if the image starts at cycle 2 (which is the same cycle that the shifters shift for the first time), so the sprite 0 flag will be raised at this point at the earliest. Actual pixel output is delayed further due to internal render pipelining, and the first pixel is output during cycle 4.

The shifters are reloaded during ticks 9, 17, 25, ..., 257.

**Note:** At the beginning of each scanline, the data for the first two tiles is already loaded into the shift registers (and ready to be rendered), so the first tile that gets fetched is Tile 3.

While all of this is going on, [sprite evaluation](https://www.nesdev.org/wiki/PPU_sprite_evaluation) for the *next* scanline is taking place as a seperate process, independent to what's happening here.

###### Cycles 257-320

The tile data for the sprites on the *next* scanline are fetched here. Again, each memory access takes 2 PPU cycles to complete, and 4 are performed for each of the 8 sprites:

1. Garbage nametable byte
2. Garbage nametable byte
3. Pattern table tile low
4. Pattern table tile high (8 bytes above pattern table tile low address)

The garbage fetches occur so that the same circuitry that performs the BG tile fetches could be reused for the sprite tile fetches.

If there are less than 8 sprites on the next scanline, then dummy fetches to tile $FF occur for the left-over sprites, because of the dummy sprite data in the secondary OAM (see [sprite evaluation](https://www.nesdev.org/wiki/PPU_sprite_evaluation)). This data is then discarded, and the sprites are loaded with a transparent set of values instead.

In addition to this, the X positions and attributes for each sprite are loaded from the secondary OAM into their respective counters/latches. This happens during the second garbage nametable fetch, with the attribute byte loaded during the first tick and the X coordinate during the second.

All garbage nametable bytes except the first are the same address as the first nametable fetch on the upcoming scanline. The first garbage nametable fetch is a mix due to the PPU's bus being multiplexed, where the lower eight bits [reflect both increments](https://www.nesdev.org/wiki/PPU_scrolling#Between_dot_328_of_a_scanline,_and_256_of_the_next_scanline) of [v that happen on dot 256](https://www.nesdev.org/wiki/PPU_scrolling#At_dot_256_of_each_scanline) but the upper six bits [have already been reloaded](https://www.nesdev.org/wiki/PPU_scrolling#At_dot_257_of_each_scanline).

###### Cycles 321-336

This is where the first two tiles for the *next* scanline are fetched, and loaded into the shift registers. Again, each memory access takes 2 PPU cycles to complete, and 4 are performed for the two tiles:

1. Nametable byte
2. Attribute table byte
3. Pattern table tile low
4. Pattern table tile high (8 bytes above pattern table tile low address)

###### Cycles 337-340

Two bytes are fetched, but the purpose for this is unknown. These fetches are 2 PPU cycles each.

1. Nametable byte
2. Nametable byte

Both of the bytes fetched here are the same nametable byte that will be fetched at the beginning of the next scanline (tile 3, in other words). At least one mapper -- [MMC5](https://www.nesdev.org/wiki/MMC5) -- is known to use this string of three consecutive nametable fetches to clock a scanline counter.

##### Post-render scanline (240)

The PPU just idles during this scanline. Even though accessing PPU memory from the program would be safe here, the VBlank flag isn't set until *after* this scanline.

##### Vertical blanking lines (241-260)

The VBlank flag of the PPU is set at tick 1 (the *second* tick) of scanline 241, where the VBlank NMI also occurs. The PPU makes no memory accesses during these scanlines, so PPU memory can be freely accessed by the program.

#### PPU address bus contents

During frame rendering, provided rendering is enabled (i.e., when either background or sprite rendering is enabled in [$2001:3-4](https://www.nesdev.org/wiki/PPU_registers)), the value on the PPU address bus is as indicated in the descriptions above and in the frame timing diagram below. During VBlank and when rendering is disabled, the value on the PPU address bus is the current value of the [v](https://www.nesdev.org/wiki/PPU_scrolling) register.

To save pins, the PPU multiplexes the lower eight VRAM address pins, also using them as the VRAM data pins. This leads to each VRAM access taking two PPU cycles:

1. During the first cycle, the entire VRAM address is output on the PPU address pins and the lower eight bits stored in an external octal latch by asserting the ALE (Address Latch Enable) line. (The octal latch is the lower chip to the right of the PPU in [this wiring diagram](https://www.nesdev.org/w/images/default/f/f3/Neswires.jpg).)
2. During the second cycle, the PPU only outputs the upper six bits of the address, with the octal latch providing the lower eight bits (VRAM addresses are 14 bits long). During this cycle, the value is read from or written to the lower eight address pins.

As an example, the PPU VRAM address pins will have the value $2001 followed by the value $20AB for a read from VRAM address $2001 that returns the value $AB.

#### Frame timing diagram

［画像: [File:Ppu.svg](https://www.nesdev.org/wiki/File:Ppu.svg)] NTSC timing diagram

#### See also

- [Nametable](https://www.nesdev.org/wiki/PPU_nametables)
- [Attribute table](https://www.nesdev.org/wiki/PPU_attribute_tables)
- [NTSC video](https://www.nesdev.org/wiki/NTSC_video)
- [PPU frame timing](https://www.nesdev.org/wiki/PPU_frame_timing)
- [PPU sprite evaluation](https://www.nesdev.org/wiki/PPU_sprite_evaluation)

### References

[NTSC 2C02 technical reference](http://nesdev.org/2C02%20technical%20reference.TXT)

1. [↑](https://www.nesdev.org/wiki/PPU_rendering#cite_ref-1) [Forum post:](https://forums.nesdev.org/viewtopic.php?p=265093#p265093) Fiskbit's greyscale_column_sparkle_test

<!-- /item: ppu__ppu-rendering -->

## PPU scrolling

<!-- source: NESdev Wiki:PPU scrolling -->
<!-- item: ppu__ppu-scrolling -->

**分類:** PPU

### 書式

`PPU scrolling`

最終編集: 2025-10-17T09:15:40Z rev 23139。出典: https://www.nesdev.org/wiki/PPU_scrolling

### 説明

**Scrolling** is the movement of the displayed portion of the map. Games scroll to show an area much larger than the 256x240 pixel screen. For example, areas in *Super Mario Bros.* are many screens wide. The NES's first major improvement over its immediate predecessors (ColecoVision and Sega SG-1000) was pixel-level scrolling of playfields.

#### The common case

Ordinarily, a program writes to two [PPU registers](https://www.nesdev.org/wiki/PPU_registers) to set the scroll position in its NMI handler:

1. Find the 9-bit X and Y coordinates of the upper left corner of the visible area (the part seen by the "camera")
2. Write the lower 8 bits of the X coordinate to [PPUSCROLL](https://www.nesdev.org/wiki/PPU_registers) ($2005)
3. Write the lower 8 bits of the Y coordinate to PPUSCROLL
4. Write the 9th bit of X and Y to bits 0 and 1, respectively, of [PPUCTRL](https://www.nesdev.org/wiki/PPU_registers) ($2000)
  - This is the nametable that's visible in the top-left corner

The scroll position written to PPUSCROLL is applied at the end of vertical blanking, just before rendering begins, therefore these writes need to occur before the end of vblank. Also, because writes to [PPUADDR](https://www.nesdev.org/wiki/PPU_registers) ($2006) can overwrite the scroll position, the two writes to PPUSCROLL and the write to PPUCTRL must be done after any updates to VRAM using PPUADDR.

By itself, this allows moving the camera within a usually two-screen area (see [Mirroring](https://www.nesdev.org/wiki/Mirroring)), with horizontal and vertical wraparound if the camera goes out of bounds. To scroll over a larger area than the two screens that are already in VRAM, you choose appropriate offscreen columns or rows of the nametable, and you write that to VRAM before you set the scroll, as seen in the animation below. The area that needs rewritten at any given time is sometimes called the "seam" of the scroll.

［画像: [File:NTS scrolling seam.gif](https://www.nesdev.org/wiki/File:NTS_scrolling_seam.gif)]

##### Frequent pitfalls

Don't take too long If your NMI handler routine takes too long and PPUSCROLL ($2005) is not set before the end of vblank, the scroll will not be correctly applied this frame. Most games do not write more than 64 bytes to the nametable per NMI; more than this may require advanced techniques to fit this narrow window of time. Set the scroll last After using PPUADDR ($2006), the program must always set PPUCTRL and PPUSCROLL again. They have a shared internal register and using PPUADDR will overwrite the scroll position.

#### PPU internal registers

If the screen does not use split-scrolling, setting the position of the background requires only writing the X and Y coordinates to $2005 and the high bit of both coordinates to $2000.

Programming or emulating a game that uses complex raster effects, on the other hand, requires a complete understanding of how the various address registers inside the PPU work.

Here are the related registers:

v Current VRAM address (15 bits) t Temporary VRAM address (15 bits); can also be thought of as the address of the top left onscreen tile. x Fine X scroll (3 bits) w First or second write toggle (1 bit)

The PPU uses the current VRAM address for both reading and writing PPU memory thru $2007, and for fetching nametable data to draw the background. As it's drawing the background, it updates the address to point to the nametable data currently being drawn. Bits 10-11 hold the base address of the nametable minus $2000. Bits 12-14 are the Y offset of a scanline within a tile.

The 15 bit registers *t* and *v* are composed this way during rendering:

```
yyy NN YYYYY XXXXX
||| || ||||| +++++-- coarse X scroll
||| || +++++-------- coarse Y scroll
||| ++-------------- nametable select
+++----------------- fine Y scroll
```

Note that while the *v* register has 15 bits, the [PPU memory space](https://www.nesdev.org/wiki/PPU_memory_map) is only 14 bits wide. The highest bit is unused for access through [$2007](https://www.nesdev.org/wiki/PPU_registers).

#### Register controls

In the following, *d* refers to the data written to the port, and *A* through *H* to individual bits of a value.

$2005 and $2006 share a common write toggle *w*, so that the first write has one behaviour, and the second write has another. After the second write, the toggle is reset to the first write behaviour. This toggle may be manually reset by reading $2002.

##### $2000 (PPUCTRL) write

```
t: ...GH.. ........ <- d: ......GH
   <used elsewhere> <- d: ABCDEF..
```

##### $2002 (PPUSTATUS) read

```
w:                  <- 0
```

##### $2005 (PPUSCROLL) first write (*w* is 0)

```
t: ....... ...ABCDE <- d: ABCDE...
x:              FGH <- d: .....FGH
w:                  <- 1
```

Note that *w* is shared between $2005 and $2006. For a worked example of interleaving writes to both, see [§ Details](https://www.nesdev.org/wiki/PPU_scrolling#Details)

##### $2005 (PPUSCROLL) second write (*w* is 1)

```
t: FGH..AB CDE..... <- d: ABCDEFGH
w:                  <- 0
```

##### $2006 (PPUADDR) first write (*w* is 0)

```
t: .CDEFGH ........ <- d: ..CDEFGH
       <unused>     <- d: AB......
t: Z...... ........ <- 0 (bit Z is cleared)
w:                  <- 1
```

##### $2006 (PPUADDR) second write (*w* is 1)

```
t: ....... ABCDEFGH <- d: ABCDEFGH
w:                  <- 0
   (wait 1 to 1.5 dots after the write completes)
v: <...all bits...> <- t: <...all bits...>
```

##### $2007 (PPUDATA) reads and writes

Outside of rendering, reads from or writes to $2007 will add either 1 or 32 to *v* depending on the VRAM increment bit set via $2000. During rendering (on the pre-render line and the visible lines 0-239, provided either background or sprite rendering is enabled), it will update *v* in an odd way, triggering a [coarse X increment](https://www.nesdev.org/wiki/PPU_scrolling#Coarse_X_increment) and a [Y increment](https://www.nesdev.org/wiki/PPU_scrolling#Y_increment) simultaneously (with normal wrapping behavior). Internally, this is caused by the carry inputs to various sections of *v* being set up for rendering, and the $2007 access triggering a "load next value" signal for **all** of *v* (when not rendering, the carry inputs are set up to linearly increment *v* by either 1 or 32). This behavior is not affected by the status of the increment bit. The Young Indiana Jones Chronicles uses this for some effects to adjust the Y scroll during rendering, and also Burai Fighter (U) to draw the scorebar. If the $2007 access happens to coincide with a standard VRAM address increment (either horizontal or vertical), it will presumably *not* double-increment the relevant counter.

---

##### At dot 256 of each scanline

If rendering is enabled, the PPU increments the vertical position in *v*. The effective Y scroll coordinate is incremented, which is a complex operation that will correctly skip the attribute table memory regions, and wrap to the next nametable appropriately. See [Wrapping around](https://www.nesdev.org/wiki/PPU_scrolling#Wrapping_around) below.

##### At dot 257 of each scanline

If rendering is enabled, the PPU copies all bits related to horizontal position from *t* to *v*:

```
v: ....A.. ...BCDEF <- t: ....A.. ...BCDEF
```

##### During dots 280 to 304 of the pre-render scanline (end of vblank)

If rendering is enabled, at the end of vblank, shortly after the horizontal bits are copied from *t* to *v* at dot 257, the PPU will repeatedly copy the vertical bits from *t* to *v* from dots 280 to 304, completing the full initialization of *v* from *t*:

```
v: GHIA.BC DEF..... <- t: GHIA.BC DEF.....
```

##### Between dot 328 of a scanline, and 256 of the next scanline

If rendering is enabled, the PPU increments the horizontal position in *v* many times across the scanline, it begins at dots 328 and 336, and will continue through the next scanline at 8, 16, 24... 240, 248, 256 (every 8 dots across the scanline until 256). Across the scanline the effective coarse X scroll coordinate is incremented repeatedly, which will also wrap to the next nametable appropriately. See [Wrapping around](https://www.nesdev.org/wiki/PPU_scrolling#Wrapping_around) below.

---

##### Explanation

- The implementation of scrolling has two components. There are two fine offsets, specifying what part of an 8x8 tile each pixel falls on, and two coarse offsets, specifying which tile. Because each tile corresponds to a single byte addressable by the PPU, during rendering the coarse offsets reuse the same VRAM address register (*v*) that is normally used to send and receive data from the PPU. Because of this reuse, the two registers $2005 and $2006 both offer control over *v*, but $2005 is mapped in a more obscure way, designed specifically to be convenient for scrolling.
- $2006 is simply to set the VRAM address register. This is why the second write will immediately set *v*; it is expected you will immediately use this address to send data to the PPU via $2007. The PPU memory space is only 14 bits wide, but *v* has an extra bit that is used for scrolling only. The first write to $2006 will clear this extra bit (for reasons not known).
- $2005 is designed to set the scroll position before the start of the frame. This is why it does not immediately set *v*, so that it can be set at precisely the right time to start rendering the screen.
- The high 5 bits of the X and Y scroll settings sent to $2005, when combined with the 2 nametable select bits sent to $2000, make a 12 bit address for the next tile to be fetched within the nametable address space $2000-2FFF. If set before the end of vblank, this 12 bit address gets loaded directly into *v* precisely when it is needed to fetch the tile for the top left pixel to render.
- The low 3 bits of X sent to $2005 (first write) control the fine pixel offset within the 8x8 tile. The low 3 bits goes into the separate *x* register, which just selects one of 8 pixels coming out of a set of shift registers. This fine X value does not change during rendering; the only thing that changes it is a $2005 first write.
- The low 3 bits of Y sent to $2005 (second write) control the vertical pixel offset within the 8x8 tile. The low 3 bits goes into the high 3 bits of the *v* register, where during rendering they are not used as part of the PPU memory address (which is being overridden to use the nametable space $2000-2FFF). Instead they count the lines until the coarse Y memory address needs to be incremented (and wrapped appropriately when nametable boundaries are crossed).

See also: [PPU Frame timing](https://www.nesdev.org/wiki/PPU_rendering#Frame_timing_diagram)

##### Summary

The following diagram illustrates how several different actions may update the various internal registers related to scrolling. See [Examples](https://www.nesdev.org/wiki/PPU_scrolling#Examples) below for usage examples.

| Action | Before | Instructions | After | Notes |  |  |  |  |  |  |
|---|---|---|---|---|---|---|---|---|---|---|
| t | v | x | w | t | v | x | w |  |  |  |
| (PPUCTRL) $2000 write | ....... ........ | ....... ........ | ... | . | LDA #$00 (%00000000) STA $2000 | ...00.. ........ | ....... ........ | ... | . |  |
| (PPUSTATUS) $2002 read | ...00.. ........ | ....... ........ | ... | . | LDA $2002 | ...00.. ........ | ....... ........ | ... | 0 | Resets paired write latch *w* to 0. |
| (PPUSCROLL) $2005 write 1 | ...00.. ........ | ....... ........ | ... | 0 | LDA #$7D (%01111101) STA $2005 | ...00.. ...01111 | ....... ........ | 101 | 1 |  |
| (PPUSCROLL) $2005 write 2 | ...00.. ...01111 | ....... ........ | 101 | 1 | LDA #$5E (%01011110) STA $2005 | 1100001 01101111 | ....... ........ | 101 | 0 |  |
| (PPUADDR) $2006 write 1 | 1100001 01101111 | ....... ........ | 101 | 0 | LDA #$3D (%00111101) STA $2006 | 0111101 01101111 | ....... ........ | 101 | 1 | Bit 14 (15th bit) of *t* gets set to zero |
| (PPUADDR) $2006 write 2 | 0111101 01101111 | ....... ........ | 101 | 1 | LDA #$F0 (%11110000) STA $2006 | 0111101 11110000 | 0111101 11110000 | 101 | 0 | After *t* is updated, contents of *t* copied into *v* |

#### Wrapping around

The following pseudocode examples explain how wrapping is performed when incrementing components of *v*. This code is written for clarity, and is not optimized for speed.

##### Coarse X increment

The coarse X component of *v* needs to be incremented when the next tile is reached. Bits 0-4 are incremented, with overflow toggling bit 10. This means that bits 0-4 count from 0 to 31 across a single nametable, and bit 10 selects the current nametable horizontally.

```
if ((v & 0x001F) == 31) // if coarse X == 31
  v &= ~0x001F          // coarse X = 0
  v ^= 0x0400           // switch horizontal nametable
else
  v += 1                // increment coarse X
```

##### Y increment

If rendering is enabled, fine Y is incremented at dot 256 of each scanline, overflowing to coarse Y, and finally adjusted to wrap among the nametables vertically.

Bits 12-14 are fine Y. Bits 5-9 are coarse Y. Bit 11 selects the vertical nametable.

```
if ((v & 0x7000) != 0x7000)        // if fine Y < 7
  v += 0x1000                      // increment fine Y
else
  v &= ~0x7000                     // fine Y = 0
  int y = (v & 0x03E0) >> 5        // let y = coarse Y
  if (y == 29)
    y = 0                          // coarse Y = 0
    v ^= 0x0800                    // switch vertical nametable
  else if (y == 31)
    y = 0                          // coarse Y = 0, nametable not switched
  else
    y += 1                         // increment coarse Y
  v = (v & ~0x03E0) | (y << 5)     // put coarse Y back into v
```

Row 29 is the last row of tiles in a nametable. To wrap to the next nametable when incrementing coarse Y from 29, the vertical nametable is switched by toggling bit 11, and coarse Y wraps to row 0.

Coarse Y can be set out of bounds (> 29), which will cause the PPU to read the attribute data stored there as tile data. If coarse Y is incremented from 31, it will wrap to 0, but the nametable will not switch. For this reason, a write >= 240 to $2005 may appear as a "negative" scroll value, where 1 or 2 rows of attribute data will appear before the nametable's tile data is reached. (Some games use this to move the top of the nametable out of the [Overscan](https://www.nesdev.org/wiki/Overscan) area.)

##### Tile and attribute fetching

The high bits of *v* are used for fine Y during rendering, and addressing nametable data only requires 12 bits, with the high 2 CHR address lines fixed to the 0x2000 region. The address to be fetched during rendering can be deduced from *v* in the following way:

```
 tile address      = 0x2000 | (v & 0x0FFF)
 attribute address = 0x23C0 | (v & 0x0C00) | ((v >> 4) & 0x38) | ((v >> 2) & 0x07)
```

The low 12 bits of the attribute address are composed in the following way:

```
 NN 1111 YYY XXX
 || |||| ||| +++-- high 3 bits of coarse X (x/4)
 || |||| +++------ high 3 bits of coarse Y (y/4)
 || ++++---------- attribute offset (960 bytes)
 ++--------------- nametable select
```

#### Examples

##### Single scroll

If only one scroll setting is needed for the entire screen, this can be done by writing $2000 once, and $2005 twice before the end of vblank.

1. The low two bits of $2000 select which of the four nametables to use.
2. The first write to $2005 specifies the X scroll, in pixels.
3. The second write to $2005 specifies the Y scroll, in pixels.

This should be done after writes to $2006 are completed, because they overwrite the *t* register. The *v* register will be completely copied from *t* at the end of vblank, setting the scroll.

Note that the series of two writes to $2005 presumes the toggle that specifies which write is taking place. If the state of the toggle is unknown, reset it by reading from $2002 before the first write to $2005.

Instead of writing $2000, the first write to $2006 can be used to select the nametable, if this happens to be more convenient (usually it is not because it will toggle *w*).

##### Split X scroll

The X scroll can be changed at the end of any scanline when the horizontal components of *v* get reloaded from *t*: Simply make writes to $2000/$2005 before the end of the line.

1. The first write to $2005 alters the horizontal scroll position. The fine *x* register (sub-tile offset) gets updated immediately, but the coarse horizontal component of *t* (tile offset) does not get updated until the end of the line.
2. An optional second write to $2005 is inconsequential; the changes it makes to *t* will be ignored at the end of the line. However, it will reset the write toggle *w* for any subsequent splits.
3. Write to $2000 if needed to set the high bit of X scroll, which is controlled by bit 0 of the value written. Writing $2000 changes [other rendering properties](https://www.nesdev.org/wiki/PPU_registers) as well, so make sure the other bits are set appropriately.

Like the single scroll example, reset the toggle by reading $2002 if it is in an unknown state. Since a write to $2005 and a read from $2002 are equally expensive in both bytes and time, whether you use one or the other to prepare for subsequent screen splits is up to you.

The first write to $2005 should usually be made as close to the end of the line as possible, but before the start of hblank when the coarse x scroll is copied from *t* to *v*. Because about 4 pixels of timing jitter are normally unavoidable, $2005 should be written a little bit early (once hblank begins, it is too late). The resulting glitch at the end of the line can be concealed by a line of one colour pixels or a sprite.

It is also possible to completely hide this glitch by first writing a combination of the new coarse X and old fine X to a mirror of $2005 before dot 257, then writing the entire new X to $2005 between dot 257 and the end of the scanline. On certain alignments, the PPU will use the contents of open bus to set fine X for one pixel. Thus the correct mirror to use is one where the lowest 3 bits of its upper byte matches the lowest 3 bits of the value you're writing. e.g. Write %xxxxx000 to $2005, write %xxxxx001 to $2105, etc.

The code may look like this:

```
  lda new_x  ; Combine bits 7-3 of new X with 2-0 of old X
  eor old_x
  and #%11111000
  eor old_x
  sta $2005  ; Write old fine X and new coarse X
  bit $2002  ; Clear first/second write toggle
  lda new_x  
  sta old_x
  nop        ; Wait for the next write to land in hblank
  nop
  sta $2005  ; Write entire new X
  bit $2002  ; Clear first/second write toggle
```

For more flexible control, the following more advanced X/Y scroll technique could be used to update *v* during hblank instead.

##### Split X/Y scroll

Cleanly setting the complete scroll position (X and Y) mid-screen takes four writes:

1. Nametable number << 2 (that is: $00, $04, $08, or $0C) to $2006
2. Y to $2005
3. X to $2005
4. Low byte of nametable address to $2006, which is ((Y & $F8) << 2) | (X >> 3)

The last two writes should occur during horizontal blanking (cycle 256 or later) to avoid visual errors. (Because of right [overscan](https://www.nesdev.org/wiki/Overscan) and the [background pixel pipeline](https://www.nesdev.org/wiki/PPU_rendering), it may be acceptable to land the third write as early as cycle 252.)

The code may look like this:

```
; The first two PPU writes can come anytime during the scanline:
; Nametable number << 2 to $2006.
lda new_nametable_x
lsr
lda new_nametable_y
rol
asl
asl
sta $2006

; Y position to $2005.
lda new_y
sta $2005

; Prepare for the 2 later writes:
; We reuse new_x to hold (Y & $F8) << 2.
and #%11111000
asl
asl
ldx new_x  ; X position in X for $2005 later.
sta new_x

; ((Y & $F8) << 2) | (X >> 3) in A for $2006 later.
txa
lsr
lsr
lsr
ora new_x

; Burn cycles until start of hblank
; (Adjust for your application)
nop
nop

; The last two PPU writes must happen during hblank:
stx $2005
sta $2006

; Restore new_x.
stx new_x
```

###### Details

To split both the X and Y scroll on a scanline, we must perform four writes to $2006 and $2005 alternately in order to completely reload *v*. Without the second write to $2006, only the horizontal portion of *v* will loaded from *t* at the end of the scanline. By writing twice to $2006, the second write causes an immediate full reload of *v* from *t*, allowing you to update the vertical scroll in the middle of the screen. Because of the background pattern FIFO, the visible effect of a mid-scanline write is delayed by 1 to 2 tiles.

The writes to PPU registers are done in the order of $2006, $2005, $2005, $2006. This order of writes is important, understanding that the write toggle for $2005 is shared with $2006. As always, if the state of the toggle is unknown before beginning, read $2002 to reset it.

In this example we will perform two writes to each of $2005 and $2006. We will set the X scroll (X), Y scroll (Y), and nametable select (N) by writes to $2005 and $2006. Repeating the above summaries:

```
N: %01
X: %01111101 = $7D
Y: %00111110 = $3E
```

```
$2005 (w=0) = X                                                          = %01111101 = $7D
$2005 (w=1) = Y                                                          = %00111110 = $3E
$2006 (w=0) = ((Y & %11000000) >> 6) | ((Y & %00000011) << 4) | (N << 2) = %00010100 = $14
$2006 (w=1) = ((X & %11111000) >> 3) | ((Y & %00111000) << 2)            = %11101111 = $EF
```

However, since there is a great deal of overlap between the data sent to $2005 and $2006, only the last write to any particular bit of *t* matters. This makes the first write to $2006 mostly redundant, and we can simplify its setup significantly:

```
$2006 (w=0) = N << 2                                                     = %00000100 = $04
```

There are other redundancies in the writes to $2005, but since it is likely the original X and Y values are already available, these can be left as an exercise for the reader.

| Before | Instructions | After | Notes |  |  |  |  |  |  |
|---|---|---|---|---|---|---|---|---|---|
| t | v | x | w | t | v | x | w |  |  |
| ....... ........ | ....... ........ | ... | 0 | LDA #$04 (%00000100) STA $2006 | 0000100 ........ | ....... ........ | ... | 1 | Bit 14 of *t* set to zero |
| 0000100 ........ | ....... ........ | ... | 1 | LDA #$3E (%00111110) STA $2005 | 1100100 111..... | ....... ........ | ... | 0 | Behaviour of 2nd $2005 write |
| 1100100 111..... | ....... ........ | ... | 0 | LDA #$7D (%01111101) STA $2005 | 1100100 11101111 | ....... ........ | 101 | 1 | Behaviour of 1st $2005 write |
| 1100100 11101111 | ....... ........ | 101 | 1 | LDA #$EF (%11101111) STA $2006 | 1100100 11101111 | 1100100 11101111 | 101 | 0 | After *t* is updated, contents of *t* copied into *v* |

Timing for this series of writes is important. Because the Y scroll in *v* will be incremented at dot 256, you must either set it to the intended Y-1 before dot 256, or set it to Y after dot 256. Many games that use split scrolling have a visible glitch at the end of the line by timing it early like this.

Alternatively you can set the intended Y after dot 256. The last two writes ($2005 (w=0) / $2006 (w=1)) can be timed to fall within hblank to avoid any visible glitch. Hblank begins after dot 256, and ends at dot 320 when the first tile of the next line is fetched.

Because this method sets *v* immediately, it can be used to set the scroll in the middle of the line. This is not normally recommended, as the difficulty of exact timing and interaction of tile fetches makes it difficult to do cleanly.

##### Quick coarse X/Y split

Since it is the write to $2006 when *w*=1 that transfers the contents of *t* to *v*, it is not strictly necessary to perform all 4 writes as above, so long as one is willing to accept some trade-offs.

For example, if you only write to $2006 twice, you can update coarse X, coarse Y, N, and the bottom 2 bits of fine y. The top bit of fine y is cleared, and fine x is unchanged.

$2006's contents are in the same order as *t*, so you can affect the bits as:

```
   First      Second
/¯¯¯¯¯¯¯¯¯\ /¯¯¯¯¯¯¯\
0 0yy NN YY YYY XXXXX
  ||| || || ||| +++++-- coarse X scroll
  ||| || ++-+++-------- coarse Y scroll
  ||| ++--------------- nametable select
  +++------------------ fine Y scroll
```

#### See Also

- [PPU rendering](https://www.nesdev.org/wiki/PPU_rendering)
- [PPU sprite evaluation](https://www.nesdev.org/wiki/PPU_sprite_evaluation)
- [Palette change mid frame](https://www.nesdev.org/wiki/Palette_change_mid_frame)
- [Errata](https://www.nesdev.org/wiki/Errata)

#### References

- [The skinny on NES scrolling](http://nesdev.org/loopyppu.zip) original document by loopy, 1999-04-13
- [Drag's X/Y scrolling example](http://forums.nesdev.org/viewtopic.php?p=78593#p78593) from the forums
- [VRAM address register](https://www.nesdev.org/wiki/File:Vramaddr.jpg) chip photograph analysis by Quietust

<!-- /item: ppu__ppu-scrolling -->

## PPU signals

<!-- source: NESdev Wiki:PPU signals -->
<!-- item: ppu__ppu-signals -->

**分類:** PPU

### 書式

`PPU signals`

最終編集: 2026-03-21T02:29:52Z rev 23677。出典: https://www.nesdev.org/wiki/PPU_signals

### 説明

The PPU has many internal signals for controlling its various actions during the frame. Each signal can control many things in the chip, and each of these can have a different amount of delay between the signal being generated and being used. These delays can be critical for correct operation.

#### H decoder

These signals are all generated from the current dot number. Some of these signals are combinations of multiple H decoder signals, and most of them are disabled during vblank (scanlines 240-260) and fblank. For two of them, they are disabled specifically during scanlines 240-261, but since this is so uncommon, it is called out as needed rather than in a dedicated column.

| Dots | Disabled during vblank/fblank | Names | Purpose |
|---|---|---|---|
| dot % 8 == 0..1 | Yes | Breaks: /F_NT | Pattern address register control **(Delay: 1 dot) Pattern address register**: During 2nd half even dots, this produces a signal that is used in the next half dot to latch data into the register used to generate pattern addresses. This signal latches OAM buffer bit 0 into the bit 12 register, bits 7-0 of the PPU data bus (delayed 0.5 dots) and OAM buffer bytes into the bits 11-4 registers, and bits 3-0 of the OAM in-range result (delayed 0.5 dots) into bits 3-0. The address register selects which data to use for output based on the fetch sprites (256-319) signal. **(Delay: 1 dot) Sprite fetch**: During 2nd half even dots, this latches the OAM buffer value's in-range result to be used while loading sprite shifters. Commentary: This signal is used for creating pattern addresses for both background and sprites. The latching is delayed half a dot to allow the OAM tile byte to be loaded into the OAM buffer. Much of the data used for this register is latched, but the live inputs are used for the pattern table selection, sprite size, and background fine y. |
| dot % 8 == 2..3 (0..255, 320..335) | Yes | Breaks: F_AT | Background attributes control **(Delay: 0.5 dots) VRAM address mux**: When a pattern address is not selected, this causes an attributes address to be used instead of a nametable address. **(Delay: 1 dot) Background rendering**: During 2nd half even dots, this transfers the PPU data bus value into the attributes register. Commentary: This signal is relevant for palette corruption. Palette corruption happens when the palette address changes during 2nd half dots, which normally happens from rendering toggles. The output from the VRAM address mux is used to select between the rendering pipeline output and the low 5 bits of v for the palette RAM address. The low 4 bits are not synchronized and can change any time. Rendering state changes the addresses sent to the VRAM address mux, allowing the mux's output to immediately change and switch the low 4 bits of the palette RAM address. Rendering state controls bits 13-12 of the attributes address sent to the mux, making them either a fixed %10 or bits 13-12 of v. If rendering turns off during an attributes fetch, this mutated address can cause corruption by changing the selected palette RAM address even if v itself wasn't pointing into palette RAM; this happens any time v & $3C00 == $3C00. At other times, the nametable address (which becomes v) becomes selected when rendering disables, so v has to point into palette RAM to trigger corruption (v & $3F00 == $3F00). |
| dot % 8 == 4..5 (0..255, 320..335) | Yes | Breaks: F_TA | Background low pattern register control **(Delay: 1 dot) Background rendering**: During 2nd half even dots, this transfers the PPU data bus value into the low pattern bits register. |
| dot % 8 == 6..7 (0..255, 320..335) | Yes | Breaks: F_TB | Background sliver commit **(Delay: 1 dot) Background rendering**: During 2nd half even dots, this increments coarse x and transfers data from the PPU data bus and pattern and attributes registers into the background shift registers. |
| 0..7 | No | Breaks: CLIP_O / CLIP_B | Clipping enable **(Delay: 2 dots) Background rendering**: This signal permits the left column background masking bit in [PPUCTRL](https://www.nesdev.org/wiki/PPU_registers#PPUCTRL) to clear the pixels coming out of the background shift registers. **(Delay: 1.5 dots) Sprite rendering**: This signal permits the left column sprite masking bit in [PPUCTRL](https://www.nesdev.org/wiki/PPU_registers#PPUCTRL) to clear the pixels coming out of the sprite shifters. Commentary: This same clipping mechanism is used to block pixel output during not-visible pixels and when rendering components are disabled. This signal is actually a combination of a 0-7 or 256-263 signal and a !(0-255 on scanlines 0-239) signal, but only the 0-7 part of it can actually have any impact on the screen. |
| 0..63 | Yes | Breaks: I_OAM2 | OAM2 init **(Delay: 1 dot) OAM2 init**: This overrides the input to the OAM buffer with $FF instead of the value read from OAM (so that $FF can be written to OAM2). Note that there's an additional 1 dot of delay before the OAM buffer latches its input (it latches during 2nd half dots and is normally read during 1st half dots), so the $FF exists in the buffer on dots 2-65. **(Delay: 1.5 dots) OAM2 init**: This suppresses OAM1ADDR increments that normally happen automatically during the 1st half visible odd dots. **(Delay: 1.5 dots) OAM2 init**: During 1st half odd dots, this increments OAM2ADDR. **(Delay: 1 dot) Sprite evaluation**: This forces the OAM in-range input to the sprite evaluation in-range circuit to 0 (out of range). **(Delay: 1 dot) Sprite evaluation**: This continuously clears the eval_done signal (which, when set, forces the sprite evaluation version of the OAM in-range result to 0 and turns OAM2 writes into reads). |
| 0..255 (scanlines 0-239) | Yes | Breaks: /VIS | Handle visible dots **(Delay: 1.5 dots) Background rendering**: Outside this range, background pixels are clipped (forced to transparent). **(Delay: 2.5 dots) Sprite rendering**: Outside this range, sprite pixels are clipped (forced to transparent). **(Delay: 1.5 dots) Sprite evaluation**: During 1st half odd dots, this causes OAM1ADDR to increment unless suppressed by OAM2 init. **(Delay: 1 dot) Sprite evaluation**: This signal causes odd dots to use OAM1ADDR to address OAM. Otherwise, all dots during rendering use OAM2ADDR. **(Delay: 1 dot) Sprite evaluation**: When this signal is false, it forces the OAM in-range input to the sprite evaluation in-range circuit to 0 (out of range). **(Delay: 1 dot) Sprite evaluation / Sprite fetch**: When this signal is false, the automatic writes to OAM on even dots (for writing to OAM2 during OAM2 init and sprite evaluation) are instead reads. **(Delay: 1 dot) Sprite rendering**: During 2nd half odd dots, this allows sprite shifters to output-and-shift pixels for a dot if they are not counting. **(Delay: 1 dot) Sprite 0 hit**: When this signal is false, the sprite 0 hit flag cannot be set. Commentary: Most H decoder signals are enabled during the pre-render scanline, but this one is not. This produces unusual behavior for sprite rendering during the pre-render scanline in that it disables OAM2 init and sprite evaluation, but not sprite fetch. This usually (but not always) causes scanline 0 to be sprite-free. |
| 0..255, 320..335 | Yes | Breaks: /FO | Handle background **(Delay: 1 dot) Background rendering**: During 2nd half dots, this clocks the background shift registers. Commentary: This is the signal that limits the 'Every n..n+1' signals for background handling. |
| 256..319 | Yes | Breaks: OBJ_READ | Sprite fetch **(Delay: 1 dot) Sprite evaluation**: This continuously resets OAM1ADDR ($2003). **(Delay: 1 dot) Sprite 0 hit**: During 1st half dots, this enables the sprite_0_on_this_scanline flip-flop so it can store the current output of the sprite_0_on_next_scanline flip-flop. **(Delay: 1 dot) Sprite fetch**: During 1st half dots, this increments OAM2ADDR (if it's not being otherwise suppressed) if bit 2 of the dot (delayed 0.5 dots) is 0. Because this sprite fetch signal also changes during 1st half dots, this creates asynchronous timing at the start of dot 321, where the signal goes from 1 to 0 while OAM2ADDR is using it to increment. In practice, this reliably causes an extra increment. **(Delay: 1 dot) Sprite fetch**: This enables a demux that takes the low 3 bits of the dot number (delayed 1 dot) and produces 4 signals that tell the sprite shifters when to load each piece of data. The signals from the demux are latched during 2nd half dots. **(Delay: 1 dot) Pattern address register**: During 2nd half dots, this selects between background and sprite data for the bits of the pattern address register. Commentary: The extra OAM2ADDR increment that occurs on dot 321 is critical for software because it provides a wide window during sprite idle where rendering can be safely turned off without setting up the conditions for OAM corruption later on. Games rely on this behavior. |
| 63, 255, 339 | Yes | Breaks: /EVAL | OAM2ADDR reset **(Delay: 1.5 dots) OAM2 init / Sprite evaluation / Sprite fetch**: During 1st half dots, this clears OAM2ADDR and oam2_overflow. **(Delay: 1.5 dots) Sprite evaluation / Sprite fetch**: This prevents OAM2ADDR from being able to increment. |
| 65 | Yes | Breaks: S_EV | Sprite 0 detection **(Delay: 1 dot) Sprite 0 hit**: During 1st half dots, this enables the sprite_0_on_next_scanline flip-flop so it can store the sprite evaluation version of the OAM in-range result. |
| 255 | Yes | Breaks: E_EV | Increment v **(Delay: 1 dot) Background rendering**: During 2nd half dots, this increments the y component of v. **(Delay: 2 dots) Background rendering**: During 2nd half dots, this copies the coarse x component of t to v. |
| 339 | Yes | Breaks: 0_HPOS | Start sprite shifter counters **(Delay: 2.5 dots) Sprite rendering**: This sets an SR latch in each sprite shifter that makes the shifter count instead of output-and-shift pixels. When the counter expires, the latch is cleared. Commentary: When the last dot of pre-render is skipped, this signal arrives at the sprite shifters one dot too late, so every shifter outputs its first pixel at X=0 and then they start counting on the next dot, outputting the remaining 7 pixels at their usual time. |
| 339 | Yes | Breaks: /HPLA_5 | End of scanline (odd frames) **(Delay: 0 dots) Frame end**: This signal, along with a scanline 261 (delayed 1 dot) signal, allows an even/odd frame toggle to act as another input to the same end-of-scanline circuit as dot 340. |
| 340 | No | Breaks: HPLA_23 | End of scanline **(Delay: 0 dots) Scanline end**: This signal increments the scanline counter. **(Delay: 0.5 dots) Scanline end / Frame end**: This signal clears the dot counter. If the scanline is 261 (delayed 0.5 dots), it also clears the scanline counter. |

<!-- /item: ppu__ppu-signals -->

## PPU sprite evaluation

<!-- source: NESdev Wiki:PPU sprite evaluation -->
<!-- item: ppu__ppu-sprite-evaluation -->

**分類:** PPU

### 書式

`PPU sprite evaluation`

最終編集: 2025-02-11T12:50:14Z rev 22442。出典: https://www.nesdev.org/wiki/PPU_sprite_evaluation

### 説明

**PPU sprite evaluation** is an operation done by the PPU once each scanline. It prepares the set of sprites and fetches their data to be rendered on the next scanline.

This is a separate step from sprite rendering.

#### Overview

Each scanline, the PPU reads the spritelist (that is, Object Attribute Memory) to see which to draw:

1. First, it clears the list of sprites to draw.
2. Second, it reads through OAM, checking which sprites will be on this scanline. It chooses the first eight it finds that do.
3. Third, if eight sprites were found, it checks (in a wrongly-implemented fashion) for further sprites on the scanline to see if the sprite overflow flag should be set.
4. Fourth, using the details for the eight (or fewer) sprites chosen, it determines which pixels each has on the scanline and where to draw them.

#### Details

During all visible scanlines, the PPU scans through OAM to determine which sprites to render on the next scanline. Sprites found to be within range are copied into the secondary OAM, which is then used to initialize eight internal sprite output units.

*OAM[n][m]* below refers to the byte at offset *4*n + m* within OAM, i.e. OAM byte *m* (0-3) of sprite *n* (0-63).

During each pixel clock (341 total per scanline), the PPU accesses OAM in the following pattern:

1. Cycles 1-64: Secondary OAM (32-byte buffer for current sprites on scanline) is initialized to $FF - attempting to read $2004 will return $FF. Internally, the clear operation is implemented by reading from the OAM and writing into the secondary OAM as usual, only a signal is active that makes the read always return $FF.
2. Cycles 65-256: Sprite evaluation
  - *On odd cycles, data is read from (primary) OAM*
  - *On even cycles, data is written to secondary OAM (unless secondary OAM is full, in which case it will read the value in secondary OAM instead)*
  - 1. Starting at n = 0, read a sprite's Y-coordinate (OAM[n][0], copying it to the next open slot in secondary OAM (unless 8 sprites have been found, in which case the write is ignored).
    - 1a. If Y-coordinate is in range, copy remaining bytes of sprite data (OAM[n][1] thru OAM[n][3]) into secondary OAM.
  - 2. Increment n
    - 2a. If n has overflowed back to zero (all 64 sprites evaluated), go to 4
    - 2b. If less than 8 sprites have been found, go to 1
    - 2c. If exactly 8 sprites have been found, disable writes to secondary OAM because it is full. This causes sprites in back to drop out.
  - 3. Starting at m = 0, evaluate OAM[n][m] as a Y-coordinate.
    - 3a. If the value is in range, set the sprite overflow flag in $2002 and read the next 3 entries of OAM (incrementing 'm' after each byte and incrementing 'n' when 'm' overflows); if m = 3, increment n
    - 3b. If the value is not in range, increment n **and** m (without carry). If n overflows to 0, go to 4; otherwise go to 3
      - *The m increment is a hardware bug - if only n was incremented, the overflow flag would be set whenever more than 8 sprites were present on the same scanline, as expected.*
  - 4. Attempt (and fail) to copy OAM[n][0] into the next free slot in secondary OAM, and increment n (repeat until HBLANK is reached)
3. Cycles 257-320: Sprite fetches (8 sprites total, 8 cycles per sprite)
  - 1-4: Read the Y-coordinate, tile number, attributes, and X-coordinate of the selected sprite from secondary OAM
  - 5-8: Read the X-coordinate of the selected sprite from secondary OAM 4 times (while the PPU fetches the sprite tile data)
  - For the first empty sprite slot, this will consist of sprite #63's Y-coordinate followed by 3 $FF bytes; for subsequent empty sprite slots, this will be four $FF bytes
4. Cycles 321-340+0: Background render pipeline initialization
  - Read the first byte in secondary OAM (while the PPU fetches the first two background tiles for the next scanline)

This pattern was determined by doing carefully timed reads from $2004 using various sets of sprites, and simulation in Visual 2C02 has subsequently confirmed this behavior.

#### Sprite overflow bug

During sprite evaluation, if eight in-range sprites have been found so far, the sprite evaluation logic continues to scan the primary OAM looking for one more in-range sprite to determine whether to set the sprite overflow flag. The first such check correctly checks the y coordinate of the next OAM entry, but after that the logic breaks and starts scanning OAM "diagonally", evaluating the tile number/attributes/X-coordinates of subsequent OAM entries as Y-coordinates (due to incorrectly incrementing m when moving to the next sprite). This results in inconsistent sprite overflow behavior showing both false positives and false negatives.

##### Cause of the sprite overflow bug

After investigation in [Visual 2C02](https://www.nesdev.org/wiki/Visual_2C02), the culprit of the sprite overflow bug appears to be the write disable signal that goes high after eight in-range sprites have been found (to prevent further updates to the secondary OAM), along with an error in the sprite evaluation logic.

As seen above, a side effect of the OAM write disable signal is to turn writes to the secondary OAM into reads from it. Once eight in-range sprites have been found, the value being read during write cycles from that point on is the y coordinate of the first sprite copied into the secondary OAM. Due to a logic error, the result of comparing this y coordinate to the current scanline number (which will always yield "in range", since the sprite would have had to be in range to get copied into the secondary OAM) is allowed to influence the sprite address incrementation logic, causing the glitchy updates to the sprite address seen above (due to how the timing works out). Once one more sprite has been found, another signal prevents the comparison from influencing the sprite address incrementation logic, and the bug is no longer in effect.

##### Examples of usage

For some examples of games using this bug/quirk, refer to the [Sprite overflow games](https://www.nesdev.org/wiki/Sprite_overflow_games) page.

#### Rendering disable or enable during active scanline

If [PPUMASK](https://www.nesdev.org/wiki/PPU_registers) ($2001) with *both* BG and sprites disabled, rendering will be halted immediately. Changing this state mid-screen can create difficult problems.<sup>[[1]](https://www.nesdev.org/wiki/PPU_sprite_evaluation#cite_note-1)</sup>

If rendering is disabled during an active scanline before evaluation completes, a corruption of [OAMADDR](https://www.nesdev.org/wiki/PPU_registers) logic may cause sprites to be lost during [OAMDMA](https://www.nesdev.org/wiki/PPU_registers) on the following frame. This appears to be avoidable by making the write with a pixel timing after evaluation:

- x=192 for lines with no sprites
- x=240 for lines with at least one sprite

Disabling rendering mid-frame, then re-enabling it on the same frame may have additional corruption, at least on the first scanline it is re-enabled.

#### Notes

- Sprite evaluation does not happen on the pre-render scanline. Because evaluation applies to the next line's sprite rendering, no sprites will be rendered on the first scanline, and this is why there is a 1 line offset on a sprite's Y coordinate.
- Sprite evaluation occurs if *either* the sprite layer or background layer is enabled via $2001. Unless both layers are disabled, it merely hides sprite rendering.
- Sprite evaluation does not cause sprite 0 hit. This is handled by sprite rendering instead.
- On the 2C02G and 2C02H, if the sprite address ([OAMADDR, $2003](https://www.nesdev.org/wiki/PPU_registers)) is not zero, the process of starting sprite evaluation triggers an [OAM hardware refresh bug](https://www.nesdev.org/wiki/Errata) that causes the 8 bytes beginning at OAMADDR & $F8 to be copied and replace the first 8 bytes of OAM.<sup>[[2]](https://www.nesdev.org/wiki/PPU_sprite_evaluation#cite_note-2)</sup><sup>[[3]](https://www.nesdev.org/wiki/PPU_sprite_evaluation#cite_note-3)</sup>
- [Visual 2C02](https://www.nesdev.org/wiki/Visual_2C02) might be helpful when trying to understand how the algorithm operates and what the precise timings are.

#### References

1. [↑](https://www.nesdev.org/wiki/PPU_sprite_evaluation#cite_ref-1) [Forum](https://forums.nesdev.org/viewtopic.php?p=284029): OAM corruption errata when turning off rendering during active scanline.
2. [↑](https://www.nesdev.org/wiki/PPU_sprite_evaluation#cite_ref-2) [Forum](http://forums.nesdev.org/viewtopic.php?p=110019#p110019): Re: Just how cranky is the PPU OAM? (test notes by quietust)
3. [↑](https://www.nesdev.org/wiki/PPU_sprite_evaluation#cite_ref-3) [Forum](http://forums.nesdev.org/viewtopic.php?f=3&t=12407): Huge Insect does not fully start

<!-- /item: ppu__ppu-sprite-evaluation -->

## PPU sprite priority

<!-- source: NESdev Wiki:PPU sprite priority -->
<!-- item: ppu__ppu-sprite-priority -->

**分類:** PPU

### 書式

`PPU sprite priority`

最終編集: 2025-08-03T04:50:24Z rev 22861。出典: https://www.nesdev.org/wiki/PPU_sprite_priority

### 説明

［画像: [File:Sprite priority quirk.png](https://www.nesdev.org/wiki/File:Sprite_priority_quirk.png)] Piranha plant sprite with lower index and back priority overlaps bullet sprite with higher index and front priority

In the [NES PPU](https://www.nesdev.org/wiki/PPU), sprites may overlap each other and the background. The PPU decides what pixel to display based on **priority** rules. Each sprite has two values that affect priority: the index of the sprite within [OAM](https://www.nesdev.org/wiki/PPU_OAM) (0 to 63), and the sprite-to-background priority bit ([attribute](https://www.nesdev.org/wiki/PPU_OAM) bit 5, set to 0 for front or 1 for back).

In short:

- Sprites with lower OAM indices are drawn in front. For example, sprite 0 is in front of sprite 1, which is in front of sprite 63.
- At any given pixel, if the *frontmost* opaque sprite's priority bit is true (1), an opaque background pixel is drawn in front of it.

Putting a back-priority sprite at a lower OAM index than a front-priority sprite can cover up the the front-priority sprite and let the background show through. [*Super Mario Bros. 3* uses this](https://www.nesdev.org/wiki/Tricky-to-emulate_games) for power-ups sprouting from blocks, by putting a non-transparent back-priority sprite "behind" the block at a low index and putting the power-up at a higher index. (You can see the corners of the back-priority sprite when Mario hits a note block in World 1-2, as the note block becomes more squared off.) The advantage of this approach is that the power-up can be hidden behind the block and still have front priority, meaning the area above the block doesn't have to be pure bg pixels like in Super Mario Bros.

The Nintendo DS PPU handles priority the "obvious" way,<sup>[[1]](https://www.nesdev.org/wiki/PPU_sprite_priority#cite_note-1)</sup> and some NES emulator developers incorrectly think the NES PPU handles it the same manner, i.e.:

1. Front priority sprites in front
2. The background plane in the middle
3. Back priority sprites in back

What really happens in the NES PPU is conceptually more like this:

1. During [sprite evaluation](https://www.nesdev.org/wiki/PPU_sprite_evaluation) for each scanline (cycles 65 through 240), the PPU searches for the eight frontmost sprites on this line. Then during sprite pattern fetch (cycles 257 to 320), these eight sprites get drawn front (lower index) to back (higher index) into a buffer, taking only the first opaque pixel that matches each X coordinate. Priority does not affect ordering in this buffer but is saved with each pixel.
2. The background gets drawn to a separate buffer.
3. For each pixel in the background buffer, the corresponding sprite pixel replaces it only if the sprite pixel is opaque and front priority or if the background pixel is transparent.

The buffers don't actually exist as full-scanline buffers inside the PPU but instead as a set of counters and shift registers. The above logic is implemented a pixel at a time, as [PPU rendering](https://www.nesdev.org/wiki/PPU_rendering) explains.

#### Detailed internals of the sprite priority quirk

During sprite evaluation the PPU copies the sprites that are in y range from the primary to the secondary OAM, from which eight internal sprite output units are then initialized. These sprite output units are wired such that the lowest-numbered unit that outputs a non-transparent pixel always wins, regardless of front/back sprite priority and regardless of what the background pixel at the corresponding location is.

Hence, when a back-priority sprite is hidden behind non-bg background pixels, it will still hide output from higher-numbered sprite output units wherever it has a non-transparent pixel.

#### References

1. [↑](https://www.nesdev.org/wiki/PPU_sprite_priority#cite_ref-1) [GBATEK reference: DS Video OBJs](http://problemkaputt.de/gbatek.htm#dsvideoobjs)

<!-- /item: ppu__ppu-sprite-priority -->

## PPU variants

<!-- source: NESdev Wiki:PPU variants -->
<!-- item: ppu__ppu-variants -->

**分類:** PPU

### 書式

`PPU variants`

最終編集: 2026-11-13T12:11:16Z rev 24668。出典: https://www.nesdev.org/wiki/PPU_variants

### 説明

Beyond the well-studied 2C02G, we know of the following PPU revisions, both made by Ricoh and other manufacturers:

#### Official

Chips officially licensed by Nintendo for use in official consoles and arcade systems.

##### Composite

---

###### NTSC

All official NTSC PPUs expect a 21.477272 MHz master clock.

| Part | Picture | First Seen | Last Seen | Notes |
|---|---|---|---|---|
| RP2C02 | ［画像: [File:画像](https://www.nesdev.org/wiki/File:%E7%94%BB%E5%83%8F)] ［画像: [File:画像](https://www.nesdev.org/wiki/File:%E7%94%BB%E5%83%8F)] | 1983-06 3F4 13 | 1983-08 3H2 10 | Extremely rare. Likely only a few thousand made. <http://web.archive.org/web/20160315221802/kitayama3800.publog.jp/archives/cat_915765.html> (pictures not archived)] |
| RP2C02A | ［画像: [File:画像](https://www.nesdev.org/wiki/File:%E7%94%BB%E5%83%8F)] | 1983-08 3H1 43 | 1983-10 3L1 54 | Sometimes erroneous sprite pixels appear in X=255. Some modern PCBs generate almost exclusively glitchy pattern fetches. [PPUMASK](https://www.nesdev.org/wiki/PPU_registers) and [PPUCTRL](https://www.nesdev.org/wiki/PPU_registers) seem to be entirely asynchronous, and writes to [PPUMASK](https://www.nesdev.org/wiki/PPU_registers) can disable rendering for one pixel with the commensurate bugs resulting. |
| RP2C02B | ［画像: [File:画像](https://www.nesdev.org/wiki/File:%E7%94%BB%E5%83%8F)] | 1983-12 3M3 73 | 1984-05 4E1 54 | Erroneous sprite pixels appear at X=255, just like 2C02A. Production seems to have halted to produce the 2C02C, but 2C02C production stopped and 2C02B production resumed, for unknown reasons. |
| RP2C02C | ［画像: [File:画像](https://www.nesdev.org/wiki/File:%E7%94%BB%E5%83%8F)] | 1983-12 3M1 10 | 1984-02 4B4 98 | Eventually stopped being produced in favor of resuming 2C02B production, for unknown reasons. |
| RC2C02C | ［画像: [File:画像](https://www.nesdev.org/wiki/File:%E7%94%BB%E5%83%8F)] | 1984-01 4A3 15 | Comes in a ceramic package.[[1]](http://offgao.blog112.fc2.com/blog-entry-28.html) Currently only found inside serviced Famicoms. |  |
| RP2C02D | ［画像: [File:画像](https://www.nesdev.org/wiki/File:%E7%94%BB%E5%83%8F)] | 1984-07 4G4 27 | 1984-12 4M2 29 |  |
| RP2C02D-0 | ［画像: [File:画像](https://www.nesdev.org/wiki/File:%E7%94%BB%E5%83%8F)] | 1984-10 4K3 63 | 1984-12 4M2 58 |  |
| RP2C02E | ［画像: [File:画像](https://www.nesdev.org/wiki/File:%E7%94%BB%E5%83%8F)] | 1984-12 4M3 14 | 1985-10 5K4 36 |  |
| RP2C02E-0 | ［画像: [File:画像](https://www.nesdev.org/wiki/File:%E7%94%BB%E5%83%8F)] | 1985-03 5C5 46 | 1987-03 7C4 29 | In this and all previous revisions, [OAMDATA](https://www.nesdev.org/wiki/PPU_registers) and palette RAM are not readable. [Various OAM evaluation bugs](https://forums.nesdev.org/viewtopic.php?p=194740#p194740) |
| RP2C02G-0 | ［画像: [File:画像](https://www.nesdev.org/wiki/File:%E7%94%BB%E5%83%8F)] | 1987-05 7E2 80 | 1993-10 3KM 1H | Writes to [OAMADDR](https://www.nesdev.org/wiki/PPU_registers) cause corruption of OAM. Leaving OAMADDR at a value of 8 or greater causes OAM corruption when rendering starts. Particularly susceptible to reflections causing OAM corruption, fixed by putting series resistors between the CPU and the cartridge ROM. |
| RP2C02H-0 | ［画像: [File:画像](https://www.nesdev.org/wiki/File:%E7%94%BB%E5%83%8F)] | 1993-12 3MM 40 | 1999-05 9EM 5B | Thought have to have fixed some of the glitches in the previous 2C02G-0 revision<sup>(which?)</sup>. |
| RP2C02H-0 (laser) | ［画像: [File:画像](https://www.nesdev.org/wiki/File:%E7%94%BB%E5%83%8F)] | 2000-10 0KL 40 | 2003-01 3AL 4B | Reported (along with PAL PPUs) to have some kind of difference that caused problems with address bus filtering in earlier versions of the Hi-Def NES firmware. |

###### PAL

All official PAL PPUs expect a 26.601712 MHz master clock.

| Part | Picture | First Seen | Last Seen | Notes |
|---|---|---|---|---|
| RP2C07 | ［画像: [File:画像](https://www.nesdev.org/wiki/File:%E7%94%BB%E5%83%8F)] | 1985-12 5M4 26 | PAL-B PPU. Vblanking is 71 scanlines long. OAM evaluation can never be fully disabled. Red/green color emphasis swapped. [OAMADDR](https://www.nesdev.org/wiki/PPU_registers) works correctly, not corrupting OAM contents] |  |
| RP2C07-0 | ［画像: [File:画像](https://www.nesdev.org/wiki/File:%E7%94%BB%E5%83%8F)] | 1987-10 7K3 27 | 1992-01 2AM 11 |  |
| RP2C07A-0 | ［画像: [File:画像](https://www.nesdev.org/wiki/File:%E7%94%BB%E5%83%8F)] | 1992-06 2FM 22 | Some subtle differences in PPU that make this work better with Kevtris's HDNES, but otherwise believed identical to 2C07. |  |

##### RGB

All official RGB PPUs are NTSC and expect a 21.477272 MHz master clock.

---

| Part | Picture | First Seen | Last Seen | Notes |
|---|---|---|---|---|
| RC2C03 | ［画像: [File:画像](https://www.nesdev.org/wiki/File:%E7%94%BB%E5%83%8F)] | 1983-11 3L4 15 | Found in the [Sharp C1](https://www.nesdev.org/wiki/Sharp_C1) TV. Suspected to be same core as 2C02 letterless. |  |
| RP2C03B | ［画像: [File:画像](https://www.nesdev.org/wiki/File:%E7%94%BB%E5%83%8F)] ［画像: [File:画像](https://www.nesdev.org/wiki/File:%E7%94%BB%E5%83%8F)] | 1984-02 4B2 36 | 1989-03 9C4 23 | RGB PPU. Color emphasis bits set the corresponding channel to full brightness. Otherwise believed identical to 2C02B. OAMDATA and PPU palette are not readable. |
| RC2C03B | ［画像: [File:画像](https://www.nesdev.org/wiki/File:%E7%94%BB%E5%83%8F)] | 1983-12 3M3 40 | 1984-01 4A4 30 |  |
| RP2C03C | ［画像: [File:画像](https://www.nesdev.org/wiki/File:%E7%94%BB%E5%83%8F)] | 1984-03 4C2 63 | RGB PPU. Believed to be same core as 2C02C. |  |
| RC2C03C | ［画像: [File:画像](https://www.nesdev.org/wiki/File:%E7%94%BB%E5%83%8F)] | 1984-01 4A2 10 | Believed identical to RP2C03C. |  |
| RP2C04 0001 | ［画像: [File:画像](https://www.nesdev.org/wiki/File:%E7%94%BB%E5%83%8F)] | 1984-03 4C2 01 | 1984-05 4E4 35 | RGB PPU with a [scrambled palette](https://www.nesdev.org/wiki/PPU_palettes#2C04) and some added colors, for copy protection purposes. Equivalent to 2C02D, but keeps 2C03 timing (no skipped dot). |
| RP2C04 0002 | ［画像: [File:画像](https://www.nesdev.org/wiki/File:%E7%94%BB%E5%83%8F)] | 1984-07 4G3 15 | 1984-10 4K2 35 | Scrambles the palette uniquely compared to the previous revision. |
| RP2C04 0003 | ［画像: [File:画像](https://www.nesdev.org/wiki/File:%E7%94%BB%E5%83%8F)] | 1984-10 4K5 13 | 1984-11 4L4 33 | Scrambles the palette uniquely compared to the previous revisions. |
| RP2C04 0004 | ［画像: [File:画像](https://www.nesdev.org/wiki/File:%E7%94%BB%E5%83%8F)] | 1984-11 4L3 18 | 1984-11 4L5 36 | Scrambles the palette uniquely compared to the previous revisions. |
| RC2C05-01 | ［画像: [File:画像](https://www.nesdev.org/wiki/File:%E7%94%BB%E5%83%8F)] | 1985-06 5F5 10 | 1985-06 5F5 11 | [PPUCTRL](https://www.nesdev.org/wiki/PPU_registers) and [PPUMASK](https://www.nesdev.org/wiki/PPU_registers) swap locations. Five LSBs of [PPUSTATUS](https://www.nesdev.org/wiki/PPU_registers) return a constant. Otherwise believed to behave like 2C03. |
| RC2C05-02 |  |  | Believed to be the same as 2C05-01, with the PPUSTATUS constant changed. |  |
| RC2C05-03 | ［画像: [File:画像](https://www.nesdev.org/wiki/File:%E7%94%BB%E5%83%8F)] | 1985-07 5G1 12 | Believed to be the same as 2C05-01, with the PPUSTATUS constant changed. |  |
| RC2C05-04 | ［画像: [File:画像](https://www.nesdev.org/wiki/File:%E7%94%BB%E5%83%8F)] | 1987-03 7C3 12 | Believed to be the same as 2C05-01, with the PPUSTATUS constant changed. |  |
| RC2C05-99 | ［画像: [File:画像](https://www.nesdev.org/wiki/File:%E7%94%BB%E5%83%8F)] | 1988-11 8L4 11 | 1988-12 8M4 14 | An RGB PPU with RP2C02E behavior: OAM and palettes are unreadable, but OAM corruption added in revision E is present. [PPUSTATUS](https://www.nesdev.org/wiki/PPU_registers) behavior is normal (the low 5 bits are PPU open bus). Grayscale is normal (palette & $30). Uses 2C02 timing (a dot is skipped every other frame), unlike other RGB PPUs. The palette and emphasis behavior match other RGB PPUs. [PPUCTRL](https://www.nesdev.org/wiki/PPU_registers) and [PPUMASK](https://www.nesdev.org/wiki/PPU_registers) aren't swapped. Used in the [Famicom Titler](https://en.wikipedia.org/wiki/Famicom_Titler). ([picture of Titler PCBs](http://photozou.jp/photo/photo_only/165213/17829839)) |

#### Unofficial

These chips are found exclusively inside of Famiclone systems, made by multiple companies.

| Part | Clock | Video | Picture | Notes |
|---|---|---|---|---|
| UA6528 | 21.48 MHz | NTSC | ［画像: [File:画像](https://www.nesdev.org/wiki/File:%E7%94%BB%E5%83%8F)] ［画像: [File:画像](https://www.nesdev.org/wiki/File:%E7%94%BB%E5%83%8F)] | UMC-made clone of 2C02E (or something earlier) [[2]](https://forums.nesdev.org/viewtopic.php?&t=20591) |
| UA6528P | 21.49 MHz | PAL-N | ［画像: [File:画像](https://www.nesdev.org/wiki/File:%E7%94%BB%E5%83%8F)] | UMC-made variant for PAL-N (Argentina) [[3]](https://forums.nesdev.org/viewtopic.php?f=9&t=13530) System crystal is 21492337.5 Hz (exactly 6×229.2516×15625) |
| UA6538(P??) | 26.60 MHz | PAL-B | ［画像: [File:画像](https://www.nesdev.org/wiki/File:%E7%94%BB%E5%83%8F)] | UMC-made variant for playing NTSC games in PAL countries. Emits PAL-B video. Vblank interrupt intentionally emitted 50 scanlines later than 2C07. Video DAC is brighter and more saturated <sup>(how so?)</sup>. See also [Clock rate](https://www.nesdev.org/wiki/Cycle_reference_chart). |
| UA6541 | 26.60 MHz | PAL | ［画像: [File:画像](https://www.nesdev.org/wiki/File:%E7%94%BB%E5%83%8F)] | UMC-made clone of 2C07 [[4]](https://forums.nesdev.org/viewtopic.php?t=17257) |
| UA6548 | 21.45 MHz | PAL-M | ［画像: [File:画像](https://www.nesdev.org/wiki/File:%E7%94%BB%E5%83%8F)] | UMC-made variant for PAL-M (Brazil) System crystal is 21453671… Hz (exactly 6×227.25×4500000÷286) |
| UM6558 | 21.31 MHz | SECAM | ［画像: [File:画像](https://www.nesdev.org/wiki/File:%E7%94%BB%E5%83%8F)] | UMC-made variant of UA6538 for SECAM countries. Emits 8-bit "[Color Data](https://forums.nesdev.org/viewtopic.php?p=194423#p194423)" digital bus, for conversion into SECAM by UM6559 IC. Color palette [noticeably off](http://www.emu-land.net/forum/index.php/topic,27910.msg1091380.html#msg1091380). System crystal is 21312500 Hz (exactly 4×341×15625). Maybe supports both 50 and 60 Hz operation? |
| UM6561xx-1 | 21.48 MHz | NTSC | ［画像: [File:画像](https://www.nesdev.org/wiki/File:%E7%94%BB%E5%83%8F)] | UMC-made NES-on-a-chip for NTSC. PPU half believed to be mostly identical to UA6528. Revisions "xx" F, AF, BF, CF known. Emphasis is much stronger than on UA6528 and official PPUs. |
| UM6561xx-2 | ? | PAL-B | ［画像: [File:画像](https://www.nesdev.org/wiki/File:%E7%94%BB%E5%83%8F)] ［画像: [File:画像](https://www.nesdev.org/wiki/File:%E7%94%BB%E5%83%8F)] | UMC-made NES-on-a-chip for PAL-B. PPU half believed to be mostly identical to UA6538. Revisions "xx" F, AF, BF, CF known. AF revision has graphical and timing glitches in Prince of Persia perhaps caused by sprite 0 hit being missed for reasons not yet understood. F and BF revisions are not affected. Emphasis is much stronger than on UA6538 and official PPUs. |
| TA-02N | 21.48 MHz | NTSC | ［画像: [File:画像](https://www.nesdev.org/wiki/File:%E7%94%BB%E5%83%8F)] ［画像: [File:画像](https://www.nesdev.org/wiki/File:%E7%94%BB%E5%83%8F)] | ??-made die-mask clone of 2C02G, despite the "6528" label.[[5]](https://forums.nesdev.org/viewtopic.php?p=286601#p286601) Chip underside also has two codes of currently unknown purpose. |
| TA-02NP | ? | PAL | ［画像: [File:画像](https://www.nesdev.org/wiki/File:%E7%94%BB%E5%83%8F)] ［画像: [File:画像](https://www.nesdev.org/wiki/File:%E7%94%BB%E5%83%8F)] | ??-made PPU, Dendy compatible (not a 6538 clone). Pins 14-17 are background color in, like normal 2C03[[6]](https://forums.nesdev.org/viewtopic.php?p=274318#p274318) |
| TA-02NPB | ? | Select | ［画像: [File:画像](https://www.nesdev.org/wiki/File:%E7%94%BB%E5%83%8F)] | ??-made PPU, "NTSC for PAL-B" (NPB) Dendy-compatible. Has a unique video switching capability shared between it and other TA-02NPx chipsets, as well as the WDL chipset. |
| TA-08 | ? | SECAM | ［画像: [File:画像](https://www.nesdev.org/wiki/File:%E7%94%BB%E5%83%8F)] | ??-made PPU, Second source alternative to UM6558. Color Data bus bit-reversed? |
| MG-N-502 | ? | NTSC | ［画像: [File:画像](https://www.nesdev.org/wiki/File:%E7%94%BB%E5%83%8F)] |  |
| MG-P-502 | 26.60 MHz | PAL-B | ［画像: [File:画像](https://www.nesdev.org/wiki/File:%E7%94%BB%E5%83%8F)] | Micro Genius / TXC. Die shot matches UA6538. |
| 1818N | 21.48 MHz | NTSC | ［画像: [File:画像](https://www.nesdev.org/wiki/File:%E7%94%BB%E5%83%8F)] | ??-made NES-on-a-chip, NTSC timing. |
| 1818P | 26.60 MHz | PAL-B | ［画像: [File:画像](https://www.nesdev.org/wiki/File:%E7%94%BB%E5%83%8F)] | SiS-made[[7]](https://forums.nesdev.org/viewtopic.php?t=24499)] NES-on-a-chip.[[8]](https://forums.nesdev.org/viewtopic.php?p=228515#p228515). Requires external 2KiB RAMs for CPU and PPU. UA6538 timing. |
| PM02-1 | ? | PAL-M | ［画像: [File:画像](https://www.nesdev.org/wiki/File:%E7%94%BB%E5%83%8F)] | [Gradiente](https://en.wikipedia.org/wiki/IGB_Eletr%C3%B4nica)-made variant for PAL-M (Brazil). [[9]](https://forums.nesdev.org/viewtopic.php?p=195175#p195175) |
| VT01 | ? | Select |  | V.R.Tech-made clone of UA6561. Only seen as chip-on-board. Supports composite out; RGB out; or 2bpp STN LCD, either greyscale or [red/cyan checkerboard](https://www.nesdev.org/wiki/VT01_STN_Palette), 240 px wide, 80/120/160/240px tall. The chip was extended significantly in [VT02](https://www.nesdev.org/wiki/VTxx#VT02) and newer NOACs. |
| GS87008 | 21.48 MHz | NTSC | ［画像: [File:画像](https://www.nesdev.org/wiki/File:%E7%94%BB%E5%83%8F)] | (Goldstar??)-made NTSC clone [[10]](http://gxemu.blog67.fc2.com/blog-entry-363.html) Found in MicroGenius clone with PAL/NTSC switch.<sup>[[1]](https://www.nesdev.org/wiki/PPU_variants#cite_note-1)</sup> |
| GS87008P | ? | PAL | ［画像: [File:画像](https://www.nesdev.org/wiki/File:%E7%94%BB%E5%83%8F)] |  |
| KC-6078 | 26.60 MHz | PAL-B | ［画像: [File:画像](https://www.nesdev.org/wiki/File:%E7%94%BB%E5%83%8F)] | Found in MT777-DX famiclone, behaves exactly like UA6538 |
| 6022 | ? | NTSC | ［画像: [File:画像](https://www.nesdev.org/wiki/File:%E7%94%BB%E5%83%8F)] | ??-made NTSC clone. Details unknown. |
| 2010 | ? | ? | ［画像: [File:画像](https://www.nesdev.org/wiki/File:%E7%94%BB%E5%83%8F)] |  |
| 2A02E | ? | ? | ［画像: [File:画像](https://www.nesdev.org/wiki/File:%E7%94%BB%E5%83%8F)] | Dendy Timing. On a large solid-color background (especially yellow, green), every other row has a horizontal stripe. |
| 02 | ? | ? | ［画像: [File:画像](https://www.nesdev.org/wiki/File:%E7%94%BB%E5%83%8F)] |  |
| GT-01 | ? | ? | ［画像: [File:画像](https://www.nesdev.org/wiki/File:%E7%94%BB%E5%83%8F)] | In PLCC |
| HA6538 | ? | PAL | ［画像: [File:画像](https://www.nesdev.org/wiki/File:%E7%94%BB%E5%83%8F)] ［画像: [File:画像](https://www.nesdev.org/wiki/File:%E7%94%BB%E5%83%8F)] | PAL video output. |
| SENITON 6538U-8 | ? | PAL | ［画像: [File:画像](https://www.nesdev.org/wiki/File:%E7%94%BB%E5%83%8F)] | PAL video output. |
| SENITON 6538A | ? | PAL | ［画像: [File:画像](https://www.nesdev.org/wiki/File:%E7%94%BB%E5%83%8F)] | PAL video output. |
| 6528 (WDL6528) | 21.48 MHz | NTSC | ［画像: [File:画像](https://www.nesdev.org/wiki/File:%E7%94%BB%E5%83%8F)] ［画像: [File:画像](https://www.nesdev.org/wiki/File:%E7%94%BB%E5%83%8F)] | WDL made chip, often referred to as "WDL6528". NTSC timing. Palette like RP2C02. Palette RAM and OAMDATA cannot be read. |
| 8Z02 | 21.48 MHz | NTSC | ［画像: [File:画像](https://www.nesdev.org/wiki/File:%E7%94%BB%E5%83%8F)] | Found in Family Game by NTDEC. |
| TECH28 | ? | PAL | ［画像: [File:画像](https://www.nesdev.org/wiki/File:%E7%94%BB%E5%83%8F)] | PAL video output. |

If you know of other differences or other revisions, please add them!

#### See also

- [CPU variants](https://www.nesdev.org/wiki/CPU_variants)
- [Clock rate](https://www.nesdev.org/wiki/Cycle_reference_chart)
- [NES_2.0#Byte_13_.28Vs._hardware.29](https://www.nesdev.org/wiki/NES_2.0)
- <https://forums.nesdev.org/viewtopic.php?p=150127#p150127>

1. [↑](https://www.nesdev.org/wiki/PPU_variants#cite_ref-1) <https://forums.nesdev.org/viewtopic.php?p=241514#p241514>

<!-- /item: ppu__ppu-variants -->

## Visual 2C02

<!-- source: NESdev Wiki:Visual 2C02 -->
<!-- item: ppu__visual-2c02 -->

**分類:** PPU

### 書式

`Visual 2C02`

最終編集: 2024-03-06T15:33:38Z rev 21650。出典: https://www.nesdev.org/wiki/Visual_2C02

### 説明

**Note: Visual 2A03 and Visual 2C02 are hosted on a limited uplink, so please avoid e.g. shift-reloading them frequently. Normal reloading should work fine and should properly catch any updates to the data files.**

[Visual 2C02](https://www.qmtpro.com/~nes/chipimages/visual2c02/) is a transistor-level simulator of the NTSC PPU by Quietust, using the same core as the [Visual 6502](http://visual6502.org/) project. It can be used to figure out exactly how the PPU operates under various circumstances.

### Manual

*This page covers the basic user interface and tracing functionality. For making sense of the circuit display, see [this tutorial](https://www.nesdev.org/wiki/Visual_circuit_tutorial).*

#### Section overview

［画像: [File:Visual 2C02 sections.jpeg](https://www.nesdev.org/wiki/File:Visual_2C02_sections.jpeg)] caption

##### Running (section 1)

The controls in this section start, stop, and reset the simulation. The *Scanline:* and *Pixel:* status displays are based on internal PPU counters and should be self-explanatory (see [this timing diagram](https://www.nesdev.org/wiki/File:Ppu.svg) for what operation is carried out at each dot). The starting state to use when resetting the simulation can be selected with the radio buttons in section 6.

Currently supported reset states:

Power-on Immediately after pulsing the PPU's RESET input. Note that chip operation will be [severely limited](https://www.nesdev.org/wiki/PPU_power_up_state) in this state, and sprite RAM will be in an indeterminate state (neither 0 nor 1) until it is properly initialized. Pre-render scanline, even frame The chip is powered on, all sprite and palette RAM has been initialized, and the chip has been simulated for 260 complete scanlines, leaving it at the very beginning of the pre-render scanline. Pre-render scanline, odd frame Same as the above, but the pre-render scanline will end one cycle early. Post-render scanline, odd frame The above state after 241 scanlines of simulation, leaving it 1 scanline before VBLANK begins.

##### Register access (section 2)

This is a list of register accesses to be carried out, going in sequence from top to bottom. (The simulated 2C02 isn't attached to any other simulated devices.)

For example, *W 1 1e* decodes as *write $1E to $2001*. Reads are included as they can be significant for some registers - in this case, the "value" column will be filled in with whatever was read from the register.

Register accesses can be removed by clicking on the '-' and added by clicking on the '+'. A '-' in the R/W column indicates a delay (use the numpad to input the '-'), where e.g. 1 23 as the numeric values means 0x123 master half-cycles. The '*' shows the current access, and can be clicked to jump to that point in the sequence.

##### Memory (section 3)

Memory display. Can also be used to modify memory.

- 3F00-3F1F — Palettes. Some of the cells are mirrors. Only visible if "Show palette RAM contents" is checked in section 6.
- S000-S11F — OAM. For example, S000 holds the y position for sprite 0. Only visible if "Show sprite RAM contents" is checked in section 6.
  - S000-S0FF — Primary OAM.
  - S100-S11F — Secondary OAM (normally not directly accessible).
- 0000-03FF — Pattern tables. This 1KB segment is mirrored eight times to fill out the entire CHR space.
- 2000-23FF — Nametables. The simulation uses a kind of "one-screen low" mirroring, and the data here is mirrored to fill out the entire nametable space.
  - This layout for pattern and name tables happens to be the same as the PPU A13 variant of [iNES Mapper 218](https://www.nesdev.org/wiki/INES_Mapper_218).

Select a byte of memory by clicking on it, then type the desired new value in hexadecimal. You can use the arrow keys to navigate to adjacent cells.

##### Video waveform (section 4)

Video output waveform display, based on the *vid_* node. You will at least see some level changes and squiggly stuff here near the end of each scanline, which is the NTSC hsync and colorburst.

##### Picture display (section 5)

This contains the picture being rendered by the 2C02, done by extracting the pixel values being fed into the NTSC luma/chroma generators and drawing them using the PlayChoice-10 RGB palette (with extra grays added in column 0xD). Note that this does *not* yet simulate color emphasis.

##### Navigation (section 6)

Pretty self-explanatory. Node numbers or node names (e.g. "spr0_hit") can be entered in the *Find:* edit box to locate them in the diagram.

If you want to manipulate an external pin, you can enter its node ID in the "Modify" box (or simply click on it) and press the "High"/"Low"/"Float" buttons to the right. Using this with internal nodes is not recommended, since it may result in unexpected behavior as the High/Low states will *persist* until you select them and choose "Float" (except for nodes connected to [power sources](https://www.nesdev.org/wiki/Visual_circuit_tutorial#Power_sources), which must be set to "High" in order to function correctly).

##### Tracing (section 7)

Tracing of node values. Additional nodes to trace can be added in the *Trace these too:* edit box, separated by either spaces or commas (e.g. "spr0_hit tile_l vid_" or "spr0_hit,tile_l,vid_").

The cycle column is based on the master clock, which the PPU divides by four. Each line in the trace corresponds to a half-cycle, so there are 4*2 = 8 lines per PPU tick.

###### Finding nodes to trace

A list of nodes can be found in <https://www.qmtpro.com/~nes/chipimages/visual2c02/nodenames.js> . For nodes that have many bits, e.g. *finex0*, *finex1*, *finex2*, you can trace all of them at once by using "finex" as the node name.

#### Improving performance

Turning off tracing and unticking *Animate during simulation* and *Show sprite RAM contents* can massively speed up the simulation.

#### Tutorial: Outputting some pixels

1. Put 81 at pattern table address 0000. This will make the palette index for each pixel of the first row of the first tile, in order, '10000001'. (Putting 81 at 0008 as well would make it '30000003', etc.)

(Since the nametables are initialized to 0 by default, this is the tile that will be used for all the background tiles by default.)

2. Change the value at 3F01, which is the BG palette entry that will be used. 20 seems to work fine.

3. Run the simulation (and note the Performance section). The first line is the pre-render line, so nothing will be seen here. At scanline 1, you should see some pixels being output in the waveform display corresponding to the 81 pattern.

#### Some things to look out for

- Note that the default register writes might move around sprite 0 and do other stuff, so you might have to remove some of them or manually modify memory later to get the state you want.

- There's a bunch of sprites sitting at (0,0). If sprites are enabled and all use a black tile, this means you will see black for the first 8 pixels of scanlines 1-8. (Sprites don't start drawing until scanline 1 at the earliest since the y OAM coordinate is one less than the actual position.)

<!-- /item: ppu__visual-2c02 -->

