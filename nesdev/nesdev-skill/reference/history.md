# 歴史・用語

出典: NESdev Wiki https://www.nesdev.org/wiki/ (MediaWiki API 経由で取得し項目ごとに再構成)。Wiki の免責ページは投稿情報はパブリックドメインとみなす旨を宣言していますが、既定ライセンスの設定はなく、投稿者によっては個別のライセンス表明があります。権利関係はこの一式の LICENSES.md を参照してください。

出典: NESdev Wiki の記事ページ（7 項目）。項目は題名順です。各項目の冒頭に出典ページと項目スラッグを示します。生成日: 2026-12-13。取得日: 2026-12-12。

## Accuracy

<!-- source: NESdev Wiki:Accuracy -->
<!-- item: history__accuracy -->

**分類:** 歴史・用語

### 書式

`Accuracy`

最終編集: 2025-10-23T23:23:07Z rev 23181。出典: https://www.nesdev.org/wiki/Accuracy

### 説明

**Compatibility** is how well an emulator produces the same output as the original system when running a particular known program. **Accuracy** refers to how well an emulator produces the same output as the original system when running an arbitrary unknown program. An emulator can be highly compatible without being very accurate; NESticle was this way back in the 1990s, running a wide selection of popular North American commercial games.

Accuracy cannot be measured directly.<sup>[[1]](https://www.nesdev.org/wiki/Accuracy#cite_note-1)</sup> Compatibility with [ROMs designed to test obscure behaviors](https://www.nesdev.org/wiki/Emulator_tests) and [games relying on obscure behaviors](https://www.nesdev.org/wiki/Tricky-to-emulate_games) is a good (though not perfect) predictor of accuracy.

In many cases, an emulator is more forgiving than the hardware, especially in when a program is allowed to write to a register. NESticle, for instance, allowed writes to [$2007](https://www.nesdev.org/wiki/PPU_registers) at any time, while the NES only allows it during scanlines 240-260 of each frame (vertical blanking) or when $2001 & #$18 == 0 (forced blanking). Most emulators allow the program to twiddle PPU registers immediately, while the NES PPU [ignores most writes for the first frame after a reset](https://www.nesdev.org/wiki/PPU_power_up_state). Inaccuracies like these led to inadvertent development of [programs that the NES itself cannot run](https://www.nesdev.org/wiki/Program_compatibility) during the early years of NES homebrew.

Whenever you discover a difference in behavior between the NES and best-of-breed [emulators](https://www.nesdev.org/wiki/Emulators) (like Mesen, Nintendulator, and Nestopia), you can help emulators become more accurate. First reduce your program to a [minimal test case](http://sscce.org/): keep removing things while the program continues to exhibit this difference. Then characterize the behavior difference as best you can, add it to the [test suite](https://www.nesdev.org/wiki/Emulator_tests), and notify emulator developers through their projects' issue trackers.

Some emulators attempt to [enhance](https://www.nesdev.org/wiki/Enhancement) the games to make them appear more appealing than they did on the original NES.

#### See also

- [Emulator tests](https://www.nesdev.org/wiki/Emulator_tests)
- [Tricky-to-emulate games](https://www.nesdev.org/wiki/Tricky-to-emulate_games)
- [Game bugs](https://www.nesdev.org/wiki/Game_bugs) - Accurate emulation should correctly reproduce known software bugs.
- [Program compatibility](https://www.nesdev.org/wiki/Program_compatibility) - Homebrew games that may suffer from compatibility problems.

#### References

1. [↑](https://www.nesdev.org/wiki/Accuracy#cite_ref-1) Measuring an arbitrary emulator's accuracy reduces to the [halting problem](https://en.wikipedia.org/wiki/Halting_problem) over [linear bounded automata](https://en.wikipedia.org/wiki/Linear_bounded_automaton), which is intractable. It'd be easier to [formally prove](https://en.wikipedia.org/wiki/Formal_verification) equivalence to the netlist of [Visual 2A03 and 2C02](https://www.nesdev.org/wiki/Visual_circuit_tutorial).

- [Topic on BBS](https://forums.nesdev.org/viewtopic.php?t=5797)
- [Different grades of accuracy on BBS](https://forums.nesdev.org/viewtopic.php?p=30784#p30784)
- [How to make a minimal test case](https://wiki.mozilla.org/QA/Minimal_Test_Cases) (focuses on HTML, but applies to any virtual machine)

<!-- /item: history__accuracy -->

## Forbidden Four

<!-- source: NESdev Wiki:Forbidden Four -->
<!-- item: history__forbidden-four -->

**分類:** 歴史・用語

### 書式

`Forbidden Four`

最終編集: 2025-11-14T08:52:03Z rev 23269。出典: https://www.nesdev.org/wiki/Forbidden_Four

### 説明

［画像: [File:ForbiddenFour.png](https://www.nesdev.org/wiki/File:ForbiddenFour.png)] Screenshot of menu

**Double Crossing: The Forbidden Four** is a multicart engine based on *The Legend of Zelda* and designed to accommodate the four hardest-to-obtain NES games in the first-generation *[Animal Crossing](https://en.wikipedia.org/wiki/Animal_Crossing_(video_game))* games.

#### Background

*Animal Crossing*, a social simulator for Nintendo GameCube, included NES consoles with built-in games as collectible furniture items. The player could play these games through *AC'*s built-in emulator. There were several ways to receive games:

- Common games
  - Buy them from Tom Nook or Redd when he has them in stock
  - Enter a "universal code" created with a code generator in Tom Nook's store
- Uncommon games
  - A neighbor announces on the bulletin board that he has buried one of these in some part of town; use a shovel, find the star mark denoting a buried item, and dig it up
  - Enter a "universal code" created with a code generator in Tom Nook's store
- Rare games*
  - Enter a code in the letter and send it to a neighbor
  - Connect a Game Boy Advance system and do a particular trading sequence on the island
  - Enter a trade code, given to a specific player name in a specific town name, in Tom Nook's store as the right player in the right town (most commonly for *[Punch-Out!!](https://www.nesdev.org/wiki/MMC2)*)
  - Enter a "universal code" created with a code generator in Tom Nook's store
- Forbidden games
  - Receive one of these games at a Nintendo trade show
  - Scan a particular e-Reader card (for Mario Bros and Ice Climber)
  - Use Action Replay to change the ID number of a furni in your inventory

The forbidden games are *Mario Bros.*, *Ice Climber*, *Super Mario Bros.*, and *The Legend of Zelda*. The code for Tom Nook's store is specifically designed to reject universal codes that refer to the ID numbers of these games. These games are also completely missing from *Dōbutsu no Mori e+*, an upgraded version of the Japanese GameCube release.<sup>[[1]](https://www.nesdev.org/wiki/Forbidden_Four#cite_note-1)</sup>

*Animal Crossing: Wild World* didn't have NES games because it was too soon after the release of Famicom Mini/Classic NES Series on GBA. Later games on Nintendo platforms (*City Folk* and *New Leaf*) didn't have NES games because they would compete with Virtual Console games from Wii Shop Channel/Nintendo eShop. *Pocket Camp* runs on hardware whose input device differs too much from that of the NES. NES furniture items would finally return (along with the addition of other Nintendo consoles) in the version 3.0 update for *New Horizons*, though playing them requires an active Nintendo Switch Online subscription.<sup>[[2]](https://www.nesdev.org/wiki/Forbidden_Four#cite_note-2)</sup>

* None of them from [the developer of *Battletoads*](https://www.nesdev.org/wiki/Rare)

#### Instructions

1. Install 7-Zip. (Windows version on 7-Zip.org; under Ubuntu, `sudo apt-get install p7zip` to add .7z support to the File Roller archive manager.)
2. Download and unpack [Forbidden Four](http://pics.pineight.com/nes/ForbiddenFour.7z).
3. Put two [NROM](https://www.nesdev.org/wiki/NROM)-128 games in [iNES](https://www.nesdev.org/wiki/INES) format named "bros.nes" and "ice.nes" (not included) in the same folder as "menu.nes".
4. Put one NROM-256 game named "smb1.nes" (not included) in the same folder.
5. (Optional) Use a nametable editor to edit the names of the games in dxinglogo.nam and use CC65 to recompile the menu binary.
6. Put The *Legend of Zelda* (or possibly other select games) named "loz.nes" in the same folder.
7. (On systems other than Windows) Recompile the ROM builder 'buildf4'.
8. Run "Build Multicart.bat", or on systems other than Windows, run tools/buildf4.

#### How it works

Forbidden Four is a multicart engine that can take any four NES ROMs that fit the following criteria:

- Any NROM-128 game, called "Bros"
- A second NROM-128 game, called "Ice"
- Any NROM-256 game, called "SMB1"
- The *Legend of Zelda*, called "LoZ", or any other 1 Mbit [SNROM](https://www.nesdev.org/wiki/MMC1) game with the same init code

Two further restrictions: The NROM code must not write to ROM $8000-$9FFF or $E000-$FFFF, as this will trigger an unexpected bankswitch on the [MMC1](https://www.nesdev.org/wiki/MMC1) and probably crash the game. The NROM-128 games also must not depend on values read from the ROM [mirror](https://www.nesdev.org/wiki/Mirroring) at $8000-$BFFF because this ROM mirror does not exist in the multicart.

This SNROM has 256 KiB of PRG ROM, 8 KiB of CHR RAM, and 8 KiB of battery-backed PRG RAM. The ROM of any MMC1 based game is divided into 16 KiB banks. There are sixteen such banks in Forbidden Four:

```
 0  LoZ PRG 0
 1  LoZ PRG 1
 2  LoZ PRG 2
 3  LoZ PRG 3
 4  LoZ PRG 4
 5  LoZ PRG 5
 6  LoZ PRG 6
 7  LoZ PRG 7
 8  SMB1 PRG 0
 9  SMB1 PRG 1
10  Bros CHR and SMB1 CHR
11  Bros PRG
12  Ice CHR and menu CHR
13  Ice PRG
14  Menu PRG
15  LoZ PRG 7 (duplicate for vectors)
```

The last bank of LoZ PRG is duplicated because the game expects to find it in both bank 7 and the MMC1's fixed bank.

The first 256 bytes of Menu contain

1. a jump table with four entries,
2. code to copy a CHR RAM loader and a jump table manager into RAM at $0300, and
3. the CHR RAM loader and jump table manager.

The four entries in the jump table specify which CHR page to load, which PRG page to load, how to set up the memory mapping and the mirroring, and where to put the program counter.

From the mapper init code of LoZ:

```
setMMC1CTRL = $FF98
setMMC1PRG = $FFAC
$FF76:A9 0F     LDA #$0F
$FF78:20 98 FF  JSR setMMC1CTRL
; Omitted code: set CHR bank to 0
$FF90:A9 07     LDA #$07
$FF92:20 AC FF  JSR setMMC1PRG
$FF95:4C 40 E4  JMP $E440
```

So in order to intercept Zelda's boot sequence, we need to change the start bank and start address to point to our boot sequence at $8020, and make sure it ends up at ctrl=$0F bank=$07 PC=$E440 by the time Zelda starts.

```
$FF91: 0E
$FF96: 20
$FF97: 80
```

This passes control to the first 256 bytes of Menu, which sets up CPU RAM and starts the menu using a mechanism similar to the jump table. This is done because the first 256 bytes of Menu are designed to run from $8000-$80FF, so that LoZ can pass control to it, while the rest of Menu runs from $C100-$FFFF, so that it can take over the vertical blank NMI for display timing.

#### Further developments

If you are building this on top of an SNROM base game other than LoZ, you will need to change the addresses a bit in buildf4.c and then use GCC to rebuild buildf4.exe. If you have a patch to buildf4.c to support hooking other 1 Mbit SNROM games' init code, [talk](https://www.nesdev.org/w/index.php?title=Talk:Forbidden_Four&action=edit&redlink=1) about it.

#### Usage in *Animal Crossing*

*AC* contains a blank NES/[Disk System](https://www.nesdev.org/wiki/Family_Computer_Disk_System) furniture item that can be obtained through rare events (or more commonly with cheats), which seemingly does not function when interacted with. However, it was discovered several years after release that it attempts to load formatted NES ROMs or [QD](https://www.nesdev.org/wiki/QD) images from the same memory card as town/save data.<sup>[[3]](https://www.nesdev.org/wiki/Forbidden_Four#cite_note-3)</sup> It is possible to encode games such as Forbidden Four into the required format, insert the data into a memory card, and have it loaded by the blank NES item in-game.<sup>[[4]](https://www.nesdev.org/wiki/Forbidden_Four#cite_note-4)</sup><sup>[[5]](https://www.nesdev.org/wiki/Forbidden_Four#cite_note-5)</sup>

The original Nintendo 64 release of *Dōbutsu no Mori* was also discovered to contain a similar feature using bankswitched controller paks (used officially for a limited giveaway of *Ice Climber*), making game injections also possible in this version.<sup>[[6]](https://www.nesdev.org/wiki/Forbidden_Four#cite_note-6)</sup>

#### External Links

- [Project thread](https://forums.nesdev.org/viewtopic.php?t=3087)

#### References

1. [↑](https://www.nesdev.org/wiki/Forbidden_Four#cite_ref-1) "[Forbidden Four](https://nookipedia.com/wiki/Forbidden_Four)" on Nookipedia
2. [↑](https://www.nesdev.org/wiki/Forbidden_Four#cite_ref-2) ["Animal Crossing: New Horizons – Nintendo Switch 2 Edition & Free Update – Announcement Trailer" by Nintendo of America](https://youtu.be/7nODHyw3lgs&t=580) (12 minutes) - "Nintendo crossover items" timestamped at 9:40.
3. [↑](https://www.nesdev.org/wiki/Forbidden_Four#cite_ref-3) "[NES (Animal Crossing)](https://nookipedia.com/wiki/Item:NES_(Animal_Crossing))" on Nookipedia
4. [↑](https://www.nesdev.org/wiki/Forbidden_Four#cite_ref-4) ["Injecting NES / Famicom Disk System Games into Animal Crossing" by Hunter R.](https://youtu.be/2w0U_evVEd4) (11 minutes)
5. [↑](https://www.nesdev.org/wiki/Forbidden_Four#cite_ref-5) ["Forbidden Four multicart & AccuracyCoin in Dōbutsu no Mori e+" by TakuikaNinja](https://youtu.be/rZZsNrOC4Bo) (7 minutes)
6. [↑](https://www.nesdev.org/wiki/Forbidden_Four#cite_ref-6) [Replicating Nintendo's Ice Climber Controller Pak for Doubutsu no Mori (N64)](https://hunter-r.com/posts/ice-climber-pak/)

<!-- /item: history__forbidden-four -->

## Glossary

<!-- source: NESdev Wiki:Glossary -->
<!-- item: history__glossary -->

**分類:** 歴史・用語

### 書式

`Glossary`

最終編集: 2025-04-13T23:54:21Z rev 22604。出典: https://www.nesdev.org/wiki/Glossary

### 説明

These terms are commonly used in technical discussions about the Nintendo Entertainment System and Nintendo Family Computer. Additional well-known computer science terms are listed at [Before the basics](https://www.nesdev.org/wiki/Before_the_basics), and terms specific to integrated circuits are at [Visual circuit tutorial#Terms](https://www.nesdev.org/wiki/Visual_circuit_tutorial#Terms).

#### 0

10NES The program running on the [CIC](https://www.nesdev.org/wiki/CIC_lockout_chip). 60-pin Referring to Famicom cassettes. The Famicom and most famiclones for the Asian market use 60-pin cassettes, which have audio passthrough and no lockout chip. 72-pin Referring to NES Game Paks. The NES and most famiclones for the North American and European markets use 72-pin Game Paks, which have expansion port passthrough and a different lockout chip for each market.

#### A

Address decoding Translation of addresses on the console's address buses into chip enables and addresses for the various ROMs and RAMs in the cartridge. In most cartridges, this involves some form of bank switching. ASIC Application specific integrated circuit. Used with mappers involving complicated logic that the IC chip is made specific to this purpose. Attribute A part of video memory that selects which part of the palette is used for a given sprite or area of the background. Attribute table The 64-byte table of background tile attributes at the end of each of the four nametables. Audio Processing Unit ([APU](https://www.nesdev.org/wiki/APU)) The hardware on the NES/Famicom that generates audio output.

#### B

Background A grid of tiles (programmed using [nametables](https://www.nesdev.org/wiki/PPU_nametables)). Backdrop Pixels which do not contain either an opaque background or opaque sprite pixel, which display either the color in entry 0 of palette RAM or the palette index inputted on the PPU's EXT pins (normally 0). Bank switching The primary function of a mapper. Because the CPU and PPU don't have enough address space to see the entire ROM at once, the ROM is conceptually divided into "pages" or "banks", where the most significant bits of the ROM address are treated as a page number. The CPU writes a page number to the mapper's port, and the mapper puts this number on the most significant bits of the ROM address to make the selected page visible to the rest of the system. More advanced mappers have "fine-grained bank switching", which makes separate banks available in separate windows of the address space. Battery RAM RAM made nonvolatile by the addition of a battery backup circuit. This is used to let the player save progress in games with more than one chapter. Almost all battery RAM in NES games is PRG RAM; a couple games on very uncommon mappers have battery-backed CHR RAM.

#### C

Camera Abstraction for the part of a world that is displayed on the screen. The illusion of a moving camera is created by scrolling the background and moving all the sprites at once. Cassette Japanese term for "cartridge" that corresponds to the term "Game Pak" used in other markets. Philips [Compact Cassette](https://en.wikipedia.org/wiki/Compact_Cassette), the magnetic tape storage medium for the [Famicom Data Recorder](https://en.wikipedia.org/wiki/Famicom_Data_Recorder) and for homemade mix tapes of NES game background music. cel a frame of animation CGRAM (Color Generator RAM) Used by Nintendo to mean Palette RAM. CHR (character) Another word for pattern tables, after the traditional name [character generator](https://en.wikipedia.org/wiki/character_generator) for a tiled background plane. CHR RAM An SRAM on the cartridge, usually 8192 bytes, normally mapped at $0000-$1FFF and holding pattern tables. CHR ROM ROM in the cartridge which is connected to the PPU, normally mapped at $0000-$1FFF and holding pattern tables. CIC (Checking Integrated Circuit) Nintendo's term for what the public knows better as the lockout chip. CIC clone A microcontroller generating the same pseudorandom stream as the authentic CIC. Examples include Tengen's Rabbit and Kevin Horton's CIClone. CIC stun Freezing the CIC by using a charge pump to pulse negative voltage on the data pins. CIRAM (Console-Internal RAM) A 2 KiB SRAM in the NES, normally mapped at $2000-$3FFF on the PPU bus and used to hold nametables and attribute tables. The cartridge controls where and even if this is mapped. CIRAM may have originally stood for Character-Internal RAM, but this is rarely mapped in the pattern table region. CL Used on PCBs to refer to solder jumpers that are connected by default and must be cut to disconnect them. Collision The coincidence or overlapping of two "objects" which may be made of background tiles, one or more sprites, or a combination of these. Collision detection is done by the software since the Famicom/NES hardware has no collision detection circuitry. Control Deck The console itself, into which the Game Pak is inserted and to which the controllers and outputs are connected.

#### D

Dendy A brand name of clone Famicom consoles from Russia that use PAL signals but using timings to allow NTSC games to run. Discrete logic Mapper logic involving standard digital logic ICs such as 74xx series. Display list A set of data to be copied to video memory. On the NES, it is usual to prepare display lists for sprites and the background during draw time and copy them to video memory during vertical blank. DRAM Dynamic random access memory, or memory that needs to be periodically refreshed. Draw time Time outside vertical blanking, when the PPU is busy drawing the picture. Duty cycle The fraction of a cycle a signal stays high. For example, most input clock signals have a duty cycle of 50%. The [pulse channels](https://www.nesdev.org/wiki/APU_Pulse) in the APU have a variable duty cycle.

#### E

Expansion audio Extra audio in the cartridge in several titles, used in Famicom only, not in NES.

#### F

Famiclone A third-party clone of the Famicom and/or NES hardware. A few units have swapped [APU duty cycles](https://www.nesdev.org/wiki/APU_Pulse), as 12.5, 50, 25 and 25 negated instead. Family Computer, Famicom, FC A video game console released by Nintendo in 1983 that would later be redesigned and rebranded as the Nintendo Entertainment System, or NES. There are a few key [differences](https://www.nesdev.org/wiki/Family_Computer#Differences_from_the_NES) between the two consoles. Fixed bank A window of address space that always points to the same bank, or the bank that appears in this window. Because a fixed bank is unaffected by bank switching. Often used to store interrupt handlers, code that accesses large amounts of data spread across several banks, or anything else that must always be available. Several mappers fix the last bank of the PRG ROM at $C000-$FFFF or $E000-$FFFF. Mappers that use outer bank switching will have a separate fixed bank for each outer bank. Flip Reflection of an image. For example, a "vertical flip" turns an M into a W as the pixels move vertically across a horizontal axis. Forced blanking Turning off the rendering circuitry by writing zero to [$2001](https://www.nesdev.org/wiki/PPU_registers). When bits 4 and 3 of this port are both clear (`xxx00xxx`), the CPU can access VRAM through the PPU ports outside the vertical blanking period. Front-loader NES-001, the original version of the 72-pin NES. It uses a pseudo-ZIF socket for Game Paks. Four screen A mapping of cartridge memory to the PPU bus that expands the memory available for nametables to 4K, thus allowing four distinct nametables.

#### G

[Game Genie](https://www.nesdev.org/wiki/Game_Genie) A lock-on unit developed by Codemasters and distributed by Galoob that patches NES games with user-entered single-byte changes. Game Pak A cartridge for a Nintendo console. It contains ROMs, mappers, and possibly other circuitry. [Golf](https://en.wikipedia.org/wiki/Code_golf) Aggressive micro-optimization of a program for speed or size, often as a friendly competition to produce the fastest or smallest version of a particular routine. Compare the concept of "frame wars" in the tool-assisted speedrun community. In practice, [golf is far less necessary](https://en.wikipedia.org/wiki/Premature_optimization) on the NES than on the Atari 2600 except in a few cases. These include squeezing 17K of code into 16K for an [NROM](https://www.nesdev.org/wiki/NROM)-128 release, squeezing a routine into a ROM hack of an already tightly packed game such as *Super Mario Bros.*, getting a routine to finish in one frame or one vertical blank, or producing a code library used by other programs that have a similar reason to be space or time efficient.

#### I

IRQ (Interrupt Request) A maskable hardware interrupt. Used most often by external hardware to do split-screen scrolling or to trigger events (like disk-loading on the Famicom Disk System or ending a game on the NES-EVENT boards).

#### L

Left pattern table The pattern table at PPU $0000-$0FFF. So-called due to display conventions in debugging emulators. Lock-on Referring to a cartridge with two connectors: one to connect to the console and another to connect to another cartridge to use its CIC and/or to modify its program. Lockout chip Nintendo's scheme used in the front-loading NES to block the use of infringing copies of its games and to reassure retailers that the NES wouldn't have the flood of low-quality games seen on second-generation consoles. Nintendo was successfully sued in antitrust court over this and other practices. It consists of two 4-bit CIC microcontrollers, one in the Control Deck and one in each Game Pak, passing a stream of pseudorandom numbers back and forth. Lockout defeat Various ways of getting a program to run without an authentic CIC. These include CIC clone and CIC stun.

#### M

[Mapper](https://www.nesdev.org/wiki/Mapper) Circuitry on the Game Pak to perform address decoding and counting. Mapper hack A patch to a ROM that uses one mapper to make it work with a different kind of mapper. Memory Management Controller (MMC) Name for ASIC mappers made by Nintendo. Metatile A block of tile numbers written to the background as a unit. These blocks, often 2x2 tiles (16x16 pixels) in size, are common building blocks for area maps in NES games. [Mirroring](https://www.nesdev.org/wiki/Mirroring) Presence of one memory area at more than one place in the memory map. In the PPU memory, mirroring is used in the nametables to repeat the screen horizontally or vertically, thus the distinguishing terms "horizontal mirroring" and "vertical mirroring" are used. [Multicart](https://www.nesdev.org/wiki/Multicart) A cartridge containing several otherwise unrelated programs.

#### N

[Nametable](https://www.nesdev.org/wiki/PPU_nametables) Any of four areas in VRAM (PPU addresses $2000-$23FF, $2400-$27FF, $2800-$2BFF, $2C00-$2FFF) specifying which tiles to display at which places in the background. Each is 32 by 30 tiles and ends with an attribute table. Nintendo Entertainment System, NES A video game console released by Nintendo in 1985 that was redesigned and rebranded from the Family Computer (Famicom). NMI Non-maskable interrupt. Used in NES/Famicom for vertical blank.

#### O

[Object Attribute Memory (OAM)](https://www.nesdev.org/wiki/PPU_OAM) A 256-byte DRAM inside the PPU holding the sprite display list. [Open bus](https://www.nesdev.org/wiki/Open_bus_behavior) A data bus that repeats the last read value when no memory or I/O circuit responds to a particular address. Outer bank A large bank that encompasses a complete set of smaller banks. A mapper supporting an outer bank has one set of ports for "normal" bank switching and a second set of ports that switches higher address lines to make completely separate programs appear. It usually even switches otherwise fixed banks. Used most commonly in multicarts.

#### P

Palette A color lookup table. Palette RAM A 28-entry RAM inside the PPU specifying the colors used by the eight 4-color palettes. Pattern table Two 4096 byte areas of video memory, mapped at PPU $0000-$0FFF and $1000-$1FFF. Each contains 256 tiles. Picture Processing Unit ([PPU](https://www.nesdev.org/wiki/PPU)) It generates the video signal. Piggyback Synonym for lock-on used by [Home Entertainment Suppliers (HES)](http://www.consoledatabase.com/companies-organisations/hes/). Port An address mapped to input or output instead of ROM or RAM. PRG (program) Memory in the cartridge on the CPU bus. PRG RAM RAM in the cartridge on the CPU bus, in contrast to the internal RAM at $0000-$07FF which is usually called main RAM, system RAM, or just RAM. With few exceptions, PRG RAM is located at $6000-$7FFF and decoded with the equivalent of [a circuit like this](https://www.nesdev.org/wiki/PRG_RAM_circuit) inside the mapper. PRG ROM ROM on the CPU's bus, containing a program to be executed and data for the program to use. In games using CHR RAM, it may also contain data to be copied to CHR RAM. Priority Which graphics appear in front of other graphics. In general, sprites earlier in OAM appear in front of later sprites, and a sprite may appear in front of or behind the background. Proportional font A font whose glyphs (character pictures) have different widths. These can fit more text onto the screen than the more common monospace (fixed-width) fonts but are rarely used on NES because of the processing overhead involved with drawing each line of text.

#### R

Raster A horizontal line of the output picture. (Also: scanline) Ratchet scrolling Scrolling that is only allowed by the game engine to occur in one direction. *Super Mario Bros.* is a famous example of this. Rendering The video memory access and processing done by the PPU to produce a video signal. Rendering is enabled through bits 3 and 4 of $2001; disabling it is called forced blanking. Rendering is in progress if it is enabled and the PPU is not in vertical blanking. Right pattern table The pattern table at PPU $1000-$1FFF. So-called due to display conventions in debugging emulators.

#### S

Scanline A horizontal line of the output picture. (Also: raster) [Scrolling](https://www.nesdev.org/wiki/PPU_scrolling) Movement of the visible portion of a background. SL Used on PCBs to refer to solder jumpers that are not connected by default and must be soldered to connect them. Sliver An 8x1-pixel section of a tile. The PPU operates by fetching 2-byte slivers from pattern tables and passing them through shift registers. [Spin](https://en.wikipedia.org/wiki/Busy_waiting) To repeatedly read a particular address in a loop until its value changes. A program can spin on an input port or on a RAM address that is modified by an interrupt handler. Sprite An entry of 4 bytes in OAM, controlling a small block of 8x8 pixels that can be moved around on the screen. It has X and Y coordinates, a tile index into one of the pattern tables, vertical and horizontal flip switches, and priority. Sprite 0 hit A PPU feature that performs pixel-perfect collision detection between sprite 0 and the background. When a non-transparent pixel of the first sprite in OAM overlaps a non-transparent pixel of the background, bit 6 ($40) of PPU register $2002 is set to 1. This is commonly used to provide timing for split-screen scrolling when the cartridge doesn't have some kind of IRQ. Sprite limit The PPU cannot render more than eight sprite slivers on one scanline. Sprites beyond the eighth will drop out. SRAM [Static random access memory](https://en.wikipedia.org/wiki/Static_random_access_memory) is memory made with latches, which does not need to be refreshed but takes four to six times as much die space as DRAM. PRG RAM and CHR RAM are generally SRAM. Occasionally, it stands for "save RAM", which means the same as battery RAM. [Stack](https://www.nesdev.org/wiki/Stack) An area of memory used to store values in last-in, first-out (LIFO) manner, especially the area at $0100-$01FF used to store return addresses when a subroutine is called. Strobe A signal that defines sampling points for another signal. Think of a strobe light that captures the state of whatever it's shining on when it's on to get the analogy.

#### T

Tile An 8x8 pixel piece of graphics. Tile data on the NES has 2 bits per pixel, and each pixel in a tile can have one of three colors or transparency. Top-loader NES-101, a 72-pin console released during the end of the NES's commercial era that takes cartridges in the top, like most other consoles. It has no lockout chip. Trainer In video games, a [trainer](https://en.wikipedia.org/wiki/Trainer_(games)) is a patch to add a cheat menu. In [iNES](https://www.nesdev.org/wiki/INES), a "trainer" is an extra 512-byte segment of PRG ROM that can be used by a ROM image that has had a trainer added but is more commonly used by support routines used by mapper hacks for obsolete floppy-disk-based copiers. Transparent In the case of overlapping graphics, a transparent pixel means that pixels from the graphics behind this graphic show through.

#### U

Unlicensed Referring to video games for the NES published outside of a contract with Nintendo. Most of these use a lockout defeat; a few use lock-on.

#### V

Variable-width font (VWF) Synonym for proportional font. Vector One of three addresses at the end of the [CPU memory map](https://www.nesdev.org/wiki/CPU_memory_map), telling the CPU where to start executing instructions after an [interrupt](https://www.nesdev.org/wiki/CPU_interrupts) is asserted. Vertical blank The interval between video frames. VRAM Video RAM. This is a generic term for the PPU bus which encompasses memory for pattern tables, nametables, attributes tables, and palettes.

#### W

Window A set of contiguous CPU or PPU addresses mapped to a particular bank of memory. Work RAM, WRAM See PRG RAM.

#### Z

[Zapper](https://www.nesdev.org/wiki/Zapper) The [light gun](https://en.wikipedia.org/wiki/light_gun) for NES.

<!-- /item: history__glossary -->

## Myths

<!-- source: NESdev Wiki:Myths -->
<!-- item: history__myths -->

**分類:** 歴史・用語

### 書式

`Myths`

最終編集: 2025-09-25T23:26:59Z rev 23006。出典: https://www.nesdev.org/wiki/Myths

### 説明

This page documents some **myths** about the NES hardware that originate in obsolete documents and emulators.

#### NTSC picture height

**Myth:** The NTSC NES picture is only 224 pixels tall. (Seen in [nesfreq.txt](http://nesdev.org/nesfreq.txt), [a post by chaotic_thought on ngemu.com](http://ngemu.com/threads/true-resolution-of-psx-320x224.59392/#post-826552), and elsewhere)

**Fact:** The NTSC NES picture is 242 pixels tall: 240 lines of picture and 2 lines of vertical border. The PPU fetches and generates a signal for all 240 lines, even if TVs [cut off the edges](https://www.nesdev.org/wiki/Overscan).

Ideally, NES games place nametable [mirroring](https://www.nesdev.org/wiki/Mirroring) glitches in the overscan, and some emulators simulate overscan in order to hide these glitches. For example, PocketNES for Game Boy Advance hides the top 16 pixels, the bottom 11, and 8 on the left and right sides. The Mega Man Anniversary Collection (GameCube/XBOX/PS2) likewise hides the top/bottom 8 lines, plus an extra left/right clipping to hide the attribute color glitch on scrolling. Also, the Wii Virtual Console (NES) does not display the top and bottom 8 lines.

#### Scrolling registers

**Myth:** Usage of the [PPUADDR](https://www.nesdev.org/wiki/PPU_registers) ($2006) register is needed to scroll. (Seen in [Nestech.txt section 10: Programming the NES](https://www.nesdev.org/wiki/Nestech.txt#Programming_the_NES))

**Fact:** The proper way to [set the scroll position](https://www.nesdev.org/wiki/PPU_scrolling) is to write the upper bits of the X and Y coordinates to [PPUCTRL](https://www.nesdev.org/wiki/PPU_registers) ($2000), and then bits 0-7 of the X and Y coordinates to [PPUSCROLL](https://www.nesdev.org/wiki/PPU_registers) ($2005). The NES will update the VRAM address register near the end of the pre-render scanline (261 on NTSC, 311 on PAL).

PPUADDR ($2006) is needed to scroll only when changing the vertical part of the scroll position during rendering time. This could happen if rendering is turned on late to free up more VRAM update time, or the screen is split.

*Super Mario Bros.* appears to zero out PPUADDR after writing a buffer to PPUDATA, but this was later discovered to be a workaround for a rare [palette corruption](https://www.nesdev.org/wiki/PPU_registers#Palette_corruption) bug instead.

#### Mappers

##### MMC4

**Myth:** The [MMC4](https://www.nesdev.org/wiki/MMC4) is used in the Japanese version of *Mike Tyson's Punch-Out!!* (source: [Nintendo Entertainment System Documentation v0.40 by Y0SHi](https://gamefaqs.gamespot.com/nes/916386-nes/faqs/2949))

**Fact:** The MMC4 is used only in three Japan-only games published by Nintendo in the *Famicom Wars* and *Fire Emblem* series. Known Japanese versions of *Mike Tyson's Punch-Out!!* use the same [MMC2](https://www.nesdev.org/wiki/MMC2) as their American and PAL counterparts.

##### MMC5

**Myth:** The [MMC5](https://www.nesdev.org/wiki/MMC5) supports [memory for 4-screen nametables](https://www.nesdev.org/wiki/Mirroring#4-Screen) (source: [Nintendo Entertainment System Documentation v0.40 by Y0SHi](https://gamefaqs.gamespot.com/nes/916386-nes/faqs/2949))

**Fact:** MMC5 uses the 2 KiB of RAM in the Control Deck for two nametables. It has its own 1 KiB ExRAM, and one of the four possible modes for ExRAM uses it as a third nametable. It also supports fill mode, a fourth limited-function nametable filled with 960 copies of a single tile number. So in total, while the MMC5 supports four different modes for each nametable, it does not support memory for the sort of 4-screen nametables seen in *Napoleon Senki* and *Gauntlet*.

##### VRC6

**Myth:** The VRC6 is a very complex mapper even superior to the MMC5.

**Fact:** The [VRC6](https://www.nesdev.org/wiki/VRC6) is a decent mapper able to do standard PRG and CHR bankswitching, a CPU cycle counter, and 3 extra sound channels. The [MMC5](https://www.nesdev.org/wiki/MMC5) has extended video possibilities, a true scanline counter, and countless features that the VRC6 lacks, but only has 2 extra sound channels. Rumor has been made that the VRC6 was superior to the MMC5 because the MMC5 *Castlevania III: Dracula's Curse* was censored, and (like other 72-pin games) didn't use extra sound. But in fact, *Castlevania III* doesn't even come close to using all MMC5 capabilities, and it likely used MMC5 because it supported the VRC6's PRG ROM and CHR ROM bankswitching modes and was cheaper than Konami getting the VRC6 approved through Nintendo of America and Nintendo of Europe.

#### Largest game

**Myth:** *Dragon Quest/Warrior IV* (DQ4) is the largest NES game, having 1 MiB (1,048,576 bytes) of ROM. (Source: [NES Technical/Emulation/Development FAQ version 1.4](http://nesdev.org/NESTechFAQ.htm#biggestgame) via [Reddit](https://www.reddit.com/r/todayilearned/comments/2qdz5q/til_the_biggest_offical_nes_game_ever_made_was/))

**Fact:** Both the Japanese *Dragon Quest IV* and the American *Dragon Warrior IV* releases use [SUROM](https://www.nesdev.org/wiki/MMC1), as pictured at [NesCartDB's entry for *Dragon Warrior IV*](http://bootgod.dyndns.org:7777/profile.php?id=1276). They use 512 KiB PRG ROM and 8 KiB CHR RAM, which is not larger than quite a few other licensed games. This rumor was due to a 1MiB overdump of *Dragon Quest IV* floating around.

Games larger than *Dragon Quest IV* include the following:

- The largest licensed Famicom game is *Metal Slader Glory* (512 KiB PRG + 512 KiB CHR + [MMC5](https://www.nesdev.org/wiki/MMC5)).
- The largest licensed NES game is *Kirby's Adventure* (512 KiB PRG + 256 KiB CHR + [MMC3](https://www.nesdev.org/wiki/MMC3)).
- The largest unlicensed non-pirate NES game from the original era is *Action 52* (1,536 KiB PRG + 512 KiB CHR + [custom mapper](https://www.nesdev.org/wiki/INES_Mapper_228)).
- The largest unlicensed non-pirate NES production from the modern era is *A Winner Is You* (64 MiB), which is a music cartridge and not a game.
- One large "Hong Kong Original" port is *[Final Fantasy VII](https://en.wikipedia.org/wiki/Final_Fantasy_VII_(NES_video_game))* (2 MiB PRG + CHR RAM).
- Some pirate multicarts are 4 MiB or larger.

The largest games cannot be represented in the the original [iNES](https://www.nesdev.org/wiki/INES) format, which has a practical limit of 2 MiB PRG ROM and 1 MiB CHR ROM. [NES 2.0](https://www.nesdev.org/wiki/NES_2.0) should be used instead.

#### Old programs

**Myth:** If a binary file has a .nes file extension, it will work as intended on an NES, and emulators should be tweaked to match how it is supposed to work.

**Fact:** No, especially older NES programs tend to have been tested only on bad emulators. Emulators should match the behavior of an NES or at least that of an accurate emulator. Dirty iNES headers might break it.

A lot of emulators, especially prior to about 2005, were based on incomplete knowledge of how the NES works. Some old demos expect all internal memory ($0000-$07FF) to be $00. Since then, public knowledge of the [quirks of the NES hardware behavior](https://www.nesdev.org/wiki/Errata) has grown, and emulators such as Mesen and Nintendulator more faithfully reproduce the misbehaviors in sloppy or [cargo-cult-programmed](https://en.wikipedia.org/wiki/Cargo_cult_programming) code. See [Program Compatibility](https://www.nesdev.org/wiki/Program_compatibility) for a list of homebrew known to have problems on an NES.

#### Old tutorials

**Myth:** [GBAGuy's NES tutorial](http://patater.com/gbaguy/nesasm.htm) is worth following.

**Fact:** Old tutorials like these are full of cargo-cult programming because the authors apparently didn't fully understand the hardware. For example, this tutorial in particular treats the [OAM address](https://www.nesdev.org/wiki/PPU_registers) register as 16-bit (just like [PPUADDR](https://www.nesdev.org/wiki/PPU_registers)) and attempts to initialize variables in [system RAM](https://en.wikipedia.org/wiki/.bss) using .db statements - a lot of the programs don't even work on a NES. [NES 101](http://nesdev.org/NES101.zip) and [Nerdy Nights](https://nerdy-nights.nes.science) are considered better. Even the webmaster of Patater.com now recommends Nerdy Nights.

#### PPU details

**Myth:** [OAMADDR](https://www.nesdev.org/wiki/PPU_registers) ($2003) must be cleared on VBlank ending.

**Fact:** The PPU itself sets the sprite address to zero at the end of VBlank, but due to a design flaw it can result in minor sprite RAM corruption if it was nonzero beforehand - in particular, it can cause values from one 8-byte "page" of sprite RAM to leak into another due to its lack of proper memory refreshing. Some Chinese games actually rely on this behavior and will lock up otherwise.

**Myth:** "There is 16k of internal VRAM" (source [Nestech.txt 0.40 by Y0shi](https://www.gamefaqs.com/nes/916386-nes/faqs/2949))

**Fact:** The PPU has an address range of 14 bits addressing 16 KiB, but there's only 2 KiB of internal VRAM, typically used for nametables. This was corrected to "16 kbits" in later editions of [Nestech.txt](https://www.nesdev.org/wiki/Nestech.txt).

#### Color emphasis

**Myth:** Enabling more than one [color emphasis](https://www.nesdev.org/wiki/Colour_emphasis) bit at once will damage the PPU, or at least cause the TV to lose sync. (Source: [Nintendo Entertainment System Architecture](http://fms.komkon.org/EMUL8/NES.html) by Marat)

**Fact:** Enabling multiple color emphasis bits is perfectly safe - in fact, [some licensed games](https://www.nesdev.org/wiki/Colour-emphasis_games) including *Felix the Cat* and *Just Breed* enable all of them simultaneously to dim the screen. On the other hand, enabling all emphasis bits results in an unreadable white screen on an RGB PPU, such as that in the Famicom Titler or the [Sharp C1](https://www.nesdev.org/wiki/Sharp_C1) (Famicom TV). Worse, setting the PPU into *slave* mode (by setting the *master/slave* bit in [PPUCTRL](https://www.nesdev.org/wiki/PPU_registers)) is theoretically capable of causing actual damage, as it results in high current draw from the EXT pins (due to them trying to output +5V despite being wired to GND).

<!-- /item: history__myths -->

## Nestech.txt errata

<!-- source: NESdev Wiki:Nestech.txt errata -->
<!-- item: history__nestech-txt-errata -->

**分類:** 歴史・用語

### 書式

`Nestech.txt errata`

最終編集: 2019-07-15T12:22:42Z rev 9344。出典: https://www.nesdev.org/wiki/Nestech.txt_errata

### 説明

*This document is of historical interest. For the latest community version, see [Nestech.txt](https://www.nesdev.org/wiki/Nestech.txt).*

**Nintendo Entertainment System Documentation**, sometimes referred to as **nestech.txt** after its filename, is a document written in October 1999 by [koitsu/Jeremy Chadwick](https://www.nesdev.org/wiki/User:Koitsu) that synthesized the public knowledge about the NES hardware at the time it was written. Much of it is still believed accurate; some isn't. This document explains how the public's understanding of NES hardware changed between the publication of version 2.00 of nestech.txt and the wiki.nesdev.org era. It was used to produce an updated revision of [nestech.txt](https://www.nesdev.org/wiki/Nestech.txt) that incorporates new discoveries.

#### Introduction

A. Disclaimer Implies that Nintendo was still offering NES development tools in the Nintendo 64 era. E. "Thank You"s People listed here who are active in the NES scene as of 2015 include at least Kevtris, Loopy and Memblers.

#### Acronymns

[sic]

pAPU "There is no physical IC for audio processing nor generation" may mislead. True, the APU is not a discrete component, but it's certainly physical, taking up roughly half the CPU die. SPR-RAM "OAM" (object attribute memory) is more common nowadays. SRAM Used to mean "save RAM", but means "static RAM" on NESdev Wiki. Going forward, the term "battery RAM" should be unambiguous. Dandy Misspelling of Dendy, a PAL famiclone distributed by Steepler that uses a [long post-render period](https://www.nesdev.org/wiki/Cycle_reference_chart#Clock_rates) to improve Famicom game compatibility.

#### CPU

A. General Information The PAL CPU clock frequency is that of the Dendy, which uses a /15 divider. The PAL NES CPU is 6.25% slower because of its /16 divider.

#### PPU

B. Memory Map The size of Name Tables in the RAM Memory Map is given as $800, which is enough for two. Some carts have one, three, or four; see [Mirroring](https://www.nesdev.org/wiki/Mirroring). The following Programmer Memory Map is correct. F. Palettes The "lookup table" interpretation is valid for RGB PPUs (2C03-2C05), but the underlying relationship with composite and YUV used by the 2C02 and 2C07 wasn't confirmed until later. G. Name Table Mirroring The explanation of horizontal mirroring doesn't distinguish addresses in nametable memory ($000-$7FF) from where they are mapped in ($2000-$23FF and $2800-$2BFF). It could be misinterpreted as implying $2400 as the second nametable, which is correct for vertical arrangement on the Super NES and Game Boy Advance but not on the NES. H. Palette Mirroring $3F00 defines background color only when rendering is on or the current VRAM address is outside $3F00-$3FFF. If rendering is off, and the VRAM address points into the palette, the color at the current VRAM address is used as the background color. Ignoring this can cause rainbow glitches during updates. I. Background Scrolling The example uses "A" and "B" in a screen-aligned, and the implicit "arrangement" naming convention isn't clearly distinguished from the "mirroring" convention used later on. The position of nametables #2 and #3 ($2800 and $2C00) above nametables #0 and #1 ($2000 and $2400) is equally valid but not common outside this document. The reason for "negative" values (later) isn't explained. J. Screen and Sprite Layering The diagram implies the naive understanding of [PPU sprite priority](https://www.nesdev.org/wiki/PPU_sprite_priority), not the more nuanced understanding needed to get occlusion working in *Super Mario Bros. 3* and *RHDE*. K. Sprites and SPR-RAM The fact that OAM "will gradually degrade" was discovered early on, but we didn't know how rapid this was. It was discovered to be so fast that the PAL NES PPU enters a refresh pattern after the first 20 lines of vblank just to keep it from decaying. L. Sprite #0 Hit Flag The failure to detect at X=255 isn't mentioned. M. Horizontal and Vertical Blanking The diagram implies that the NTSC PPU generates a 263-line signal with 3 lines of post-render, 20 lines of vblank, and zero pre-render. (The correct values are 1, 20, and 1.) Nor is the 341-dot length of most scanlines mentioned. N. $2005/2006 Magic This section cites Loopy's "[The skinny on NES scrolling](https://www.nesdev.org/wiki/PPU_scrolling)", which dates nestech.txt after "Skinny". O. PPU Quirks It mentions the 1-byte lag and the lack thereof in palette memory, but it doesn't mention how bits 3-0 read back when grayscale mode ($2001 bit 0) is on.

#### pAPU

To be written. This dates nestech.txt before Brad Taylor's APU document. Frustration with lack of APU documentation was one of the things that drove [Tepples](https://www.nesdev.org/wiki/User:Tepples) toward the GBA scene for several years, another being the lack of any way to run homebrew on an NES without [modding donors](https://www.nesdev.org/wiki/Mask_ROM_pinout#Converting_a_donor_board).

#### Joypads, paddles, expansion ports

A. General Information "Signature" applies only to the Four Score and Satellite accessories. Its mention outside that context is misleading. In addition, first-party and most licensed third-party controllers do not return 0 after the report; they return 1. (The third-party U-Force controller does return 0.) D. Paddles The description of D1 of $4016 and D1 of $4017 is for the Famicom version of the [Arkanoid controller](https://www.nesdev.org/wiki/Arkanoid_controller). The NES version uses D3 and D4 of $4017 instead. H. Expansion ports Holding the strobe output ($4016 bit 0) high doesn't allow "communicating with the expansion port." Some specialized controllers, such as the Power Glove, use the strobe for outgoing serial communication, but not nearly in the manner described here.

#### Memory Mapping Hardware

This section cites FireBug's mappers.nfo, which dates nestech.txt after mappers.nfo.

#### Registers

$2000 D6: PPU Master/Slave Selection Not "unused". The "slave mode" ($2000 bit 6 = 1) enables output of bits 3-0 of the current color on four PPU pins, which later NES RGB mods use. The "master mode" ($2000 bit 6 = 0) uses these pins as an input. $2001 D7-D5: Full Background Colour (when D0 == 1) This only applies "Colour Intensity" to the grayscaled output. And plenty of games "use more than one type". $2001 D0 Display Type It doesn't specify how the monochrome display is achieved, which is by ANDing all values read from the palette with $30. $2002 D5: Scanline Sprite Count Implies that the bit turns off once [PPU sprite evaluation](https://www.nesdev.org/wiki/PPU_sprite_evaluation) no longer finds 8 sprites on the "current scanline". It actually turns off at the end of vblank. Nor does it mention the pathological diagonal fetch pattern, which was discovered later. $2002 D4: VRAM Write Flag Does not exist on the NES. May have been a misinterpretation of open bus behavior. $2003 | SPR-RAM Address Register (W) Does not mention glitches in the OAM DRAM controller that corrupt OAM when this is written. $4015, $4017 [APU Frame Counter](https://www.nesdev.org/wiki/APU_Frame_Counter) was not understood, and it was confused with the Vertical Clock Signal coming from the PPU.

#### File Formats

A. iNES Format Describes the iNES 0.7 variant of the [.NES format](https://www.nesdev.org/wiki/INES), without the Vs. bit, PRG RAM size, or TV system bytes.

#### Programming the NES

C. PPU Notes The vblank wait that it recommends (spinning on $2002) is affected by a race condition. It's useful [during power-up](https://www.nesdev.org/wiki/PPU_power_up_state), but afterward an [NMI](https://www.nesdev.org/wiki/NMI) handler should be used. (It doesn't mention power-up restrictions at all.) And you don't have to "clear the internal VRAM address via $2006", which appears to be a misguided attempt to set the scroll. True, licensed games do this, but just because licensed games do something doesn't mean you have to [join the same cargo cult](https://en.wikipedia.org/wiki/Cargo_cult_programming) with your own original programs. Licensed programmers didn't have perfect docs either. Make sure to finish your VRAM update code and [set the scroll position](https://www.nesdev.org/wiki/PPU_scrolling#The_common_case) before the end of vertical blanking, and it'll be fine.

#### Emulation

A. General Information Open bus section contradicts itself. Reads from a nonexistent SRAM are said to "return data previously left on the bus", but emulators are advised to "return 0" instead. Returning 0 breaks [tricky games](https://www.nesdev.org/wiki/Tricky-to-emulate_games) that (intentionally or unintentionally) rely on values read from open bus, such as *Low G Man* and *Earthworm Jim 2*. And the initial state of internal RAM at cold boot isn't all zeroes. B. CPU Notes The 6502 core is correctly identified as the NMOS version. But the [CPU unofficial opcodes](https://www.nesdev.org/wiki/CPU_unofficial_opcodes) are called "bad", and it recommends that emulators "ignore" them. Treating all of them as synonymous with $EA (1 byte NOP) breaks a few later licensed games.

#### Reference Material

Full of broken links, which we can forgive.

- [Nintendo Entertainment System documentation](https://nesdev.org/ndox200.zip)

<!-- /item: history__nestech-txt-errata -->

## Patents

<!-- source: NESdev Wiki:Patents -->
<!-- item: history__patents -->

**分類:** 歴史・用語

### 書式

`Patents`

最終編集: 2026-07-29T17:13:11Z rev 24056。出典: https://www.nesdev.org/wiki/Patents

### 説明

| Patent No. | Title | Inventor | Asignee | Filing date | Issue date | Notes |
|---|---|---|---|---|---|---|
| [4665453](https://patents.google.com/patent/US4665453A/) | Floppy disc recording and/or reproducing apparatus | Makoto Mikamoto et al | Mitsumi Electric Co., Ltd. | 1984-04-25 | 1987-05-12 | [Quick Disk](https://www.nesdev.org/wiki/QD) & drive mechanism |
| [4745478](https://patents.google.com/patent/US4745478A) | RF switch | Katsuya Nakagawa et al | Nintendo Co., Ltd. | 1985-08-01 | 1988-05-17 | RF switch |
| [4687200](https://patents.google.com/patent/US4687200A) | Multi-directional switch | Ichiro Shirai | Nintendo Co., Ltd. | 1985-08-09 | 1987-08-18 | D-Pad, first used in *Donkey Kong* (Game & Watch) |
| [D294020](https://patents.google.com/patent/USD294020S) | Cartridge for game machine | Masayuki Yukawa | Nintendo Co., Ltd. | 1985-10-07 | 1988-02-02 | NES cartridge design |
| [D296347](https://patents.google.com/patent/USD296347S) | Game robot | Makoto Kanoh | Nintendo Co., Ltd. | 1985-11-04 | 1988-06-21 | [R.O.B.](https://www.nesdev.org/wiki/R.O.B.) design |
| [D299726](https://patents.google.com/patent/USD299726S) | Video game control unit | Masayuki Yukawa | Nintendo Co., Ltd. | 1985-11-04 | 1989-02-07 | NES-001 (frontloader) design |
| [4799635](https://patents.google.com/patent/US4799635A) | System for determining authenticity of an external memory used in an information processing apparatus | Katsuya Nakagawa | Nintendo Co., Ltd. | 1985-12-23 | 1989-01-24 | NES w/ [CIC](https://www.nesdev.org/wiki/CIC_lockout_chip), also describes usage with the [FDS](https://www.nesdev.org/wiki/Family_Computer_Disk_System) |
| [4729563](https://patents.google.com/patent/US4729563A) | Robot-like game apparatus | Gunpei Yokoi | Nintendo Co., Ltd. | 1985-12-24 | 1988-03-08 | [R.O.B.](https://www.nesdev.org/wiki/R.O.B.) |
| [4860128](https://patents.google.com/patent/US4860128A) | Recordable data device having identification symbols formed thereon and cooperating data processing system having registering symbols | Katsuya Nakagawa | Nintendo Co., Ltd. | 1986-04-24 | 1989-08-22 | [FDS](https://www.nesdev.org/wiki/Family_Computer_Disk_System) diskette |
| [4783812](https://patents.google.com/patent/US4783812A) | Electronic sound synthesizer | Yukio Kaneoka | Nintendo Co., Ltd. | 1986-08-05 | 1988-11-08 | [FDS audio](https://www.nesdev.org/wiki/FDS_audio) |
| [4763300](https://patents.google.com/patent/US4763300A) | Front loading apparatus for a memory cartridge utilized for a data processing machine | Masayuki Yukawa | Nintendo Co., Ltd. | 1986-08-27 | 1988-08-09 | Cartridge front-loading |
| [D292399](https://patents.google.com/patent/USD292399S) | Cartridge for game machine | Masayuki Yukawa | Nintendo Co., Ltd. | 1986-10-27 | 1987-10-20 | Alternate NES cartridge design |
| [D308197](https://patents.google.com/patent/USD308197S) | Adaptor for a game machine cartridge | Yoshihiro Inoue | Nintendo Co., Ltd. | 1987-01-09 | 1990-05-29 | Famicom-to-NES cartridge adaptor design |
| [4824106](https://patents.google.com/patent/US4824106A) | T.V. game system having reduced memory needs | Hiroo Ueda et al | Ricoh Co., Ltd., Nintendo Co., Ltd. | 1987-02-12 | 1989-04-25 | [PPU](https://www.nesdev.org/wiki/PPU) |
| [D312081](https://patents.google.com/patent/USD312081S) | Cartridge for game machine | Masayuki Yukawa | Nintendo Co., Ltd. | 1987-04-17 | 1990-11-13 | Alternate NES cartridge design |
| [4844465](https://patents.google.com/patent/US4844465A) | Adaptor of a cartridge for gaming machine | Toshiro Hibino et al | Nintendo Co., Ltd. | 1987-04-17 | 1989-07-04 | Famicom-to-NES cartridge adaptor |
| [4926372](https://patents.google.com/patent/US4926372A) | Memory cartridge bank selecting | Katsuya Nakagawa | Nintendo Co., Ltd. | 1987-05-05 | 1990-05-15 | [UNROM](https://www.nesdev.org/wiki/UxROM) |
| [4813682](https://patents.google.com/patent/US4813682A) | Video target control and sensing circuit for photosensitive gun | Satoru Okada | Nintendo Co., Ltd. | 1987-06-10 | 1989-03-21 | [Zapper](https://www.nesdev.org/wiki/Zapper) Light Gun |
| [4922420](https://patents.google.com/patent/US4922420A) | Video game software selection data processing system | Katsuya Nakagawa et al | Nintendo Co., Ltd. | 1987-06-23 | 1990-05-01 | PlayChoice-10 |
| [D317913](https://patents.google.com/patent/USD317913S) | Adaptor for game machine cartridge | Yoshihiro Inoue | Nintendo Co., Ltd. | 1987-10-05 | 1991-07-02 | Famicom-to-NES cartridge adaptor design |
| [D307921](https://patents.google.com/patent/USD307921S) | Joy stick controller for video game | Lance N. Barr | Nintendo of America Inc. | 1987-10-13 | 1990-05-15 | NES Advantage design |
| [4949298](https://patents.google.com/patent/US4949298A) | Memory cartridge having a multi-memory controller with memory bank switching capabilities and data processing apparatus | Yoshiaki Nakanishi et al | Nintendo Co., Ltd. | 1987-11-12 | 1990-08-14 | [MMC1](https://www.nesdev.org/wiki/MMC1) variant (7-bit shift register instead of 5-bit) |
| [4865321](https://patents.google.com/patent/US4865321A) | Memory cartridge and information processor unit using such cartridge | Katsuya Nakagawa et al | Nintendo Co., Ltd. | 1987-11-27 | 1989-09-12 | NES Cartridge |
| [4815733](https://patents.google.com/patent/US4815733A) | Photosensing video game control system | Gunpei Yokoi | Nintendo Co., Ltd. | 1988-02-23 | 1989-03-28 | [R.O.B.](https://www.nesdev.org/wiki/R.O.B.) |
| [5014982](https://patents.google.com/patent/US5014982A) | Memory cartridge and game apparatus using the same | Satoru Okada et al | Nintendo Co., Ltd. | 1988-08-24 | 1991-05-14 | Password system |
| [D315902](https://patents.google.com/patent/USD315902S) | Game cartridge | Yoshiaki Nakauma | Namco, Ltd. | 1988-12-15 | 1991-04-02 | Alternate NES cartridge design |
| [5070479](https://patents.google.com/patent/US5070479A) | External memory having an authenticating processor and method of operating same | Katsuya Nakagawa | Nintendo Co., Ltd. | 1989-01-13 | 1991-12-03 | NES w/ [CIC](https://www.nesdev.org/wiki/CIC_lockout_chip), also describes usage with the [FDS](https://www.nesdev.org/wiki/Family_Computer_Disk_System) |
| [D324244](https://patents.google.com/patent/USD324244S) | Adapter housing for a video game control deck | Christopher Stamper et al | Nintendo of America Inc. | 1989-02-22 | 1992-02-25 | [Four controller port adapter](https://www.nesdev.org/wiki/Four_player_adapters) design |
| [4918434](https://patents.google.com/patent/US4918434A) | T.V. game system | Hiroo Ueda et al | Nintendo Co., Ltd., Ricoh Co., Ltd. | 1989-04-25 | 1990-04-17 | [PPU](https://www.nesdev.org/wiki/PPU) |
| [D326117](https://patents.google.com/patent/USD326117S) | Hands free controller for video games | Lance Barr et al | Nintendo of America Inc. | 1989-06-20 | 1992-05-12 | HFC design |
| [5007256](https://patents.google.com/patent/US5007256A) | Cartridge operated entertainment system with removal deterrent device for preventing unauthorized use | Thomas E. Lowe | Thomas E. Lowe | 1989-09-20 | 1991-04-16 | Homework First (cartridge lock) |
| [5004232](https://patents.google.com/patent/US5004232A) | Computer game cartridge security circuit | John J. Wong et al | Macronix, Inc. | 1989-10-13 | 1991-04-02 | [CIC stun](https://www.nesdev.org/wiki/CIC_lockout_chip#Defeating) circuit/IC |
| [D325049](https://patents.google.com/patent/USD325049S) | Video game remote control signal receiver | John P. Cordell | Nintendo of America Inc. | 1989-11-27 | 1992-03-31 | [NES Satellite](https://www.nesdev.org/wiki/Four_player_adapters#NES_Satellite) receiver design |
| [D322242](https://patents.google.com/patent/USD322242S) | Remote control transmitter | John P. Cordell | Nintendo of America Inc. | 1989-11-27 | 1991-12-10 | [NES Satellite](https://www.nesdev.org/wiki/Four_player_adapters#NES_Satellite) transmitter design |
| [5025526](https://patents.google.com/patent/US5025526A) | Apparatus for cleaning electronic game consoles and cartridges | Norio Ichitsubo et al | Nintendo of America Inc. | 1989-12-13 | 1991-06-25 | NES Cleaning Kit |
| [5148572](https://patents.google.com/patent/US5148572A) | Video game console and cartridge cleaning kit | James M. Wells et al | James M. Wells et al | 1989-12-20 | 1992-09-22 | Cleaning Kit |
| [D327918](https://patents.google.com/patent/USD327918S) | Multi-user adaptor for a video game | John Cordell | Nintendo of America Inc. | 1989-12-27 | 1992-07-14 | [NES Four Score](https://www.nesdev.org/wiki/Four_player_adapters#Four_Score) design |
| [D332948](https://patents.google.com/patent/USD332948S) | Housing for a keyboard | Lance Barr | Nintendo of America Inc. | 1989-12-27 | 1993-02-02 | Housing for the AVS equivalent of the [Family BASIC Keyboard](https://www.nesdev.org/wiki/Family_BASIC_Keyboard)? |
| [4984193](https://patents.google.com/patent/US4984193A) | Memory cartridge | Katsuya Nakagawa | Nintendo Co., Ltd. | 1989-12-29 | 1991-01-08 | [UNROM](https://www.nesdev.org/wiki/UxROM) |
| [5276831](https://patents.google.com/patent/US5276831A) | Memory cartridge having a multi-memory controller with memory bank switching capabilities and data processing apparatus | Yoshiaki Nakanishi et al | Nintendo Co., Ltd. | 1990-05-24 | 1994-01-04 | [MMC1](https://www.nesdev.org/wiki/MMC1) variant (7-bit shift register instead of 5-bit) |
| [5125671](https://patents.google.com/patent/US5125671A) | T.V. game system having reduced memory needs | Hiroo Ueda et al | Ricoh Co., Ltd., Nintendo Co., Ltd. | 1990-06-07 | 1992-06-30 | [PPU](https://www.nesdev.org/wiki/PPU) |
| [5226136](https://patents.google.com/patent/US5226136A) | Memory cartridge bank selecting apparatus | Katsuya Nakagawa | Nintendo Co., Ltd. | 1990-11-05 | 1993-07-06 | [UNROM](https://www.nesdev.org/wiki/UxROM) |
| [5243730](https://patents.google.com/patent/US5243730A) | Apparatus for cleaning electronic game consoles and cartridges | Norio Ichitsubo et al | Nintendo of America Inc. | 1991-04-08 | 1993-09-14 | NES Cleaning Kit |
| [5291189](https://patents.google.com/patent/US5291189A) | Direct memory access apparatus in image processing system and external storage device used therein | Masahiro Otake et al | Nintendo Co., Ltd., Ricoh Co., Ltd. | 1991-08-26 | 1994-03-01 | [SNES HDMA](https://snes.nesdev.org/wiki/HDMA) |
| [5317714](https://patents.google.com/patent/US5317714A) | Digital sound source apparatus and external memory cartridge used therefor | Katsuya Nakagawa et al | Nintendo Co., Ltd. | 1991-09-02 | 1994-05-31 | [MMC5 PCM](https://www.nesdev.org/wiki/MMC5_audio#PCM_description) |
| [RE34161](https://patents.google.com/patent/USRE34161E) | Memory cartridge and information processor unit using such cartridge | Katsuya Nakagawa et al | Nintendo Co., Ltd. | 1991-09-10 | 1993-01-12 | Cartridge front-loading |
| [5181965](https://patents.google.com/patent/US5181965A) | Method of cleaning electrical contacts for computer and video games | Louis J. Bakanowsky et al | Curtis Manufacturing Company, Inc. | 1992-05-12 | 1993-01-26 | Cleaning kit |
| [5308086](https://patents.google.com/patent/US5308086A) | Video game external memory arrangement with reduced memory requirements | Hiroo Ueda et al | Ricoh Co., Ltd., Nintendo Co., Ltd. | 1992-06-19 | 1994-05-03 | [PPU](https://www.nesdev.org/wiki/PPU) |
| [5469191](https://patents.google.com/patent/US5469191A) | Cursor control system | Jay Smith et al | Jay Smith et al | 1992-11-30 | 1995-11-21 | *Videomation* |
| [5265888](https://patents.google.com/patent/US5265888A) | Game apparatus and memory cartridge used therefor | Masao Yamamoto et al | Nintendo Co., Ltd. | 1993-02-19 | 1993-11-30 | Dr. Mario |
| [5288078](https://patents.google.com/patent/US5288078A/en) | Control interface apparatus | David G. Capper; Stan Axelrod |  | 1992-07-16 | 1994-02-22 | [U-Force](https://www.nesdev.org/w/index.php?title=U-Force&action=edit&redlink=1); sheets 7 and 8 describe plungers on T-bar |
| [5395112](https://patents.google.com/patent/US5395112A) | Memory cartridge | Richard Darling | Codemasters Limited | 1993-04-05 | 1995-03-07 | Aladdin Deck Enhancer |
| [5426762](https://patents.google.com/patent/US5426762A) | System for determining a truth of software in an information processing apparatus | Katsuya Nakagawa | Nintendo Co., Ltd. | 1993-04-07 | 1995-06-20 | NES w/ [CIC](https://www.nesdev.org/wiki/CIC_lockout_chip), also describes usage with the [FDS](https://www.nesdev.org/wiki/Family_Computer_Disk_System) |
| [5435573](https://patents.google.com/patent/US5435573A) | Wireless remote control and position detecting system | Howerd Oakford | Visioneering International, Inc. | 1993-04-13 | 1995-07-25 | [U-Force](https://www.nesdev.org/w/index.php?title=U-Force&action=edit&redlink=1)? |
| [D350782](https://patents.google.com/patent/USD350782S) | Controller for video game machine | Lance Barr | Nintendo of America Inc. | 1993-05-24 | 1994-09-20 | Unused controller design |
| [D350992](https://patents.google.com/patent/USD350992S) | Electronic game housing | Lance Barr | Nintendo Co., Ltd. | 1993-05-24 | 1994-09-27 | NES-101 (toploader) design |
| [5337069](https://patents.google.com/patent/US5337069A) | Still picture display apparatus and external storage device used therein | Masahiro Otake et al | Nintendo Co., Ltd., Ricoh Co., Ltd. | 1993-11-16 | 1994-08-09 | SNES PPU |
| [5560614](https://patents.google.com/patent/US5560614A) | Video game system having reduced memory needs for a raster scanned display | Hiroo Ueda et al | Ricoh Co., Ltd., Nintendo Co., Ltd. | 1994-03-22 | 1996-10-01 | [PPU](https://www.nesdev.org/wiki/PPU) |
| [5495266](https://patents.google.com/patent/US5495266A) | Still picture display apparatus and external storage device used therein | Masahiro Otake et al | Nintendo Co., Ltd., Ricoh Co., Ltd. | 1994-07-18 | 1996-02-27 | SNES PPU |
| [5599232](https://patents.google.com/patent/US5599232A) | Memory cartridge with interface having graphics co-processor | Richard Darling | Codemasters Limited | 1994-10-06 | 1997-02-04 | Aladdin Deck Enhancer |
| [RE36675](https://patents.google.com/patent/USRE36675E) | Game apparatus and memory cartridge used therefor | Masao Yamamoto et al | Nintendo Co., Ltd. | 1995-11-29 | 2000-04-25 | Dr. Mario |

<!-- /item: history__patents -->

## Public domain

<!-- source: NESdev Wiki:Public domain -->
<!-- item: history__public-domain -->

**分類:** 歴史・用語

### 書式

`Public domain`

最終編集: 2010-06-08T02:19:13Z rev 10862。出典: https://www.nesdev.org/wiki/Public_domain

### 説明

**Public domain** refers to works and inventions not subject to a third party's exclusive rights.

#### Copyright

Most commonly, "public domain" refers to lack of copyright.

Before the late twentieth century, works entered the public domain after a period of years. But the Copyright Act of 1976 began the periodic extension of the term of U.S. copyright, which would become recognized as a pattern of "perpetual copyright on the installment plan" in 1998. So nowadays, the most common way for a work published after 1922 to enter the public domain is by the author intentionally abandoning copyright in the work.

In order to avoid liability for copyright infringement, some dial-up bulletin board systems would require all uploaded software to be in the public domain. They eventually relaxed the rules to allow any copyrighted computer program licensed for free redistribution. The word "[freeware](https://en.wikipedia.org/wiki/freeware)" eventually came to refer to these programs, yet some BBSes continued to refer to freeware as "PD".

Starting in the 1980s, works began to be published under [free software licenses](https://en.wikipedia.org/wiki/Free_software_license), such as the [GNU General Public License](https://en.wikipedia.org/wiki/GNU_General_Public_License) and the [BSD License](https://en.wikipedia.org/wiki/BSD_License). These copyright licenses struck a balance between copyright and the public domain in order to preserve "freedoms", or the right of the owner of a copy to use, improve, and share computer programs and other works.

The GoodCodes naming convention used by Cowering's [GoodTools](https://en.wikipedia.org/wiki/GoodTools) uses (PD) to refer to to ROMs distributed freely over the Internet, whether or not it is in the public domain or free software in the GNU sense. This and the name of the [PDRoms homebrew repository](http://pdroms.de/) follow the BBS "misuse" of the term.

#### Patent

An invention in the public domain was published before anyone applied for a patent on the invention, or the patent was applied for more than 20 years ago. For example, the [LZW](https://en.wikipedia.org/wiki/LZW) compression used in GIF images was under a patent owned by Unisys until 2003, when it entered the public domain.

#### External links

- [Wikipedia:Public domain](https://en.wikipedia.org/wiki/Public_domain)

<!-- /item: history__public-domain -->

