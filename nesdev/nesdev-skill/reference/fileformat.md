# ファイル形式

出典: NESdev Wiki https://www.nesdev.org/wiki/ (MediaWiki API 経由で取得し項目ごとに再構成)。Wiki の免責ページは投稿情報はパブリックドメインとみなす旨を宣言していますが、既定ライセンスの設定はなく、投稿者によっては個別のライセンス表明があります。権利関係はこの一式の LICENSES.md を参照してください。

出典: NESdev Wiki の記事ページ（18 項目）。項目は題名順です。各項目の冒頭に出典ページと項目スラッグを示します。生成日: 2026-12-13。取得日: 2026-12-12。

## .pal

<!-- source: NESdev Wiki:.pal -->
<!-- item: fileformat__pal -->

**分類:** ファイル形式

### 書式

`.pal`

最終編集: 2023-02-12T00:59:02Z rev 20359。出典: https://www.nesdev.org/wiki/.pal

### 説明

**.pal** is an extension used by palette files for NES emulators. Palette files are required for emulation of the RGB PPUs of the VS Unisystem, PlayChoice 10, and Famicom Titler systems. Before [NTSC video](https://www.nesdev.org/wiki/NTSC_video) was fully understood, emulators also used palette files to translate the [PPU's color values](https://www.nesdev.org/wiki/PPU_palettes) into sRGB values for the PC display.

Most palette files used by NES emulators are 192 bytes in size, consisting of 64 3-byte entries, one for each of 64 NES color values.

Each entry consists of three unsigned 8-bit bytes, in this order:

1. red intensity
2. green intensity
3. blue intensity

Intensity is most commonly ranged from 0 (black) to 255 (full intensity), presuming the [sRGB](https://en.wikipedia.org/wiki/sRGB) color space used by most monitors.

Most emulators will ignore any entries past the first 64, but an optional extension of the .pal format (currently only known to be supported by Nintendulator 0.965 and later, and FCEUX 2.3.0) lengthens the file to 1536 bytes in order to store each palette value when colour (de-)emphasis bits are applied. This allows customization of the emphasis behaviour, and is particularly useful for representing the alternative emphasis behaviour of the RGB PPU used in the [Vs. System](https://www.nesdev.org/wiki/Vs._System) and PlayChoice.

#### See Also

- [PPU palettes](https://www.nesdev.org/wiki/PPU_palettes)

#### External links

- [VGA Palette on ModdingWiki](http://www.shikadi.net/moddingwiki/VGA_Palette)
- [Editing custom NES palettes in Linux](https://forums.libretro.com/t/editing-custom-nes-palettes-in-linux/6733/6) instructions on editing .pal files in GIMP

<!-- /item: fileformat__pal -->

## FDS disk format

<!-- source: NESdev Wiki:FDS disk format -->
<!-- item: fileformat__fds-disk-format -->

**分類:** ファイル形式

### 書式

`FDS disk format`

最終編集: 2026-03-06T08:02:20Z rev 23575。出典: https://www.nesdev.org/wiki/FDS_disk_format

### 説明

The [Famicom Disk System](https://www.nesdev.org/wiki/Family_Computer_Disk_System) uses disks that are a modified version of Mitsumi Quick Disk hardware, with a custom data format stored on the disk.

Each side can hold more than 64KB of data.

For archive and emulation, dumps of these disks are often preserved using the [FDS file format](https://www.nesdev.org/wiki/FDS_file_format) (.FDS).

#### FDS Disk Side format

Each disk side must be structured into block as follows :

1, 2, 3, 4, 3, 4, ...., 3, 4

The 3, 4 pattern should be repeated once per file present on the disk.

Blocks type 1 and 2 represent information about the disk and how many files it has, and each block type 3 and 4 pair represents a single file. See *[Block format](https://www.nesdev.org/wiki/FDS_disk_format#Block_format)* below.

##### Gaps

Physically on the disk, there are "gaps" of 0 recorded between blocks and before the start of the disk. Length of the gaps are as follows:

- Before the start of the disk : At least 26150 bits, 28300 typical.
- Gap between blocks : At least 480 bits, 976 bits typical.

Gaps are teminated by a single '1' bit. In terms of bytes, it would be $80, as the data is stored in little endian format.

##### CRCs

At the end of each block, a 16-bit CRC is stored. This CRC is *not* calculated by the CPU executing the BIOS code, but by the [RP2C33](https://www.nesdev.org/wiki/RP2C33_pinout) handling the disk drive signals. It will automatically set $4030.D4 = 1 (leading to error code 27) if a block's CRC value does not match the calculated one during loading.

The CRC algorithm used is the common [CRC-16/KERMIT](https://reveng.sourceforge.io/crc-catalogue/16.htm#crc.cat.crc-16-kermit) algorithm. The '1' bit at the end of the gap is included in the calculation.

##### True disk capacity

The commonly used [FDS file format](https://www.nesdev.org/wiki/FDS_file_format) is limited to 65500 bytes per side and does not contain CRCs or gaps. The [QD file format](https://www.nesdev.org/wiki/QD) observed in rereleases on Nintendo platforms is limited to 65536 bytes per side and contains CRCs, but no gaps.

The actual disk capacity is somewhat larger, and there are a few variant disk formats that may have even more capacity.

#### Block format

##### Disk info block (block 1)

| Offset | Length (bytes) | Description | Details |
|---|---|---|---|
| $00 | 1 | Block code | Raw byte: $01 |
| $01 | 14 | Disk verification | Literal ASCII string: *NINTENDO-HVC* Used by BIOS to verify legitimate disk image |
| $0F | 1 | Licensee code | See [Licensee codes](https://www.nesdev.org/wiki/Licensee_codes) |
| $10 | 3 | Game name | 3-letter ASCII code per game (e.g. ZEL for *The Legend of Zelda*) |
| $13 | 1 | Game type | $20 = " " — Normal disk $45 = "E" — Event (e.g. Japanese national [DiskFax](http://ja.wikipedia.org/wiki/%E3%83%95%E3%82%A1%E3%83%9F%E3%83%AA%E3%83%BC%E3%82%B3%E3%83%B3%E3%83%94%E3%83%A5%E3%83%BC%E3%82%BF_%E3%83%87%E3%82%A3%E3%82%B9%E3%82%AF%E3%82%B7%E3%82%B9%E3%83%86%E3%83%A0#.E3.83.87.E3.82.A3.E3.82.B9.E3.82.AF.E3.83.95.E3.82.A1.E3.82.AF.E3.82.B9) tournaments) $4A = "J" — Unknown. May indicate [Family Computer Network Adapter](https://www.nesdev.org/wiki/Family_Computer_Network_Adapter) $52 = "R" — Reduction in price via advertising |
| $14 | 1 | Game version | Starts at $00, increments per revision |
| $15 | 1 | Side number | $00 = Side A, $01 = Side B. Single-sided disks use $00 |
| $16 | 1 | Disk number | First disk is $00, second is $01, etc. |
| $17 | 1 | Disk type (FMC) | $01 for FMC blue-disk releases, and $00 otherwise <sup>[[1]](https://www.nesdev.org/wiki/FDS_disk_format#cite_note-1)</sup> |
| $18 | 1 | Unknown | $00 in all known games |
| $19 | 1 | Boot read file code | Refers to the file code/file number to load upon boot/start-up |
| $1A | 5 | Unknown | Raw bytes: $FF $FF $FF $FF $FF |
| $1F | 3 | Manufacturing date | See [Date format](https://www.nesdev.org/wiki/FDS_disk_format#Date_format) |
| $22 | 1 | Country code | $49 = Japan |
| $23 | 1 | Unknown | Raw byte: $61. Speculative: Region code? |
| $24 | 1 | Unknown | Raw byte: $00. Speculative: Location/site? |
| $25 | 2 | Unknown | Raw bytes: $00 $02 |
| $27 | 5 | Unknown | Speculative: some kind of game information representation? |
| $2C | 3 | "Rewritten disk" date | See [Date format](https://www.nesdev.org/wiki/FDS_disk_format#Date_format). It's speculated this refers to the date the disk was formatted and rewritten by something like a [Disk Writer kiosk](http://www.nintendolife.com/news/2014/03/weirdness_this_footage_of_the_famicom_disk_writer_kiosk_is_a_bit_awesome). In the case of an original (non-copied) disk, this should be the same as [Manufacturing date](https://www.nesdev.org/wiki/FDS_disk_format#) |
| $2F | 1 | Unknown |  |
| $30 | 1 | Unknown | Raw byte: $80 |
| $31 | 2 | Disk Writer serial number |  |
| $33 | 1 | Unknown | Raw byte: $07 |
| $34 | 1 | Disk rewrite count | Value stored in [BCD](https://en.wikipedia.org/wiki/Binary-coded_decimal) format. $00 = Original (no copies). |
| $35 | 1 | Actual disk side | $00 = Side A, $01 = Side B |
| $36 | 1 | Disk type (other) | $00 = yellow disk, $FF = blue disk, $FE = prototype, sample, or internal-use (white or pink) disk. Some prototype disks have been observed with value $00, but this may indicate the field was simply not filled in. |
| $37 | 1 | Disk version | Unknown how this differs from game version ($14). Disk version numbers indicate different software revisions. Speculation is that disk version incremented with each disk received from a licensee. |
| $38 | 2 | CRC | (Omitted from .FDS files) |

The *NINTENDO-HVC* string, stored in ASCII, proves that this is a FDS disk. If the string doesn't match, the BIOS will refuse to read the disk further.

If the FDS is started with a disk whose side number and disk number aren't both $00, it will be prompted to insert the first disk side. However, some games make this number $00, even for the second disk to make it bootable too.

All files with IDs smaller or equals to the *boot read file code* will be loaded when the game is booting.

###### Date format

All bytes are stored in BCD format, in order of year, month, and day. The year is usually represented as the 1-indexed number of years since the start of the current [Japanese calendar](https://en.wikipedia.org/wiki/Japanese_calendar) era, either the Shōwa era (1926) or Heisei era (1989). Values observed are $61-63 for 1986-1988 and $01-03 for 1989-1991. Disk Writer kiosks continued to use Shōwa era dates beyond the end of the Shōwa era, so disks written by the service up to its discontinuation in 2003 may have year values as high as $78.

A small number of games used the last two digits of the current year instead of a Japanese calendar date. Values observed are $85-$86 for 1985-1986.

##### File amount block (block 2)

This block contains the total number of files recorded on disk.

| Offset | Length (bytes) | Description | Details |
|---|---|---|---|
| $00 | 1 | Block code | Raw byte: $02 |
| $01 | 1 | File Amount |  |
| $02 | 2 | CRC | (Omitted from .FDS files) |

More files might exist on the disk, but the BIOS load routine will ignore them, those files are called "hidden" files. Some games have a simple copy protection this way: They have their own loading routine similar to the one from the BIOS but hard-code the file amount to a higher number, which will allow for loading hidden files. This also allows the game to load faster because the BIOS will stop reading the disk after the last non-hidden file.

##### File header block (block 3)

This block stores metadata for the file data block which follows it. Because the BIOS has to manually seek through the disk one byte at a time, it relies on the header block fields to correctly load or skip file data blocks.

| Offset | Length (bytes) | Description | Details |
|---|---|---|---|
| $00 | 1 | Block code | Raw byte: $03 |
| $01 | 1 | File Number |  |
| $02 | 1 | File ID | The ID specified at disk-read function call. |
| $03 | 8 | File Name | Typically in uppercase ASCII. |
| $0B | 2 | File Address | 16-bit little-endian. The destination address when loading. |
| $0D | 2 | File Size | 16-bit little-endian. |
| $0F | 1 | File Type | 0: Program (PRG-RAM) 1: Character (CHR-RAM) 2: Nametable (VRAM) |
| $10 | 2 | CRC | (Omitted from .FDS files) |

File Numbers are generally in increasing order, first file is 0. The BIOS does not use file Numbers during reads, and file Numbers written when calling AppendFile/WriteFile are manually counted from the first file.

File IDs can be freely assigned, and this is the number which will decide which file is loaded from the disk (instead of the file number). For example, the parameter disks for *Quick Hunter* uses identical file Numbers for everything except the first file and only distinguishes them by file IDs. A file ID smaller or equal to than the *boot read file code* means the file is a boot file, and will be loaded on first start up.

The BIOS only writes to the PPU when the file type is not equal to 0, so types 2 and above are functionally identical to type 1.

##### File data block (block 4)

This block stores the actual file data.

| Offset | Length (bytes) | Description | Details |
|---|---|---|---|
| $00 | 1 | Block code | Raw byte: $04 |
| $01 | -- | File data |  |
| -- | 2 | CRC | (Omitted from .FDS files) |

##### Test data block (block 5)

| Offset | Length (bytes) | Description | Details |
|---|---|---|---|
| $00 | 1 | Block code | Raw byte: $05 |
| $01 | -- | Test data | Repeating sequence of $6D, $B6, $DB to fill the disk side. |
| -- | 2 | CRC | (Omitted from .FDS files) |

This block type and fragments of its data has been observed in retail disks. It appears to be test data used during the disk formatting process. *FMC Disk Card Checker* is capable of writing and verifying this block.

#### Non-standard disk formats

Because the disk format is only enforced in software by the BIOS disk I/O routines, custom formats are possible through the use of low-level disk I/O routines.

Some unlicensed disks have been observed to use non-standard formats, often as a means of copy-protection:

- *Kosodate Gokko* stores its main program without any block indicator and loads it using the BIOS' disk IRQ handler. (data is prefixed with a $12 byte)
- *Quick Hunter* uses a block type of 0 to store its encrypted main program. (data is XORed with $C9) Note that common dumps of this disk lack the needed 0 byte.
- *Graphic Editor Hokusai* and *Jingorou* use a custom format (interleaved + encrypted PRG/CHR data) with fake file header/data blocks for their main programs.
- Game Doctor/Magic Card devices switch in a replacement BIOS to load [custom disk formats](https://www.nesdev.org/wiki/Game_Doctor/Magic_Card_FDS_Format).
  - Block type 5 is used by some Magic Card 1M/2M/4M disks to store trainer data.

#### See also

- [FDS file format](https://www.nesdev.org/wiki/FDS_file_format) (**.FDS**)
- [QD file format](https://www.nesdev.org/wiki/QD) (**.QD**)
- [FDS technical reference.txt](https://nesdev.org/FDS%20technical%20reference.txt) by Brad Taylor
- [Enri's Famicom Disk System page](http://cmpslv3.stars.ne.jp/Famic/Famdis.htm) (Japanese)
- [Enri's Famicom Disk System page](https://web.archive.org/web/20091023182159/http://www2.odn.ne.jp/~haf09260/Famic/Famdis.htm) (Japanese) (old/outdated)
- [Fantasy's FDS Maniacs page](http://park19.wakwak.com/~fantasy/fds/) (Japanese). Technical information is in the [ディスクシステム資料室](http://park19.wakwak.com/~fantasy/fds/document/document.htm) section.
- [FDS Study site](https://web.archive.org/web/20080515232015/http://fdsstudy.hp.infoseek.co.jp/) via archive.org (Japanese). The FDSStudy program can still be found [here](https://w.atwiki.jp/famicomall/pages/589.html).
- [fds-nori.txt](https://nesdev.org/fds-nori.txt) - FDS reference in Japanese by Nori
- [Forum post](https://forums.nesdev.org/viewtopic.php?p=194867#p194867): .fds format: Can checksums be heuristically detected? - Includes a CRC implementation in C.
- [Forum thread](https://forums.nesdev.org/viewtopic.php?t=26370): Block type 5 in non-Game-Doctor FDS disks
- [Forum thread](https://forums.nesdev.org/viewtopic.php?t=18777): Copy protection methods on FDS disks

#### References

1. [↑](https://www.nesdev.org/wiki/FDS_disk_format#cite_ref-1) [FamicomWorld:](http://famicomworld.com/workshop/articles/product-codes-fmc-and-fsc/) FMC and FSC product codes

<!-- /item: fileformat__fds-disk-format -->

## FDS file format

<!-- source: NESdev Wiki:FDS file format -->
<!-- item: fileformat__fds-file-format -->

**分類:** ファイル形式

### 書式

`FDS file format`

最終編集: 2025-07-06T11:00:43Z rev 22826。出典: https://www.nesdev.org/wiki/FDS_file_format

### 説明

**fwNES** was an [NES emulator](https://www.nesdev.org/wiki/NES_emulator) developed by Fan Wan Yang and Shu Kondo. Its most lasting contribution to the NES scene was its disk image file format, an image of the Quick Disk media.

#### fwNES FDS file format

The FDS format (filename suffix `.fds`) is a way to store [Famicom Disk System](https://www.nesdev.org/wiki/Family_Computer_Disk_System) disk data. It consists of the following sections, in order:

1. Header (16 bytes), **sometimes omitted**
2. Disk data (65500 * *x* bytes)

The format of the header is as follows:

| Bytes | Description |
|---|---|
| 0-3 | Constant $46 $44 $53 $1A ("FDS" followed by MS-DOS end-of-file) |
| 4 | Number of disk sides |
| 5-15 | Zero filled padding |

Some .FDS images may **omit the header**.

##### Disk data

The disk data follows the [FDS disk format](https://www.nesdev.org/wiki/FDS_disk_format), but gaps and CRCs are not included in the .FDS image.

Most games are an even number of sides. Ports from NROM were one side. No commercial FDS game had an odd number of sides greater than 1. Disk sides comes in the following order:

- Disk 1 Side A
- Disk 1 Side B
- Disk 2 Side A
- Disk 2 Side B
- etc...

After the last file block, fill a side with all 0 so that the disk side reaches exactly 65500 bytes.

#### See also

- [QD file format](https://www.nesdev.org/wiki/QD) (**.QD**)

<!-- /item: fileformat__fds-file-format -->

## Family BASIC Data Recorder

<!-- source: NESdev Wiki:Family BASIC Data Recorder -->
<!-- item: fileformat__family-basic-data-recorder -->

**分類:** ファイル形式

### 書式

`Family BASIC Data Recorder`

最終編集: 2026-10-29T18:25:26Z rev 24570。出典: https://www.nesdev.org/wiki/Family_BASIC_Data_Recorder

### 説明

［画像: [File:Nintendo-Family-BASIC-Data-Recorder.jpg](https://www.nesdev.org/wiki/File:Nintendo-Family-BASIC-Data-Recorder.jpg)] The Family BASIC Data Recorder device

The **Family BASIC Data Recorder** (HVC-008) is a device manufactured by Matsushita/Panasonic for Nintendo and was released sometime in 1984 only in Japan. The device serves as an addition to the [Family BASIC Keyboard](https://www.nesdev.org/wiki/Family_BASIC_Keyboard) to read and write data from BASIC programs created by users. Several Famicom titles also used it to save its own data. The device itself can be substituted with any compact cassette player device or other audio capable devices that plug into the 3.5mm monaural phone jacks.

Example Titles:

- *Family BASIC*
- *Family BASIC V3*
- *Arkanoid II*
- *Castle Excellent*
- *Excitebike*
- *Lode Runner*
- *Mach Rider*
- *Wrecking Crew*

#### Hardware interface

The [Family BASIC Keyboard](https://www.nesdev.org/wiki/Family_BASIC_Keyboard) provides two ⅛" (3.5mm) monaural phone jacks which can be plugged into the data recorder. Other [expansion port](https://www.nesdev.org/wiki/Expansion_port#Famicom) devices may also provide this interface (e.g. Hori SD Station, ASCII Stick II Turbo, etc.). [This circuit](http://nesdev.org/tapedrv.PNG) will provide the same interface on the NES.

##### Input ($4016 write)

```
7  bit  0
---- ----
xxxx xExS
      | |
      | +- 1-bit DAC audio to audio cassette
      +--- When 0, force audio readback to always read as binary 0 (5V)
```

The audio to the cassette recorder goes through a first-order highpass at 100Hz and is attenuated to 5mVPP at the input to the recorder.

##### Output ($4016 read)

```
7  bit  0
---- ----
xxxx xxAx
       |
       +-- 1-bit ADC audio from audio cassette
```

Because of how magnetic tape works, playing back the tape will produce a signal that is the lowpassed derivative of the original. Then this audio from the cassette recorder goes through a highpass with corner frequency of 800Hz before being discretized. In simulation, square waves of frequency 600 Hz up to the bandwidth of the tape appear to be recovered by this processing.

For an emulator, just play back the same bit stream as it was emitted.

#### Software

It is not known whether Family BASIC uses [Kansas City Standard](https://en.wikipedia.org/wiki/Kansas_City_Standard) encoding, [Bell 103](https://en.wikipedia.org/wiki/Bell_103_modem) or [202](https://en.wikipedia.org/wiki/Bell_202_modem), or some other arbitrary home-grown convention for encoding the audio on the tape. Castle Excellent's recorder handling code mostly exists between $8000 and $80FE, and provides save games using the 1200 baud ('CUTS') and *bit-reversed* variant of Kansas City Standard. Wrecking Crew uses the [tape format](https://web.archive.org/web/20190512151624/https://original.sharpmz.org/tapeprob01.htm) from the [Sharp MZ](https://en.wikipedia.org/wiki/Sharp_MZ) personal computer.

For homebrew use, Chris Covell wrote a set of KCS [-generating](http://www.chrismcovell.com/TapeDump_Controls.html) and [-decoding](http://forums.nesdev.org/viewtopic.php?p=111232#p111232) routines, which could easily be adapted to work with the data recorder.

#### References

Reverse-engineered schematics by [Enri](http://cmpslv3.stars.ne.jp/):

- <http://cmpslv3.stars.ne.jp/Famic/Fambas.htm>
- Also available [here](http://atariusa.com/Famicom_Schematics/FC%20Family%20Basic%20Keyboard%20and%20Sound%20Circuit%20Schematic.png) and [here](http://atariusa.com/Famicom_Schematics/FC%20Keyboard%20Key%20Schematic.png)
- [ccovell identified Wrecking Crew's encoding](http://forums.nesdev.org/viewtopic.php?p=109242#p109242)

<!-- /item: fileformat__family-basic-data-recorder -->

## Game Doctor/Magic Card FDS Format

<!-- source: NESdev Wiki:Game Doctor/Magic Card FDS Format -->
<!-- item: fileformat__game-doctor-magic-card-fds-format -->

**分類:** ファイル形式

### 書式

`Game Doctor/Magic Card FDS Format`

最終編集: 2023-01-29T10:45:28Z rev 20318。出典: https://www.nesdev.org/wiki/Game_Doctor/Magic_Card_FDS_Format

### 説明

The Front Fareast (Super) Magic Card, Bung (Super) Game Doctor/Game Master and Venus Game Doctor [RAM cartridges](https://www.nesdev.org/wiki/RAM_cartridge) load games from the same 2.8" floppy disk media as the [Famicom Disk System](https://www.nesdev.org/wiki/Family_Computer_Disk_System). The basic header/block structure is identical to the [FDS disk format](https://www.nesdev.org/wiki/FDS_disk_format), with the Doctor Header file having a special significance.

#### Doctor Header file

- Address: CPU $43FF or $4FFF
- Size: 8 bytes

Game Doctor/Magic Card disks are run by placing the device between the FDS RAM Adapter and the console. By the default, the Game Doctor/Magic Card merely passes through all signals, so that the normal FDS BIOS screen is shown.

The FDS BIOS boots the disk and tries to store the first data byte of the Doctor Header file to $43FF or $4FFF. This operation switches the Game Doctor/Magic Card from Pass-through into Load mode, switching-in its replacement BIOS at $E000-$FFFF. Since the FDS BIOS' instruction that stores bytes read from disk is at offset $E53A, the entry point into the Game Doctor/Magic Card BIOS is offset $E53C.

The Game Doctor BIOS will read and interpret the Doctor Header file and all subsequent blocks as well as prompt for the insertion of additional disks. All blocks must have valid CRC fields, and the gap length between blocks is like on any regular FDS disk.

The Front Fareast Super Magic Card is different in that it displays its own GUI at power-on from which Magic Card disks may be run, but can be set to pass-through mode via a menu choice ("RUN IC CARD" or "RUN NTD 2.8").

##### Front Fareast Magic Card 1M/2M/4M disks

```
Offset Meaning
$0     Flag byte        
       1TMM ....
       ||++------ 0: Not a Magic Card 4M game
       ||         1: Magic Card 4M game, 128+256 KiB data
       ||         2: Magic Card 4M game, 256+128 KiB data
       ||         3: Magic Card 4M game, 256+256 KiB data
       |+-------- 1: Trainer present
       |          0: No trainer present
       +--------- 1: Magic Card disk (if offset $7=0 as well)
               
$1     Mode byte
       This byte is written to register $42FF.

$2-$6  Catalogue number
       Can be in ASCII or FDS BIOS tile numbers.

$7     Must be $00 to indicate Magic Card 1M/2M/4M disk
```

- A Magic Card disk is identified by having byte $0 bit 7 set, and byte $7=00.
- The number of expected disk sides is:
  - If byte $0 bit 4 or 5 is set, 6 sides if one of the two bits is set, or 8 sides if both are set.
  - Otherwise, it is derived from bits 5-7 of byte $1:
    - 0: 2 sides (UNROM)
    - 1-3: 4 sides (UOROM)
    - 4: 3 sides (GNROM)
    - 5-7: 1 side (CNROM/NROM)
- If byte $0 bit 6 is set, following all the files on the first side, there must be a block type $5 containing 512 bytes of trainer data to be loaded to $7000, and an RTS-returning Init routine at $7003 that will be called by BIOS prior to JMPing to the game's Reset handler.
- No data loaded to RAM prior to encountering the Doctor Header file can be assumed to remain present.
- "128+256 KiB data" on Magic Card 4M games means that the first 128 KiB of data are loaded to the beginning of the 512 KiB PRG-RAM, then there is a 128 KiB hole, followed by the remaining 256 KiB of data. The second 256 KiB will contain CHR pattern data that is copied from PRG-RAM to the 32 KiB of CHR-RAM as needed by the Trainer program.

##### Front Fareast Super Magic Card disks

```
Offset Meaning
$0     Flag byte        
       1T.. ....
       |+-------- 1: Trainer present
       |          0: No trainer present
       +--------- 1: Super Magic Card disk (if offset $7=$AA as well)

$1     Mode byte
       This byte is written to register $42FF.

$2     Trainer address MSB 
$3     Number of 8 KiB PRG banks 
$4     Number of 8 KiB CHR banks
$5     8 KiB PRG bank number to be initially mapped to $E000-$FFFF
$6     Number of disk sides minus 1
$7     Must be $AA to indicate Super Magic Card disk
```

- A Super Magic Card disk is identified by having byte $0 bit 7 set, and byte $7=$AA.
- If byte $0 bit 6 is set, a 512-byte trainer must have been loaded to CPU RAM at $0600 prior to encountering the Doctor Header file. BIOS will move it to the address specified at Doctor Header byte $2, and JMP to it *instead* of JMPing to the game's Reset handler.

##### Bung Super Game Doctor disks

```
Offset Meaning
$0     Flag byte        
       1T.. ....
       |+-------- 1: Trainer present
       |          0: No trainer present
       +--------- 1: Super Game Doctor disk (if offset $7 !=0 as well)

$1     Mode byte
       This byte is written to register $42FF.

$2-$6  Catalogue number
       Can be in ASCII or FDS BIOS tile numbers.

$7     Number of disk sides minus 1.   
```

- A Super Game Doctor disk is identified by having byte $0 bit 7 set, and byte $7 !=0 (and not $AA).
- If byte $0 bit 6 is set, an RTS-returning Init routine at $7003 that will be called by BIOS prior to JMPing to the game's Reset handler. This trainer data must have been loaded to $7000 as a normal FDS file prior to encountering the Doctor Header file.
- A game disk is furthermore free to load data to any other address between $6000-$7FFF, or even CPU RAM at $0000-$07FF, prior to encountering the Doctor Header file, and JMPing or JSRing to it from the normal game code.
- A special value $FE of byte $0 is used by the Makko Copy Master. In its presence, BIOS keeps the Super Game Doctor in Load mode and just JMPs to $6000 after loading all files from the first disk side.

##### Venus Turbo Game Doctor disks

```
Offset Meaning
$0     Flag byte        
       0TL. ....
       ||+------- 1: Special load hooks present
       |+-------- 1: Trainer present
       |          0: No trainer present
       +--------- 0: Turbo Game Doctor disk

$1     Mode byte
       This byte is written to register $42FF.

$2-$6  Catalogue number
       Can be in ASCII or FDS BIOS tile numbers.
 
$7     Number of disk sides minus 1.
```

- A Turbo Game Doctor disk is identified by having byte $0 bit 7 clear.
- If byte $0 bit 6 is set, an RTS-returning Init routine at $7003 that will be called by BIOS prior to JMPing to the game's Reset handler. This trainer data must have been loaded to $7000 as a normal FDS file prior to encountering the Doctor Header file.
- If byte $0 bit 5 is set, BIOS will JMP to certain RAM addresses during the load process. The code must have been loaded to $0400 as a normal FDS file prior to encountering the Doctor Header file.
  - $0400 ... after reading block type 2 of sides B and later. It must JMP to $E569 to continue with BIOS.
  - $0403 ... after encountering Doctor Header file. It must JMP to $E55F to continue with BIOS.
  - $0406 ... before JMPing to ($FFFC). It must RTS or JMP to ($FFFC) by itself.
- A game disk is furthermore free to load data to any other address between $6000-$7FFF, or even CPU RAM at $0000-$07FF, prior to encountering the Doctor Header file, and JMPing or JSRing to it from the normal game code.
- A special value $FE of byte $0 is used by the Makko Copy Master. In its presence, BIOS keeps the Turbo Game Doctor in Load mode and just JMPs to $6000 after loading all files from the first disk side.

#### File Header (block type 3)/File Data (block type 4)

As with normal FDS disks, file data is stored as pairs of File Header (block type 3) and File Data (block type 4) blocks.

- Magic Card and Super Game Doctor disks ignore the address and size fields of the File Header block, only paying attention to bit 0 of the file type (CPU/PPU) byte. CPU files are always assumed to have a size of 32768 bytes, and PPU bytes 8192, 16384 or 32768 bytes depending on byte $1 of the Doctor Header file, each being loaded sequentially into the Magic Card/Game Doctor's own RAM. The target address is then automatically incremented. The File Header block thereby containing potentially incorrect file sizes serves as a simple copy protection method.
- Super Magic Card disks faithfully obey the address and size fields of the File Header block, and use the file ID (offset $1 in block type 3) as PRG A13-A18/CHR A10-A17.
- Turbo Game Doctor disks faithfully obey the address and size fields of the File Header block, and use bits 1-7 of the file type byte as higher target address bits:

```
 File Header byte $E:
 .PPP P..0
  ||| |  +- Denote CPU address space
  +++-+---- PRG A18..A15
  
 ...C CC.1
    | || +- Denote PPU address space
    +-++--- CHR A17..A15
```

#### Hidden file

The Bung Game Doctor 1M and the Venus Game Converter 1M expect a hidden file, meaning an additional block type 3/block type 4 pair, after the file count denoted in block type 2. Content, size and address do not matter. Later Game Doctors have no such requirement.

#### Magic Card Trainer (block type 5)

On Magic Card 1M/2M/4M games only, if the Doctor Header file's byte $0 has bit 6 set, a block type 5 must be follow the file blocks denoted in block type 2. The block type 5 byte is followed directly by 512 bytes of Trainer data to be stored at CPU $7000, followed by a standard CRC word.

This method of storing Trainer data is unique to Magic Card 1M/2M/4M disks; Super and Turbo Game Doctor disks store Trainers as regular FDS files prior to the Doctor Header file.

<!-- /item: fileformat__game-doctor-magic-card-fds-format -->

## INES

<!-- source: NESdev Wiki:INES -->
<!-- item: fileformat__ines -->

**分類:** ファイル形式

### 書式

`INES`

最終編集: 2025-10-27T02:04:12Z rev 23194。出典: https://www.nesdev.org/wiki/INES

### 説明

The **.NES file format** (file name suffix `.nes`) is the de facto standard for distribution of NES binary programs, with use even in licensed emulators such as commercialized PocketNES and Wii Virtual Console. It is often called the **iNES format**, as it was created by Marat Fayzullin for an emulator called iNES. The format was later extended with [NES 2.0](https://www.nesdev.org/wiki/NES_2.0) to fix many of its shortcomings.

#### iNES emulator

**iNES** was an early [NES emulator](https://www.nesdev.org/wiki/NES_emulator) developed by Marat Fayzullin. Its most lasting contribution to the NES scene was its popularization of the iNES ROM file format and mapper numbering system.

#### Name of file format

This file format is commonly referred to as the iNES file format/iNES header format. The file extension is `.nes`, so it is sometimes referred to as the *.nes file format*, and files in it as *.nes files*. Now that the [NES 2.0](https://www.nesdev.org/wiki/NES_2.0) file format exists, which uses the same `.nes` extension, a *.nes file*/the *.nes file format* could mean the iNES file format or NES 2.0 format, so the full format names should be used where the differences in the formats are relevant, like specifications or format support.

#### iNES file format

An iNES file consists of the following sections, in order:

1. Header (16 bytes)
2. Trainer, if present (0 or 512 bytes)
3. PRG [ROM](https://www.nesdev.org/wiki/ROM) data (16384 * *x* bytes)
4. CHR ROM data, if present (8192 * *y* bytes)
5. PlayChoice INST-ROM, if present (0 or 8192 bytes)
6. PlayChoice PROM, if present (16 bytes Data, 16 bytes CounterOut) (this is often missing; see [PC10 ROM-Images](https://www.nesdev.org/wiki/PC10_ROM-Images) for details)

Some ROM-Images additionally contain a 128-byte (or sometimes 127-byte) title at the end of the file.

The format of the header is as follows:

| Bytes | Description |
|---|---|
| 0-3 | Constant $4E $45 $53 $1A (ASCII "NES" followed by MS-DOS end-of-file) |
| 4 | Size of PRG ROM in 16 KB units |
| 5 | Size of CHR ROM in 8 KB units (value 0 means the board uses CHR RAM) |
| 6 | [Flags 6](https://www.nesdev.org/wiki/INES#Flags_6) – Mapper, mirroring, battery, trainer |
| 7 | [Flags 7](https://www.nesdev.org/wiki/INES#Flags_7) – Mapper, VS/Playchoice, [NES 2.0](https://www.nesdev.org/wiki/NES_2.0) |
| 8 | [Flags 8](https://www.nesdev.org/wiki/INES#Flags_8) – PRG-RAM size (rarely used extension) |
| 9 | [Flags 9](https://www.nesdev.org/wiki/INES#Flags_9) – TV system (rarely used extension) |
| 10 | [Flags 10](https://www.nesdev.org/wiki/INES#Flags_10) – TV system, PRG-RAM presence (unofficial, rarely used extension) |
| 11-15 | Unused padding (should be filled with zero, but some rippers put their name across bytes 7-15) |

##### Flags 6

```
76543210
||||||||
|||||||+- Nametable arrangement: 0: vertical arrangement ("horizontal mirrored") (CIRAM A10 = PPU A11)
|||||||                          1: horizontal arrangement ("vertically mirrored") (CIRAM A10 = PPU A10)
||||||+-- 1: Cartridge contains battery-backed PRG RAM ($6000-7FFF) or other persistent memory
|||||+--- 1: 512-byte trainer at $7000-$71FF (stored before PRG data)
||||+---- 1: Alternative nametable layout
++++----- Lower nybble of mapper number
```

In the iNES format, cartridge boards are divided into classes called "[mappers](https://www.nesdev.org/wiki/Mapper)" based on similar board hardware and behavior, and each mapper has an 8-bit number (or 12-bit in [NES 2.0](https://www.nesdev.org/wiki/NES_2.0)). The low 4 bits of this mapper are given here in bits 7-4 of this field.

The presence of persistent saved memory is given by bit 1. This usually takes the form of battery-backed PRG-RAM at $6000, but there are some mapper-specific exceptions:

- [UNROM 512](https://www.nesdev.org/wiki/UNROM_512) and [GTROM](https://www.nesdev.org/wiki/GTROM) use flash memory to store their game state by rewriting the PRG-ROM area.

###### Nametable Arrangement

See: [Nametable Mirroring](https://www.nesdev.org/wiki/Mirroring#Nametable_Mirroring)

For mappers with hard-wired nametable layout, connecting CIRAM A10 to PPU A10 or A11 for a vertical or horizontal arrangement is specified by bit 0.

The exact meaning of the "Alternative nametable layout" bit varies by the mapper, with both current and historical (deprecated) uses of this bit. Some mappers have a [4-screen](https://www.nesdev.org/wiki/Mirroring) variation of the board, which is specified with bit 3:

- [MMC3](https://www.nesdev.org/wiki/MMC3) for *Rad Racer 2*
- [Mapper 206](https://www.nesdev.org/wiki/INES_Mapper_206) for *Gauntlet*

Others use both nametable layout bits together:

- [UNROM 512](https://www.nesdev.org/wiki/UNROM_512) uses `%....1..0` to indicate a 1-screen board, and `%....1..1` to indicate a 4-screen board.
- [Mapper 218](https://www.nesdev.org/wiki/INES_Mapper_218) (*Magic Floor*) has 4 unusual CIRAM configurations corresponding to each of the possible values.

Several mappers have some form of 4-screen as their only option. ROMs might be found with bit 3 set to redundantly indicate this:

- *[Napoleon Senki](https://www.nesdev.org/wiki/INES_Mapper_077)*
- [Vs. System](https://www.nesdev.org/wiki/Vs._System)
- [GTROM](https://www.nesdev.org/wiki/GTROM)

Historically a number of other ROM images have used it:

- [Mapper 78](https://www.nesdev.org/wiki/INES_Mapper_078). "Alternative" is H/V. "Normal" is 1scA/1scB. NES2.0 submappers were allocated for both.
- [Mapper 70](https://www.nesdev.org/wiki/INES_Mapper_070). "Alternative" was 1scA/1scB. "Normal" was hard-wired. "Alternative" was relocated to [Mapper 152](https://www.nesdev.org/wiki/INES_Mapper_152).

Ambiguity:

- Many mappers ([MMC1](https://www.nesdev.org/wiki/MMC1), [MMC3](https://www.nesdev.org/wiki/MMC3), [AxROM](https://www.nesdev.org/wiki/AxROM), …) have mapper-controlled nametable mirroring. These will ignore bit 0.
- Mappers that share 4-screen nametable RAM with CHR-RAM may interact with the [NES 2.0](https://www.nesdev.org/wiki/NES_2.0) CHR-RAM in byte 11.
- Historical belief that bit 3 always meant 4-screen nametables results in many emulators poorly supporting this, with various bad side effects if the game then tries to write the mirroring control register.

###### Trainer

The trainer usually contains mapper register translation and CHR-RAM caching code for

- early RAM cartridges that could not mimic mapper ASICs and only had 32 KiB of CHR-RAM;
- Nesticle, an old but influential NES emulator for DOS.

It is not used on unmodified dumps of original ROM cartridges.

##### Flags 7

```
76543210
||||||||
|||||||+- VS Unisystem
||||||+-- PlayChoice-10 (8 KB of Hint Screen data stored after CHR data)
||||++--- If equal to 2, flags 8-15 are in NES 2.0 format
++++----- Upper nybble of mapper number
```

The PlayChoice-10 bit is not part of the official specification, and most emulators simply ignore the extra 8 KB of data. PlayChoice games are designed to look good with the 2C03 RGB PPU, which handles color emphasis differently from a standard [NES PPU](https://www.nesdev.org/wiki/PPU).

Vs. games have a coin slot and different palettes. The detection of which palette a particular game uses is left unspecified.

[NES 2.0](https://www.nesdev.org/wiki/NES_2.0) is a more recent extension to the format that allows more flexibility in ROM and RAM size, among other things.

##### Flags 8

```
76543210
||||||||
++++++++- PRG RAM size
```

Size of PRG RAM in 8 KB units (Value 0 infers 8 KB for compatibility; see [PRG RAM circuit](https://www.nesdev.org/wiki/PRG_RAM_circuit))

This was a later extension to the iNES format and not widely used. [NES 2.0](https://www.nesdev.org/wiki/NES_2.0) is recommended for specifying PRG RAM size instead.

##### Flags 9

```
76543210
||||||||
|||||||+- TV system (0: NTSC; 1: PAL)
+++++++-- Reserved, set to zero
```

Though in the official specification, very few emulators honor this bit as virtually no ROM images in circulation make use of it.

##### Flags 10

```
76543210
  ||  ||
  ||  ++- TV system (0: NTSC; 2: PAL; 1/3: dual compatible)
  |+----- PRG RAM ($6000-$7FFF) (0: present; 1: not present)
  +------ 0: Board has no bus conflicts; 1: Board has bus conflicts
```

This byte is **not** part of the official specification, and relatively few emulators honor it.

The PRG RAM Size value (stored in byte 8) was recently added to the official specification; as such, virtually no ROM images in circulation make use of it.

Older versions of the iNES emulator ignored bytes 7-15, and several ROM management tools wrote messages in there. Commonly, these will be filled with "DiskDude!", which results in 64 being added to the mapper number.

A general rule of thumb: if the last 4 bytes are not all zero, and the header is not marked for NES 2.0 format, an emulator should either mask off the upper 4 bits of the mapper number or simply refuse to load the ROM.

##### Variant comparison

Over the years, the header of the .NES file format has changed as new features became needed. There are three discernable generations:

Archaic iNES Created by Marat Fayzullin and used in very old versions of iNES and in NESticle. ROM image conversion and auditing tools tended to store signature strings at offsets 7-15. iNES 0.7 Created by Marat Fayzullin when the scene discovered the diversity of NES cartridge hardware. Mapper high nibble is supported in emulators since roughly 2000. iNES Later revisions added byte 8 (PRG RAM size) and byte 9 (TV system), though few other emulators supported these fields. [NES 2.0](https://www.nesdev.org/wiki/NES_2.0) Created by kevtris for the FPGA Kevtendo and maintained by the NESdev community to clarify ambiguous cases that previous headers did not clarify. Became widely adopted starting in the 2010s.

| Thing | Archaic iNES | iNES | NES 2.0 |
|---|---|---|---|
| Byte 7 | Unused | Mapper high nibble, Vs. | Mapper high nibble, NES 2.0 signature, PlayChoice, Vs. |
| Byte 8 | Unused | Total PRG RAM size (linear) | Mapper highest nibble, mapper variant |
| Byte 9 | Unused | TV system | Upper bits of ROM size |
| Byte 10 | Unused | Unused | PRG RAM size (logarithmic; battery and non-battery) |
| Byte 11 | Unused | Unused | VRAM size (logarithmic; battery and non-battery) |
| Byte 12 | Unused | Unused | TV system |
| Byte 13 | Unused | Unused | Vs. PPU variant |
| Byte 14 | Unused | Unused | Miscellaneous ROMs |
| Byte 15 | Unused | Unused | Default expansion device |
| Mappers supported | 0-15 | 0-255 | 0-4095 |

Recommended detection procedure:

1. If byte 7 AND $0C = $08, and the size taking into account byte 9 does not exceed the actual size of the ROM image, then NES 2.0.
2. If byte 7 AND $0C = $04, archaic iNES.
3. If byte 7 AND $0C = $00, and bytes 12-15 are all 0, then iNES.
4. Otherwise, iNES 0.7 or archaic iNES.

#### See also

- [INES 1.0 Mapper Grid](https://www.nesdev.org/wiki/Mapper)
- [List of INES mappers](https://www.nesdev.org/wiki/List_of_mappers)
- [TNES](https://www.nesdev.org/wiki/TNES) – file format used by 3DS Virtual Console

#### References

- [Official iNES file format specification](http://fms.komkon.org/EMUL8/NES.html#LABM)
- [iNES format by rvu](http://nesdev.org/iNES.txt)
- [iNES header/format by VmprHntrD](http://nesdev.org/neshdr20.txt)
- [iNES emulator](http://fms.komkon.org/iNES/)

<!-- /item: fileformat__ines -->

## NES 2.0

<!-- source: NESdev Wiki:NES 2.0 -->
<!-- item: fileformat__nes-2-0 -->

**分類:** ファイル形式

### 書式

`NES 2.0`

最終編集: 2026-11-29T13:46:06Z rev 24719。出典: https://www.nesdev.org/wiki/NES_2.0

### 説明

**NES 2.0** extends the [iNES](https://www.nesdev.org/wiki/INES) single file cart format to better describe NES/Famicom-compatible cartridge hardware. Some of its purpose include:

- Removing the need to use ROM checksums, or other information outside the header, to disambiguate emulation behavior not encoded by iNES.
- Making room for new mapper allocation.
- Allowing for larger ROM sizes.
- Supporting other than standard NES/Famicom console types such as the Nintendo Vs. System and enhanced Famiclones.
- Providing additional information such as the CPU/PPU timing and default expansion port devices.
- Replaces the deprecated [UNIF](https://www.nesdev.org/wiki/UNIF) format.

The format is [backwards-compatible](https://www.nesdev.org/wiki/NES_2.0#Backwards_Compatibility_to_iNES) to iNES, so that ROM images with a NES 2.0 header run in non-NES-2.0-compliant emulators as long as they do not require NES-2.0-exclusive features.

### Identification

A file is a NES 2.0 ROM image file if it begins with "NES<EOF>" (same as iNES) and, additionally, the byte at offset 7 has bit 2 clear and bit 3 set:

```
bool iNESFormat=false;
if (header[0]=='N' && header[1]=='E' && header[2]=='S' && header[3]==0x1A)
        iNESFormat=true;

bool NES20Format=false;
if (iNESFormat==true && (header[7]&0x0C)==0x08)
        NES20Format=true;
```

### File Structure

A NES 2.0 file contains a sixteen-byte header, followed by Trainer, PRG-ROM, CHR-ROM and Miscellaneous ROM data.

#### Header

```
Offset Meaning
--------------
0-3    Identification String. Must be "NES<EOF>".

4      PRG-ROM size LSB
5      CHR-ROM size LSB

6      Flags 6
       D~7654 3210
         ---------
         NNNN FTBM
         |||| |||+-- Hard-wired nametable layout
         |||| |||     0: Vertical arrangement ("mirrored horizontally") or mapper-controlled
         |||| |||     1: Horizontal arrangement ("mirrored vertically")
         |||| ||+--- "Battery" and other non-volatile memory
         |||| ||      0: Not present
         |||| ||      1: Present
         |||| |+--- 512-byte Trainer
         |||| |      0: Not present
         |||| |      1: Present between Header and PRG-ROM data
         |||| +---- Alternative nametables
         ||||        0: No
         ||||        1: Yes
         ++++------ Mapper Number D3..D0

7      Flags 7
       D~7654 3210
         ---------
         NNNN 10TT
         |||| ||++- Console type
         |||| ||     0: Nintendo Entertainment System/Family Computer
         |||| ||     1: Nintendo Vs. System
         |||| ||     2: Nintendo Playchoice 10
         |||| ||     3: Extended Console Type
         |||| ++--- NES 2.0 identifier
         ++++------ Mapper Number D7..D4

8      Mapper MSB/Submapper
       D~7654 3210
         ---------
         SSSS NNNN
         |||| ++++- Mapper number D11..D8
         ++++------ Submapper number

9      PRG-ROM/CHR-ROM size MSB
       D~7654 3210
         ---------
         CCCC PPPP
         |||| ++++- PRG-ROM size MSB
         ++++------ CHR-ROM size MSB
       If the respective nibble is $F, the exponent-multiplier notation is used.

10     PRG-RAM/EEPROM size
       D~7654 3210
         ---------
         pppp PPPP
         |||| ++++- PRG-RAM (volatile) shift count
         ++++------ PRG-NVRAM/EEPROM (non-volatile) shift count
       If the shift count is zero, there is no PRG-(NV)RAM.
       If the shift count is non-zero, the actual size is
       "64 << shift count" bytes, i.e. 8192 bytes for a shift count of 7.

11     CHR-RAM size
       D~7654 3210
         ---------
         cccc CCCC
         |||| ++++- CHR-RAM size (volatile) shift count
         ++++------ CHR-NVRAM size (non-volatile) shift count
       If the shift count is zero, there is no CHR-(NV)RAM.
       If the shift count is non-zero, the actual size is
       "64 << shift count" bytes, i.e. 8192 bytes for a shift count of 7.

12     CPU/PPU Timing
       D~7654 3210
         ---------
         .... ..VV
                ++- CPU/PPU timing mode
                     0: RP2C02 ("NTSC NES")
                     1: RP2C07 ("Licensed PAL NES")
                     2: Multiple-region
                     3: UA6538 ("Dendy")

13     When Byte 7 AND 3 =1: Vs. System Type
       D~7654 3210
         ---------
         MMMM PPPP
         |||| ++++- Vs. PPU Type
         ++++------ Vs. Hardware Type

       When Byte 7 AND 3 =3: Extended Console Type
       D~7654 3210
         ---------
         .... CCCC
              ++++- Extended Console Type

14     Miscellaneous ROMs
       D~7654 3210
         ---------
         .... ..RR
                ++- Number of miscellaneous ROMs present

15     Default Expansion Device
       D~7654 3210
         ---------
         .DDD DDDD
          +++-++++- Default Expansion Device
```

#### Trainer Area

The Trainer Area follows the 16-byte Header and precedes the PRG-ROM area if bit 2 of Header byte 6 is set. It is always 512 bytes in size if present, and contains data to be loaded into CPU memory at $7000. It is only used by some games that were modified to run on different hardware from the original cartridges, such as early RAM cartridges and emulators, and which put some additional compatibility code into those address ranges.

#### PRG-ROM Area

The PRG-ROM Area follows the 16-byte Header and the Trainer Area and precedes the CHR-ROM Area. Header byte 4 (LSB) and bits 0-3 of Header byte 9 (MSB) together specify its size. If the MSB nibble is $0-E, LSB and MSB together simply specify the PRG-ROM size in 16 KiB units:

```
  ++++----------- Header byte 9 D3..D0
  |||| ++++-++++- Header byte 4
D~BA98 7654 3210
  --------------
  BBBB BBBB BBBB
  ++++-++++-++++- PRG-ROM size in 16 KiB units,
                  values $000-$EFF for 0..62,898,176 bytes
```

If the MSB nibble is $F, an exponent-multiplier notation is used:

```
  ++++----------- Header byte 9 D3..D0
  |||| ++++-++++- Header byte 4
D~BA98 7654 3210
  --------------
  1111 EEEE EEMM
       |||| ||++- Multiplier, actual value is MM*2+1 (1,3,5,7)
       ++++-++--- Exponent (2^E), 0-63

The actual PRG-ROM size is 2^E *(MM*2+1) bytes.
```

The exponent-multiplier form may only be used if the PRG-ROM size cannot be specified correctly using the simpler notation. If the PRG-ROM data has an odd size that cannot be represented in either notation, the data must be padded to a size that can be represented.

In Vs. Dual System ROM images, the first half block of the specified PRG-ROM size belongs to the first unit, and the second half block of PRG-ROM belongs to the the second unit. 24 KiB (half-)blocks are mapped to $A000-$FFFF both in Vs. Unisystem and Vs. Dual System. An exception is granted for two oddly-sized Vs. System ROM images with a total of 40 KiB PRG-ROM, which are defined to represent 32 KiB +8 KiB instead:

- *Vs. Gumshoe*, [Vs. Hardware type](https://www.nesdev.org/wiki/NES_2.0#Vs._System_Type) #0:
  - First 32 KiB represent the entire CPU $8000-$FFFF area, including the CPU $8000-$9FFF area with $4016 D2=0;
  - Second 8 KiB represent the CPU $8000-$9FFF area with $4016 D2=1.
- *Vs. Raid on Bungeling Bay*, [Vs. Hardware type](https://www.nesdev.org/wiki/NES_2.0#Vs._System_Type) #6:
  - First 32 KiB represent the first unit's PRG-ROM at CPU $8000-$FFFF;
  - Second 8 KiB represent the second unit's PRG-ROM at CPU $E000-$FFFF.
  - The second unit only executes a dummy program that does nothing except set a flag in the shared WRAM at $6000-$67FF.

#### CHR-ROM Area

The CHR-ROM Area, if present, follows the Trainer and PRG-ROM Areas and precedes the Miscellaneous ROM Area. Header byte 5 (LSB) and bits 4-7 of Header byte 9 (MSB) specify its size. If the MSB nibble is $0-E, LSB and MSB together simply specify the CHR-ROM size in 8 KiB units:

```
  ++++----------- Header byte 9 D7..D4
  |||| ++++-++++- Header byte 5
D~BA98 7654 3210
  --------------
  BBBB BBBB BBBB
  ++++-++++-++++- CHR-ROM size in 8 KiB units,
                  values $000-$EFF for 0..31,449,088 bytes
```

If the MSB nibble is $F, an exponent-multiplier notation is used:

```
  ++++----------- Header byte 9 D7..D4
  |||| ++++-++++- Header byte 5
D~BA98 7654 3210
  --------------
  1111 EEEE EEMM
       |||| ||++- Multiplier, actual value is MM*2+1 (1,3,5,7)
       ++++-++--- Exponent (2^E), 0-63

The actual CHR-ROM size therefore becomes 2^E * (MM*2+1).
```

The exponent-multiplier form may only be used if the CHR-ROM size cannot be specified correctly using the simpler notation. If the CHR-ROM data has an odd size that cannot be represented by either notation, the data must be padded to a size that can be represented.

For Vs. Dual System ROM images, if the CHR-ROM size is 32 KiB, the first 16 KiB belong to the first unit, and the second 16 KiB of CHR-ROM belong to the second unit. If the CHR-ROM size is 16 KiB, the both units use the same bank-switched 16 KiB CHR-ROM data.

#### Miscellaneous ROM Area

The Miscellaneous ROM Area, if present, follows the CHR-ROM area and occupies the remainder of the file. Its size is not explicitly denoted in the header, and can be deduced by subtracting the 16-byte Header, Trainer, PRG-ROM and CHR-ROM Area sizes from the total file size. The meaning of this data depends on the console type and mapper type; Header byte 14 is used to denote the presence of the Miscellaneous ROM Area and the number of ROM chips in case any disambiguation is needed. Currently, miscellaneous ROMs are defined for the following situations:

- on console type [Playchoice 10](https://www.nesdev.org/wiki/PC10_ROM-Images), an 8 KiB INST ROM, 16 bytes of PROM Data, 16 bytes of PROM Counter Out data, for a total of "3" miscellaneous ROMs;
- on console type [VT369](https://www.nesdev.org/wiki/VTxx#VT369), 4 KiB of ROM that is embedded into the NES-on-a-chip itself;
- on [INES Mapper 086](https://www.nesdev.org/wiki/INES_Mapper_086) submapper 1, a single miscellaneous ROM containing speech data;
- on [NES 2.0 Mapper 355](https://www.nesdev.org/wiki/NES_2.0_Mapper_355), the embedded ROM of the PIC16C54 microcontroller that the games use for protection purposes.
- on [NES 2.0 Mapper 561](https://www.nesdev.org/wiki/NES_2.0_Mapper_561) and [NES 2.0 Mapper 562](https://www.nesdev.org/wiki/NES_2.0_Mapper_562) to deliver trainers that do not match the iNES trainer conventions in size (512 byte) or location ($7000).

### Notes

#### Backwards Compatibility to iNES

- Bytes 0-7 have the same meaning as in [iNES](https://www.nesdev.org/wiki/INES), so that NES-2.0-headered games will still run in emulators that do not support NES 2.0 unless the header specifies features that those older emulators did not support anyway.
- The NES 2.0 identifier (Byte 7 D3..D2) has been chosen so that it does not collide with any valid iNES header nor with any known ROM image that has garbage in bytes 7-15 such as "DiskDude!".

#### Nametable layout

Byte 6 (Flags 6) contains two bits to describe the [nametable layout](https://www.nesdev.org/wiki/Mirroring#Nametable_Mirroring) of the cartridge.

```
 D~7654 3210
   ---------
   .... F..M
        |  +-- Horizontal/vertical hard-wired mirroring.
        +----- All other nametable layout variations
```

- Bit 0 is normally relevant only if the mapper does not allow the mirroring type to be switched. It should be set to zero otherwise.
- For some mappers, bit 3 means that 4 KiB of RAM are present at PPU $2000-2FFF, exclusive to that region, and cannot be banked, replaced, or rearranged. This applies to:
  - [Mapper 4](https://www.nesdev.org/wiki/MMC3) (MMC3)
  - [Mapper 206](https://www.nesdev.org/wiki/INES_Mapper_206) (DxROM, etc. MMC3-like subset)
  - [Mapper 262](https://www.nesdev.org/wiki/NES_2.0_Mapper_262) (Street Heroes)
- Several mappers use bit 3 to mean something different:
  - [Mapper 30](https://www.nesdev.org/wiki/UNROM_512#Nametable_Configuration) (UNROM 512) - This board can be wired for H/V fixed, 1-screen, or 4-screen.
  - [Mapper 218](https://www.nesdev.org/wiki/INES_Mapper_218) (Magic Floor) - This experimental board has 4 configurations that allow the internal 2k CIRAM to be used for both CHR and nametables at once.

#### PRG-(NV)RAM/EEPROM

The PRG-(NV)RAM/EEPROM fields specify the sizes of...

- Memory that is mapped into CPU address space, regardless of whether that memory is internal to a mapper chip or in a separate RAM chip;
- EEPROM even if it is not mapped into CPU address space.

They do not specify the sizes of...

- Mapper-chip-internal memory that is not mapped into CPU address space, even if battery-backed, such as the [Namco 163](https://www.nesdev.org/wiki/INES_Mapper_019)'s wavetable RAM which some games use to store saved game data. The size of such memory is part of the Mapper definition instead. The Battery bit (Header byte 6 bit 1) denotes whether such memory is battery-backed. The [MMC5](https://www.nesdev.org/wiki/MMC5)'s EXRAM is not included in the PRG-RAM size, as it can be mapped by software to CPU, PPU, or no address space at all;
- self-flashable PRG-ROM;
- external storage such as cassette tape or the ASCII Turbo File.

When the upper nibble (PRG-NVRAM/EEPROM) has a non-zero value, the Battery bit (Header byte 6 bit 1) must always be set for compatibility with [iNES](https://www.nesdev.org/wiki/INES). Conversely, if the Battery bit is set, the upper nibble must have a non-zero value, unless the only battery-backed memory is either mapper-chip-internal memory that is not mapped into CPU address space, such as the [Namco 163](https://www.nesdev.org/wiki/INES_Mapper_019)'s wavetable RAM, or the PRG-ROM is self-flashable.

For cartridges with self-flashable PRG-ROM, the Battery bit is only set if the game actually uses that capability, be it for saving high scores or game progress. It is not set merely because the board hardware *could* flash PRG-ROM; that capability will already be implied in the mapper number.

#### CHR-(NV)RAM

- In the presence of a NES 2.0 Header, an emulator must not assume that if a ROM image specifies no CHR-ROM, the game will automatically have 8 KiB of CHR-RAM; all CHR-RAM must instead be explicitly specified in Header byte 11.
- Memory that is permanently mapped into the nametable address space (PPU $2000-$2FFF) is not included in the CHR-RAM size. Setting the hard-wired four-screen mode bit in Header byte 6 bit 3 therefore does not entail a 4 KiB increase of the CHR-RAM size.
- The [MMC5](https://www.nesdev.org/wiki/MMC5)'s EXRAM is not included in the CHR-RAM size, as it can be mapped by software to CPU, PPU, or no address space at all.

#### CPU/PPU Timing

This field's value signals to the emulator which CPU/PPU combination's timing should be used for emulating this game:

```
Value  Meaning
0      RP2C02 ("NTSC")
1      RP2C07 ("Licensed PAL")
2      Multiple
3      UA6538 ("Dendy")
```

Value 2 ("multiple") means that a game runs as intended either with RP2C02 or RP2C07 timing because it detects the console's timing and self-adjusts, in particular music speed and pitch.

There is no bitfield to specify all "compatible" timings, as "compatible" can mean "sort-of runs, but with wrong music speed" or "runs perfectly, as intended by the developer", and because timing-related glitches that only are visible late into the game would tempt the incorrect setting of compatibility bits. Instead, [nes20db](https://forums.nesdev.org/viewtopic.php?t=19940) aims at determining a "correct" value through the following convention:

- For *licensed* games, deduce the timing from a game's *region*:
  - Value 0 (RP2C02) is used when a particular PRG-ROM has only been released in Japan or North America;
  - Value 1 (RP2C07) is used when a particular PRG-ROM has only been released in Europe, Australia, Oceania or for the "Hong Kong version" of the Nintendo Entertainment System;
  - Value 2 (Multiple) is used when the exact same PRG-ROM has been released both in Japan/North America *and* in Europe/Australia/Oceania/for Hong Kong NES.
  - Value 3 (Dendy) is not used for licensed games at all.
  - Bootleg versions and homebrew hacks of licensed games use the value of the game's original version.
- *Unlicensed*, *homebrew* and *aftermarket* games can only follow a mostly-empirical approach:
  - If a particular timing has been denoted by the author or publisher ("PAL-only demo"), use its respective value;
  - If a game self-adjusts to NTSC or PAL/Dendy, in particular its music speed and/or pitch, use value 2 ("multiple");
  - If a game exhibits glitches on all timings except one, use the value of that non-glitched timing;
  - In the case of an original game by known Chinese publishers such as Waixing/Yancheng/Nanjing, use Value 3 (Dendy);
  - Otherwise assume NTSC. This applies to the majority of pre-1997 unlicensed games American, Japanese and Taiwanese titles, unless one of the other points applies.

[V.R. Technology Famiclones](https://www.nesdev.org/wiki/VTxx) only come with RP2C02 or UA6538 timing, so games with such a console type can only bear values 0, 2 or 3.

ROM files extracted from the Virtual Console storefronts do not neatly map to their storefront region; in particular, the Nintendo 3DS Virtual Console contains mostly NTSC versions even in PAL-region storefronts.

#### Vs. System Type

When the console type in Header byte 7 D1..D0 is 1 (Vs. System), the lower nibble of Header byte 13 specifies the Vs. PPU type, and the upper nibble the non-PPU-based protection type and whether the ROM is for the Vs. Unisystem or the Vs. Dual System.

```
Vs. PPU types (Header byte 13 D3..D0):
$0: Any RP2C03/RC2C03 variant
$1: reserved
$2: RP2C04-0001
$3: RP2C04-0002
$4: RP2C04-0003
$5: RP2C04-0004
$6: reserved
$7: reserved
$8: RC2C05-01 (signature unknown)
$9: RC2C05-02 ($2002 AND $3F =$3D)
$A: RC2C05-03 ($2002 AND $1F =$1C)
$B: RC2C05-04 ($2002 AND $1F =$1B)
$C: reserved
$D-F: reserved
```

For copy protection purposes, these PPU types have different [palettes](https://www.nesdev.org/wiki/PPU_palettes); the RC2C05 PPUs furthermore swap [PPU registers](https://www.nesdev.org/wiki/PPU_registers) $2000 and $2001 and return a signature in the lower bits of $2002. If a game uses the DIP switches to select different PPU models, this field represents the correct PPU model when those DIP switches are all set to zero. The sole known game to use RC2C05-01, 忍者じゃじゃ丸くん (Ninja Jajamaru-kun), does not check $2002 for a signature.

```
Vs. Hardware type (Header byte 13 D7..D4):
$0: Vs. Unisystem (normal)
$1: Vs. Unisystem (RBI Baseball protection)
$2: Vs. Unisystem (TKO Boxing protection)
$3: Vs. Unisystem (Super Xevious protection)
$4: Vs. Unisystem (Vs. Ice Climber Japan protection)
$5: Vs. Dual System (normal)
$6: Vs. Dual System (Raid on Bungeling Bay protection)
```

Refer to the [Vs. System](https://www.nesdev.org/wiki/Vs._System) entry for more information.

#### Extended Console Type

When the console type in Header byte 7 D1..D0 is 3 (Extended), the lower nibble of Header byte 13 specifies the type of console on which the ROM image is supposed to be run.

```
$0      [Regular NES/Famicom/Dendy]
$1      [Nintendo Vs. System]
$2      [Playchoice 10]
$3      Regular Famiclone, but with CPU that supports Decimal Mode
$4      Regular NES/Famicom with EPSM module or plug-through cartridge
$5      V.R. Technology VT01 with red/cyan STN palette
$6      V.R. Technology VT02
$7      V.R. Technology VT03
$8      V.R. Technology VT09
$9      V.R. Technology VT32
$A      V.R. Technology VT369
$B      UMC UM6578
$C      Famicom Network System
$D-$F   reserved
```

Values $0-$2 are not used for the extended console type, as they can be expressed by only using Header byte 7 D1..D0. They are reserved here so that emulators can fold the information in Header Byte 7 D1..D0 and Header byte 13 into one "console type" variable without recoding the values.

#### Default Expansion Device

Header byte 15 indicates that the ROM expects a specific set of devices accessible at CPU $4016/$4017. For an emulator that wishes to automatically provide selection of needed peripherals, this gives the required information directly within the header.

Value $00 is reserved for compatibility with older versions of this specification and indicates no information on the default input device.

In almost all cases, this byte will specify *the* device without which the game cannot be played at all, such as the NES Zapper or Power Pad. If a game supports an *optional* expansion port device, and having that device connected does not preclude using the normal controllers with that game, this byte will specify that device, such as the ASCII Turbo File or the Arkanoid Vaus Controller. For games that support multiple combinations of expansion devices, this byte will denote the game's default selection. Expansion devices that are only used by a game's debug mode, such as the use of the Family BASIC keyboard in *Zanac*, are not denoted as the default expansion device.

This byte does not denote devices that connect to a cartridge; such devices are part of the respective Mapper's definition.

```
$00     Unspecified
$01     Standard NES/Famicom controllers
$02     NES Four Score/Satellite with two additional standard controllers
$03     Famicom Four Players Adapter with two additional standard controllers using the "simple" protocol
$04     Vs. System (1P via $4016)
$05     Vs. System (1P via $4017)
$06     NES Four Score on $4016/4017 bit 0 plus Hori 4-player Adapter on $4016/$4017 bit 1, for 8-player input
$07     Vs. Zapper
$08     Zapper ($4017)
$09     Two Zappers
$0A     Bandai Hyper Shot Lightgun
$0B     Power Pad Side A
$0C     Power Pad Side B
$0D     Family Trainer Side A
$0E     Family Trainer Side B
$0F     Arkanoid Vaus Controller (NES)
$10     Arkanoid Vaus Controller (Famicom)
$11     Two Vaus Controllers plus Famicom Data Recorder
$12     Konami Hyper Shot Controller
$13     Coconuts Pachinko Controller
$14     Exciting Boxing Punching Bag (Inflatable Boxer)
$15     Jissen Mahjong Controller
$16     米澤 (Yonezawa) Party Tap 
$17     Oeka Kids Tablet
$18     Sunsoft Barcode Battler
$19     Miracle Piano Keyboard
$1A     Pokkun Moguraa Tap-tap Mat (Whack-a-Mole Mat and Mallet)
$1B     Top Rider Bike
$1C     Double-Fisted (Requires or allows use of two controllers by one player)
$1D     Famicom 3D System
$1E     Doremikko Keyboard
$1F     R.O.B. Gyromite
$20     Famicom Data Recorder ("silent" keyboard)
$21     ASCII Turbo File
$22     IGS Storage Battle Box
$23     Family BASIC Keyboard plus Famicom Data Recorder
$24     东达 (Dōngdá) PEC Keyboard
$25     普澤 (Pǔzé, a.k.a. Bit Corp.) Bit-79 Keyboard
$26     小霸王 (Xiǎobàwáng, a.k.a. Subor) Keyboard
$27     小霸王 (Xiǎobàwáng, a.k.a. Subor) Keyboard plus Macro Winners Mouse
$28     小霸王 (Xiǎobàwáng, a.k.a. Subor) Keyboard plus Subor Mouse via $4016
$29     SNES Mouse ($4016)
$2A     Multicart
$2B     Two SNES controllers replacing the two standard NES controllers
$2C     RacerMate Bicycle
$2D     U-Force
$2E     R.O.B. Stack-Up
$2F     City Patrolman Lightgun
$30     Sharp C1 Cassette Interface
$31     Standard Controller with swapped Left-Right/Up-Down/B-A
$32     Excalibur Sudoku Pad
$33     ABL Pinball
$34     Golden Nugget Casino extra buttons
$35     科达 (Kēdá) Keyboard
$36     小霸王 (Xiǎobàwáng, a.k.a. Subor) Keyboard plus Subor Mouse via $4017
$37     Port test controller
$38     Bandai Multi Game Player Gamepad buttons
$39     Venom TV Dance Mat
$3A     LG TV Remote Control
$3B     Famicom Network Controller
$3C     King Fishing Controller
$3D     Croaky Karaoke Controller
$3E     科王 (Kēwáng, a.k.a. Kingwon) Keyboard
$3F     泽诚 (Zéchéng) Keyboard
$40     小霸王 (Xiǎobàwáng, a.k.a. Subor) Keyboard plus L90-rotated PS/2 mouse in $4017
$41     PS/2 Keyboard in UM6578 PS/2 port, PS/2 Mouse via $4017
$42     PS/2 Mouse in UM6578 PS/2 port
$43     裕兴 (Yùxìng) Mouse via $4016
$44     小霸王 (Xiǎobàwáng, a.k.a. Subor) Keyboard plus 裕兴 (Yùxìng) Mouse mouse in $4016
$45     Gigggle TV Pump
$46     步步高 (Bùbùgāo, a.k.a. BBK) Keyboard plus R90-rotated PS/2 mouse in $4017
$47     Magical Cooking
$48     SNES Mouse ($4017)
$49     Zapper ($4016)
$4A     Arkanoid Vaus Controller (Prototype)
$4B     TV 麻雀 Game (TV Mahjong Game) Controller
$4C     麻雀激闘伝説 (Mahjong Gekitou Densetsu) Controller
$4D     小霸王 (Xiǎobàwáng, a.k.a. Subor) Keyboard plus X-inverted PS/2 mouse in $4017
$4E     IBM PC/XT Keyboard
$4F     小霸王 (Xiǎobàwáng, a.k.a. Subor) Keyboard plus Mega Book Mouse
$50     Hori Track
```

Notes:

- The Famicom Four Players Adapter ($03) is denoted only if the additional controllers provide *independent* 3P/4P input, not if they just alias the built-in 1P/2P controllers.
- So far, there have been no games that provide independent 3P/4P input solely through the ["Hori"](https://www.nesdev.org/wiki/Four_player_adapters#Hori_4_Players_Adapter) protocol, which is why there has been no value assigned for it yet.
- For Vs. System games that do not care which stick is used and therefore could be denoted either with value $04 or $05, use value $04.
- Value $06 originally denoted "Pinball (Japan)" and was thought to represent a unique wiring variant, but was since found to represent a peculiar MAME behavior that MAME has since removed. It has been reassigned to a method of simultaneously connecting two four-player adapters providing 8-player input.
- "Family Trainer Side A" ($0D) and "Pokkun Moguraa Tap-tap Mat" ($1A) use logically equivalent mat layouts with identical interfaces.
- "Two Vaus Controllers plus Famicom Data Recorder" ($11) can be trivially emulated as just connecting a Famicom Vaus controller, or sophisticatedly emulated as "Connect two daisy-chained Vaus controllers on startup, disconnect them and connect Family BASIC keyboard with Data Recorder when the user selects Tape Playback or Tape Record from the emulator's user interface; detach these and re-connect the two Vaus controllers when the user selects Tape Stop".
- "Double-Fisted" ($1C) means Player 1 takes controller 1 into the left hand and controller 2 into the right hand, and player 2 takes controller 3 into the left hand and controller 4 into the right hand, each rotated 90 degrees clockwise, so that the D-Pad is on top. This assumes a Four Score is connected, which allows two players to use two controllers at once (Smash T.V.) if the game supports two players.
- The difference between "Famicom Data Recorder" ($20) and "Family BASIC Keyboard" ($23) is that although $20 emulates the Family BASIC keyboard's response to strobe, no actual emulated keyboard input is registered ("silent" keyboard), allowing desktop emulators to keep allowing the use of the host's keyboard for other purposes (such as D-Pad input), and not necessitating the display of an on-screen keyboard on mobile emulators.
- "Multicart" ($2A) is only used if any game on that multicart actually uses expansion port devices. As these will be mostly Zapper games, emulating an expansion port Zapper together with two standard controllers is the simplest way of implementing this value. Such an approach will fail with multicarts that contain the game *Armadillo*, as that game's IGS [Battle Box](https://www.nesdev.org/wiki/Battle_Box) code will be distracted by the Zapper's bit 3 indicating that light has not been sensed.
- Because the [Subor Mouse](https://www.nesdev.org/wiki/Subor_Mouse)'s movements are detected by non-mouse-aware programs as the equivalent response of a [standard controller](https://www.nesdev.org/wiki/Standard_controller), care must be taken to only assign values $28 and $36 if the *amount* of the movement is actually interpreted.
- The [PowerPak](https://www.nesdev.org/wiki/PowerPak)'s official loader considers any .NES file with a non-zero byte 15 to be invalid, and will fail to load the ROM. A [patched N.MAP loader](https://forums.nesdev.org/viewtopic.php?p=283943#p283943) is available.

#### Version History

- 2006-09-18 - Original version of specification by kevtris.
  - [NES 2.0 "Official" Specification](https://forums.nesdev.org/viewtopic.php?p=17727#p17727)
- 2019-01-02 - Additions by NewRisingSun.
  - [Additions proposal by NewRisingSun](https://forums.nesdev.org/viewtopic.php?f=3&t=17213&start=45#p220624)
  - Flags 7: adds [Extended Console Type](https://www.nesdev.org/wiki/NES_2.0#Extended_Console_Type) value
  - Flags 12: adds [Dendy](https://www.nesdev.org/wiki/NES_2.0#CPU/PPU_Timing) value
  - Flags 13: adds [Extended Console Type](https://www.nesdev.org/wiki/NES_2.0#Extended_Console_Type) field
  - Flags 14: adds [miscellaneous ROM](https://www.nesdev.org/wiki/NES_2.0#Miscellaneous_ROM_Area) specifier
  - Flags 15: adds [Default Expansion Device](https://www.nesdev.org/wiki/NES_2.0#Default_Expansion_Device)

#### See Also

- [NES 2.0 submappers](https://www.nesdev.org/wiki/NES_2.0_submappers) - disambiguation for mappers that were under-specified in iNES 1
- [NES 2.0 header for ca65](https://www.nesdev.org/wiki/NES_2.0_header_for_ca65) - macro header generator for ca65 assembly
- [NES 2.0 header for cc65](https://www.nesdev.org/wiki/NES_2.0_header_for_cc65) - macro header generator for cc65 C code

#### References

- [Original proposal by kevtris](https://forums.nesdev.org/viewtopic.php?p=17727#p17727)
- [Additions proposal by NewRisingSun](https://forums.nesdev.org/viewtopic.php?f=3&t=17213&start=45#p220624)
- [NES 2.0 XML Database, with link to Python script for applying it to a ROM files collection](https://forums.nesdev.org/viewtopic.php?t=19940)

<!-- /item: fileformat__nes-2-0 -->

## NES 2.0 header for ca65

<!-- source: NESdev Wiki:NES 2.0 header for ca65 -->
<!-- item: fileformat__nes-2-0-header-for-ca65 -->

**分類:** ファイル形式

### 書式

`NES 2.0 header for ca65`

最終編集: 2025-05-08T19:41:00Z rev 22653。出典: https://www.nesdev.org/wiki/NES_2.0_header_for_ca65

### 説明

This macro pack for ca65 constructs a 16-byte [NES 2.0](https://www.nesdev.org/wiki/NES_2.0) header.

A port for cc65 C code is available [NES 2.0 header for cc65](https://www.nesdev.org/wiki/NES_2.0_header_for_cc65)

```
;
; NES 2.0 header generator for ca65 (nes2header.inc)
; 
; Copyright 2016 Damian Yerrick
; Copying and distribution of this file, with or without
; modification, are permitted in any medium without royalty provided
; the copyright notice and this notice are preserved in all source
; code copies.  This file is offered as-is, without any warranty.
;

;;
; Puts ceil(log2(sz / 64)) in logsz, which should be
; local to the calling macro.  Used for NES 2 RAM sizes.
.macro _nes2_logsize sz, logsz
  .assert sz >= 0 .and sz <= 1048576, error, "RAM size must be 0 to 1048576"
  .if sz < 1
    logsz = 0
  .elseif sz <= 128
    logsz = 1
  .elseif sz <= 256
    logsz = 2
  .elseif sz <= 512
    logsz = 3
  .elseif sz <= 1024
    logsz = 4
  .elseif sz <= 2048
    logsz = 5
  .elseif sz <= 4096
    logsz = 6
  .elseif sz <= 8192
    logsz = 7
  .elseif sz <= 16384
    logsz = 8
  .elseif sz <= 32768
    logsz = 9
  .elseif sz <= 65536
    logsz = 10
  .elseif sz <= 131072
    logsz = 11
  .elseif sz <= 262144
    logsz = 12
  .elseif sz <= 524288
    logsz = 13
  .else
    logsz = 14
  .endif
.endmacro

;;
; Sets the PRG ROM size to sz bytes. Must be multiple of 16384;
; should be a power of 2.
; example: nes2prg 131072
.macro nes2prg sz
.local sz1
  sz1 = (sz) / 16384
_nes2_prgsize = <sz1
_nes2_prgsizehi = >sz1
.endmacro

;;
; Sets the CHR ROM size to sz bytes. Must be multiple of 8192;
; should be a power of 2.  Default is 0, meaning only CHR RAM.
; example: nes2chr 32768
.macro nes2chr sz
.local sz1
  sz1 = (sz) / 8192
_nes2_chrsize = <sz1
_nes2_chrsizehi = >sz1
.endmacro

;;
; Sets the (not battery-backed) work RAM size in bytes.
; Default is 0.
.macro nes2wram sz
.local logsz
  _nes2_logsize sz, logsz
  _nes2_wramsize = logsz
.endmacro

;;
; Sets the battery-backed work RAM size in bytes.  Default is 0.
.macro nes2bram sz
.local logsz
  _nes2_logsize sz, logsz
  _nes2_bramsize = logsz
.endmacro

;;
; Sets the (not battery-backed) CHR RAM size in bytes.  Default is 0
; if CHR ROM or battery-backed CHR RAM is defined; otherwise 8192.
.macro nes2chrram sz
.local logsz
  _nes2_logsize sz, logsz
  _nes2_chrramsize = logsz
.endmacro

;;
; Sets the battery-backed CHR RAM size in bytes.  Default is 0.
.macro nes2chrbram sz
.local logsz
  _nes2_logsize sz, logsz
  _nes2_chrbramsize = logsz
.endmacro

;;
; Sets nametable arrangement to one of these values:
; 'V' (vertical arrangement, horizontal mirroring)
; 'H' (horizontal arrangement, vertical mirroring)
; '4' (four-screen VRAM)
; 218 (four-screen and vertical bits on, primarily for mapper 218)
; Default is 'V'.
.macro nes2arrange arr
.local mi1
  mi1 = arr
  .if mi1 = 'v' .or mi1 = 'V'
    _nes2_mirror = 0
  .elseif mi1 = 'h' .or mi1 = 'H'
    _nes2_mirror = 1
  .elseif mi1 = '4'
    _nes2_mirror = 8
  .elseif mi1 = 218
    _nes2_mirror = 9
  .else
    .assert 0, error, "Nametable arrangement must be 'H', 'V', or '4'"
  .endif
.endmacro

;;
; Same as nes2arrange, except 'H' and 'V' are swapped to use the
; "mirroring" terminology introduced by the emulation scene.
.macro nes2mirror mir
.local mi1
  mi1 = mir
  .if mi1 = 'h' .or mi1 = 'H'
    _nes2_mirror = 0
  .elseif mi1 = 'v' .or mi1 = 'V'
    _nes2_mirror = 1
  .elseif mi1 = '4'
    _nes2_mirror = 8
  .elseif mi1 = 218
    _nes2_mirror = 9
  .else
    .assert 0, error, "Nametable mirroring must be 'H', 'V', or '4'"
  .endif
.endmacro

;;
; Sets the mapper (board class) ID.  For example, MMC3 is usually
; mapper 4, but TLSROM is 118 and TQROM is 119.  Some mappers have
; variants.
.macro nes2mapper mapperid, submapper
.local mi1, ms1
  mi1 = mapperid
  .assert mi1 >= 0 .and mi1 < 4096, error, "Mapper must be 0 to 4095"
  .ifnblank submapper
    .assert ms1 >= 0 .and ms1 < 16, error, "Submapper must be 0 to 15"
    ms1 = submapper
  .else
    ms1 = 0
  .endif
  _nes2_mapper6 = (mi1 & $0F) << 4
  _nes2_mapper7 = mi1 & $F0
  _nes2_mapper8 = (mi1 >> 8) | (ms1 << 4)
.endmacro

;;
; Sets the ROM's intended TV system:
; 'N' for NTSC NES/FC/PC10
; 'P' for PAL NES
; 'N','P' for dual compatible, preferring NTSC
; 'P','N' for dual compatible, preferring PAL NES
; Default is 'N'.
.macro nes2tv tvsystem, dual_compatible
.local tv1, tv2
  tv1 = tvsystem
  .ifnblank dual_compatible
    tv2 = $02
  .else
    tv2 = $00
  .endif
  .if tv1 = 'n' .or tv1 = 'N'
    _nes2_tvsystem = $00 | tv2
  .elseif tv1 = 'p' .or tv1 = 'P'
    _nes2_tvsystem = $01 | tv2
  .else
    .assert 0, error, "TV system must be 'N' or 'P'"
  .endif
.endmacro

;;
; Writes the header configured by previous nes2 macros.
.macro nes2end
.local battery_bit
  ; Apply defaults
  .ifndef _nes2_chrsize
    nes2chr 0
  .endif
  .ifndef _nes2_mirror
    nes2arrange 'V'
  .endif
  .ifndef _nes2_wramsize
    nes2wram 0
  .endif
  .ifndef _nes2_bramsize
    nes2bram 0
  .endif
  .ifndef _nes2_chrbramsize
    nes2chrbram 0
  .endif
  .ifndef _nes2_chrramsize
    .if _nes2_chrsize .or _nes2_chrsizehi .or _nes2_chrbramsize
      nes2chrram 0
    .else
      nes2chrram 8192
    .endif
  .endif
  .ifndef _nes2_tvsystem
    nes2tv 'N'
  .endif
  .if _nes2_bramsize .or _nes2_chrbramsize
    battery_bit = $02
  .else
    battery_bit = $00
  .endif

  .pushseg
  .segment "INESHDR"
  .byte "NES",$1A
  .byte _nes2_prgsize, _nes2_chrsize
  .byte _nes2_mapper6 | _nes2_mirror | battery_bit
  .byte _nes2_mapper7 | $08  ; not supporting vs/pc10 yet

  .byte _nes2_mapper8
  .byte (_nes2_chrsizehi << 4) | _nes2_prgsizehi
  .byte (_nes2_bramsize << 4) | _nes2_wramsize
  .byte (_nes2_chrbramsize << 4) | _nes2_chrramsize

  .byte _nes2_tvsystem, 0, 0, 0
  .popseg
.endmacro
```

#### Linker script requirement

Your linker configuration file will need to have a segment called `INESHDR` in the first ROM memory area.

```
MEMORY {
  HEADER: start = 0, size = $0010, type = ro, file = %O, fill=yes, fillval=$00;
  # Other memory area definitions appropriate for your board
}
SEGMENTS {
  INESHDR:  load = HEADER, type = ro, align = $10;
  # Other segment definitions appropriate for your board
}
```

#### Examples

A [CNROM](https://www.nesdev.org/wiki/CNROM) board with vertical arrangement (V pad bridged, also called horizontal [mirroring](https://www.nesdev.org/wiki/Mirroring)) for NTSC systems:

```
.include "nes2header.inc"
nes2mapper 3
nes2prg 32768
nes2chr 32768
nes2arrange 'V'
nes2tv 'N'
nes2end
```

An [SLROM](https://www.nesdev.org/wiki/MMC1) board with 128 KiB PRG ROM, 128 KiB CHR ROM, 8 KiB battery-backed WRAM, and PAL-preferred but dual-compatible program:

```
.include "nes2header.inc"
nes2mapper 1
nes2prg 131072
nes2chr 131072
nes2bram 8192
nes2tv 'P','N'
nes2end
```

An [MMC3](https://www.nesdev.org/wiki/MMC3) board with 512 KiB PRG ROM, 32 KiB CHR RAM, and NTSC-only program:

```
.include "nes2header.inc"
nes2mapper 4
nes2prg 524288
nes2chrram 32768
nes2tv 'N'
nes2end
```

<!-- /item: fileformat__nes-2-0-header-for-ca65 -->

## NES 2.0 header for cc65

<!-- source: NESdev Wiki:NES 2.0 header for cc65 -->
<!-- item: fileformat__nes-2-0-header-for-cc65 -->

**分類:** ファイル形式

### 書式

`NES 2.0 header for cc65`

最終編集: 2022-12-21T03:25:03Z rev 20145。出典: https://www.nesdev.org/wiki/NES_2.0_header_for_cc65

### 説明

A cc65 compatible header file for generating a [NES 2.0](https://www.nesdev.org/wiki/NES_2.0) with macros

The original ASM version for ca65 is available [NES 2.0 header for ca65](https://www.nesdev.org/wiki/NES_2.0_header_for_ca65)

```
/**
 * NES 2.0 header generator for cc65 (nes2header.h)
 * 
 * USAGE: Generates a header for the NES2 format with C macros
 *
 * NES2_HEADER(segmentname) - Creates a NES header in the segment provided by segment name.
 * The values can be configured using all the of the options described below.
 *
 * EXAMPLE:
 * 
 * #define NES2_MAPPER 4    // REQUIRED: Choose mapper number 4
 * #define NES2_PRG 65536   // REQUIRED: With 64kb PRG ROM
 * #define NES2_BRAM 8192   // And 8kb PRG RAM
 * #define NES2_MIRROR 'V'  // Vertical screen mirroring
 * #define NES2_TV 'N'      // For NTSC tvs
 * NES2_HEADER("INESHDR");  // and now build the header into the segment named `INESHDR`
 * 
 * DESCRIPTION: The following values can be defined to set the corresponding NES 2.0 header fields
 *
 * - NES2_MAPPER, NES2_SUBMAPPER
 *    Sets the mapper (board class) ID.  For example, MMC3 is usually
 *    mapper 4, but TLSROM is 118 and TQROM is 119.  Some mappers have
 *    variants.
 *    NO DEFAULT (Required)
 *    Example: (sets the mapper to MMC3 with submapper variant 1 used by StarTropics)
 *     #define NES2_MAPPER 4
 *     #define NES2_SUBMAPPER 1
 * 
 * - NES2_PRG
 *    Sets the PRG ROM size to sz bytes. Must be multiple of 16384;
 *    should be a power of 2.
 *    NO DEFAULT (Required)
 *    Example: #define NES2_PRG 131072
 * 
 * - NES2_CHR
 *    Sets the CHR ROM size to sz bytes. Must be multiple of 8192;
 *    should be a power of 2.
 *    Default value: 0
 *    Example: #define NES2_CHR 32768
 * 
 * - NES2_WRAM
 *    Sets the (not battery-backed) work RAM size in bytes.
 *    Default is 0.
 *    Example: #define NES2_WRAM 8192
 * 
 * - NES2_BRAM
 *    Sets the battery-backed work RAM size in bytes.
 *    Default is 0.
 *    Example: #define NES2_BRAM 8192
 * 
 * - NES2_CHRBRAM
 *    Sets the battery-backed CHR RAM size in bytes.
 *    Default is 0.
 *    Example: #define NES2_CHRBRAM 8192
 * 
 * - NES2_MIRROR
 *    Sets the mirroring to one of these values:
 *    'H' (horizontal mirroring, vertical arrangement)
 *    'V' (vertical mirroring, horizontal arrangement)
 *    '4' (four-screen VRAM)
 *    '8' (four-screen and vertical bits on, primarily for mapper 218)
 *    Default is 'H'
 *    Example: #define NES2_MIRROR 'V'
 * 
 * - NES2_TV
 *    Sets the ROM's intended TV system:
 *    'N' for NTSC NES/FC/PC10
 *    'P' for PAL NES
 *    '1' for dual compatible, preferring NTSC
 *    '2' for dual compatible, preferring PAL NES
 *    Default is 'N'
 *    Example: #define NES2_TV '1'
 * 
 * Original ca65 macro Copyright 2016 Damian Yerrick
 * cc65 macro Copyright 2022 James Rowe
 * Copying and distribution of this file, with or without
 * modification, are permitted in any medium without royalty provided
 * the copyright notice and this notice are preserved in all source
 * code copies.  This file is offered as-is, without any warranty.
 * 
 */

#ifndef NES2HEADER_P_H
#define NES2HEADER_P_H

#ifndef NES2_SUBMAPPER
  #define NES2_SUBMAPPER 0x0
#endif //NES2_SUBMAPPER

// Define the bytes for the mapper fields
#define _NES2_MAPPER6 (((NES2_MAPPER) & 0x0F) << 4)
#define _NES2_MAPPER7 ((NES2_MAPPER) & 0xF0)
#define _NES2_MAPPER8 (((NES2_MAPPER) >> 8) | ((NES2_SUBMAPPER) << 4))

#define _NES2_PRG_SIZE (((NES2_PRG) / 16384) & 0xFF)
#define _NES2_PRG_SIZE_HI ((((NES2_PRG) / 16384) >> 8) & 0xFF)

// Define the defaults for the constants
#ifdef NES2_CHR
  #define _NES2_CHR_SIZE (((NES2_CHR) / 8192) & 0xFF)
  #define _NES2_CHR_SIZE_HI ((((NES2_CHR) / 8192) >> 8) & 0xFF)
#else
  #define _NES2_CHR_SIZE 0
  #define _NES2_CHR_SIZE_HI 0
#endif //NES2_CHR_SIZE

// Helper function: Computes ceil(log2(sz / 64)) Used for NES2 RAM sizes.
#define _NES2_ERROR -1
#define _NES2_LOGSIZE(sz) \
  (((sz) < 1L)       ? 0  : \
   ((sz) <= 128L)    ? 1  : \
   ((sz) <= 256L)    ? 2  : \
   ((sz) <= 512L)    ? 3  : \
   ((sz) <= 1024L)   ? 4  : \
   ((sz) <= 2048L)   ? 5  : \
   ((sz) <= 4096L)   ? 6  : \
   ((sz) <= 8192L)   ? 7  : \
   ((sz) <= 16384L)  ? 8  : \
   ((sz) <= 32768L)  ? 9  : \
   ((sz) <= 65536L)  ? 10 : \
   ((sz) <= 131072L) ? 11 : \
   ((sz) <= 262144L) ? 12 : \
   ((sz) <= 524288L) ? 13 : \
   ((sz) <= 1048576L)? 14 : _NES2_ERROR)

#define _NES2_MIRROR_HELPER(x) \
    (((x) == 'h' || (x) == 'H') ? 0 : \
     ((x) == 'v' || (x) == 'V') ? 1 : \
     ((x) == '4') ? 8 : \
     ((x) == '8') ? 9 : _NES2_ERROR)

#ifdef NES2_MIRROR
  #define _NES2_MIRROR_OUT (_NES2_MIRROR_HELPER(NES2_MIRROR))
#else
  #define _NES2_MIRROR_OUT (_NES2_MIRROR_HELPER('H'))
#endif //NES2_MIRROR

#ifdef NES2_WRAM
  #define _NES2_WRAM_SIZE (_NES2_LOGSIZE(NES2_WRAM))
#else
  #define _NES2_WRAM_SIZE (_NES2_LOGSIZE(0))
#endif //NES2_WRAM

#ifdef NES2_BRAM
  #define _NES2_BRAM_SIZE (_NES2_LOGSIZE(NES2_BRAM))
#else
  #define _NES2_BRAM_SIZE (_NES2_LOGSIZE(0))
#endif //NES2_BRAM

#ifdef NES2_CHRBRAM
  #define _NES2_CHRBRAM_SIZE (_NES2_LOGSIZE(NES2_CHRBRAM))
#else
  #define _NES2_CHRBRAM_SIZE (_NES2_LOGSIZE(0))
#endif //NES2_CHRBRAM

#ifdef NES2_CHRRAM
  #define _NES2_CHRRAM_SIZE (_NES2_LOGSIZE(NES2_CHRRAM))
#else
  // CHRRAM size depends on if the mapper has CHRBRAM or CHR already defined 
#define _NES2_CHRRAM_SIZE \
  ((((_NES2_CHR_SIZE) + _NES2_CHR_SIZE_HI + (_NES2_CHRBRAM_SIZE)) > 0) ? 0 : _NES2_LOGSIZE(32768L))
#endif

// Battery bit is set if we have either BRAM or CHRBRAM
#define _NES2_BATTERY_BIT \
  ((((_NES2_BRAM_SIZE) + (_NES2_CHRBRAM_SIZE)) > 0) ? 0x02 : 0x0)

#define _NES2_TV_HELPER(x) \
    (((x) == 'n' || (x) == 'N') ? 0 : \
     ((x) == 'p' || (x) == 'P') ? 1 : \
     ((x) == '1') ? 2 : \
     ((x) == '2') ? 3 : -1)

#ifdef NES2_TV
  #define _NES2_TV_SYSTEM _NES2_TV_HELPER(NES2_TV)
#else
  #define _NES2_TV_SYSTEM _NES2_TV_HELPER('N')
#endif //NES2_TV

#define _NES2_STRINGIFY(a) #a

#define NES2_HEADER(segment) \
  _Pragma( _NES2_STRINGIFY( rodata-name ## ( ## push, ## segment ## ) ## ) ); \
  _Static_assert (_NES2_WRAM_SIZE != _NES2_ERROR, "WRAM size must be 0 to 1048576"); \
  _Static_assert (_NES2_BRAM_SIZE != _NES2_ERROR, "BRAM size must be 0 to 1048576"); \
  _Static_assert (_NES2_CHRBRAM_SIZE != _NES2_ERROR, "CHRBRAM size must be 0 to 1048576"); \
  _Static_assert (_NES2_MIRROR_OUT != _NES2_ERROR, "Mirroring mode must be 'H', 'V', '4', or '8'"); \
  _Static_assert (_NES2_TV_SYSTEM != _NES2_ERROR, "TV system must be 'N', 'P', '1', or '2'"); \
  const unsigned char nes2header[16] = {\
    'N', 'E', 'S', 0x1A,\
    _NES2_PRG_SIZE, _NES2_CHR_SIZE,\
    _NES2_MAPPER6 | _NES2_MIRROR_OUT | _NES2_BATTERY_BIT, \
    _NES2_MAPPER7 | 0x08, \
    _NES2_MAPPER8, \
    (_NES2_CHR_SIZE_HI << 4) | _NES2_PRG_SIZE_HI, \
    (_NES2_BRAM_SIZE << 4) | _NES2_WRAM_SIZE, \
    (_NES2_CHRBRAM_SIZE << 4) | _NES2_CHRRAM_SIZE, \
    _NES2_TV_SYSTEM, 0, 0, 0 \
  };\
  _Pragma("rodata-name(pop)");

#endif //NES2HEADER_P_H
```

#### Linker script requirement

Your linker configuration file will need to have a segment for the header in the first ROM memory area. This segment can have any name, but should have 16 bytes of size.

```
MEMORY {
  HEADER: start = 0, size = $0010, type = ro, file = %O, fill=yes, fillval=$00;
  # Other memory area definitions appropriate for your board
}
SEGMENTS {
  INESHDR:  load = HEADER, type = ro, align = $10;
  # Other segment definitions appropriate for your board
}
```

#### Examples

A [CNROM](https://www.nesdev.org/wiki/CNROM) board with horizontal [mirroring](https://www.nesdev.org/wiki/Mirroring) (V pad) for NTSC systems:

```
#include "nes2header.h"
#define NES2_MAPPER 3
#define NES2_PRG 32768
#define NES2_CHR 32768
#define NES2_MIRROR 'H'
#define NES2_TV 'N'
NES2_HEADER("INESHDR");
```

An [SLROM](https://www.nesdev.org/wiki/MMC1) board with 128 KiB PRG ROM, 128 KiB CHR ROM, 8 KiB battery-backed WRAM, and PAL-preferred but dual-compatible program:

```
#include "nes2header.inc"
#define NES2_MAPPER 1
#define NES2_PRG 131072
#define NES2_CHR 131072
#define NES2_BRAM 8192
#define NES2_TV 'P','N'
NES2_HEADER("INESHDR");
```

An [MMC3](https://www.nesdev.org/wiki/MMC3) board with 512 KiB PRG ROM, 32 KiB CHR RAM, and NTSC-only program:

```
#include "nes2header.inc"
#define NES2_MAPPER 4
#define NES2_PRG 524288
#define NES2_CHRRAM 32768
#define NES2_TV 'N'
NES2_HEADER("INESHDR");
```

<!-- /item: fileformat__nes-2-0-header-for-cc65 -->

## NSFDRV

<!-- source: NESdev Wiki:NSFDRV -->
<!-- item: fileformat__nsfdrv -->

**分類:** ファイル形式

### 書式

`NSFDRV`

最終編集: 2026-03-10T06:41:51Z rev 23613。出典: https://www.nesdev.org/wiki/NSFDRV

### 説明

**NSFDRV** is an 8-byte header ID in the ROM of an [NSF](https://www.nesdev.org/wiki/NSF) file used to identify the sound driver used.

#### Usage and applications

- NSF players can use this ID to identify old sound drivers developed with inaccurate emulation, and therefore patch the drivers accordingly.

- Authors can assert that their NSF is original (i.e. NSF is not ripped from a ROM).

- In sound driver bug reporting, the developer can use this ID to identify the driver version.

#### File Format

The tag consists of 8 bytes on the actual program data of the NSF file.

Since the program data follows immediately after the NSF header, these 8 bytes are defined as follows:

```
Offset          Bytes   Function
-------------------------------------------------
$0000 - $007F   128     NSF Header
$0080 - $0085   6       Sound driver ID
$0086           1       Major version number
$0087           1       Minor version number
```

#### List of NSFDRV sound driver IDs

- OFGS (<http://offgao.no-ip.org/ofgs/>)

```
ASCII  :      "OFGS  "
Binary :      $4F $46 $47 $53 $20 $20
```

- FamiTracker NSF Driver (<http://www.famitracker.com>)

```
ASCII  :      "FTDRV "
Binary :      $46 $54 $44 $52 $56 $20
```

- NES Sound Driver & Library (<https://github.com/Shaw02/nsdlib>)

```
ASCII  :      "NSDL  "
Binary :      $4E $53 $44 $4C $20 $20
```

A blank NSFDRV ID may be used for sound drivers under development.

```
ASCII  :      "      "
Binary :      $20 $20 $20 $20 $20 $20
```

#### Player implementations

The following players implement NSFDRV identification:

- [TNS-HFC4](https://www.nesdev.org/wiki/TNS-HFC#TNS-HFC4)
- hoot

<!-- /item: fileformat__nsfdrv -->

## Nintendo header

<!-- source: NESdev Wiki:Nintendo header -->
<!-- item: fileformat__nintendo-header -->

**分類:** ファイル形式

### 書式

`Nintendo header`

最終編集: 2025-11-03T04:50:35Z rev 23224。出典: https://www.nesdev.org/wiki/Nintendo_header

### 説明

Around a third of licensed Nintendo NES games have at least part of a header present before their CPU vectors.<sup>[[1]](https://www.nesdev.org/wiki/Nintendo_header#cite_note-1)</sup> The [FamicomBox](https://www.nesdev.org/wiki/FamicomBox) reads this header to determine the validity and title of an inserted game. Homebrew games can include this header for compatibility with FamicomBox consoles that have been modified to bypass the CIC. A script is able to generate valid headers.<sup>[[2]](https://www.nesdev.org/wiki/Nintendo_header#cite_note-2)</sup>

The info in these headers is frequently incomplete and/or inaccurate. Value $00 or $FF is often used for empty fields.

- **$FFE0-$FFEF** : Title of the game, right-justified and in the specified encoding. See title encoding and title length below. Left-justifying, padding on the right with spaces, and setting a max length is acceptable, but nonstandard. The title is often abbreviated, a code, wrongly-justified, or incorrect.
- **$FFF0-$FFF1** : PRG checksum (NROM/CNROM/UNROM: the whole PRG-ROM; GNROM: each 32 KiB bank; MMC: the last 16 KiB). Sum of all bytes in the relevant area, excluding the two PRG checksum bytes. Big-endian.
- **$FFF2-$FFF3** : CHR checksum. $0000 if RAM. Big-endian.
- **$FFF4** : Data sizes and type. Although PRG size 0 is intended to mean 8 KiB, no game ever used it this way.
  - D7-D4: PRG size (0 = 8 or 64 KiB, 1 = 16 KiB, 2 = 32 KiB, 3 = 128 KiB, 4 = 256 KiB, 5 = 512 KiB)
  - D3: CHR type (0 = CHR ROM, 1 = CHR RAM)
  - D2-D0: CHR size (0 = 8 KiB, 1 = 16 KiB, 2 = 32 KiB, 3 = 64 or 128 KiB, 4 = 256 KiB)
- **$FFF5** : Board type.
  - D7: Nametable [arrangement](https://www.nesdev.org/wiki/Mirroring) (0 = Horizontal arrangement, 1 = Vertical arrangement). Inverse of [iNES mirroring bit](https://www.nesdev.org/wiki/INES#Flags_6). If mapper-controlled, this is supposed to be 0, but in practice is often 1, perhaps indicating a primary arrangement.
  - D6-D0: Mapper (0 = NROM, 1 = CNROM, 2 = UNROM, 3 = GNROM, 4 = MMC (any)). Determines which area to checksum.
- **$FFF6** : Title encoding (0 = No title entered, 1 = ASCII ($20-3F and $41-5A allowed), 2 = [JIS X 0201](https://en.wikipedia.org/wiki/JIS_X_0201) (possibly [Shift JIS](https://en.wikipedia.org/wiki/Shift_JIS)?)). The JIS X 0201 encoding appears to support at least the ASCII encoding plus single-byte katakana characters.
- **$FFF7** : Title length - 1 (0 = No title entered, 1-15 = 2-16 bytes). Unknown if 1-byte titles are supported, but using a 2-byte title padded on the right with a space is equivalent. Title lengths are frequently off by one.
- **$FFF8** : [Licensee code](https://www.nesdev.org/wiki/Licensee_codes) (0 = No code entered).
- **$FFF9** : Header validation byte. 8-bit checksum of $FFF2-$FFF9 should = 0.

#### FamicomBox compatibility

The FamicomBox is the only device known to use the Nintendo header. Its firmware cartridge validates game cartridges using the header validation byte and the PRG checksum. If these are both correct, the game is marked as valid and the header title is copied, and otherwise, the game is looked up in the [firmware cartridge's database](https://www.nesdev.org/wiki/FamicomBox_database) for a match. Titles are assumed to use ASCII encoding; the title encoding byte is ignored.

As part of validation, the FamicomBox performs writes to the game cartridge's mapper. It does this by searching forward from $8000-FFFF, ANDing each byte by a write mask and comparing against the write value. If they match, the value at that ROM address is read and then written back. This is done to avoid bus conflicts. If no match is found, $0000 is read and written, instead.

The sequence of operations for validating a cartridge are as follows:

1. The slot is checked for whether it contains a cartridge by checking 17 addresses for any non-$FF value. These addresses are: $0000, $8000, $8001, $8002, $8004, $8008, $8010, $8020, $8040, $8080, $8100, $8200, $8400, $8800, $9000, $A000, $C000. If only $FF is found, the slot is skipped. Note that the check on $0000 appears to result in false positives and so it is the CIC that normally identifies an empty slot.
2. The mapper is written with value $00 and mask $FF.
3. The header is validated by verifying that $FFF2-FFF9 sum to 0. If they do not, the validation process is stopped and the database is checked.
4. The PRG checksum is calculated based on the cartridge's mapper type. The bytes at $FFF0 and $FFF1 are each subtracted from this sum and the result is compared to $FFF0-FFF1 (big endian). If they do not match, the validation process is stopped and the database is checked. Note that the bank is not changed between completing the sum and using the header's PRG checksum values.
  - **NROM/CNROM**: The PRG size is determined by looking for the largest range containing unique data ($E000-FFFF if $C000-DFFF and $E000-FFFF match, $C000-FFFF if $8000-BFFF and $C000-EFFF match, and $8000-FFFF otherwise). This range is summed.
  - **UNROM**: A single checksum is created by summing 8 banks together. The 8 banks are loaded by writing $00-07 with mask $07 to the mapper. For each bank, $8000-BFFF is summed into the combined total.
  - **GNROM**: Each of 4 banks is individually checked, so each requires its own checksum at $FFF0-FFF1. The 4 banks are loaded by writing $00, $10, $20, and $30 with mask $30 to the mapper. For each bank, $8000-FFFF is summed.
  - **MMC**: $C000-FFFF is summed.
  - **Other**: The match automatically fails.
5. The title length at $FFF7 is checked. If it isn't in the range $01-0F, the title is considered invalid, so a 16-byte title of value $20 (space) is used and the slot is marked as valid with an invalid title. Otherwise, the right-aligned title is copied from $FFE0-FFEF and stored left-aligned, the remaining space on the right is padded with value $20, and the slot is marked as valid with a valid title. Note that 1-character titles will be seen as invalid, but this can be fixed by incrementing the length and suffixing the title with a space. Any bytes to the left of the used portion of the title are free for general-purpose use.

For database lookups, $00 with mask $FF is written to the mapper and then the NROM/CNROM-style checksum is calculated. $FFF0-FFF1 are not subtracted from this checksum.

##### Caveats for particular mappers

UNROM The checksum routine avoids bus conflicts by searching ROM for the first byte in the currently-loaded $8000-FFFF region whose low 3 bits match the target bank number, reading that byte, and writing it back. This causes problems with variants supporting more than 8 banks, such as UOROM, because the remaining bits will depend on the value that was found by the search, so a checksum generator must perform this search to find which of the 8 banks are visited when calculating the checksum. For 64 KiB UNROM, such as [240p Test Suite](https://github.com/pinobatch/240p-test-mini), the checksum routine reads each of the four banks twice. Thus, it double counts every byte, but still subtracts the checksum bytes only once. The checksum value must account for this. A potential strategy is to generate a checksum, and then reduce the value of an unused byte by half the sum of the two checksum bytes. AxROM and BxROM The header does not support these mapper types. The Japanese release of Battletoads uses AOROM and has a header that claims to be UNROM, but its checksum does not adhere to UNROM rules. These are best supported using the NROM or MMC types and placing the header information in the first bank. MMC1 The mapper is not reset before the checksum is read, so the last bank may not be fixed to $C000-FFFF. Therefore, every bank that could be mapped there at power-on needs its own header with its own checksum. MMC3, most VRCs, FME-7 These mappers have a fixed bank at $E000-$FFFF and an unpredictable switchable bank at $C000-$DFFF. To get the checksum to match, either the $00 mapper write needs to be used to make this region predictable, or the sum of all 8 KiB banks that can be mapped there must be identical. For MMC3, placing $00 at the start of the second-last bank will send this write to the [bank select register](https://www.nesdev.org/wiki/MMC3#Bank_select_($8000-$9FFE,_even)) at $8000 if the mapper starts in PRG ROM bank mode 1, fixing $C000-DFFF to the second-last bank. Note that power-on state may be consistent for variants of these mappers, and Super Chinese 2 for FamicomBox (Sharp MMC3B) relies on starting in PRG ROM bank mode 0.

In general, the MMC mapper type is likely the best fit for any given project, with the header and checksum included in any place that can be loaded after a write of $00 to first of any address that can contain $00.

#### References

1. [↑](https://www.nesdev.org/wiki/Nintendo_header#cite_ref-1) [Forum post:](https://forums.nesdev.org/viewtopic.php?p=57051#p57051) Survey of headers in commercial games
2. [↑](https://www.nesdev.org/wiki/Nintendo_header#cite_ref-2) [GitHub:](https://github.com/pinobatch/240p-test-mini/blob/master/nes/tools/sssfix.py) PinoBatch's Nintendo header script

<!-- /item: fileformat__nintendo-header -->

## PC10 ROM-Images

<!-- source: NESdev Wiki:PC10 ROM-Images -->
<!-- item: fileformat__pc10-rom-images -->

**分類:** ファイル形式

### 書式

`PC10 ROM-Images`

最終編集: 2023-01-28T23:03:14Z rev 20311。出典: https://www.nesdev.org/wiki/PC10_ROM-Images

### 説明

Playchoice 10 ROM images can be stored in two formats:

#### iNES Format

PC10 games in [iNES](https://www.nesdev.org/wiki/INES) format are indicated by Bit1 of Byte 7 of the iNES header. If the flag is set, then the file should contain some additional entries after the PRG ROM and CHR ROM areas:

- 8Kbyte INST ROM (containing data and Z80 code for instruction screens)
- 16 bytes RP5H01 PROM Data output (needed to decrypt the INST ROM)
- 16 bytes RP5H01 PROM CounterOut output (needed to decrypt the INST ROM) (usually constant: 00,00,00,00,FF,FF,FF,FF,00,00,00,00,FF,FF,FF,FF)

The two required PROM sections are missing in older ROM images. A tool for upgrading such incomplete dumps can be found at <http://problemkaputt.de/pc10make.zip>

Note: Some very old ROM images don't have the PC10 flag set in the header, and, instead, they declare the 8K INST ROM as an additional CHR ROM bank.

#### MAME Format

Instead of using a single ROM image file, MAME stores all ROM, EPROM, and PROM chips in separate files.

The PROM data is typically stored in a file called "security.prm". It contains only the 16 Data bytes (not the CounterOut bytes). All bits in the PROM file are inverted, and the bit ordering is reversed: bit0 (the first bit of the PROM's serial bitstream) is stored in bit7 of the 1st byte of the file).

#### PC10 Emulators

The iNES format is used by no$nes. The MAME format is used by MAME.

<!-- /item: fileformat__pc10-rom-images -->

## QD

<!-- source: NESdev Wiki:QD -->
<!-- item: fileformat__qd -->

**分類:** ファイル形式

### 書式

`QD`

最終編集: 2025-07-06T10:46:22Z rev 22822。出典: https://www.nesdev.org/wiki/QD

### 説明

The **QD** file format is an image of Quick Disk media and is the format used for [FDS](https://www.nesdev.org/wiki/Family_Computer_Disk_System) games in emulators by Nintendo.

#### QD file format

The QD format (filename suffix `.qd`) is a way to store [Famicom Disk System](https://www.nesdev.org/wiki/Family_Computer_Disk_System) disk data. It consists of:

1. Disk data (**65536** * *x* bytes)

##### Disk data

The disk data follows the [FDS disk format](https://www.nesdev.org/wiki/FDS_disk_format), and *includes* CRCs after each block. Gaps are not included in the .QD image.

Most games are an even number of sides. Ports from NROM were one side. No commercial FDS game had an odd number of sides greater than 1. Disk sides come in the following order:

- Disk 1 Side A
- Disk 1 Side B
- Disk 2 Side A
- Disk 2 Side B
- etc...

After the CRC value of the last file block, fill a side with all 0 so that the disk side reaches exactly **65536** bytes.

#### Differences from FDS file format

The QD format has significant differences from the popular [FDS file format](https://www.nesdev.org/wiki/FDS_file_format) (`.fds`):

- No header. This means that the number of disk sides must always be calculated based on the file size.
- **65536** bytes per disk side instead of 65500 bytes per disk side.
- CRC values are *included* after each file block. Emulators should treat these as bytes that can always be read from/written to the disk, regardless of if they are being used for CRC calculation/verification.
  - Some Virtual Console releases are known to have patched the .QD image without updating the CRCs, so images extracted from these may trigger unexpected load errors. ([BIOS error code](https://www.nesdev.org/wiki/FDS_BIOS#Error_list) = 27)

#### See also

- [TNES](https://www.nesdev.org/wiki/TNES) - 3DS Virtual Console ROM format, which can also encapsulate .QD images.
- [FDS file format](https://www.nesdev.org/wiki/FDS_file_format) (**.FDS**)
- [GitHub Gist](https://gist.github.com/einstein95/6545066905680466cdf200c4cc8ca4f0) - Python script to convert between QD/FDS formats.

#### References

- [FDS .qd format](https://forums.nesdev.org/viewtopic.php?f=2&t=15792)

<!-- /item: fileformat__qd -->

## StudyBox file format

<!-- source: NESdev Wiki:StudyBox file format -->
<!-- item: fileformat__studybox-file-format -->

**分類:** ファイル形式

### 書式

`StudyBox file format`

最終編集: 2021-12-26T11:04:58Z rev 19024。出典: https://www.nesdev.org/wiki/StudyBox_file_format

### 説明

The StudyBox file format contains the mono audio and decoded data of a single cassette tape for the [Fukutake StudyBox](https://www.nesdev.org/wiki/Fukutake_Study_Box) in a chunked format. The file extension is ".studybox". It starts with the following file header:

```
Offset Length          Meaning
$0     char[4]         "STBX" identifier
$4     uint32_le       Length of all following fields ($00000004)
$8     uint32_le       Version number *0x100 (0x100 =1.00)
```

The header must be followed by decoded PAGE data chunks. A page chunk has the following format:

```
Offset Length          Meaning
$0     char[4]         "PAGE" identifier
$4     uint32_le       Length of all following fields
$8     uint32_le       Audio offset in samples into the audio chunk at which the lead-in section (0-bits followed by a single 1-bit) originally began
$C     uint32_le       Audio offset in samples into the audio chunk at which the data originally began
$10    uint8[]         Decoded data for this page (size varies)
```

Each page chunk's audio offset must be greater than the previous page chunk's audio offset.

The page chunks must be followed by an AUDI chunk representing the audio portion of the cassette tape:

```
Offset Length          Meaning
$0     char[4]         "AUDI" identifier
$4     uint32_le       Length of all following fields
$8     uint32_le       File type
                       $0: .WAV
                       $1: .flac
                       $2: .ogg
                       $3: .mp3
$C     uint8[]         Embedded audio file
```

The audio chunk must come after the page chunks. Since the "Audio offset" field in the page chunks refer to samples in this audio, trimming the audio or changing the sampling rate will require changing the audio offsets of all the page chunks.

<!-- /item: fileformat__studybox-file-format -->

## Super Magic Card file format

<!-- source: NESdev Wiki:Super Magic Card file format -->
<!-- item: fileformat__super-magic-card-file-format -->

**分類:** ファイル形式

### 書式

`Super Magic Card file format`

最終編集: 2021-12-06T22:15:22Z rev 18910。出典: https://www.nesdev.org/wiki/Super_Magic_Card_file_format

### 説明

The Front Fareast [Super Magic Card](https://www.nesdev.org/wiki/Super_Magic_Card) can load games and real-time save states from 3.5" MS-DOS FAT12 floppy disks in a custom file format that is also known just as the "FFE format" by fwNES and uCON64. Similar to [iNES](https://www.nesdev.org/wiki/INES), it contains a 512-byte header describing the game's mapper and size as well as trainer, PRG and CHR data. Unlike iNES, it only supports the mappers that the [Super Magic Card](https://www.nesdev.org/wiki/Super_Magic_Card) itself supports.

Format of the 512-byte header:

```
+$0   8 bytes   Doctor header
+$8   2 bytes   Signature $AA $BB 
+$A   1 byte    File type, 0=Game, 1=Realtime save state
+$B   501 bytes Unused
-----
$200
```

In the case of "Game" files, the 512-byte header is followed by

- 512 bytes of trainer data if the [Doctor Header file](https://www.nesdev.org/wiki/Game_Doctor/Magic_Card_FDS_Format#Doctor_Header_file)'s byte $0 bit 6 was set;
- PRG data, size determined by
  - Doctor header byte $3 times 8192 bytes if Doctor header byte $7=$AA (i.e. a Super Magic Card game);
  - Doctor header byte $0 bit 5 clear=128 KiB, set=256 KiB bytes if Doctor header byte 0 bits 4 or 5 are set (i.e. a Magic Card 4M game);
  - Doctor header byte $1 bits 5-7 otherwise (i.e. a Magic Card 1M or 2M game):

```
Byte $1 bits 5-7   PRG size
 0,4               128 KiB
 1-3               256 KiB
 5-7               32 KiB
```

- CHR data, size determined by
  - Doctor header byte $4 times 8192 bytes if Doctor header byte $7=$AA (i.e. a Super Magic Card game);
  - Doctor header byte $0 bit 4 clear=128 KiB, set=256 KiB bytes if Doctor header byte 0 bits 4 or 5 are set (i.e. a Magic Card 4M game);
  - Doctor header byte $1 bits 5-7 otherwise (i.e. a Magic Card 1M or 2M game):

```
Byte $1 bits 5-7   CHR size
 0-3               0 KiB
 4-5               32 KiB
 6                 16 KiB
 7                 8 KiB
```

The SMC Game file format is supported (to varying degrees) by:

- the [Super Magic Card](https://www.nesdev.org/wiki/Super_Magic_Card)'s BIOS when using 3.5" MS-DOS FAT12 floppy disks;
- Front Fareast's "VGS.EXE" utility to [remotely control the Super Magic Card from an MS-DOS PC](https://www.nesdev.org/wiki/Super_Magic_Card#Remote_Control);
- [uCON64](https://ucon64.sourceforge.io/);
- NintendulatorNRS;
- fwNES.

<!-- /item: fileformat__super-magic-card-file-format -->

## TNES

<!-- source: NESdev Wiki:TNES -->
<!-- item: fileformat__tnes -->

**分類:** ファイル形式

### 書式

`TNES`

最終編集: 2025-09-28T05:06:11Z rev 23023。出典: https://www.nesdev.org/wiki/TNES

### 説明

The **TNES** file format was discovered in Nintendo 3DS Virtual Console games. It fulfills much the same role as the [iNES](https://www.nesdev.org/wiki/INES) format, but it can also encapsulate [QD](https://www.nesdev.org/wiki/QD) images for [FDS](https://www.nesdev.org/wiki/Family_Computer_Disk_System) games and avoids [allegations of having misappropriated a format from the emulation scene](https://forums.nesdev.org/viewtopic.php?f=5&t=15403).

#### TNES Header Format

| Offset | Contents |
|---|---|
| 0-3 | "TNES" ($54 $4E $45 $53) |
| 4 | Mapper (TNES codes, not iNES codes) |
| 5 | PRG ROM size in 8192 byte units |
| 6 | CHR ROM size in 8192 byte units |
| 7 | WRAM (0 for none, 1 for 8192 bytes) |
| 8 | Mirroring (0 mapper-controlled; 1 horizontal; 2 vertical) |
| 9 | Battery (0 none; 1 battery present) |
| 10-11 | Used only for FDS images; purpose unknown, possibly side count |
| 12-15 | Zero |

##### TNES Mapper Numbers

[Mapper](https://www.nesdev.org/wiki/Mapper) numbers differ, and Nintendo's own ASIC mappers have a contiguous block:

| TNES mapper | iNES mapper | Meaning | Notes |
|---|---|---|---|
| 0 | [0](https://www.nesdev.org/wiki/NROM) | [NROM](https://www.nesdev.org/wiki/NROM) |  |
| 1 | [1](https://www.nesdev.org/wiki/MMC1) | SxROM ([MMC1](https://www.nesdev.org/wiki/MMC1)) |  |
| 2 | [9](https://www.nesdev.org/wiki/MMC2) | PNROM ([MMC2](https://www.nesdev.org/wiki/MMC2)) |  |
| 3 | [4](https://www.nesdev.org/wiki/MMC3) | TxROM ([MMC3](https://www.nesdev.org/wiki/MMC3)) | And presumably HKROM ([MMC6](https://www.nesdev.org/wiki/MMC6)) |
| 4 | [10](https://www.nesdev.org/wiki/MMC4) | FxROM ([MMC4](https://www.nesdev.org/wiki/MMC4)) |  |
| 5 | [5](https://www.nesdev.org/wiki/MMC5) | ExROM ([MMC5](https://www.nesdev.org/wiki/MMC5)) |  |
| 6 | [2](https://www.nesdev.org/wiki/UxROM) | [UxROM](https://www.nesdev.org/wiki/UxROM) |  |
| 7 | [3](https://www.nesdev.org/wiki/CNROM) | [CNROM](https://www.nesdev.org/wiki/CNROM) |  |
| 9 | [7](https://www.nesdev.org/wiki/AxROM) | [AxROM](https://www.nesdev.org/wiki/AxROM) |  |
| 31 | [86](https://www.nesdev.org/wiki/INES_Mapper_086) | Jaleco JF-13 |  |
| 100 |  | [FDS](https://www.nesdev.org/wiki/Family_Computer_Disk_System) | ROM image consists of a modified 8192 byte [BIOS](https://www.nesdev.org/wiki/FDS_BIOS)<sup>[[1]](https://www.nesdev.org/wiki/TNES#cite_note-1)</sup> followed by [QD](https://www.nesdev.org/wiki/QD) sides. Size bytes 5-9 are zero, but 10-11 are used. |

#### References

- Based on [TNES format](https://pastebin.com/KLeWt2W3) by einstein95, via [TCRF forum post](http://jul.rustedlogic.net/thread.php?id=17316)
- [FDS .qd format](https://forums.nesdev.org/viewtopic.php?f=2&t=15792)

1. [↑](https://www.nesdev.org/wiki/TNES#cite_ref-1) [TCRF: FDS BIOS modifications in 3DS VC](https://tcrf.net/Family_Computer_Disk_System#3DS_Virtual_Console)

<!-- /item: fileformat__tnes -->

## Turbo File

<!-- source: NESdev Wiki:Turbo File -->
<!-- item: fileformat__turbo-file -->

**分類:** ファイル形式

### 書式

`Turbo File`

最終編集: 2026-07-08T05:47:56Z rev 24026。出典: https://www.nesdev.org/wiki/Turbo_File

### 説明

The **Turbo File** (for [Family Computer](https://www.nesdev.org/wiki/Family_Computer)) is a Famicom [expansion port](https://www.nesdev.org/wiki/Expansion_port) peripheral developed by ASCII Corporation, and is used to store save data for certain games. Variants of the device were also produced for the Game Boy (Turbo File GB), Game Boy Advance (Turbo File Advance), and Super Famicom ([Turbo File Twin](https://snes.nesdev.org/wiki/Turbo_File_Twin)). Original Famicom Turbo File devices can be connected to a Super Famicom using an adapter unit, allowing certain SFC games to use the device in lieu of the Turbo File Twin.

The device exists in two iterations:

- The original model (AS-TFO2) containing 8K of battery-backed SRAM. This has two variants which connect to either the Famicom expansion port or the [ASCII Stick II Turbo's "OPTION" port](https://forums.nesdev.org/viewtopic.php?t=26282).
- The **Turbo File II** (AS-TF21) containing 32K of battery-backed SRAM (HM62256ALP-15), which is split into four 8K banks that can be manually switched to allow for four individual game saves.
  - The TFII also includes a proprietary cartridge slot which accepts "データROM" (Data ROM) packs. These packs have a switch that toggles between accessing the contents of the ROM (in which case the bank select switch is used to move between four 8K ROM banks) or the TFII's save RAM. Only two such packs were ever sold through direct mail order; both of which contain team data for games in the *Best Play Pro Yakyuu* series. ('89-Apr. and '90-Jun.)

Both devices have an LED that illuminates when connected to a Famicom that is powered on, as well as a write protect switch to prevent accidentally overwriting save data.

#### Supported titles

Famicom games that support the Turbo File include:

- *Best Keiba - Derby Stallion* (1991)
- *Best Play Pro Yakyuu* (1988)
- *Best Play Pro Yakyuu '90* (1990)
- *Best Play Pro Yakyuu II* (1990)
- *Best Play Pro Yakyuu Shin Data* (1988)
- *Best Play Pro Yakyuu Special* (1992)
- *Castle Excellent* (1986) - also supports the [Family BASIC Data Recorder](https://www.nesdev.org/wiki/Family_BASIC_Data_Recorder). (Functionality removed from *Castlequest*, the US version)
- *Derby Stallion - Zenkoku Ban* (1992)
- *Downtown - Nekketsu Monogatari* (1989) & *Kunio 8-in-1* (Pirate multicart that contains the game as "HEROS STORY")
- *Dungeon Kid* (1990)
- *Famicom Shougi - Ryuuousen* (1991)
- *Fleet Commander* (1988)
- *Haja no Fuuin* (1987)
- *Itadaki Street - Watashi no Mise ni Yottette* (1990)
- *The Money Game 2 - Kabutochou no Kiseki* (1989)
- *Ninjara Hoi!* (1990)
- *Wizardry - Legacy of Llylgamyn* (1989)
- *Wizardry - Proving Grounds of the Mad Overlord* (1987)
- *Wizardry - The Knight of Diamonds* (1991)

Most titles bear a "TF" logo on the cartridge label signifying their compatibility.

#### Hardware interface

##### Input ($4017 Read)

```
7  bit  0
---- ----
xxxx xDxx
      |
      +---- Data input
```

##### Output ($4016 Write)

```
7  bit  0
---- ----
xxxx xCRD
      |||
      ||+-- Data output
      |+--- 0: Reset to address $0000
      +---- Clock line (1: high, 0: low)
```

To reset to address $0000:

1. Write $00 to $4016.
2. Write $02 to $4016.

To read a bit (and write it back unchanged):

1. Read the old data from $4017.D2: `old = ([$4017] & $04) >> 2`
2. Write `$06 | old` to $4016 (clock high).
3. Write `$02 | old` to $4016 (clock low).

To write a new bit:

1. Write `$06 | new` to $4016 (clock high).
2. Write `$02 | new` to $4016 (clock low).

The address automatically increments after 8 bits/clocks. To read/write a given address, the program must reset the address to $0000 and seek to the desired address by performing dummy reads.

#### Memory Setup and File Format

The first byte of memory (offset $0000) is unused, potentially out of fear that certain games with controller access might disrupt it, so a dummy byte is used to skip it after resetting the address. The rest of the space ($0001-$1FFF) is used to store save data, with files attached directly after each other. Invalid file IDs indicate the start of free memory.

The majority of Turbo File games utilize the following format for save files. Data is transferred **LSB** first:

```
2   ID "AB" ($41,$42)
2   Filesize (16+N+2) (including title and checksum)
16  Title in ASCII (terminated by $00 or $01)
N   Data Portion
2   Checksum (all N bytes in Data Portion added together)
```

The exception to this, *Castle Excellent*, forgoes a filename and allocates a hardcoded size of 512 bytes ($0000-$01FF). Data is transferred **MSB** first:

```
1   Don't care ;fixed at offset $0000
2   ID $AA,$55 ;fixed at offset $0001..$0002
509 Data Portion (Data, end code "BEDEUTUN", followed by some unused bytes)
```

Due to the bit-reversal, interpreting the above data using the "standard" format would result in $??, $55, $AA, and so on.

Due to the hardcoded memory offset, *Castle Excellent* will destroy any other file that is located at the same address. Some later games for both the Famicom and Super Famicom (such as *Fleet Commander* and *Wizardry V*) are able to properly manage the *Castle Excellent* save file.

##### File Deletion Support

File deletion features are uncommon in Turbo File games, primarily due to a lack of system RAM to perform file relocation. The following games have limited or full support for file deletion:

- *Derby Stallion - Zenkoku Ban* allows erasing files from the end of the filesystem to free up space for its save data. (Note: cannot handle *Castle Excellent* data)
- *Wizardry V - Heart of the Maelstrom* (SFC, JP version only) supports importing party members from files saved by the FC *Wizardry* games (via the adapter), and allows deleting individual files.

#### See Also

- [FDS-TurboFile-Dumper](https://github.com/TakuikaNinja/FDS-TurboFile-Dumper) - FDS program to dump/rewrite Turbo File contents via disk.
- [GitHub Gist](https://gist.github.com/TakuikaNinja/64ba846b38d211edc6c785e5b64406a6) - Python script for listing files within Turbo File saves.
- [Turbo File Twin](https://snes.nesdev.org/wiki/Turbo_File_Twin) - Super Famicom variant. Has a TFII mode which simulates a Turbo File II connected to an adapter.

#### References

- nocash's NES documentation: <https://problemkaputt.de/everynes.htm#storageturbofile>
- enri's Famicom documentation: <http://cmpslv3.stars.ne.jp/Famic/Famic.htm> (scroll down to ターボファイル )

<!-- /item: fileformat__turbo-file -->

## UNIF

<!-- source: NESdev Wiki:UNIF -->
<!-- item: fileformat__unif -->

**分類:** ファイル形式

### 書式

`UNIF`

最終編集: 2026-06-05T03:01:30Z rev 23877。出典: https://www.nesdev.org/wiki/UNIF

### 説明

**UNIF** (Universal NES Image Format) is an alternative format for holding NES and Famicom ROM images.

Its motivation was to offer more description of the mapper board than the popular [iNES 1.0](https://www.nesdev.org/wiki/INES) format, but it suffered from other limiting constraints and a lack of popularity. The format is considered deprecated, replaced by the [NES 2.0](https://www.nesdev.org/wiki/NES_2.0) revision of the iNES format, which better addresses the issues it had hoped to solve.

There are a small number of game rips that currently [only exist as UNIF](https://www.nesdev.org/wiki/UNIF_to_NES_2.0_Mapping#So-far_unassigned_UNIF_board_names).

#### History

The originator of the UNIF format, Tennessee Carmel-Veilleux, publically abandoned the format in December of 2008, and had its [website](http://web.archive.org/web/20080827175203/http://www.parodius.com/~veilleux/) deleted.

Since 2011 the UNIF standard has been maintained as part of the [libunif project](http://github.com/eteran/libunif), a library for loading and creating UNIF files.

UNIF is currently considered a deprecated standard. Further updates to UNIF are unlikely, and it is recommended that new games or rips requiring special mapper specifications use the [NES 2.0](https://www.nesdev.org/wiki/NES_2.0) format instead of attempting to extend UNIF.

#### Format

The suggested file extension for UNIF is .unf or .unif.

("LE16" and "LE32" below denote little-endian 16/32-bit integers.)

UNIF images start with a 32-byte header:

| Offset | Length (bytes) | Value |
|---|---|---|
| 0 | 4 | "UNIF" |
| 4 | 4 | LE32, minimum version number required to parse all chunks in file |
| 8 | 24 | all nulls |

The header is followed by any number of Type+Length+Value blocks:

| Offset | Length (bytes) | Value |
|---|---|---|
| 0 | 4 | Type, varies, defined below |
| 4 | 4 | LE32, length |
| 8 | length | content encoding varies by type |

##### Types

The following Types are known:

| Type | Length | Minimum version required | Encoding | Content meaning |
|---|---|---|---|---|
| MAPR | variable | 1 | null-terminated UTF-8 | A unique human-readable identifier specifying the exact hardware used; **not** an iNES mapper number, and **not** a full text description of the mapper; required |
| PRG*n* | variable, usually power of two | 4 | raw | the contents of the *n*th PRG ROM; at least PRG0 is required; *n* is in hexadecimal |
| CHR*n* | variable, usually power of two | 4 | raw | the contents of the *n*th CHR ROM |
| PCK*n* | 4 | 5 | LE32 | the CRC-32 of the *n*th PRG ROM |
| CCK*n* | 4 | 5 | LE32 | the CRC-32 of the *n*th CHR ROM |
| NAME | variable | 1 | null-terminated UTF-8 | the name of the game |
| WRTR | variable | unknown | null-terminated UTF-8 | unofficial, invalid. The name of the dumping software. Should be in a DINF chunk instead |
| READ | variable | 1 | null-terminated UTF-8 | comments about the game, especially licensing information for homebrew |
| DINF | 204 | 2 | special | Dumping information Offset Length (bytes) Value 0 100 null-terminated UTF-8 dumper name 100 1 day-of-month of dump 101 1 month-of-year of dump 102 2 LE16, year of dump 104 100 null-terminated UTF-8 the name of the dumping software or mechanism |
| TVCI | 1 | 6 | byte | TV standard compatibility information- 0. NTSC only 1. PAL only 2. compatible with both |
| CTRL | 1 | 7 | byte | Controllers usable by this game (bitmask) 1. [Standard controller](https://www.nesdev.org/wiki/Standard_controller) 2. [Zapper](https://www.nesdev.org/wiki/Zapper) 4. R.O.B. 8. [Arkanoid controller](https://www.nesdev.org/wiki/Arkanoid_controller) 16. [Power Pad](https://www.nesdev.org/wiki/Power_Pad) 32. [Four Score](https://www.nesdev.org/wiki/Four_player_adapters) 64. expansion (leave cleared) 128. expansion (leave cleared) |
| BATR | 1 | 5 | byte | Boolean specifying whether the RAM is battery-backed. |
| VROR | 1 | 5 | byte | "If this chunk is present, then the CHR-ROM area will be considered as RAM even if ROM is present." |
| MIRR | 1 | 5 | byte | [What CIRAM A10 is connected to](https://www.nesdev.org/wiki/Mirroring): 0. PPU A11 (horizontal mirroring) 1. PPU A10 (vertical mirroring) 2. Ground (one-screen A) 3. Vcc (one-screen B) 4. Extra memory has been added (four-screen) 5. Mapper-controlled |

#### Shortcomings

Prior to 2013, no encoding was specified for any of the fields; 7-bit-clean ASCII was assumed, making NAME inadequate for the vast majority of non-US games. In the first quarter of 2013, [UTF-8 became the encoding](http://forums.nesdev.org/viewtopic.php?f=3&t=9883).

Chunks can come in any order, so conventional patching tools cannot work without going through an "unpacked" intermediary stage.

MAPR chunks are nominally supposed to use the text on the PCB, such as "NES-SNROM". However, some games have no identifying text on the PCB at all. Other games have only symbols in [Japanese](http://bootgod.dyndns.org:7777/profile.php?id=1762) or Chinese. Sometimes the [same PCB](https://www.nesdev.org/wiki/UxROM) can have [different incompatible behavior](https://www.nesdev.org/wiki/INES_Mapper_180), depending on how things are populated or what things are jumpered. The workaround has been to add extra text in the MAPR chunk (in the *Crazy Climber* case, ["HVC-UNROM+74HC08"](http://bootgod.dyndns.org:7777/profile.php?id=3869)).

There is no ability to specify PRG RAM outside of the MAPR chunk. Two games using VRC4 ([Gradius II](http://bootgod.dyndns.org:7777/profile.php?id=1565) and [Bio Miracle Bokutte Upa](http://bootgod.dyndns.org:7777/profile.php?id=3988)) use the exact same PCB, but the former adds 2KiB PRG RAM and the latter adds none.

For greater emulator compatibility, people sometimes use already-known-supported MAPR chunks to get something that's "close enough", rather than specifying a new MAPR for not-necessarily-identical behavior.

BATR chunks do not disambiguate which RAM is battery-backed, if more than one is present.

It's not clear exactly what VROR is supposed to mean—"Do not throw an error if this MAPR normally has CHR ROM but there are no CHR*n* chunks, just give me 8KiB of CHR RAM"? "All the data I gave you for CHR-ROM, that was actually RAM, make it writeable"? As such, Nestopia, Nintendulator, and FCEUX just ignore it.

CTRL chunks do not specify which controller should be plugged into which port, nor Famicom-only controllers, nor Super NES controllers plugged into a Famiclone or through an adapter (such as the [12-key controller](https://www.nesdev.org/wiki/Standard_controller) or the [mouse](https://www.nesdev.org/wiki/Mouse)).

There is no way to fully describe PlayChoice 10 or [Vs. System](https://www.nesdev.org/wiki/Vs._System) games.

#### References

- [libunif project on Github](http://github.com/eteran/libunif)
- [Last published version of the standard](http://raw.githubusercontent.com/eteran/libunif/master/UNIF_current.txt)

#### See also

- [UNIF to NES 2.0 Mapping](https://www.nesdev.org/wiki/UNIF_to_NES_2.0_Mapping)

<!-- /item: fileformat__unif -->

