# APU・音源

出典: NESdev Wiki https://www.nesdev.org/wiki/ (MediaWiki API 経由で取得し項目ごとに再構成)。Wiki の免責ページは投稿情報はパブリックドメインとみなす旨を宣言していますが、既定ライセンスの設定はなく、投稿者によっては個別のライセンス表明があります。権利関係はこの一式の LICENSES.md を参照してください。

出典: NESdev Wiki の記事ページ（35 項目）。項目は題名順です。各項目の冒頭に出典ページと項目スラッグを示します。生成日: 2026-12-13。取得日: 2026-12-12。

## $4017

<!-- source: NESdev Wiki:$4017 -->
<!-- item: apu__4017 -->

**分類:** APU・音源

### 書式

`$4017`

最終編集: 2020-12-30T18:36:40Z rev 4。出典: https://www.nesdev.org/wiki/%244017

### 説明

$4017 is an [APU](https://www.nesdev.org/wiki/APU) or [Joypad](https://www.nesdev.org/wiki/Controller_reading) register.

- When writing to this address, it affects the [APU Frame Counter](https://www.nesdev.org/wiki/APU#Frame_Counter_($4017)).
- When reading from this address, it [reads Player 2's controller.](https://www.nesdev.org/wiki/Controller_reading#$4016_/_$4017_Read)

<!-- /item: apu__4017 -->

## APU

<!-- source: NESdev Wiki:APU -->
<!-- item: apu__apu -->

**分類:** APU・音源

### 書式

`APU`

最終編集: 2026-10-17T15:31:34Z rev 24458。出典: https://www.nesdev.org/wiki/APU

### 説明

The **NES APU (audio processing unit)** is a [programmable sound generator](https://en.wikipedia.org/wiki/Programmable_sound_generator) that is integrated inside [RP2A03 and RP2A07](https://www.nesdev.org/wiki/2A03). It provides total 5 individual sound channels.

#### Overview

*For a simple subset of APU functionality oriented toward music engine developers rather than emulator developers, see [APU basics](https://www.nesdev.org/wiki/APU_basics).*

The APU includes five channels: two [pulse wave generators](https://www.nesdev.org/wiki/APU#Pulse), a [triangle wave](https://www.nesdev.org/wiki/APU#Triangle), [noise](https://www.nesdev.org/wiki/APU#Noise), and a [delta modulation channel](https://www.nesdev.org/wiki/APU#DMC) for playing DPCM samples.

Each channel has a variable-rate [timer](https://www.nesdev.org/wiki/APU#Glossary) clocking a waveform generator, and various modulators driven by low-frequency clocks from the [frame counter](https://www.nesdev.org/wiki/APU#Frame_Counter). The [DMC](https://www.nesdev.org/wiki/APU#DMC) plays samples while the other channels play waveforms. Each sub-unit of a channel generally runs independently and in parallel to other units, and modification of a channel's parameter usually affects only one sub-unit and doesn't take effect until that unit's next internal cycle begins.

The read/write [status register](https://www.nesdev.org/wiki/APU#) allows channels to be enabled and disabled, and their current [length counter status](https://www.nesdev.org/wiki/APU#Length_Counter) to be queried.

The outputs from all the channels are combined using a [non-linear mixing](https://www.nesdev.org/wiki/APU#Mixer) scheme.

##### Notes

- This reference describes the *abstract* operation of the APU and is more suitable for NES software programmers. For accurate APU emulation development, individual channel pages have more details about the operations. Although the *exact* (logic transistor level) hardware implementation is not necessarily relevant to an emulator, but the [Visual 2A03](http://www.qmtpro.com/~nes/chipimages/visual2a03/) project can be used to determine detailed information about the hardware implementation.
- The [Famicom](https://www.nesdev.org/wiki/Family_Computer) has an audio return loop on its [cartridge connector](https://www.nesdev.org/wiki/Cartridge_connector#Pinout_of_60-pin_Famicom_consoles_and_cartridges) allowing extra audio from individual cartridges. See [Expansion audio](https://www.nesdev.org/wiki/Category:Expansion_audio) for details on the audio produced by various [mappers](https://www.nesdev.org/wiki/Mapper).
- For a basic usage guide to the APU, see [APU basics](https://www.nesdev.org/wiki/APU_basics), or [Nerdy Nights: APU overview](https://www.nesdev.org/wiki/Nerdy_Nights:_APU_overview).
- The APU may have additional diagnostic features if CPU pin 30 is pulled high. See [diagram by Quietust](https://www.nesdev.org/wiki/File:Apu_address.jpg), [CPU Test Mode](https://www.nesdev.org/wiki/CPU_Test_Mode).

#### Registers

| Registers | Channel | Units |
|---|---|---|
| $4000–$4003 | [**Pulse 1**](https://www.nesdev.org/wiki/APU#Pulse) | [Timer](https://www.nesdev.org/wiki/APU#Glossary), [Length counter](https://www.nesdev.org/wiki/APU#Length_Counter), [Envelope](https://www.nesdev.org/wiki/APU#Envelope), [Sweep](https://www.nesdev.org/wiki/APU_Pulse) |
| $4004–$4007 | [**Pulse 2**](https://www.nesdev.org/wiki/APU#Pulse) | [Timer](https://www.nesdev.org/wiki/APU#Glossary), [Length counter](https://www.nesdev.org/wiki/APU#Length_Counter), [Envelope](https://www.nesdev.org/wiki/APU#Envelope), [Sweep](https://www.nesdev.org/wiki/APU_Pulse) |
| $4008–$400B | [**Triangle**](https://www.nesdev.org/wiki/APU#Triangle) | [Timer](https://www.nesdev.org/wiki/APU#Glossary), [Length counter](https://www.nesdev.org/wiki/APU#Length_Counter), [Linear counter](https://www.nesdev.org/wiki/APU#Linear_Counter) |
| $400C–$400F | [**Noise**](https://www.nesdev.org/wiki/APU#Noise) | [Timer](https://www.nesdev.org/wiki/APU#Glossary), [Length counter](https://www.nesdev.org/wiki/APU#Length_Counter), [Envelope](https://www.nesdev.org/wiki/APU#Envelope), Linear feedback shift register |
| $4010–$4013 | [**DMC**](https://www.nesdev.org/wiki/APU#DMC) | [Timer](https://www.nesdev.org/wiki/APU#Glossary), [Memory reader](https://www.nesdev.org/wiki/APU_DMC#Memory_reader), [Sample buffer](https://www.nesdev.org/wiki/APU_DMC#Memory_reader), [Output unit](https://www.nesdev.org/wiki/APU_DMC#Output_unit) |
| $4015 | All | [Channel enable and status](https://www.nesdev.org/wiki/APU#) |
| $4017 | All | [Frame counter](https://www.nesdev.org/wiki/APU#Frame_Counter) |

##### Pulse ($4000–$4007)

- See [APU Pulse](https://www.nesdev.org/wiki/APU_Pulse)

These two individual **pulse channels** produce a variable-width pulse wave, controlled by volume, [envelope](https://www.nesdev.org/wiki/APU#Envelope), [length counter](https://www.nesdev.org/wiki/APU#Length_Counter), and [sweep units](https://www.nesdev.org/wiki/APU_Pulse).

| $4000 / $4004 | DDLC VVVV | Duty (**D**), [Envelope](https://www.nesdev.org/wiki/APU#Envelope) loop / [Length counter](https://www.nesdev.org/wiki/APU#Length_Counter) halt (**L**), Constant volume (**C**), Volume / [Envelope](https://www.nesdev.org/wiki/APU#Envelope) divider (**V**) |
|---|---|---|
| $4001 / $4005 | EPPP NSSS | [Sweep unit](https://www.nesdev.org/wiki/APU_Pulse): Enabled (**E**), Period (**P**), Negate (**N**), Shift (**S**) |
| $4002 / $4006 | TTTT TTTT | [Timer](https://www.nesdev.org/wiki/APU#Glossary) low (**T**) |
| $4003 / $4007 | LLLL LTTT | [Length counter](https://www.nesdev.org/wiki/APU#Length_Counter) load (**L**), [Timer](https://www.nesdev.org/wiki/APU#Glossary) high (**T**), Restart [envelope](https://www.nesdev.org/wiki/APU#Envelope) and pulse phase. |

- **$4000**:
  - **D**: The width of the pulse is controlled by the duty bits in $4000/$4004
    - 0: 12.5% **`__^_______^_____`**
    - 1: 25.0% **`__^^______^^____`**
    - 2: 50.0% **`__^^^^____^^^^__`**
    - 3: 75.0% **`^^__^^^^^^__^^^^`**
  - **L**: 0 = One-shot, 1 = Infinite play.
    - If 0, the [length counter](https://www.nesdev.org/wiki/APU#Length_Counter) will run and the [envelope](https://www.nesdev.org/wiki/APU#Envelope) will not repeat when it ends. Because [length counter](https://www.nesdev.org/wiki/APU#Length_Counter) runs in parallel with [envelope](https://www.nesdev.org/wiki/APU#Envelope), the [length counter](https://www.nesdev.org/wiki/APU#Length_Counter) should be loaded with a time longer than the length of the [envelope](https://www.nesdev.org/wiki/APU#Envelope) to prevent it from being cut off early.
    - If 1, the [length counter](https://www.nesdev.org/wiki/APU#Length_Counter) will be frozen at its current value, and the [envelope](https://www.nesdev.org/wiki/APU#Envelope) will repeat forever. After reaching 0 in [envelope](https://www.nesdev.org/wiki/APU#Envelope), it will restart at volume 15 at its next period.
    - The [length counter](https://www.nesdev.org/wiki/APU#Length_Counter) and [envelope](https://www.nesdev.org/wiki/APU#Envelope) units are clocked by the [frame counter](https://www.nesdev.org/wiki/APU#Frame_Counter).
    - If the [length counter](https://www.nesdev.org/wiki/APU#Length_Counter)'s current value is 0 the channel will be silenced whether or not this bit is set.
  - **C**: If **C** is set the volume will be a constant. The [envelope unit](https://www.nesdev.org/wiki/APU#Envelope) still runs in background but it gets overrided by the current value of **V**. If **C** is clear, it uses the output from [envelope](https://www.nesdev.org/wiki/APU#Envelope) instead, starting at volume 15 and lowering to 0 over time.
  - **V**: Sets the direct volume if constant, otherwise controls the rate which the [envelope](https://www.nesdev.org/wiki/APU#Envelope) lowers.
- The frequency of the pulse channels is a division of the [CPU Clock](https://www.nesdev.org/wiki/Cycle_reference_chart#Clock_rates) (*f<sub>CPU</sub>*; 1.789773MHz NTSC, 1.662607MHz PAL). The output frequency (*f*) of the generator can be determined by the 11-bit period value (*t*) written to $4002–$4003/$4006–$4007. If *t* < 8, the corresponding pulse channel is silenced.
  - *f* = *f<sub>CPU</sub>* ÷ (16 × (*t* + 1))
  - *t* = (*f<sub>CPU</sub>* ÷ (16 × *f*)) − 1
- Writing to $4003/$4007 reloads the [length counter](https://www.nesdev.org/wiki/APU#Length_Counter), restarts the [envelope](https://www.nesdev.org/wiki/APU#Envelope), and resets the phase of the pulse generator. Because it resets the phase, music effects like vibrato should only write the low period register to avoid a phase reset click noise. At some pitches, particularly near A440, wide vibrato should normally be avoided (e.g. this flaw is heard throughout the Mega Man 2 ending).
- Registers $4001/$4005 control the [sweep unit](https://www.nesdev.org/wiki/APU_Pulse). Enabling the [sweep](https://www.nesdev.org/wiki/APU_Pulse) causes the pitch to constantly rise or fall. When the frequency reaches the end of the generator's range of output, the channel is silenced. See [APU Sweep#Muting](https://www.nesdev.org/wiki/APU_Pulse) for details.
- The two pulse channels are combined in a nonlinear mix. See [mixer](https://www.nesdev.org/wiki/APU#Mixer) below.

##### Triangle ($4008–$400B)

- See [APU Triangle](https://www.nesdev.org/wiki/APU_Triangle)

The **triangle channel** produces a quantized triangle wave. It has no volume control, but it has a [length counter](https://www.nesdev.org/wiki/APU#Length_Counter) as well as a higher resolution [linear counter](https://www.nesdev.org/wiki/APU#Linear_Counter) control (called "linear" since it uses the 7-bit value written to $4008 directly instead of a lookup table like the [length counter](https://www.nesdev.org/wiki/APU#Length_Counter)).

| $4008 | CRRR RRRR | [Length counter](https://www.nesdev.org/wiki/APU#Length_Counter) halt / [Linear counter](https://www.nesdev.org/wiki/APU#Linear_Counter) control (**C**), [Linear counter](https://www.nesdev.org/wiki/APU#Linear_Counter) load (**R**) |
|---|---|---|
| $4009 | ---- ---- | Unused |
| $400A | TTTT TTTT | [Timer](https://www.nesdev.org/wiki/APU#Glossary) low (**T**) |
| $400B | LLLL LTTT | [Length counter](https://www.nesdev.org/wiki/APU#Length_Counter) load (**L**), [Timer](https://www.nesdev.org/wiki/APU#Glossary) high (**T**), Set [linear counter](https://www.nesdev.org/wiki/APU#Linear_Counter) reload flag |

- The triangle wave has 32 steps that output a 4-bit value.
- **C**: This bit controls both the [length counter](https://www.nesdev.org/wiki/APU#Length_Counter) and [linear counter](https://www.nesdev.org/wiki/APU#Linear_Counter) at the same time.
  - When the bit is set, this will stop the [length counter](https://www.nesdev.org/wiki/APU#Length_Counter) in the same way as for the [pulse](https://www.nesdev.org/wiki/APU#Pulse)/[noise](https://www.nesdev.org/wiki/APU#Noise) channels.
  - When the bit is set, it prevents the [linear counter](https://www.nesdev.org/wiki/APU#Linear_Counter)'s internal reload flag from clearing, which effectively halts it if $400B is written after setting **C**.
  - The [linear counter](https://www.nesdev.org/wiki/APU#Linear_Counter) silences the channel after a specified time with a resolution of ≈240Hz (or ≈200Hz in PAL). See [frame counter](https://www.nesdev.org/wiki/APU#Frame_Counter) below.
  - Because both the [length](https://www.nesdev.org/wiki/APU#Length_Counter) and [linear](https://www.nesdev.org/wiki/APU#Linear_Counter) counters are be enabled at *the same time* and can halt the triangle *independently*, whichever has a longer setting is redundant.
- **R**: This reload value will be applied to the [linear counter](https://www.nesdev.org/wiki/APU#Linear_Counter) on the next quarter [frame counter tick](https://www.nesdev.org/wiki/APU#Frame_Counter), but only if its reload flag is set.
  - A write to $400B is needed to raise the reload flag.
  - After a [frame counter](https://www.nesdev.org/wiki/APU#Frame_Counter) tick applies the load value **R**, the reload flag will only be cleared if **C** is also clear, otherwise it will continually reload (i.e. halt).
- The pitch of the triangle channel is one octave below the [pulse channels](https://www.nesdev.org/wiki/APU#Pulse) with an equivalent [timer](https://www.nesdev.org/wiki/APU#Glossary) value (i.e. use the formula above but divide the resulting frequency by two).
- Silencing the triangle channel merely halts it. It will continue to output its last value rather than 0.
- There is no way to reset the triangle channel's phase.

##### Noise ($400C–$400F)

- See [APU Noise](https://www.nesdev.org/wiki/APU_Noise)

The **noise channel** produces noise with a pseudo-random bit generator. It has a volume, [envelope](https://www.nesdev.org/wiki/APU#Envelope), and [length counter](https://www.nesdev.org/wiki/APU#Length_Counter) like the [pulse channels](https://www.nesdev.org/wiki/APU#Pulse).

| $400C | --LC VVVV | [Envelope](https://www.nesdev.org/wiki/APU#Envelope) loop / [Length counter](https://www.nesdev.org/wiki/APU#Length_Counter) halt (**L**), Constant volume (**C**), Volume / [Envelope](https://www.nesdev.org/wiki/APU#Envelope) divider (**V**) |
|---|---|---|
| $400D | ---- ---- | Unused |
| $400E | M--- PPPP | Periodic noise mode (**M**), Noise period (**P**) |
| $400F | LLLL L--- | [Length counter](https://www.nesdev.org/wiki/APU#Length_Counter) load (**L**) |

- The frequency of the noise is determined by a 4-bit value in $400E, which loads a period from a lookup table (see [APU Noise](https://www.nesdev.org/wiki/APU_Noise)).
  - Lower period value generates higher frequency noise and higher period value generates lower frequency noise.
- If **M** is set, the period of the random bit generation is drastically shortened, producing a buzzing tone (e.g. the metallic ding during *Solstice*'s gameplay). The actual timbre produced depends on whatever bits happen to be in the generator when it is switched to periodic, and is essentially random.

##### DMC ($4010–$4013)

- See [APU DMC](https://www.nesdev.org/wiki/APU_DMC)

The **delta modulation channel (DMC)** provides automatic 1-bit [delta-encoded sample](https://en.wikipedia.org/wiki/Delta_modulation) playback unit with its output level also settable manually with dedicated register.

| $4010 | IL-- RRRR | DMC sample-end IRQ enable (**I**), Loop (**L**), Sample rate (**R**) |
|---|---|---|
| $4011 | -DDD DDDD | Load counter (**D**) |
| $4012 | AAAA AAAA | Sample address (**A**) |
| $4013 | LLLL LLLL | Sample length (**L**) |

- DPCM samples are stored as a stream of 1-bit deltas that control the 7-bit PCM counter that the channel outputs. A bit of 1 will increment the counter, 0 will decrement, and it will clamp rather than overflow if the 7-bit range is exceeded. It reads from the least-significant bit in the byte to the most-significant bit.
- DPCM samples may loop if the loop flag in $4010 is set, and the DMC may be used to generate an [IRQ](https://www.nesdev.org/wiki/IRQ) when the end of the sample is reached if its IRQ flag is set.
- The playback rate is controlled by register $4010 with a 4-bit frequency index value (see [APU DMC](https://www.nesdev.org/wiki/APU_DMC) for frequency lookup tables).
- DPCM samples must begin in the memory range $C000–$FFFF at an address set by register $4012 (address = `$C000 + (A * 64)`).
- The length of the sample in bytes is set by register $4013 (length = `(L * 16) + 1 bytes`).
- The playback control itself is done with [$4015](https://www.nesdev.org/wiki/APU#Status) register.

###### Other Uses

- The $4011 register can be used to play raw PCM samples by updating the counter value at a high frequency. Because this requires intensive use of the CPU, when used in games all other gameplay is usually halted to facilitate this.
- Because of the APU's [nonlinear mixing](https://www.nesdev.org/wiki/APU#Mixer), a high value in the PCM counter reduces the volume of the triangle and noise channels. This is sometimes used to apply limited volume control to the triangle channel (e.g. *Super Mario Bros.* adjusts the counter between levels to accomplish this).
- The DMC's IRQ can be used as an [IRQ](https://www.nesdev.org/wiki/IRQ)-based timer when the [mapper](https://www.nesdev.org/wiki/Mapper) used does not contain one available. See [APU DMC#Usage of DMC for syncing to video](https://www.nesdev.org/wiki/APU_DMC#Usage_of_DMC_for_syncing_to_video).

##### Master Control / Status ($4015)

The status register is used to enable and disable individual channels, control the [DMC](https://www.nesdev.org/wiki/APU#DMC), and can read the status of [length counters](https://www.nesdev.org/wiki/APU#Length_Counter) and APU interrupts.

| $4015 write | ---D NT21 | Control [DMC](https://www.nesdev.org/wiki/APU#DMC) (**D**), [Noise](https://www.nesdev.org/wiki/APU#Noise) (**N**), [Triangle](https://www.nesdev.org/wiki/APU#Triangle) (**T**), And [pulse channels](https://www.nesdev.org/wiki/APU#Pulse) (**2**/**1**) |
|---|---|---|

- Writing a zero to any of the channel enable bits (NT21) will silence the specified channel by focing the [length counter](https://www.nesdev.org/wiki/APU#Length_Counter) value to 0.
- If the DMC bit is clear, the bytes-remaining counter is set to 0 and the DMC will silence when it empties.
- If the DMC bit is set, the DMC sample will be restarted *only if* its bytes-remaining counter is 0. If there are bits remaining in the shift register, these will finish playing before the next sample is fetched.
- Writing to this register also clears the DMC sample-end interrupt flag regardless of the written value.
- [Power-up and reset](https://www.nesdev.org/wiki/CPU_power_up_state#APU) have the effect of writing $00, effeciently *silencing all channels* at reset.

| $4015 read | IF-D NT21 | DMC sample-end IRQ asserted (**I**), [Frame counter](https://www.nesdev.org/wiki/APU#Frame_Counter) interrupt (**F**), [DMC](https://www.nesdev.org/wiki/APU#DMC) sample playback active (**D**), [length counter](https://www.nesdev.org/wiki/APU#Length_Counter) > 0 (**N**/**T**/**2**/**1**) |
|---|---|---|

- **N**/**T**/**2**/**1** will return 1 if the corresponding [length counter](https://www.nesdev.org/wiki/APU#) has not been halted through either expiring or a write of 0 to the corresponding bit. For the [triangle](https://www.nesdev.org/wiki/APU#Triangle) channel, the status of the [linear counter](https://www.nesdev.org/wiki/APU#Linear_Counter) is irrelevant.
- **D** will return 1 if the remaining sample byte is non-zero.
- Reading this register clears the frame counter interrupt flag (but not the DMC interrupt flag).
  - If an interrupt flag was set at the same moment of the read, it will read back as 1 but it will *not* be cleared.
- This register is internal to the [CPU](https://www.nesdev.org/wiki/CPU) and so the external CPU data bus is disconnected when reading it. Therefore the returned value cannot be seen by the cartridge and so the value does not affect [open bus](https://www.nesdev.org/wiki/Open_bus_behavior).
- Bit 5 is [open bus](https://www.nesdev.org/wiki/Open_bus_behavior). Because the external bus is disconnected when reading $4015, the open bus value comes from the last cycle that did not read $4015.

##### Frame Counter ($4017)

- See [APU Frame Counter](https://www.nesdev.org/wiki/APU_Frame_Counter)

| $4017 | MI-- ---- | Mode (**M**, 0 = freerun, 1 = external synchronization mode), IRQ inhibit flag (**I**), Generate all clocks immediately as well if the M bit was written set. |
|---|---|---|

The **frame counter** provides reliable low frequency clocks (≈60/120/240Hz in NTSC or ≈50/100/200Hz in PAL) to [envelope](https://www.nesdev.org/wiki/APU#Envelope), [sweep](https://www.nesdev.org/wiki/APU#), [length counter](https://www.nesdev.org/wiki/APU#Length_Counter) and [linear counter](https://www.nesdev.org/wiki/APU#Linear_Counter) used in [pulse](https://www.nesdev.org/wiki/APU#Pulse), [triangle](https://www.nesdev.org/wiki/APU#Triangle) and [noise](https://www.nesdev.org/wiki/APU#Noise) channels.

The following diagram illustrates the operation of the two modes, selected by bit 7 of $4017:

```
Each ticks occur in ≈240Hz rate (or ≈200Hz in PAL)
Freerun    Ext. Sync.   Function
---------  -----------  -----------------------------
 - - - f    - - - - -    IRQ (if IRQ inhibit flag is clear)
 - l - l    - l - - l    Length counter and sweep
 e e e e    e e e - e    Envelope and linear counter
```

Despite the name being "Frame counter", the clocks generated have nothing to do with the [Vsync signal from the PPU](https://www.nesdev.org/wiki/PPU_registers#Vblank_NMI) and it counts its counter by its own. The **external synchronization mode** exists to provide a way to actually synchronize the internal counter (and essentially all the APU hardware envelope units) with the [Vblank NMI](https://www.nesdev.org/wiki/PPU_registers#Vblank_NMI).

When the mode is enabled via setting bit 7 in $4017, it takes much longer before the fourth clock arrives than in freerun mode. Or in other words, this gives you about 7000 CPU cycles of time to *reset the sequence manually* before the counter wraps around by its own. Meaning, you can write to $4017 with the mode bit set in the [Vblank NMI](https://www.nesdev.org/wiki/NMI) to reliably synchronize the APU hardware envelope sequences with the actual frame timing.

For the [IRQ](https://www.nesdev.org/wiki/IRQ) it generates, this interrupt is to synchronize the software music player program *to* the frame counter sequence (the opposite from external synchronization mode). When the sequencer mode is set to freerun mode (bit 7 of $4017 clear), it can optionally generate an [interrupt](https://www.nesdev.org/wiki/IRQ) which essentially is generated in every ≈60Hz (≈50Hz in PAL) cycles. Because the interrupt is generated by the frame counter itself, updating the music player here is synchronized with the APU hardware envelopes. Clearing the interrupt flag is done by writing to $4017 with interrupt inhibit flag set, or it can be simply done by just *reading* [$4015](https://www.nesdev.org/wiki/APU#Status) once.

###### Length Counter

- See [APU Length Counter](https://www.nesdev.org/wiki/APU_Length_Counter)

The [pulse](https://www.nesdev.org/wiki/APU#Pulse), [triangle](https://www.nesdev.org/wiki/APU#Triangle), and [noise](https://www.nesdev.org/wiki/APU#Noise) channels each have their own **length counter** unit that can automatically cut the channel in specified duration. It is clocked at ≈120Hz (≈100Hz in PAL) speed by the [frame counter](https://www.nesdev.org/wiki/APU#Frame_Counter), and counts down to zero if counting is enabled. When the counter reaches zero, the channel is silenced. It can be loaded by writing a 5-bit value to the appropriate channel's length counter register, which will load an actual counter value from a lookup table.

| Length counter index [$4003](https://www.nesdev.org/wiki/APU#Pulse)/[$4007](https://www.nesdev.org/wiki/APU#Pulse)/[$400F](https://www.nesdev.org/wiki/APU#Noise) bit 3-7 | Number of ≈120Hz (≈100Hz in PAL) ticks until silencing the channel) |
|---|---|
| $00 | 10 |
| $01 | 254 |
| $02 | 20 |
| $03 | 2 |
| $04 | 40 |
| $05 | 4 |
| $06 | 80 |
| $07 | 6 |
| $08 | 160 |
| $09 | 8 |
| $0A | 60 |
| $0B | 10 |
| $0C | 14 |
| $0D | 12 |
| $0E | 26 |
| $0F | 14 |
| $10 | 12 |
| $11 | 16 |
| $12 | 24 |
| $13 | 18 |
| $14 | 48 |
| $15 | 20 |
| $16 | 96 |
| $17 | 22 |
| $18 | 192 |
| $19 | 24 |
| $1A | 72 |
| $1B | 26 |
| $1C | 16 |
| $1D | 28 |
| $1E | 32 |
| $1F | 30 |

###### Envelope

- See [APU Envelope](https://www.nesdev.org/wiki/APU_Envelope)

The [pulse channels](https://www.nesdev.org/wiki/APU#Pulse) and [noise](https://www.nesdev.org/wiki/APU#Noise) also contain **envelope generator**, which can automatically decrement the volume as the clock from [frame counter](https://www.nesdev.org/wiki/APU#Frame_Counter) is fed. Additionally, the decay sequence can be looped via flag.

###### Linear Counter

- See [APU Triangle#Linear counter control ($4008, write)](https://www.nesdev.org/wiki/APU_Triangle#Linear_counter_control_($4008,_write))

The [triangle](https://www.nesdev.org/wiki/APU#Triangle) channel additionally contains a **linear counter** unit which is clocked four times per [frame counter](https://www.nesdev.org/wiki/APU#Frame_Counter) sequence (like the [envelope](https://www.nesdev.org/wiki/APU#Envelope) of the other channels). It functions independently of the [length counter](https://www.nesdev.org/wiki/APU#Length_Counter), and will also silence the [triangle](https://www.nesdev.org/wiki/APU#Triangle) when it reaches zero.

#### Conditions for channel output

The [pulse](https://www.nesdev.org/wiki/APU#Pulse), [triangle](https://www.nesdev.org/wiki/APU#Triangle) and [noise](https://www.nesdev.org/wiki/APU#Noise) channels will play their corresponding waveforms (at either a constant volume or at a volume controlled by an [envelope](https://www.nesdev.org/wiki/APU#Envelope) if available) only when (and in the model given here, *precisely* when) their [length counters](https://www.nesdev.org/wiki/APU#Length_Counter) are all non-zero (this includes the [linear counter](https://www.nesdev.org/wiki/APU#Linear_Counter) for the [triangle](https://www.nesdev.org/wiki/APU#Triangle) channel). There are two exceptions for the [pulse channels](https://www.nesdev.org/wiki/APU#Pulse), which can also be silenced either by having a frequency above a certain threshold, or by a [sweep](https://www.nesdev.org/wiki/APU_Pulse) towards lower frequencies (longer periods) reaching the end of the range.

The [DMC](https://www.nesdev.org/wiki/APU#DMC) channel always outputs the current value of its counter, regardless of the status of the [DMC enable bit](https://www.nesdev.org/wiki/APU#Status) and whether the sample playback is going or not; the enable bit only controls automatic playback of delta-encoded samples (which is done through counter updates).

#### Mixer

- See [APU Mixer](https://www.nesdev.org/wiki/APU_Mixer)

The APU audio output signal comes from two separate components. The [pulse channels](https://www.nesdev.org/wiki/APU#Pulse) are output on one pin, and the [triangle](https://www.nesdev.org/wiki/APU#Triangle)/[noise](https://www.nesdev.org/wiki/APU#Noise)/[DMC](https://www.nesdev.org/wiki/APU#DMC) are output on another, after which they are combined. Each of these channels has its own nonlinear DAC.

After combining the two output signals, the final signal may go through a lowpass and highpass filter. For instance, RF demodulation in televisions usually results in a strong lowpass. The NES' RCA output circuitry has a more mild lowpass filter.

#### Glossary

- All APU channels have some form of frequency control. The term **frequency** is used where larger register value(s) correspond with higher frequencies, and the term **period** is used where smaller register value(s) correspond with higher frequencies.
- In the block diagrams, a **gate** takes the input on the left and outputs it on the right, unless the control input on top tells the gate to ignore the input and always output 0.
- Some APU units use one or more of the following building blocks:
  - A **divider** outputs a clock periodically. It contains a period reload value, P, and a counter, that starts at P. When the divider is clocked, if the counter is currently 0, it is reloaded with P and generates an output clock, otherwise the counter is decremented. In other words, the divider's period is P + 1.
  - A divider can also be forced to reload its counter immediately (counter = P), but this *does not* output a clock. Similarly, changing a divider's period reload value *does not* affect the counter. Some counters offer no way to force a reload, but [setting P to 0](http://forums.nesdev.org/viewtopic.php?p=186129#p186129) at least synchronizes it to a known state once the current count expires.
  - A divider may be implemented as a down counter (5, 4, 3, …) or as a [linear feedback shift register](https://en.wikipedia.org/wiki/linear_feedback_shift_register) (LFSR). The dividers in the [pulse](https://www.nesdev.org/wiki/APU#Pulse) and [triangle](https://www.nesdev.org/wiki/APU#Triangle) channels are linear down-counters. The dividers for [noise](https://www.nesdev.org/wiki/APU#Noise), [DMC](https://www.nesdev.org/wiki/APU#DMC), and the [frame counter](https://www.nesdev.org/wiki/APU#Frame_Counter) are implemented as LFSRs to save gates compared to the equivalent down counter.
  - A **sequencer** continuously loops over a sequence of values or events. When clocked, the next item in the sequence is generated. In this APU documentation, clocking a sequencer usually means either advancing to the next step in a waveform, or the event sequence of the [frame counter](https://www.nesdev.org/wiki/APU_Frame_Counter) device.
  - A **timer** is used in each of the five channels to control the sound frequency. It contains a divider which is clocked by the [CPU clock](https://www.nesdev.org/wiki/Cycle_reference_chart). The [triangle](https://www.nesdev.org/wiki/APU#Triangle)'s timer is clocked on every CPU cycle, but the [pulse](https://www.nesdev.org/wiki/APU#Pulse), [noise](https://www.nesdev.org/wiki/APU#Noise), and [DMC](https://www.nesdev.org/wiki/APU#DMC) timers are clocked only on every second CPU cycle and thus produce only even periods.

#### References

- [Blargg's NES APU Reference](http://nesdev.org/apu_ref.txt)
- [Brad Taylor's 2A03 Technical Reference](http://nesdev.org/2A03%20technical%20reference.txt)

| [V](https://www.nesdev.org/wiki/Template:APU_nav) \| [T](https://www.nesdev.org/w/index.php?title=Template_talk:APU_nav&action=edit&redlink=1) APU |  |
|---|---|
| **Concepts** | [Registers](https://www.nesdev.org/wiki/APU) \| [Basics](https://www.nesdev.org/wiki/APU_basics) \| [Period table](https://www.nesdev.org/wiki/APU_period_table) |
| **Channels** | [Pulse 1 and Pulse 2](https://www.nesdev.org/wiki/APU_Pulse) \| [Triangle](https://www.nesdev.org/wiki/APU_Triangle) \| [Noise](https://www.nesdev.org/wiki/APU_Noise) \| [DMC](https://www.nesdev.org/wiki/APU_DMC) |
| **Components** | [Envelope](https://www.nesdev.org/wiki/APU_Envelope) \| [Sweep](https://www.nesdev.org/wiki/APU_Pulse) \| [Frame Counter](https://www.nesdev.org/wiki/APU_Frame_Counter) \| [Length Counter](https://www.nesdev.org/wiki/APU_Length_Counter) \| [DMA](https://www.nesdev.org/wiki/DMA) \| [Mixer](https://www.nesdev.org/wiki/APU_Mixer) |
| **Expansion audio** | [2C33 (Disk System)](https://www.nesdev.org/wiki/FDS_audio) \| [MMC5](https://www.nesdev.org/wiki/MMC5_audio) \| [VRC6](https://www.nesdev.org/wiki/VRC6_audio) \| [VRC7](https://www.nesdev.org/wiki/VRC7_audio) \| [Namco 163](https://www.nesdev.org/wiki/Namco_163_audio) \| [Sunsoft 5B](https://www.nesdev.org/wiki/Sunsoft_5B_audio) \| [µPD7756](https://www.nesdev.org/wiki/INES_Mapper_086#Registers) |

<!-- /item: apu__apu -->

## APU DMC

<!-- source: NESdev Wiki:APU DMC -->
<!-- item: apu__apu-dmc -->

**分類:** APU・音源

### 書式

`APU DMC`

最終編集: 2026-10-24T17:36:16Z rev 24507。出典: https://www.nesdev.org/wiki/APU_DMC

### 説明

The **[NES APU's](https://www.nesdev.org/wiki/APU) delta modulation channel (DMC)** provides [automatic](https://www.nesdev.org/wiki/APU_DMC#Sample_playback_unit_operation) 1-bit [delta-encoded sample](https://en.wikipedia.org/wiki/Delta_modulation) playback unit that can fetch a sample byte from the same [CPU memory area](https://www.nesdev.org/wiki/CPU_memory_map) by its own, or the 7-bit counter (final output level) can be [directly loaded](https://www.nesdev.org/wiki/APU_DMC#Direct_counter_load_($4011,_write)), allowing flexible manual sample playback via CPU.

```
                         Timer        Direct Load
                           |               |
                           v               v
Reader ---> Buffer ---> Shifter ---> 7-bit Counter ---> (to mixer)
```

#### Registers

##### Flags and sample playback rate ($4010, write)

```
7  bit  0
---- ----
IL.. RRRR
||   ||||
||   ++++- Playback rate index
|+-------- Sample loop flag
+--------- Enable DMC sample-end interrupt (hereinafter "DMC IRQ")
```

The rate (R bits) determines for how many CPU cycles happen between changes in the output level during [automatic sample playback](https://www.nesdev.org/wiki/APU_DMC#Sample_playback_unit_operation).

Setting the loop flag (L bit) inhibits DMC IRQ pending flag from being set.

###### Pitch table

Periods in this table are in CPU cycles. Deviation from note is given in cents, which are defined as 1/100th of a semitone.

|  | NTSC | PAL |  |  |  |  |  |  |  |  |  |  |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $4010.0-3 | Period | Frequency | Note (raw) | Note (1-byte loop) | Note (17-byte loop) | Note (33-byte loop) | Period | Frequency | Note (raw) | Note (1-byte loop) | Note (17-byte loop) | Note (33-byte loop) |
| $0 | 428 | 4181.71 Hz | C-8 -2c | C-5 -2c | B-0 -7c | *infrasound* | 398 | 4177.40 Hz | C-8 -4c | C-5 -4c | B-0 -9c | *infrasound* |
| $1 | 380 | 4709.93 Hz | D-8 +4c | D-5 +4c | C#1 -1c | *infrasound* | 354 | 4696.63 Hz | D-8 -1c | D-5 -1c | C#1 -6c | *infrasound* |
| $2 | 340 | 5264.04 Hz | E-8 -3c | E-5 -3c | Eb1 -8c | *infrasound* | 316 | 5261.41 Hz | E-8 -4c | E-5 -4c | Eb1 -9c | *infrasound* |
| $3 | 320 | 5593.04 Hz | F-8 +2c | F-5 +2c | E-1 -3c | E-0 +48c | 298 | 5579.22 Hz | F-8 -3c | F-5 -3c | E-1 -8c | E-0 +44c |
| $4 | 286 | 6257.95 Hz | G-8 -4c | G-5 -4c | F#1 -9c | F#0 +43c | 276 | 6023.94 Hz | G-8 -70c | G-5 -70c | F#1 -75c | F#0 -23c |
| $5 | 254 | 7046.35 Hz | A-8 +2c | A-5 +2c | Ab1 -3c | Ab0 +48c | 236 | 7044.94 Hz | A-8 +1c | A-5 +1c | Ab1 -4c | Ab0 +48c |
| $6 | 226 | 7919.35 Hz | B-8 +4c | B-5 +4c | Bb1 -1c | Bb0 +50c | 210 | 7917.18 Hz | B-8 +3c | B-5 +3c | Bb1 -2c | Bb0 +50c |
| $7 | 214 | 8363.42 Hz | C-9 -2c | C-6 -2c | B-1 -7c | B-0 +45c | 198 | 8397.01 Hz | C-9 +5c | C-6 +5c | B-1 +0c | B-0 +52c |
| $8 | 190 | 9419.86 Hz | D-9 +4c | D-6 +4c | C#2 -1c | C#1 +51c | 176 | 9446.63 Hz | D-9 +9c | D-9 +9c | C#2 +4c | C#1 +56c |
| $9 | 160 | 11186.1 Hz | F-9 +2c | F-6 +2c | E-2 -3c | E-1 +48c | 148 | 11233.8 Hz | F-9 +9c | F-6 +9c | E-2 +4c | E-1 +56c |
| $A | 142 | 12604.0 Hz | G-9 +8c | G-6 +8c | F#2 +3c | F#1 +55c | 132 | 12595.5 Hz | G-9 +7c | G-6 +7c | F#2 -2c | G-1 +54c |
| $B | 128 | 13982.6 Hz | A-9 -12c | A-6 -12c | Ab2 -17c | Ab1 +35c | 118 | 14089.9 Hz | A-9 +1c | A-6 +1c | Ab2 -4c | Ab1 +48c |
| $C | 106 | 16884.6 Hz | C-10 +14c | C-7 +14c | B-2 +10c | B-1 +61c | 98 | 16965.4 Hz | C-10 +23c | C-7 +23c | B-2 +18c | B-1 +69c |
| $D | 84 | 21306.8 Hz | E-10 +17c | E-7 +17c | Eb3 +12c | Eb2 +64c | 78 | 21315.5 Hz | E-10 +18c | E-7 +18c | Eb3 +13c | Eb2 +65c |
| $E | 72 | 24858.0 Hz | G-10 -16c | G-7 -16c | F#3 -21c | F#2 +31c | 66 | 25191.0 Hz | G-10 +7c | G-7 +7c | F#3 +2c | F#2 +54c |
| $F | 54 | 33143.9 Hz | C-11 -18c | C-8 -18c | B-3 -23c | B-2 +29c | 50 | 33252.1 Hz | C-11 -12c | C-8 -12c | B-3 -17c | B-2 +34c |
| Copy-friendly table: Rate $0 $1 $2 $3 $4 $5 $6 $7 $8 $9 $A $B $C $D $E $F ------------------------------------------------------------------------------ NTSC 428, 380, 340, 320, 286, 254, 226, 214, 190, 160, 142, 128, 106, 84, 72, 54 PAL 398, 354, 316, 298, 276, 236, 210, 198, 176, 148, 132, 118, 98, 78, 66, 50 |  |  |  |  |  |  |  |  |  |  |  |  |

On 2A07, the pitches at $4 and $C appear to be incorrect with respect to their intended A-440 tuning scheme.<sup>[[1]](https://www.nesdev.org/wiki/APU_DMC#cite_note-1)</sup>

All "Dendy timing" clone CPUs are known to use NTSC period table.

##### Direct counter load ($4011, write)

```
7  bit  0
---- ----
.DDD DDDD
 ||| ||||
 +++-++++- Unsigned 7-bit counter value
```

Writing to this register directly sets the counter value (final output level). If the [automatic DMC playback unit](https://www.nesdev.org/wiki/APU_DMC#Sample_playback_unit_operation) clocks the counter at the same time, the output level is occasionally not changed properly.<sup>[[2]](https://www.nesdev.org/wiki/APU_DMC#cite_note-2)</sup>

The change still occurs even when the [automatic DMC playback unit](https://www.nesdev.org/wiki/APU_DMC#Sample_playback_unit_operation) is deactivated.

##### Sample address ($4012, write)

```
7  bit  0
---- ----
AAAA AAAA
|||| ||||
++++-++++- Sample address = $C000 + (A * 64)
```

This register sets reload value. Retrigerring the sample playback reloads the value back from this register.

##### Sample length ($4013, write)

```
7  bit  0
---- ----
LLLL LLLL
|||| ||||
++++-++++- Sample length = (L * 16) + 1 bytes
```

This register sets reload value. Retrigerring the sample playback reloads the value back from this register.

##### Sample playback control, status ($4015, read/write)

```
7  bit  0 (read)
---- ----
IF.D NT21
|  |
|  +------ Sample is on playback flag
+--------- DMC IRQ asserted
```

The D bit returns 1 when the [bytes-remaining counter](https://www.nesdev.org/wiki/APU_DMC#Memory_reader) is not zero.

```
7  bit  0 (write)
---- ----
...D NT21
   |
   +------ Start / Stop DMC sample playback
```

When writing to this register with the D bit *clear*, the [bytes-remaining counter](https://www.nesdev.org/wiki/APU_DMC#Memory_reader) is set to 0, consequently finishes the playback before the next sample byte is fetched. When the write is done with the bit *set* and if the [bytes-remaining counter](https://www.nesdev.org/wiki/APU_DMC#Memory_reader) is 0, the sample playback is restarted, by reloading the [address counter](https://www.nesdev.org/wiki/APU_DMC#Memory_reader) and [bytes-remaining counter](https://www.nesdev.org/wiki/APU_DMC#Memory_reader) based on [$4012](https://www.nesdev.org/wiki/APU_DMC#Sample_address_($4012,_write)) and [$4013](https://www.nesdev.org/wiki/APU_DMC#Sample_length_($4013,_write)).

Writing to this register also clears DMC IRQ pending flag.

For full description of this register see [APU#Status](https://www.nesdev.org/wiki/APU#Status).

#### Sample playback unit operation

The output level, or the current output of the 7-bit counter is sent to the [mixer](https://www.nesdev.org/wiki/APU_Mixer) regardless the channel is [enabled or not](https://www.nesdev.org/wiki/APU_DMC#Sample_playback_control,_status_($4015,_read/write)). It can be updated via [$4011 writes](https://www.nesdev.org/wiki/APU_DMC#Direct_counter_load_($4011,_write)) *and* the automatic [delta-encoded sample](https://en.wikipedia.org/wiki/Delta_modulation) playback unit.

The automatic sample playback unit consists of two *seperate* units that operate in parallel, a [memory reader](https://www.nesdev.org/wiki/APU_DMC#Memory_reader) and an [output unit](https://www.nesdev.org/wiki/APU_DMC#Output_unit).

##### Output unit

The **output unit** take the sample byte from the sample buffer (filled by [memory reader](https://www.nesdev.org/wiki/APU_DMC#Memory_reader)) and update the output level accordingly. It includes an 8-bit **shift register** that is loaded with the content from sample buffer, shifted as the clocking happens.

The output unit runs *regardless* the sample playback is happening or not. When [timer](https://www.nesdev.org/wiki/APU#Glossary) generates clock, following occur:

1. The least significant bit of the shift register detemines whether to up or down count the output level:
  - If it is 0 and the current output level is higher than 1, decrement the output level by 2.
  - If it is 1 and the current output level is below 126, increment the output level by 2.
  - Note that the difference per a sample bit is **2** and not **1**.
2. The shift register shifts the bits to *right*.
3. If all eight bits in the shift register is spent, whether the sample buffer is empty or not determines if the new byte cycle starts or the output unit is inactive for the next eight [timer](https://www.nesdev.org/wiki/APU#Glossary) clocks.
  - If the sample buffer is empty: *do not update the output level* for the next eight [timer](https://www.nesdev.org/wiki/APU#Glossary) clocks and buffer empty check repeats.
  - Otherwise if the sample buffer is filled, the shift register is filled with the content of the sample buffer, sample buffer becomes empty state and the byte cycle repeats.
    - Emptying the sample buffer essentially means the [memory reader](https://www.nesdev.org/wiki/APU_DMC#Memory_reader) will immediately fill the sample buffer back if the current sample isn't finished.

##### Memory reader

The **memory reader** includes a [DMA device](https://www.nesdev.org/wiki/DMA#DMC_DMA) that reads the target sample byte from the [CPU memory area](https://www.nesdev.org/wiki/CPU_memory_map) by its own.

With these internal components:

- An **address counter** that points at the CPU address of the sample byte to read.
- A **bytes-remaining counter** that counts the number of bytes that are left to read.
- An 8-bit **sample buffer** that either temporary holds the current sample byte read with the DMA or is in empty *state*.

**(Re)starting a sample** reloads the address counter and the bytes-remaining counter based on [$4012](https://www.nesdev.org/wiki/APU_DMC#Sample_address_($4012,_write)) and [$4013](https://www.nesdev.org/wiki/APU_DMC#Sample_length_($4013,_write)).

The sample byte fetching process occurs whenever the sample buffer is empty *and* the bytes-remaining counter isn't 0. Which only means it occurs when one of following happens:

- The playback has started with [$4015 write](https://www.nesdev.org/wiki/APU_DMC#Sample_playback_control,_status_($4015,_read/write)) when sample buffer was empty.
- The playback has restarted because of the [loop flag (L bit)](https://www.nesdev.org/wiki/APU_DMC#Flags_and_sample_playback_rate_($4010,_write)).
- The [output unit](https://www.nesdev.org/wiki/APU_DMC#Output_unit) emptied the sample buffer to fill the shift register and the sample hasn't finished yet.

When the conditions are met, following happen:

1. [DMC DMA](https://www.nesdev.org/wiki/DMA#DMC_DMA) halts the CPU for 1-4 cycles to read the target byte, and fill the sample buffer with the byte read.
2. The address counter is incremented. If it exceeds $FFFF, it's wrapped around $8000.
3. The bytes-remaining counter is decremented. If it reaches 0-
  - and if the [loop flag (L bit)](https://www.nesdev.org/wiki/APU_DMC#Flags_and_sample_playback_rate_($4010,_write)) is set, the sample is restarted. (reloads the address counter and the bytes-remaining counter based on [$4012](https://www.nesdev.org/wiki/APU_DMC#Sample_address_($4012,_write)) and [$4013](https://www.nesdev.org/wiki/APU_DMC#Sample_length_($4013,_write)))
  - Otherwise if it reaches 0 and if the [sample-end interrupt (I bit)](https://www.nesdev.org/wiki/APU_DMC#Flags_and_sample_playback_rate_($4010,_write)) is enabled, DMC IRQ pending flag is set.
    - This means DMC IRQ cannot be generated if [loop flag (L bit)](https://www.nesdev.org/wiki/APU_DMC#Flags_and_sample_playback_rate_($4010,_write)) was set.
    - At any time, if the interrupt flag is set, the [CPU's IRQ line](https://www.nesdev.org/wiki/IRQ) is continuously asserted until the interrupt flag is cleared. It can be clared by writing any value to [$4015](https://www.nesdev.org/wiki/APU_DMC#Sample_playback_control,_status_($4015,_read/write)) or by clearing the [sample-end interrupt flag (I bit) in $4010](https://www.nesdev.org/wiki/APU_DMC#Flags_and_sample_playback_rate_($4010,_write)).

#### Conflict with controller and PPU read

On the 2A03 CPU used in the NTSC NES and [Famicom](https://www.nesdev.org/wiki/Family_Computer), if a new sample byte is fetched from memory at the same time the program is reading a register that has read side effects (such as [controllers via $4016 or $4017](https://www.nesdev.org/wiki/Controller_reading#$4016_/_$4017_Read), [PPUDATA ($2007)](https://www.nesdev.org/wiki/PPU_registers#PPUDATA), or the [Vblank flag](https://www.nesdev.org/wiki/PPU_registers#Vblank_flag) in [PPUSTATUS ($2002)](https://www.nesdev.org/wiki/PPU_registers#PPUSTATUS), that register will see multiple extra reads that result in data loss or corruption. This is mostly a problem for controllers, and special [controller reading code](https://www.nesdev.org/wiki/Controller_reading_code#DPCM_Safety) is necessary to work around this.

This problem is fixed on the 2A07 series of PAL CPUs by forcing DMA to halt on the first cycle of an instruction, which fetches an instruction opcode and thus isn't normally reading from registers.

See [DMA#DMC DMA](https://www.nesdev.org/wiki/DMA#DMC_DMA) for a thorough explanation of how DMA works and [how it conflicts with register reads](https://www.nesdev.org/wiki/DMA#Register_conflicts).

#### Usage of DMC for syncing to video

The DMC can generate [CPU interrupt](https://www.nesdev.org/wiki/IRQ) when it loaded the last sample byte to the [sample buffer](https://www.nesdev.org/wiki/APU_DMC#Memory_reader), and can play short enough sample that is *shorter than a video frame*. Using this, the DMC channel can be used to perform mid-frame video stuffs that usually required [sprite zero hit flag](https://www.nesdev.org/wiki/PPU_registers#Sprite_0_hit_flag), [sprite overflow flag](https://www.nesdev.org/wiki/PPU_registers#Sprite_overflow_flag) or external [mapper](https://www.nesdev.org/wiki/Mapper) timer IRQ.

The basic concept is about essentially playing a short silent sample at the fixed point of the screen (like at the very beginning of the [PPU NMI](https://www.nesdev.org/wiki/NMI), however because how the [playback unit](https://www.nesdev.org/wiki/APU_DMC#Output_unit) works, the sample playback **does not begin immediately** after you toggle the bit in [$4015](https://www.nesdev.org/wiki/APU_DMC#Sample_playback_control,_status_($4015,_read/write)), and it can take maximum of 8 timer clocks until the [shift register](https://www.nesdev.org/wiki/APU_DMC#Output_unit) is ready.

The easiest and straightfoward way to work around of the issue is to **measure the CPU cycles until it actually begins the playback and use that to cancel out the variable delay inside the generated IRQ**.

At a fixed point in video rendering, a dummy single-byte sample at rate $F is started. Due to a hardware quirk†, the sample needs to be started three times in a row like this:

```
sei
lda #$10 
sta $4015 
sta $4015 
sta $4015 
cli
```

- The amount of cycles before a DMC IRQ happens is then measured (either using an actual IRQ, or by polling $4015).
  - At rate $F, there are 54 CPU cycles between clocks, so there are 432 CPU cycles between boundaries.
- The main sample that will be used for the timing is then started (please refer to the table below to have sample lengths for various waiting times)
- When the main IRQ happens, the measurement from before is retrieved, and a timing loop with variable delay is used. In order to synchronize with Vblank, after a DMC IRQ we should wait 432 CPU cycles minus the time we measured.

†**Note:** The hardware quirk mentioned above deals with how DMC IRQs are generated. Basically, the IRQ is generated when the last **byte** of the sample is **read**, **not** when the last *sample* of the sample *plays*. The sample buffer sometimes has enough time to empty itself between writes to $4015, meaning your next write to $4015 will trigger an immediate IRQ. Fortunately, writing to $4015 three times will avoid this issue.<sup>[[3]](https://www.nesdev.org/wiki/APU_DMC#cite_note-3)</sup>

Still using Vblank as an example, the measurement tells how far into the 8-clock boundary Vblank occurred, and by delaying after a DMC IRQ, we perform a raster effect at the same point within the 8-clock boundary, aligning it with Vblank. By performing this same method each frame, the raster effect will have a reasonably stable timing to it. As a bonus, since mostly using [IRQ](https://www.nesdev.org/wiki/IRQ)s are being used, the CPU is free to do something else, instead of waiting in a timed loop.

It's possible to use more than one [IRQ](https://www.nesdev.org/wiki/IRQ) per frame - but the *measurement* part needs to be done at the *same time* within each frame, before the usage of any [IRQ](https://www.nesdev.org/wiki/IRQ).

Only a single split-point per [IRQ](https://www.nesdev.org/wiki/IRQ) is possible, with the shortest [IRQ](https://www.nesdev.org/wiki/IRQ) being 3.8 scanlines. For split points closer than this amount, timed code has to be used.

In order to remain silent, samples should be made up of all $00 or $FF bytes, and $00 or $7F should have been previously written to [$4011](https://www.nesdev.org/wiki/APU_DMC#Direct_counter_load_($4011,_write)). Otherwise, audio will unintentionally be created. This *is* a sound channel, after all.

##### Timing table

This table converts sample length in scanline length (all values are rounded to the higher integer).

```
NTSC               Rate 
Length              $0    $1   $2   $3   $4   $5   $6   $7   $8   $9   $a   $b   $c   $d   $e   $f 
---------------------------------------------------------------------------------------------------- 
1-byte (8 bits)     31    27   24   23   21   18   16   16   14   12   10   10   8    6    6    4 
17-byte (136 bits)  **    **   **   **   **   **   **   **   228  192  170  154  127  101  87   65 
33-byte (264 bits)  **    **   **   **   **   **   **   **   **   **   **   **   **   196  168  126 
49-byte (392 bits)  **    **   **   **   **   **   **   **   **   **   **   **   **   **   **   187 

PAL                Rate 
Length              $0    $1   $2   $3   $4   $5   $6   $7   $8   $9   $a   $b   $c   $d   $e   $f 
---------------------------------------------------------------------------------------------------- 
1-byte (8 bits)     30    27   24   23   21   18   16   15   14   12   10   9    8    6    5    4 
17-byte (136 bits)  **    **   **   **   **   **   **   **   225  189  169  151  126  100  85   64 
33-byte (264 bits)  **    **   **   **   **   **   **   **   **   **   **   **   **   194  164  124 
49-byte (392 bits)  **    **   **   **   **   **   **   **   **   **   **   **   **   **   **   184
```

##### Number of scanlines to wait table

This table gives the best sample length and frequency combinations for all possible scanlines interval to wait. They are best because they are where the CPU will have to kill the least time. However, it's still possible to use options to wait for fewer lines and kill more time during the interrupt before the video effect.

Because a PAL interrupt will always happen about the same time or a bit sooner than a NTSC interrupt, the NTSC table will be used to set the "best" setting here :

```
Scanlines  Best opt. for IRQ 
 
1-3        Timed code 
4-5        Length $0, rate $f 
6-7        Length $0, rate $d 
8-9        Length $0, rate $c 
10-11      Length $0, rate $a 
12-13      Length $0, rate $9 
14-15      Length $0, rate $8 
16-17      Length $0, rate $6 
18-20      Length $0, rate $5 
21-22      Length $0, rate $4 
23         Length $0, rate $3 
24-26      Length $0, rate $2 
27-30      Length $0, rate $1 
31-64      Length $0, rate $0 
65-86      Length $1, rate $f 
87-100     Length $1, rate $e 
101-125    Length $1, rate $d 
126        Length $2, rate $f 
127-153    Length $1, rate $c 
154-167    Length $1, rate $b 
168-169    Length $2, rate $e 
170-186    Length $1, rate $a 
187-191    Length $3, rate $f 
192-195    Length $1, rate $9 
196-227    Length $2, rate $d 
228-239    Length $1, rate $8
```

#### References

1. [↑](https://www.nesdev.org/wiki/APU_DMC#cite_ref-1) [[1]](https://forums.nesdev.org/viewtopic.php?p=94079#p94079): 2A07 DPCM period table contains two errors.
2. [↑](https://www.nesdev.org/wiki/APU_DMC#cite_ref-2) [[2]](https://forums.nesdev.org/viewtopic.php?p=104491#p104491): $4011 write can be ignored when [sample playback unit](https://www.nesdev.org/wiki/APU_DMC#Sample_playback_unit_operation) clocked it at the same time.
3. [↑](https://www.nesdev.org/wiki/APU_DMC#cite_ref-3) [[3]](https://forums.nesdev.org/viewtopic.php?p=66712#p66712): DMC IRQ workaround.

| [V](https://www.nesdev.org/wiki/Template:APU_nav) \| [T](https://www.nesdev.org/w/index.php?title=Template_talk:APU_nav&action=edit&redlink=1) [APU](https://www.nesdev.org/wiki/APU) |  |
|---|---|
| **Concepts** | [Registers](https://www.nesdev.org/wiki/APU) \| [Basics](https://www.nesdev.org/wiki/APU_basics) \| [Period table](https://www.nesdev.org/wiki/APU_period_table) |
| **Channels** | [Pulse 1 and Pulse 2](https://www.nesdev.org/wiki/APU_Pulse) \| [Triangle](https://www.nesdev.org/wiki/APU_Triangle) \| [Noise](https://www.nesdev.org/wiki/APU_Noise) \| DMC |
| **Components** | [Envelope](https://www.nesdev.org/wiki/APU_Envelope) \| [Sweep](https://www.nesdev.org/wiki/APU_Pulse) \| [Frame Counter](https://www.nesdev.org/wiki/APU_Frame_Counter) \| [Length Counter](https://www.nesdev.org/wiki/APU_Length_Counter) \| [DMA](https://www.nesdev.org/wiki/DMA) \| [Mixer](https://www.nesdev.org/wiki/APU_Mixer) |
| **Expansion audio** | [2C33 (Disk System)](https://www.nesdev.org/wiki/FDS_audio) \| [MMC5](https://www.nesdev.org/wiki/MMC5_audio) \| [VRC6](https://www.nesdev.org/wiki/VRC6_audio) \| [VRC7](https://www.nesdev.org/wiki/VRC7_audio) \| [Namco 163](https://www.nesdev.org/wiki/Namco_163_audio) \| [Sunsoft 5B](https://www.nesdev.org/wiki/Sunsoft_5B_audio) \| [µPD7756](https://www.nesdev.org/wiki/INES_Mapper_086#Registers) |

<!-- /item: apu__apu-dmc -->

## APU DMC/Register table

<!-- source: NESdev Wiki:APU DMC/Register table -->
<!-- item: apu__apu-dmc-register-table -->

**分類:** APU・音源

### 書式

`APU DMC/Register table`

最終編集: 2026-10-10T12:06:02Z rev 24403。出典: https://www.nesdev.org/wiki/APU_DMC/Register_table

### 説明

##### Flags and sample playback rate ($4010, write)

```
7  bit  0
---- ----
IL.. RRRR
||   ||||
||   ++++- Playback rate index
|+-------- Sample loop flag
+--------- Enable DMC sample-end interrupt (hereinafter "DMC IRQ")
```

The rate (R bits) determines for how many CPU cycles happen between changes in the output level during [automatic sample playback](https://www.nesdev.org/wiki/APU_DMC#Sample_playback_unit_operation).

Setting the loop flag (L bit) inhibits DMC IRQ pending flag from being set.

###### Pitch table

|  | NTSC | PAL |  |  |  |  |  |  |  |  |  |  |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $4010.0-3 | Period | Frequency | Note (raw) | Note (1-byte loop) | Note (17-byte loop) | Note (33-byte loop) | Period | Frequency | Note (raw) | Note (1-byte loop) | Note (17-byte loop) | Note (33-byte loop) |
| $0 | 428 | 4181.71 Hz | C-8 -2c | C-5 -2c | B-0 -7c | infrasound | 398 | 4177.40 Hz | C-8 -4c | C-5 -4c | B-0 -9c | infrasound |
| $1 | 380 | 4709.93 Hz | D-8 +4c | D-5 +4c | C#1 -1c | infrasound | 354 | 4696.63 Hz | D-8 -1c | D-5 -1c | C#1 -6c | infrasound |
| $2 | 340 | 5264.04 Hz | E-8 -3c | E-5 -3c | Eb1 -8c | infrasound | 316 | 5261.41 Hz | E-8 -4c | E-5 -4c | Eb1 -9c | infrasound |
| $3 | 320 | 5593.04 Hz | F-8 +2c | F-5 +2c | E-1 -3c | E-0 +48c | 298 | 5579.22 Hz | F-8 -3c | F-5 -3c | E-1 -8c | E-0 +44c |
| $4 | 286 | 6257.95 Hz | G-8 -4c | G-5 -4c | F#1 -9c | F#0 +43c | 276 | 6023.94 Hz | G-8 -70c | G-5 -70c | F#1 -75c | F#0 -23c |
| $5 | 254 | 7046.35 Hz | A-8 +2c | A-5 +2c | Ab1 -3c | Ab0 +48c | 236 | 7044.94 Hz | A-8 +1c | A-5 +1c | Ab1 -4c | Ab0 +48c |
| $6 | 226 | 7919.35 Hz | B-8 +4c | B-5 +4c | Bb1 -1c | Bb0 +50c | 210 | 7917.18 Hz | B-8 +3c | B-5 +3c | Bb1 -2c | Bb0 +50c |
| $7 | 214 | 8363.42 Hz | C-9 -2c | C-6 -2c | B-1 -7c | B-0 +45c | 198 | 8397.01 Hz | C-9 +5c | C-6 +5c | B-1 +0c | B-0 +52c |
| $8 | 190 | 9419.86 Hz | D-9 +4c | D-6 +4c | C#2 -1c | C#1 +51c | 176 | 9446.63 Hz | D-9 +9c | D-9 +9c | C#2 +4c | C#1 +56c |
| $9 | 160 | 11186.1 Hz | F-9 +2c | F-6 +2c | E-2 -3c | E-1 +48c | 148 | 11233.8 Hz | F-9 +9c | F-6 +9c | E-2 +4c | E-1 +56c |
| $A | 142 | 12604.0 Hz | G-9 +8c | G-6 +8c | F#2 +3c | F#1 +55c | 132 | 12595.5 Hz | G-9 +7c | G-6 +7c | F#2 -2c | G-1 +54c |
| $B | 128 | 13982.6 Hz | A-9 -12c | A-6 -12c | Ab2 -17c | Ab1 +35c | 118 | 14089.9 Hz | A-9 +1c | A-6 +1c | Ab2 -4c | Ab1 +48c |
| $C | 106 | 16884.6 Hz | C-10 +14c | C-7 +14c | B-2 +10c | B-1 +61c | 98 | 16965.4 Hz | C-10 +23c | C-7 +23c | B-2 +18c | B-1 +69c |
| $D | 84 | 21306.8 Hz | E-10 +17c | E-7 +17c | Eb3 +12c | Eb2 +64c | 78 | 21315.5 Hz | E-10 +18c | E-7 +18c | Eb3 +13c | Eb2 +65c |
| $E | 72 | 24858.0 Hz | G-10 -16c | G-7 -16c | F#3 -21c | F#2 +31c | 66 | 25191.0 Hz | G-10 +7c | G-7 +7c | F#3 +2c | F#2 +54c |
| $F | 54 | 33143.9 Hz | C-11 -18c | C-8 -18c | B-3 -23c | B-2 +29c | 50 | 33252.1 Hz | C-11 -12c | C-8 -12c | B-3 -17c | B-2 +34c |

(Deviation from note is given in cents, which are defined as 1/100th of a semitone.)

On RP2A07, rate $4 and $C appear to be incorrect with respect to their intended A-440 tuning scheme. [[1]](https://forums.nesdev.org/viewtopic.php?p=94079#p94079)

All "dendy timing" clone CPUs are known to use NTSC period table.

##### Direct counter load ($4011, write)

```
7  bit  0
---- ----
.DDD DDDD
 ||| ||||
 +++-++++- Unsigned 7-bit counter value
```

Writing to this register directly sets the counter value (final output level). If the [automatic DMC playback unit](https://www.nesdev.org/wiki/APU_DMC#Sample_playback_unit_operation) clocks the counter at the same time, the output level is occasionally not changed properly. [[2]](https://forums.nesdev.org/viewtopic.php?p=104491#p104491)

The change still occurs even when the [automatic DMC playback unit](https://www.nesdev.org/wiki/APU_DMC/Register_table#) is deactivated.

##### Sample address ($4012, write)

```
7  bit  0
---- ----
AAAA AAAA
|||| ||||
++++-++++- Sample address = $C000 + (A * 64)
```

This register sets reload value. Retrigerring the sample playback reloads the value back from this register.

##### Sample length ($4013, write)

```
7  bit  0
---- ----
LLLL LLLL
|||| ||||
++++-++++- Sample length = (L * 16) + 1 bytes
```

This register sets reload value. Retrigerring the sample playback reloads the value back from this register.

##### Sample playback control, status ($4015, read/write)

```
7  bit  0 (read)
---- ----
IF.D NT21
|  |
|  +------ Sample is on playback flag
+--------- DMC IRQ asserted
```

The D bit returns 1 when the [bytes-remaining counter](https://www.nesdev.org/wiki/APU_DMC#Memory_reader) is not zero.

```
7  bit  0 (write)
---- ----
...D NT21
   |
   +------ Start / Stop DMC sample playback
```

When writing to this register with the D bit *clear*, the [bytes-remaining counter](https://www.nesdev.org/wiki/APU_DMC#Memory_reader) is set to 0, consequently finishes the playback before the next sample byte is fetched. When the write is done with the bit *set* and if the [bytes-remaining counter](https://www.nesdev.org/wiki/APU_DMC#Memory_reader) is 0, the sample playback is restarted, by reloading the [address counter](https://www.nesdev.org/wiki/APU_DMC#Memory_reader) and [bytes-remaining counter](https://www.nesdev.org/wiki/APU_DMC#Memory_reader) based on [$4012](https://www.nesdev.org/wiki/APU_DMC/Register_table#Sample_address_($4012,_write)) and [$4013](https://www.nesdev.org/wiki/APU_DMC/Register_table#Sample_length_($4013,_write)).

Writing to this register also clears DMC IRQ pending flag.

For descriptions for other bits, see [APU#Register overview#APU master control and status ($4015, read/write)](https://www.nesdev.org/wiki/APU).

<!-- /item: apu__apu-dmc-register-table -->

## APU Envelope

<!-- source: NESdev Wiki:APU Envelope -->
<!-- item: apu__apu-envelope -->

**分類:** APU・音源

### 書式

`APU Envelope`

最終編集: 2026-01-19T03:49:36Z rev 23446。出典: https://www.nesdev.org/wiki/APU_Envelope

### 説明

In a synthesizer, an [envelope](https://en.wikipedia.org/wiki/ADSR_envelope) is the way a sound's parameter changes over time. The NES [APU](https://www.nesdev.org/wiki/APU) has an envelope generator that controls the volume in one of two ways: it can generate a decreasing saw envelope (like a decay phase of an [ADSR](http://en.wikipedia.org/wiki/Synthesizer#ADSR_envelope)) with optional looping, or it can generate a constant volume that a more sophisticated software envelope generator can manipulate. Volume values are practically linear (see: [APU Mixer](https://www.nesdev.org/wiki/APU_Mixer)).

Each volume envelope unit contains the following: start flag, [divider](https://www.nesdev.org/wiki/APU), and decay level counter.

```
                                   Loop flag
                                        |
               Start flag  +--------.   |   Constant volume
                           |        |   |        flag
                           v        v   v          |
Quarter frame clock --> Divider --> Decay --> |    | 
                           ^        level     |    v
                           |                  | Select --> Envelope output
                           |                  |
        Envelope parameter +----------------> |                   
```

| Address | Bitfield | Description |
|---|---|---|
| **$4000** | ddLC.VVVV | **[Pulse channel 1](https://www.nesdev.org/wiki/APU_Pulse)** duty and volume/envelope (write) |
| **$4004** | ddLC.VVVV | **[Pulse channel 2](https://www.nesdev.org/wiki/APU_Pulse)** duty and volume/envelope (write) |
| **$400C** | --LC.VVVV | **[Noise channel](https://www.nesdev.org/wiki/APU_Noise)** volume/envelope (write) |
| bit 5 | --L- ---- | [APU Length Counter](https://www.nesdev.org/wiki/APU_Length_Counter) halt flag/envelope loop flag |
| bit 4 | ---C ---- | Constant volume flag (0: use volume from envelope; 1: use constant volume) |
| bits 3-0 | ---- VVVV | Used as the volume in constant volume (C set) mode. Also used as the reload value for the envelope's divider (the period becomes V + 1 quarter frames). |
|  |  |  |
| **$4003** | LLLL.Lttt | **[Pulse channel 1](https://www.nesdev.org/wiki/APU_Pulse)** [length counter load](https://www.nesdev.org/wiki/APU_Length_Counter) and [timer](https://www.nesdev.org/wiki/APU) (write) |
| **$4007** | LLLL.Lttt | **[Pulse channel 2](https://www.nesdev.org/wiki/APU_Pulse)** [length counter load](https://www.nesdev.org/wiki/APU_Length_Counter) and [timer](https://www.nesdev.org/wiki/APU) (write) |
| **$400F** | LLLL.L--- | **[Noise channel](https://www.nesdev.org/wiki/APU_Noise)** [length counter load](https://www.nesdev.org/wiki/APU_Length_Counter) (write) |
| Side effects | Sets start flag |  |

When clocked by the [frame counter](https://www.nesdev.org/wiki/APU_Frame_Counter), one of two actions occurs: if the start flag is clear, the divider is clocked, otherwise the start flag is cleared, the decay level counter is loaded with 15, and the divider's period is immediately reloaded.

When the divider is clocked while at 0, it is loaded with V and clocks the decay level counter. Then one of two actions occurs: If the counter is non-zero, it is decremented, otherwise if the loop flag is set, the decay level counter is loaded with 15.

The envelope unit's volume output depends on the constant volume flag: if set, the envelope parameter directly sets the volume, otherwise the decay level is the current volume. The constant volume flag has no effect besides selecting the volume source; the decay level will still be updated when constant volume is selected.

Each of the three envelope units' output is fed through additional gates at the [sweep unit](https://www.nesdev.org/wiki/APU_Pulse) (pulse only), waveform generator ([sequencer](https://www.nesdev.org/wiki/APU#Glossary) or LFSR), and [length counter](https://www.nesdev.org/wiki/APU_Length_Counter).

| [V](https://www.nesdev.org/wiki/Template:APU_nav) \| [T](https://www.nesdev.org/w/index.php?title=Template_talk:APU_nav&action=edit&redlink=1) [APU](https://www.nesdev.org/wiki/APU) |  |
|---|---|
| **Concepts** | [Registers](https://www.nesdev.org/wiki/APU) \| [Basics](https://www.nesdev.org/wiki/APU_basics) \| [Period table](https://www.nesdev.org/wiki/APU_period_table) |
| **Channels** | [Pulse 1 and Pulse 2](https://www.nesdev.org/wiki/APU_Pulse) \| [Triangle](https://www.nesdev.org/wiki/APU_Triangle) \| [Noise](https://www.nesdev.org/wiki/APU_Noise) \| [DMC](https://www.nesdev.org/wiki/APU_DMC) |
| **Components** | Envelope \| [Sweep](https://www.nesdev.org/wiki/APU_Pulse) \| [Frame Counter](https://www.nesdev.org/wiki/APU_Frame_Counter) \| [Length Counter](https://www.nesdev.org/wiki/APU_Length_Counter) \| [DMA](https://www.nesdev.org/wiki/DMA) \| [Mixer](https://www.nesdev.org/wiki/APU_Mixer) |
| **Expansion audio** | [2C33 (Disk System)](https://www.nesdev.org/wiki/FDS_audio) \| [MMC5](https://www.nesdev.org/wiki/MMC5_audio) \| [VRC6](https://www.nesdev.org/wiki/VRC6_audio) \| [VRC7](https://www.nesdev.org/wiki/VRC7_audio) \| [Namco 163](https://www.nesdev.org/wiki/Namco_163_audio) \| [Sunsoft 5B](https://www.nesdev.org/wiki/Sunsoft_5B_audio) \| [µPD7756](https://www.nesdev.org/wiki/INES_Mapper_086#Registers) |

<!-- /item: apu__apu-envelope -->

## APU Frame Counter

<!-- source: NESdev Wiki:APU Frame Counter -->
<!-- item: apu__apu-frame-counter -->

**分類:** APU・音源

### 書式

`APU Frame Counter`

最終編集: 2026-10-09T15:37:45Z rev 24379。出典: https://www.nesdev.org/wiki/APU_Frame_Counter

### 説明

The **[NES APU](https://www.nesdev.org/wiki/APU) frame counter** (or **frame sequencer**) generates low-frequency clocks for the channels and an optional 60 Hz interrupt. Despite the name being "frame counter", the clocks have nothing to do with the [Vsync signal from the PPU](https://www.nesdev.org/wiki/PPU_registers#Vblank_NMI).

The sequencer is clocked on every other CPU cycle, so 2 CPU cycles = 1 APU cycle. The sequencer keeps track of how many APU cycles have elapsed in total, and each step of the sequence will occur once that total has reached the indicated amount (with an additional delay of one CPU cycle for the quarter and half frame signals). Once the last step has executed, the count resets to 0 on the next APU cycle.

##### Control register ($4017, write)

```
7  bit  0
---- ----
MI.. ....
||
|+-------- Interrupt inhibit flag
+--------- External synchronization mode
               0: Freerun
               1: Expect external synchronization
```

Writing to this register **resets the counter** to 0. If the write occurs *during* an APU cycle, the effects occur 3 CPU cycles after the write cycle, and if the write occurs *between* APU cycles, the effects occurs 4 CPU cycles after the write cycle.

When the write occurs with the bit 7 (M bit) set, both Quarter frame and Half frame clocks are also generated.

The **external synchronization mode** (M bit) exists to provide a way for synchronization with the external timing source; in NES' case, it's the [Vblank NMI](https://www.nesdev.org/wiki/PPU_registers#Vblank_NMI). When the mode is disabled, the frame counter counts it own ≈60Hz (or ≈50Hz in 2A07) cycle that is *not* synchronized with the [Vsync signal from PPU](https://www.nesdev.org/wiki/PPU_registers#Vblank_NMI). When it's enabled, it expects the CPU to manually synchronize the internal counter with the external timing source that the CPU uses. (See [below](https://www.nesdev.org/wiki/APU_Frame_Counter#$4017.7_=_1_(External_synchronization_mode)))

##### $4017.7 = 0 (Freerun mode)

| Step | APU cycles | [Envelopes](https://www.nesdev.org/wiki/APU_Envelope) & [triangle's linear counter](https://www.nesdev.org/wiki/APU_Triangle) (Quarter frame) | [Length counters](https://www.nesdev.org/wiki/APU_Length_Counter) & [sweep units](https://www.nesdev.org/wiki/APU_Pulse) (Half frame) | Interrupt flag |  |
|---|---|---|---|---|---|
| NTSC | PAL |  |  |  |  |
| 1 | 3728, PUT | 4156, PUT | Clock |  |  |
| 2 | 7456, PUT | 8313, PUT | Clock | Clock |  |
| 3 | 11185, PUT | 12469, PUT | Clock |  |  |
| 4 | 14914, GET | 16626, GET |  |  | Set if interrupt inhibit flag ([I bit](https://www.nesdev.org/wiki/APU_Frame_Counter#Control_register_($4017,_write))) is clear |
| 14914, PUT | 16626, PUT | Clock | Clock | Set if interrupt inhibit flag ([I bit](https://www.nesdev.org/wiki/APU_Frame_Counter#Control_register_($4017,_write))) is clear |  |
| 0 (14915), GET | 0 (16627), GET |  |  | Set if interrupt inhibit flag ([I bit](https://www.nesdev.org/wiki/APU_Frame_Counter#Control_register_($4017,_write))) is clear |  |
|  |  | NTSC: *240 Hz (approx.)* PAL: *200 Hz (approx)* | NTSC: *120 Hz (approx.)* PAL: *100 Hz (approx)* | NTSC: *60 Hz (approx.)* PAL: *50 Hz (approx)* |  |

- In this mode, the interrupt flag is set every 29830 CPU cycles, which is slightly (0.166%) slower than the [29780.5 CPU cycles](https://www.nesdev.org/wiki/Cycle_reference_chart) per NTSC PPU frame.
  - On the PAL RP2A07, this is every 33254 CPU cycles, still slower than the [33247.5 CPU cycles](https://www.nesdev.org/wiki/Cycle_reference_chart) per PAL PPU frame but much closer (only off by 0.0196%).
- The interrupt is intended to have the software sound player synchronized with those hardware envelopes.
- The interrupt flag is connected to the CPU's [IRQ](https://www.nesdev.org/wiki/IRQ) line, and can be acknowledged (cleared) by writing to [$4017](https://www.nesdev.org/wiki/APU_Frame_Counter#Control_register_($4017,_write)) with interrupt inhibit flag set (I bit), or reading [$4015](https://www.nesdev.org/wiki/APU) also clears the flag.

##### $4017.7 = 1 (External synchronization mode)

| Step | APU cycles | [Envelopes](https://www.nesdev.org/wiki/APU_Envelope) & [triangle's linear counter](https://www.nesdev.org/wiki/APU_Triangle) (Quarter frame) | [Length counters](https://www.nesdev.org/wiki/APU_Length_Counter) & [sweep units](https://www.nesdev.org/wiki/APU_Pulse) (Half frame) | Interrupt flag |  |
|---|---|---|---|---|---|
| NTSC | PAL |  |  |  |  |
| 1 | 3728, PUT | 4156, PUT | Clock |  |  |
| 2 | 7456, PUT | 8313, PUT | Clock | Clock |  |
| 3 | 11185, PUT | 12469, PUT | Clock |  |  |
| 4 | 14914, PUT | 16626, PUT |  |  |  |
| 5 | 18640, PUT | 20782, PUT | Clock | Clock |  |
| 0 (18641), GET | 0 (20783), GET |  |  |  |  |
|  |  | NTSC: *192 Hz (approx.), uneven timing* PAL: *160 Hz (approx.), uneven timing* | NTSC: *96 Hz (approx.), uneven timing* PAL: *80 Hz (approx.), uneven timing* | NTSC: *none* PAL: *none* |  |

- In this mode, the interrupt flag is **never** set.
- This mode essentially gives the software about 7,454 CPU cycles (8,314 in 2A07) of gap to **reset the sequencer manually** before the counter wraps around to 0.
  - The synchronization is done by writing to [$4017](https://www.nesdev.org/wiki/APU_Frame_Counter#Control_register_($4017,_write)) with the bit 7 (M bit) set at the (beginning of the) external timing source, which will reset the counter and also generate the both Quarter frame and Half frame clock.

| [V](https://www.nesdev.org/wiki/Template:APU_nav) \| [T](https://www.nesdev.org/w/index.php?title=Template_talk:APU_nav&action=edit&redlink=1) [APU](https://www.nesdev.org/wiki/APU) |  |
|---|---|
| **Concepts** | [Registers](https://www.nesdev.org/wiki/APU) \| [Basics](https://www.nesdev.org/wiki/APU_basics) \| [Period table](https://www.nesdev.org/wiki/APU_period_table) |
| **Channels** | [Pulse 1 and Pulse 2](https://www.nesdev.org/wiki/APU_Pulse) \| [Triangle](https://www.nesdev.org/wiki/APU_Triangle) \| [Noise](https://www.nesdev.org/wiki/APU_Noise) \| [DMC](https://www.nesdev.org/wiki/APU_DMC) |
| **Components** | [Envelope](https://www.nesdev.org/wiki/APU_Envelope) \| [Sweep](https://www.nesdev.org/wiki/APU_Pulse) \| Frame Counter \| [Length Counter](https://www.nesdev.org/wiki/APU_Length_Counter) \| [DMA](https://www.nesdev.org/wiki/DMA) \| [Mixer](https://www.nesdev.org/wiki/APU_Mixer) |
| **Expansion audio** | [2C33 (Disk System)](https://www.nesdev.org/wiki/FDS_audio) \| [MMC5](https://www.nesdev.org/wiki/MMC5_audio) \| [VRC6](https://www.nesdev.org/wiki/VRC6_audio) \| [VRC7](https://www.nesdev.org/wiki/VRC7_audio) \| [Namco 163](https://www.nesdev.org/wiki/Namco_163_audio) \| [Sunsoft 5B](https://www.nesdev.org/wiki/Sunsoft_5B_audio) \| [µPD7756](https://www.nesdev.org/wiki/INES_Mapper_086#Registers) |

<!-- /item: apu__apu-frame-counter -->

## APU Length Counter

<!-- source: NESdev Wiki:APU Length Counter -->
<!-- item: apu__apu-length-counter -->

**分類:** APU・音源

### 書式

`APU Length Counter`

最終編集: 2026-09-30T00:46:59Z rev 24331。出典: https://www.nesdev.org/wiki/APU_Length_Counter

### 説明

The length counter provides automatic duration control for the [NES APU](https://www.nesdev.org/wiki/APU) waveform channels. Once loaded with a value, it can optionally count down (when the length counter halt flag is clear). Once it reaches zero, the corresponding channel is silenced.

| Address | Bitfield | Description |
|---|---|---|
| **$4015** | ---d.nt21 | **[DMC](https://www.nesdev.org/wiki/APU_DMC) control and length counter [enabled flags](https://www.nesdev.org/wiki/APU)** (write) |
|  |  |  |
| **$4000** | ssHc.vvvv | **[Pulse channel 1](https://www.nesdev.org/wiki/APU_Pulse) duty cycle, length counter halt, constant volume flag, and volume/[envelope](https://www.nesdev.org/wiki/APU_Envelope)** (write) |
| **$4004** | ssHc.vvvv | **[Pulse channel 2](https://www.nesdev.org/wiki/APU_Pulse) duty cycle, length counter halt, constant volume flag, and volume/[envelope](https://www.nesdev.org/wiki/APU_Envelope)** (write) |
| **$400C** | --Hc.vvvv | **[Noise channel](https://www.nesdev.org/wiki/APU_Noise) length counter halt, constant volume flag, and volume/[envelope](https://www.nesdev.org/wiki/APU_Envelope)** (write) |
| bit 5 | --H- ---- | Halt length counter (this bit is also the [envelope's loop flag](https://www.nesdev.org/wiki/APU_Envelope)) |
|  |  |  |
| **$4008** | Hlll.llll | **[Triangle channel](https://www.nesdev.org/wiki/APU_Triangle) length counter halt and linear counter load** (write) |
| bit 7 | H--- ---- | Halt length counter (this bit is also the [linear counter's control flag](https://www.nesdev.org/wiki/APU_Triangle)) |
|  |  |  |
| **$4003** | LLLL.Lttt | **[Pulse channel 1](https://www.nesdev.org/wiki/APU_Pulse) length counter load and [timer](https://www.nesdev.org/wiki/APU_Pulse)** (write) |
| **$4007** | LLLL.Lttt | **[Pulse channel 2](https://www.nesdev.org/wiki/APU_Pulse) length counter load and [timer](https://www.nesdev.org/wiki/APU_Pulse)** (write) |
| **$400B** | LLLL.Lttt | **[Triangle channel](https://www.nesdev.org/wiki/APU_Triangle) length counter load and [timer](https://www.nesdev.org/wiki/APU_Triangle)** (write) |
| **$400F** | LLLL.L--- | **[Noise channel](https://www.nesdev.org/wiki/APU_Noise) length counter load** (write) |
| bits 7-3 | LLLL L--- | If the [enabled flag](https://www.nesdev.org/wiki/APU) is set, the length counter is loaded with entry L of the length table: \| 0 1 2 3 4 5 6 7 8 9 A B C D E F -----+---------------------------------------------------------------- 00-0F 10,254, 20, 2, 40, 4, 80, 6, 160, 8, 60, 10, 14, 12, 26, 14, 10-1F 12, 16, 24, 18, 48, 20, 96, 22, 192, 24, 72, 26, 16, 28, 32, 30 |
| Side effects | The [envelope is restarted](https://www.nesdev.org/wiki/APU_Envelope), for pulse channels phase is reset, for triangle the linear counter reload flag is set. |  |

#### Clocking

When the [enabled](https://www.nesdev.org/wiki/APU) bit is cleared (via **$4015**), the length counter is forced to 0 and cannot be changed until enabled is set again (the length counter's previous value is lost). There is no immediate effect when enabled is set.

When clocked by the [frame counter](https://www.nesdev.org/wiki/APU_Frame_Counter), the length counter is decremented *except* when:

- The length counter is 0, or
- The halt flag is set

#### Length counter internals

In the actual APU, the length counter silences the channel when clocked *while already zero* (provided the length counter halt flag isn't set). The values in the tables presented here are the actual values the length counter gets loaded with *plus one*, to allow us to use a model where the channel is silenced when the length counter *becomes* zero.

The [triangle's linear counter](https://www.nesdev.org/wiki/APU_Triangle#Linear_counter_control_($4008,_write)) works differently, and does halt the channel when it *reaches* zero.

#### Length table

The below table maps the length counter index to their corresponding length value.

| Length counter index | Actual length |
|---|---|
| $00 | 10 |
| $01 | 254 |
| $02 | 20 |
| $03 | 2 |
| $04 | 40 |
| $05 | 4 |
| $06 | 80 |
| $07 | 6 |
| $08 | 160 |
| $09 | 8 |
| $0A | 60 |
| $0B | 10 |
| $0C | 14 |
| $0D | 12 |
| $0E | 26 |
| $0F | 14 |
| $10 | 12 |
| $11 | 16 |
| $12 | 24 |
| $13 | 18 |
| $14 | 48 |
| $15 | 20 |
| $16 | 96 |
| $17 | 22 |
| $18 | 192 |
| $19 | 24 |
| $1A | 72 |
| $1B | 26 |
| $1C | 16 |
| $1D | 28 |
| $1E | 32 |
| $1F | 30 |

##### Table structure

The structure of the length table becomes clearer when rearranged like in the following index to length map (which corresponds to the order in which the values appear in the [internal APU lookup table](https://www.nesdev.org/wiki/Visual_circuit_tutorial#Decoders_and_mask_ROMs)):

```
Legend:
<bit pattern> (<value of bit pattern>) => <note length>

Linear length values:
1 1111 (1F) => 30
1 1101 (1D) => 28
1 1011 (1B) => 26
1 1001 (19) => 24
1 0111 (17) => 22
1 0101 (15) => 20
1 0011 (13) => 18
1 0001 (11) => 16
0 1111 (0F) => 14
0 1101 (0D) => 12
0 1011 (0B) => 10
0 1001 (09) => 8
0 0111 (07) => 6
0 0101 (05) => 4
0 0011 (03) => 2
0 0001 (01) => 254

Notes with base length 12 (4/4 at 75 bpm):
1 1110 (1E) => 32  (96 times 1/3, quarter note triplet)
1 1100 (1C) => 16  (48 times 1/3, eighth note triplet)
1 1010 (1A) => 72  (48 times 1 1/2, dotted quarter)
1 1000 (18) => 192 (Whole note)
1 0110 (16) => 96  (Half note)
1 0100 (14) => 48  (Quarter note)
1 0010 (12) => 24  (Eighth note)
1 0000 (10) => 12  (Sixteenth)

Notes with base length 10 (4/4 at 90 bpm, with relative durations being the same as above):
0 1110 (0E) => 26  (Approx. 80 times 1/3, quarter note triplet)
0 1100 (0C) => 14  (Approx. 40 times 1/3, eighth note triplet)
0 1010 (0A) => 60  (40 times 1 1/2, dotted quarter)
0 1000 (08) => 160 (Whole note)
0 0110 (06) => 80  (Half note)
0 0100 (04) => 40  (Quarter note)
0 0010 (02) => 20  (Eighth note)
0 0000 (00) => 10  (Sixteenth)
```

With the least significant bit set, the remaining bits select a linear length (with the exception of the 0 entry). Otherwise, we get note lengths based on a base length of 10 (MSB clear) or 12 (MSB set).

| [V](https://www.nesdev.org/wiki/Template:APU_nav) \| [T](https://www.nesdev.org/w/index.php?title=Template_talk:APU_nav&action=edit&redlink=1) [APU](https://www.nesdev.org/wiki/APU) |  |
|---|---|
| **Concepts** | [Registers](https://www.nesdev.org/wiki/APU) \| [Basics](https://www.nesdev.org/wiki/APU_basics) \| [Period table](https://www.nesdev.org/wiki/APU_period_table) |
| **Channels** | [Pulse 1 and Pulse 2](https://www.nesdev.org/wiki/APU_Pulse) \| [Triangle](https://www.nesdev.org/wiki/APU_Triangle) \| [Noise](https://www.nesdev.org/wiki/APU_Noise) \| [DMC](https://www.nesdev.org/wiki/APU_DMC) |
| **Components** | [Envelope](https://www.nesdev.org/wiki/APU_Envelope) \| [Sweep](https://www.nesdev.org/wiki/APU_Pulse) \| [Frame Counter](https://www.nesdev.org/wiki/APU_Frame_Counter) \| Length Counter \| [DMA](https://www.nesdev.org/wiki/DMA) \| [Mixer](https://www.nesdev.org/wiki/APU_Mixer) |
| **Expansion audio** | [2C33 (Disk System)](https://www.nesdev.org/wiki/FDS_audio) \| [MMC5](https://www.nesdev.org/wiki/MMC5_audio) \| [VRC6](https://www.nesdev.org/wiki/VRC6_audio) \| [VRC7](https://www.nesdev.org/wiki/VRC7_audio) \| [Namco 163](https://www.nesdev.org/wiki/Namco_163_audio) \| [Sunsoft 5B](https://www.nesdev.org/wiki/Sunsoft_5B_audio) \| [µPD7756](https://www.nesdev.org/wiki/INES_Mapper_086#Registers) |

<!-- /item: apu__apu-length-counter -->

## APU Mixer

<!-- source: NESdev Wiki:APU Mixer -->
<!-- item: apu__apu-mixer -->

**分類:** APU・音源

### 書式

`APU Mixer`

最終編集: 2026-10-27T01:14:43Z rev 24528。出典: https://www.nesdev.org/wiki/APU_Mixer

### 説明

The [NES APU](https://www.nesdev.org/wiki/APU) mixer takes the channel outputs and converts them to an analog audio signal. Each channel has its own internal digital-to-analog convertor (DAC), implemented in a way that causes non-linearity and interaction between channels, so calculation of the resulting amplitude is somewhat involved. In particular, games such as *Super Mario Bros.* and *StarTropics* use the DMC level ($4011) as a crude volume control for the triangle and noise channels.

The following formula<sup>[[1]](https://www.nesdev.org/wiki/APU_Mixer#cite_note-1)</sup> calculates the approximate audio output level within the range of 0.0 to 1.0. It is the sum of two sub-groupings of the channels:

```
output = pulse_out + tnd_out

                            95.88
pulse_out = ------------------------------------
             (8128 / (pulse1 + pulse2)) + 100

                                       159.79
tnd_out = -------------------------------------------------------------
                                    1
           ----------------------------------------------------- + 100
            (triangle / 8227) + (noise / 12241) + (dmc / 22638)
```

The values for [pulse1](https://www.nesdev.org/wiki/APU_Pulse), [pulse2](https://www.nesdev.org/wiki/APU_Pulse), [triangle](https://www.nesdev.org/wiki/APU_Triangle), [noise](https://www.nesdev.org/wiki/APU_Noise), and [dmc](https://www.nesdev.org/wiki/APU_DMC) are the output values for the corresponding channel. The dmc value ranges from 0 to 127 and the others range from 0 to 15. When the values for one of the groups are all zero, the result for that group should be treated as zero rather than undefined due to the division by 0 that otherwise results.

Faster but less accurate approximations are also possible: using an efficient [lookup table](https://www.nesdev.org/wiki/APU_Mixer#Lookup_Table), or even rougher with a [linear formula](https://www.nesdev.org/wiki/APU_Mixer#Linear_Approximation).

The NES hardware follows the DACs with a [surprisingly involved circuit](https://archive.nesdev.org/NESAudio.gif) that adds several low-pass and high-pass filters:

- A first-order high-pass filter at 90 Hz
- A first-order low-pass filter at 14 kHz
- A second-order low-pass comfortably above the audible range and thus not needed for emulation

See also:

- [blargg's data and analysis, and lidnariq's matching analog components to filters](http://forums.nesdev.org/viewtopic.php?p=44255#p44255)

The Famicom hardware instead ONLY specifies a first-order high-pass filter at 37 Hz, followed by the unknown (and varying) properties of the RF modulator and demodulator.

#### Emulation

The NES APU Mixer can be efficiently emulated using a lookup table or a less-accurate linear approximation.

##### Lookup Table

The APU mixer formulas can be efficiently implemented using two lookup tables: a 31-entry table for the two [pulse channels](https://www.nesdev.org/wiki/APU_Pulse) and a 203-entry table for the remaining channels (due to the approximation of tnd_out, the numerators are adjusted slightly to preserve the normalized output range).

```
    output = pulse_out + tnd_out

    pulse_table [n] = 95.52 / (8128.0 / n + 100)

    pulse_out = pulse_table [pulse1 + pulse2]
```

The tnd_out table is approximated (within 4%) by using a base unit close to the [DMC's](https://www.nesdev.org/wiki/APU_DMC) DAC.

```
    tnd_table [n] = 163.67 / (24329.0 / n + 100)

    tnd_out = tnd_table [3 * triangle + 2 * noise + dmc]
```

##### Linear Approximation

A linear approximation can also be used, which results in slightly louder DMC samples, but otherwise fairly accurate operation since the wave channels use a small portion of the transfer curve. The overall volume will be reduced due to the headroom required by the DMC approximation.

```
    output = pulse_out + tnd_out
    
    pulse_out = 0.00752 * (pulse1 + pulse2)
    
    tnd_out = 0.00851 * triangle + 0.00494 * noise + 0.00335 * dmc
```

#### References

1. [↑](https://www.nesdev.org/wiki/APU_Mixer#cite_ref-1) [apu_ref.txt](https://www.nesdev.org/apu_ref.txt) by blargg

| [V](https://www.nesdev.org/wiki/Template:APU_nav) \| [T](https://www.nesdev.org/w/index.php?title=Template_talk:APU_nav&action=edit&redlink=1) [APU](https://www.nesdev.org/wiki/APU) |  |
|---|---|
| **Concepts** | [Registers](https://www.nesdev.org/wiki/APU) \| [Basics](https://www.nesdev.org/wiki/APU_basics) \| [Period table](https://www.nesdev.org/wiki/APU_period_table) |
| **Channels** | [Pulse 1 and Pulse 2](https://www.nesdev.org/wiki/APU_Pulse) \| [Triangle](https://www.nesdev.org/wiki/APU_Triangle) \| [Noise](https://www.nesdev.org/wiki/APU_Noise) \| [DMC](https://www.nesdev.org/wiki/APU_DMC) |
| **Components** | [Envelope](https://www.nesdev.org/wiki/APU_Envelope) \| [Sweep](https://www.nesdev.org/wiki/APU_Pulse) \| [Frame Counter](https://www.nesdev.org/wiki/APU_Frame_Counter) \| [Length Counter](https://www.nesdev.org/wiki/APU_Length_Counter) \| [DMA](https://www.nesdev.org/wiki/DMA) \| Mixer |
| **Expansion audio** | [2C33 (Disk System)](https://www.nesdev.org/wiki/FDS_audio) \| [MMC5](https://www.nesdev.org/wiki/MMC5_audio) \| [VRC6](https://www.nesdev.org/wiki/VRC6_audio) \| [VRC7](https://www.nesdev.org/wiki/VRC7_audio) \| [Namco 163](https://www.nesdev.org/wiki/Namco_163_audio) \| [Sunsoft 5B](https://www.nesdev.org/wiki/Sunsoft_5B_audio) \| [µPD7756](https://www.nesdev.org/wiki/INES_Mapper_086#Registers) |

<!-- /item: apu__apu-mixer -->

## APU Noise

<!-- source: NESdev Wiki:APU Noise -->
<!-- item: apu__apu-noise -->

**分類:** APU・音源

### 書式

`APU Noise`

最終編集: 2026-11-01T10:21:43Z rev 24597。出典: https://www.nesdev.org/wiki/APU_Noise

### 説明

The **[NES APU](https://www.nesdev.org/wiki/APU) noise channel** generates pseudo-random 1-bit noise at 16 different frequencies.

```
   Timer --> Shift Register   Length Counter
                   |                |
                   v                v
Envelope -------> Gate ----------> Gate ---> (to mixer)
```

#### Registers

##### Noise envelope settings ($400C, write)

```
7  bit  0
---- ----
..LC VVVV
  || ||||
  || ++++- Channel volume value and envelope divider reload value
  |+------ Constant volume flag (override envelope output with V)
  +------- Length counter halt flag and envelope loop flag
```

The [envelope](https://www.nesdev.org/wiki/APU_Envelope) always runs regardless of the current state of constant volume flag (C bit) and the bit only controls if V bits override the [envelope](https://www.nesdev.org/wiki/APU_Envelope) output.

##### Noise mode and period ($400E, write)

```
7  bit  0
---- ----
M... PPPP
|    ||||
|    ++++- Noise period
+--------- Periodic noise mode
```

The timer period is set to entry P of the following, which determines how many CPU cycles happen between shift register clocks:

| Period (P) | NTSC | PAL |
|---|---|---|
| $0 | 4 | 4 |
| $1 | 8 | 8 |
| $2 | 16 | 14 |
| $3 | 32 | 30 |
| $4 | 64 | 60 |
| $5 | 96 | 88 |
| $6 | 128 | 118 |
| $7 | 160 | 148 |
| $8 | 202 | 188 |
| $9 | 254 | 236 |
| $A | 380 | 354 |
| $B | 508 | 472 |
| $C | 762 | 708 |
| $D | 1016 | 944 |
| $E | 2034 | 1890 |
| $F | 4068 (2046 in [early RP2A03 revisions](https://www.nesdev.org/wiki/CPU_variants#Official_(NTSC))) | 3778 |
| Copy-friendly table: Rate $0 $1 $2 $3 $4 $5 $6 $7 $8 $9 $A $B $C $D $E $F -------------------------------------------------------------------------- NTSC 4, 8, 16, 32, 64, 96, 128, 160, 202, 254, 380, 508, 762, 1016, 2034, 4068 (2046 in old) PAL 4, 8, 14, 30, 60, 88, 118, 148, 188, 236, 354, 472, 708, 944, 1890, 3778 |  |  |

##### Length counter load value ($400F, write)

```
7  bit  0
---- ----
LLLL L...
|||| |
++++-+---- Length counter load value
```

Writing to this register also restarts [envelope](https://www.nesdev.org/wiki/APU_Envelope).

#### Operation

The shift register is 15 bits wide LFSR.

When the timer clocks the shift register, the following actions occur in order:

1. Feedback is calculated as the exclusive-OR of bit 0 and one other bit: bit 6 if [periodic noise mode (M bit)](https://www.nesdev.org/wiki/APU_Noise#Noise_mode_and_period_($400E,_write)) is set, otherwise bit 1.
2. The shift register is shifted right by one bit.
3. Bit 14, the leftmost bit, is set to the feedback calculated earlier.

This results in a pseudo-random bit sequence, 32767 steps long when Mode flag is clear, and randomly 93 or 31 steps long otherwise. (The particular 31- or 93-step sequence depends on where in the 32767-step sequence the shift register was when Mode flag was set).

The [mixer](https://www.nesdev.org/wiki/APU_Mixer) receives the current [envelope volume](https://www.nesdev.org/wiki/APU_Envelope) except when

- bit 0 of the shift register is set, or
- the [length counter](https://www.nesdev.org/wiki/APU_Length_Counter) is zero

Within the [mixer](https://www.nesdev.org/wiki/APU_Mixer), the [DMC](https://www.nesdev.org/wiki/APU_DMC) output level has a noticeable effect on the noise's audio gain.

On power-up, the shift register is loaded with the value 1. Reset does not affect shift register.

In the earliest revisions of the 2A03 CPU, the [periodic noise flag (M bit)](https://www.nesdev.org/wiki/APU_Noise#Noise_mode_and_period_($400E,_write)) was nonexistent: the shift register always used bits 0 and 1 for feedback, and the lowest period (rate $F) lasts 2046 M2 cycles instead of 4068. These CPUs were used in the first batch of Famicom consoles (which were recalled), in Vs. System boards, and in the arcade games that used the 2A03 as a sound coprocessor.<sup>[[1]](https://www.nesdev.org/wiki/APU_Noise#cite_note-1)</sup><sup>[[2]](https://www.nesdev.org/wiki/APU_Noise#cite_note-2)</sup>

The 93-step sequence is about a quarter tone (50 cents) sharp relative to A440 tuning. The approximate frequencies and pitches (in [LilyPond's variant of Helmholtz notation](https://en.wikipedia.org/wiki/Helmholtz_pitch_notation#Variations)) are as follows:

|  | NTSC | PAL |  |  |  |  |  |  |
|---|---|---|---|---|---|---|---|---|
| [$400E](https://www.nesdev.org/wiki/APU_Noise#Noise_mode_and_period_($400E,_write)) value | Clock rate | Repeat rate | MIDI note | Pitch | Clock rate | Repeat rate | MIDI note | Pitch |
| $80 | 447443.2 Hz | 4811.2 Hz | 110.41 | d''''' + 41¢ | 415651.8 Hz | 4469.4 Hz | 109.13 | c#''''' + 13¢ |
| $81 | 223721.6 Hz | 2405.6 Hz | 98.41 | d'''' + 41¢ | 207825.9 Hz | 2234.7 Hz | 97.13 | c#'''' + 13¢ |
| $82 | 111860.8 Hz | 1202.8 Hz | 86.41 | d''' + 41¢ | 118757.6 Hz | 1277.0 Hz | 87.45 | d#''' + 45¢ |
| $83 | 55930.4 Hz | 601.4 Hz | 74.41 | d'' + 41¢ | 55420.2 Hz | 595.9 Hz | 74.25 | d'' + 25¢ |
| $84 | 27965.2 Hz | 300.7 Hz | 62.41 | d' + 41¢ | 27710.1 Hz | 298.0 Hz | 62.25 | d' + 25¢ |
| $85 | 18643.5 Hz | 200.5 Hz | 55.39 | g + 39¢ | 18893.3 Hz | 203.2 Hz | 55.62 | g + 62¢ |
| $86 | 13982.6 Hz | 150.4 Hz | 50.41 | d + 41¢ | 14089.9 Hz | 151.5 Hz | 50.54 | d + 54¢ |
| $87 | 11186.1 Hz | 120.3 Hz | 46.55 | a#, + 55¢ | 11233.8 Hz | 120.8 Hz | 46.62 | a#, + 62¢ |
| $88 | 8860.3 Hz | 95.3 Hz | 42.51 | f#, + 51¢ | 8843.7 Hz | 95.1 Hz | 42.48 | f#, + 48¢ |
| $89 | 7046.3 Hz | 75.8 Hz | 38.55 | d, + 55¢ | 7044.9 Hz | 75.8 Hz | 38.54 | d, + 54¢ |
| $8A | 4709.9 Hz | 50.6 Hz | 31.57 | g,, + 57¢ | 4696.6 Hz | 50.5 Hz | 31.52 | g,, + 52¢ |
| $8B | 3523.2 Hz | 37.9 Hz | 26.55 | d,, + 55¢ | 3522.5 Hz | 37.9 Hz | 26.54 | d,, + 54¢ |
| $8C | 2348.8 Hz | 25.3 Hz | 19.53 | g,,, + 53¢ | 2348.3 Hz | 25.3 Hz | 19.52 | g,,, + 52¢ |
| $8D | 1761.6 Hz | 18.9 Hz | 14.55 | d,,, + 55¢ | 1761.2 Hz | 18.9 Hz | 14.54 | d,,, + 54¢ |
| $8E | 879.9 Hz | 9.5 Hz | 2.53 | d,,,, + 53¢ | 879.7 Hz | 9.5 Hz | 2.52 | d,,,, + 52¢ |
| $8F | 440.0 Hz | 4.7 Hz | -9.47 | d,,,,, + 53¢ | 440.1 Hz | 4.7 Hz | -9.47 | d,,,,, + 53¢ |

#### References

1. [↑](https://www.nesdev.org/wiki/APU_Noise#cite_ref-1) [[1]](http://forums.nesdev.org/viewtopic.php?p=58046#p58046): first CPU revisions used in arcade boards.
2. [↑](https://www.nesdev.org/wiki/APU_Noise#cite_ref-2) [[2]](https://bsky.app/profile/plgdavid.bsky.social/post/3llhf3ocbx22d): David Viens's post

| [V](https://www.nesdev.org/wiki/Template:APU_nav) \| [T](https://www.nesdev.org/w/index.php?title=Template_talk:APU_nav&action=edit&redlink=1) [APU](https://www.nesdev.org/wiki/APU) |  |
|---|---|
| **Concepts** | [Registers](https://www.nesdev.org/wiki/APU) \| [Basics](https://www.nesdev.org/wiki/APU_basics) \| [Period table](https://www.nesdev.org/wiki/APU_period_table) |
| **Channels** | [Pulse 1 and Pulse 2](https://www.nesdev.org/wiki/APU_Pulse) \| [Triangle](https://www.nesdev.org/wiki/APU_Triangle) \| Noise \| [DMC](https://www.nesdev.org/wiki/APU_DMC) |
| **Components** | [Envelope](https://www.nesdev.org/wiki/APU_Envelope) \| [Sweep](https://www.nesdev.org/wiki/APU_Pulse) \| [Frame Counter](https://www.nesdev.org/wiki/APU_Frame_Counter) \| [Length Counter](https://www.nesdev.org/wiki/APU_Length_Counter) \| [DMA](https://www.nesdev.org/wiki/DMA) \| [Mixer](https://www.nesdev.org/wiki/APU_Mixer) |
| **Expansion audio** | [2C33 (Disk System)](https://www.nesdev.org/wiki/FDS_audio) \| [MMC5](https://www.nesdev.org/wiki/MMC5_audio) \| [VRC6](https://www.nesdev.org/wiki/VRC6_audio) \| [VRC7](https://www.nesdev.org/wiki/VRC7_audio) \| [Namco 163](https://www.nesdev.org/wiki/Namco_163_audio) \| [Sunsoft 5B](https://www.nesdev.org/wiki/Sunsoft_5B_audio) \| [µPD7756](https://www.nesdev.org/wiki/INES_Mapper_086#Registers) |

<!-- /item: apu__apu-noise -->

## APU Noise/Register table

<!-- source: NESdev Wiki:APU Noise/Register table -->
<!-- item: apu__apu-noise-register-table -->

**分類:** APU・音源

### 書式

`APU Noise/Register table`

最終編集: 2026-10-10T12:02:56Z rev 24401。出典: https://www.nesdev.org/wiki/APU_Noise/Register_table

### 説明

##### Noise envelope settings ($400C, write)

```
7  bit  0
---- ----
..LC VVVV
  || ||||
  || ++++- When C is set: channel volume value
  ||       When C is clear: envelope divider reload value
  |+------ Constant volume flag (override envelope with V)
  +------- Length counter halt flag and envelope loop flag
```

##### Noise mode and period ($400E, write)

```
7  bit  0
---- ----
M... PPPP
|    ||||
|    ++++- Noise period
+--------- Periodic noise mode
```

The timer period is set to entry P of the following:

| Period (P) | NTSC | PAL |
|---|---|---|
| $0 | 4 | 4 |
| $1 | 8 | 8 |
| $2 | 16 | 14 |
| $3 | 32 | 30 |
| $4 | 64 | 60 |
| $5 | 96 | 88 |
| $6 | 128 | 118 |
| $7 | 160 | 148 |
| $8 | 202 | 188 |
| $9 | 254 | 236 |
| $A | 380 | 354 |
| $B | 508 | 472 |
| $C | 762 | 708 |
| $D | 1016 | 944 |
| $E | 2034 | 1890 |
| $F | 4068 (2046 in [early RP2A03 revisions](https://www.nesdev.org/wiki/CPU_variants#Official_(NTSC))) | 3778 |

The period determines how many CPU cycles happen between shift register clocks. These periods are all even numbers because there are 2 CPU cycles in an APU cycle.

##### Length counter load value ($400F, write)

```
7  bit  0
---- ----
LLLL L...
|||| |
++++-+---- Length counter load value
```

Writing to this register also restarts [envelope](https://www.nesdev.org/wiki/APU_Envelope).

<!-- /item: apu__apu-noise-register-table -->

## APU Pulse

<!-- source: NESdev Wiki:APU Pulse -->
<!-- item: apu__apu-pulse -->

**分類:** APU・音源

### 書式

`APU Pulse`

最終編集: 2026-11-01T10:21:36Z rev 24596。出典: https://www.nesdev.org/wiki/APU_Pulse

### 説明

The **[NES APU](https://www.nesdev.org/wiki/APU) pulse (square) channels** generate a pulse wave with variable pulse width.

```
              Sweep Unit ---> Timer
                   |            |
                   |            |
                   |            v 
                   |        Sequencer   Length Counter
                   |            |             |
                   |            |             |
                   v            v             v
Envelope -------> Gate -----> Gate -------> Gate ---> (to mixer)
```

#### Registers

Register [$4000](https://www.nesdev.org/wiki/APU_Pulse#Pulse_settings_($4000_/_$4004,_write)), [$4001](https://www.nesdev.org/wiki/APU_Pulse#Sweep_control_($4001_/_$4005,_write)), [$4002](https://www.nesdev.org/wiki/APU_Pulse#Timer_period_lower_8_bits_($4002_/_$4006,_write)) and [$4003](https://www.nesdev.org/wiki/APU_Pulse#Length_counter_load_value_and_timer_period_upper_3_bits_($4003_/_$4007,_write)) correspond to the first Pulse channel, [$4004](https://www.nesdev.org/wiki/APU_Pulse#Pulse_settings_($4000_/_$4004,_write)), [$4005](https://www.nesdev.org/wiki/APU_Pulse#Sweep_control_($4001_/_$4005,_write)), [$4006](https://www.nesdev.org/wiki/APU_Pulse#Timer_period_lower_8_bits_($4002_/_$4006,_write)), [$4007](https://www.nesdev.org/wiki/APU_Pulse#Length_counter_load_value_and_timer_period_upper_3_bits_($4003_/_$4007,_write)) correspond to the second Pulse channel.

##### Pulse settings ($4000 / $4004, write)

```
7  bit  0
---- ----
DDLC VVVV
|||| ||||
|||| ++++- Channel volume value and envelope divider reload value
|||+------ Constant volume flag (override envelope output with V)
||+------- Length counter halt flag and envelope loop flag
++-------- Pulse width
               0 = 12.5%
               1 = 25.0%
               2 = 50.0%
               3 = 75.0%
```

The [envelope](https://www.nesdev.org/wiki/APU_Envelope) always runs regardless of the current state of constant volume flag (C bit) and the bit only controls if V bits override the [envelope](https://www.nesdev.org/wiki/APU_Envelope) output.

##### Sweep control ($4001 / $4005, write)

```
7  bit  0
---- ----
EPPP NSSS
|||| ||||
|||| |+++- Bit shift count
|||| +---- Negate flag
||||           0: add to period, sweeping toward lower frequencies
||||           1: subtract from period, sweeping toward higher frequencies
|+++------ Clock rate
+--------- Sweep enable flag
```

Writing to this register also sets sweep reload flag (the write does not have immediate effect, see below).

Each of the two pulse channels contain **sweep units**, which can automatically change the period by up or down without needing CPU's help to calculate it.

###### Sweep unit operation

Whenever the current period changes (either from the period register writes or update from the sweep unit), the **target period** is also calculated immediately, in this way:

1. The **change amount** is calculated by shifting the current period's bits right by the shift count ([S bits](https://www.nesdev.org/wiki/APU_Pulse#Sweep_control_($4001_/_$4005,_write))). Becomes negative if the negate flag ([N bit](https://www.nesdev.org/wiki/APU_Pulse#Sweep_control_($4001_/_$4005,_write))) is set.
2. The **target period** is the *sum of the current period and the change amount*, clamped to zero if this sum is negative.
  - The two pulse channels have their adders' carry inputs wired differently, which produces different results when each channel's change amount is made negative:
    - Pulse 1 adds the [ones' complement](https://en.wikipedia.org/wiki/Ones%27_complement) (*−c − 1*). Making 20 negative produces a change amount of −21.
    - Pulse 2 adds the [two's complement](https://en.wikipedia.org/wiki/Two%27s_complement) (*−c*). Making 20 negative produces a change amount of −20.

- If the **target period** is larger than $7FF, it **silences the channel**.
  - This muting happens regardless of the state of the sweep unit. Meaning, **even if sweep unit isn't enabled and the current period itself does't exceed $7FF**, the sweep unit mutes the channel if the calculated result overflows $7FF. Thus to fully disable the sweep unit, a program must additionally turn on the negate flag ([N bit](https://www.nesdev.org/wiki/APU_Pulse#Sweep_control_($4001_/_$4005,_write))), such as by writing $08. This ensures that the target period is not greater than the current period and therefore not greater than $7FF.

When the [frame counter](https://www.nesdev.org/wiki/APU_Frame_Counter) generates a half-frame clock (at ≈120 (NTSC) or ≈96Hz (PAL)), following occur:

1. If-
  - the sweep clock counter *is* zero,
  - the sweep is enabled (via [E flag](https://www.nesdev.org/wiki/APU_Pulse#Sweep_control_($4001_/_$4005,_write))),
  - the shift count ([S bits](https://www.nesdev.org/wiki/APU_Pulse#Sweep_control_($4001_/_$4005,_write))) is nonzero
  - *and* the sweep unit is *not* muting the channel, the pulse's current period is updated (set) to the **target period**. (see above)
2. If the sweep clock counter *is* zero *or* if the sweep reload flag is set, the counter is reloaded to [P](https://www.nesdev.org/wiki/APU_Pulse#Sweep_control_($4001_/_$4005,_write)) and the sweep reload flag is cleared. Otherwise, the counter is decremented.

##### Timer period lower 8 bits ($4002 / $4006, write)

```
7  bit  0
---- ----
TTTT TTTT
|||| ||||
++++-++++- Lower 8 bits of timer period value
```

##### Length counter load value and timer period upper 3 bits ($4003 / $4007, write)

```
7  bit  0
---- ----
LLLL LTTT
|||| ||||
|||| |+++- Upper 3 bits of timer period value
++++-+---- Length counter load value
```

Writing to this register also resets the sequencer index (i.e., the pulse phase) to the first value, restart [envelope](https://www.nesdev.org/wiki/APU_Envelope).

#### Sequencer operation

The sequencer is clocked by a [timer](https://www.nesdev.org/wiki/APU#Glossary) where the period is the current 11-bit period value *plus one*. Given "t" as the timer value, this timer is updated every APU cycles (i.e., every second CPU cycles), and counts t, t-1, ..., 0, t, t-1, ..., clocking the waveform generator when it goes *from 0 to t*.

Since the period of the timer is *t+1* APU cycles and the sequencer has 8 steps, the period of the waveform is *8*(t+1)* APU cycles, or equivalently *16*(t+1)* CPU cycles.

With:

- f<sub>CPU</sub> = the [clock rate](https://www.nesdev.org/wiki/Cycle_reference_chart#Clock_rates) of the CPU
- tval = the current period value
- f<sub>pulse</sub> = the frequency of the wave generated by this channel

Resulting:

- f<sub>pulse</sub> = f<sub>CPU</sub>/(16*(tval+1))
- tval = f<sub>CPU</sub>/(16*f<sub>pulse</sub>) - 1

**Note:** A period of *t < 8*, either set explicitly or via a [sweep](https://www.nesdev.org/wiki/APU_Pulse#Sweep_control_($4001_/_$4005,_write)) period update, **silences the corresponding pulse channel**.

###### Duty Cycle Sequences

| Duty | Output waveform |
|---|---|
| 0 | 0 1 0 0 0 0 0 0 (12.5%) |
| 1 | 0 1 1 0 0 0 0 0 (25%) |
| 2 | 0 1 1 1 1 0 0 0 (50%) |
| 3 | 1 0 0 1 1 1 1 1 (25% negated) |

Notice that a few [Famiclone](https://www.nesdev.org/wiki/CPU_variants) units have swapped APU duty cycles, works as if the meaning of the two [V bits](https://www.nesdev.org/wiki/APU_Pulse#Pulse_settings_($4000_/_$4004,_write)) are swapped each other.

###### Implementation details

The reason for the odd output from the sequencer is that the counter is initialized to zero but counts *downward* rather than upward. Thus it reads the sequence lookup table in the order 0, 7, 6, 5, 4, 3, 2, 1.

| Duty | Sequence lookup table | Output waveform |
|---|---|---|
| 0 | `0 0 0 0 0 0 0 1` | 0 1 0 0 0 0 0 0 (12.5%) |
| 1 | `0 0 0 0 0 0 1 1` | 0 1 1 0 0 0 0 0 (25%) |
| 2 | `0 0 0 0 1 1 1 1` | 0 1 1 1 1 0 0 0 (50%) |
| 3 | `1 1 1 1 1 1 0 0` | 1 0 0 1 1 1 1 1 (25% negated) |

#### Mixer output

The [mixer](https://www.nesdev.org/wiki/APU_Mixer) receives the pulse channel's current [envelope volume](https://www.nesdev.org/wiki/APU_Envelope) (lower 4 bits from [$4000 / $4004](https://www.nesdev.org/wiki/APU_Pulse#Pulse_settings_($4000_/_$4004,_write))) except when

- the sequencer output is zero, or
- overflow from the [sweep unit's adder](https://www.nesdev.org/wiki/APU_Pulse#Sweep_unit_operation) is silencing the channel, or
- the [length counter](https://www.nesdev.org/wiki/APU_Length_Counter) *is* zero, or
- the timer value is less than eight (*t<8*, noted [above](https://www.nesdev.org/wiki/APU_Pulse#Sequencer_operation)).

If any of the above are true, then the pulse channel sends zero (silence) to the mixer.

| [V](https://www.nesdev.org/wiki/Template:APU_nav) \| [T](https://www.nesdev.org/w/index.php?title=Template_talk:APU_nav&action=edit&redlink=1) [APU](https://www.nesdev.org/wiki/APU) |  |
|---|---|
| **Concepts** | [Registers](https://www.nesdev.org/wiki/APU) \| [Basics](https://www.nesdev.org/wiki/APU_basics) \| [Period table](https://www.nesdev.org/wiki/APU_period_table) |
| **Channels** | Pulse 1 and Pulse 2 \| [Triangle](https://www.nesdev.org/wiki/APU_Triangle) \| [Noise](https://www.nesdev.org/wiki/APU_Noise) \| [DMC](https://www.nesdev.org/wiki/APU_DMC) |
| **Components** | [Envelope](https://www.nesdev.org/wiki/APU_Envelope) \| [Sweep](https://www.nesdev.org/wiki/APU_Pulse) \| [Frame Counter](https://www.nesdev.org/wiki/APU_Frame_Counter) \| [Length Counter](https://www.nesdev.org/wiki/APU_Length_Counter) \| [DMA](https://www.nesdev.org/wiki/DMA) \| [Mixer](https://www.nesdev.org/wiki/APU_Mixer) |
| **Expansion audio** | [2C33 (Disk System)](https://www.nesdev.org/wiki/FDS_audio) \| [MMC5](https://www.nesdev.org/wiki/MMC5_audio) \| [VRC6](https://www.nesdev.org/wiki/VRC6_audio) \| [VRC7](https://www.nesdev.org/wiki/VRC7_audio) \| [Namco 163](https://www.nesdev.org/wiki/Namco_163_audio) \| [Sunsoft 5B](https://www.nesdev.org/wiki/Sunsoft_5B_audio) \| [µPD7756](https://www.nesdev.org/wiki/INES_Mapper_086#Registers) |

<!-- /item: apu__apu-pulse -->

## APU Pulse/Register table

<!-- source: NESdev Wiki:APU Pulse/Register table -->
<!-- item: apu__apu-pulse-register-table -->

**分類:** APU・音源

### 書式

`APU Pulse/Register table`

最終編集: 2026-10-10T11:58:54Z rev 24398。出典: https://www.nesdev.org/wiki/APU_Pulse/Register_table

### 説明

Register [$4000](https://www.nesdev.org/wiki/APU_Pulse/Register_table#Pulse_settings_($4000_/_$4004,_write)), [$4001](https://www.nesdev.org/wiki/APU_Pulse/Register_table#Sweep_control_($4001_/_$4005,_write)), [$4002](https://www.nesdev.org/wiki/APU_Pulse/Register_table#Timer_period_lower_8_bits_($4002_/_$4006,_write)) and [$4003](https://www.nesdev.org/wiki/APU_Pulse/Register_table#Length_counter_load_value_and_timer_period_upper_3_bits_($4003_/_$4007,_write)) correspond to the first Pulse channel, [$4004](https://www.nesdev.org/wiki/APU_Pulse/Register_table#Pulse_settings_($4000_/_$4004,_write)), [$4005](https://www.nesdev.org/wiki/APU_Pulse/Register_table#Sweep_control_($4001_/_$4005,_write)), [$4006](https://www.nesdev.org/wiki/APU_Pulse/Register_table#Timer_period_lower_8_bits_($4002_/_$4006,_write)), [$4007](https://www.nesdev.org/wiki/APU_Pulse/Register_table#Length_counter_load_value_and_timer_period_upper_3_bits_($4003_/_$4007,_write)) correspond to the second Pulse channel.

##### Pulse settings ($4000 / $4004, write)

```
7  bit  0
---- ----
DDLC VVVV
|||| ||||
|||| ++++- When C is set: channel volume value
||||       When C is clear: envelope divider value
|||+------ Constant volume flag (override envelope with V)
||+------- Length counter halt flag and envelope loop flag
++-------- Pulse width
               0 = 12.5%
               1 = 25.0%
               2 = 50.0%
               3 = 75.0%
```

##### Sweep control ($4001 / $4005, write)

```
7  bit  0
---- ----
EPPP NSSS
|||| ||||
|||| |+++- Bit shift count
|||| +---- Negate flag
||||           0: add to period, sweeping toward lower frequencies
||||           1: subtract from period, sweeping toward higher frequencies
|+++------ Clock counter divider value
+--------- Enable flag
```

Writing to this register also sets sweep reload flag.

See [APU Sweep](https://www.nesdev.org/wiki/APU_Pulse).

##### Timer period lower 8 bits ($4002 / $4006, write)

```
7  bit  0
---- ----
TTTT TTTT
|||| ||||
++++-++++- Lower 8 bits of timer period value
```

##### Length counter load value and timer period upper 3 bits ($4003 / $4007, write)

```
7  bit  0
---- ----
LLLL LTTT
|||| ||||
|||| |+++- Upper 3 bits of timer period value
++++-+---- Length counter load value
```

Writing to this register also resets the sequencer index (i.e., the pulse phase) to the first value, restart [envelope](https://www.nesdev.org/wiki/APU_Envelope).

<!-- /item: apu__apu-pulse-register-table -->

## APU Triangle

<!-- source: NESdev Wiki:APU Triangle -->
<!-- item: apu__apu-triangle -->

**分類:** APU・音源

### 書式

`APU Triangle`

最終編集: 2026-10-16T12:57:14Z rev 24457。出典: https://www.nesdev.org/wiki/APU_Triangle

### 説明

The **[NES APU](https://www.nesdev.org/wiki/APU) triangle channel** generates a pseudo-triangle wave. It has no volume control; the waveform is only either cycling or suspended.

```
      Linear Counter   Length Counter
            |                |
            v                v
Timer ---> Gate ----------> Gate ---> Sequencer ---> (to mixer)
```

#### Registers

##### Linear counter control ($4008, write)

```
7  bit  0
---- ----
CRRR RRRR
|||| ||||
|+++-++++- Linear counter reload value
+--------- Linear counter control flag and length counter halt flag
```

The **linear counter** is an extra hardware duration timer that provides higher accuracy than the [length counter](https://www.nesdev.org/wiki/APU_Length_Counter). It works completely seperately from [length counter](https://www.nesdev.org/wiki/APU_Length_Counter).

When the [APU Frame Counter](https://www.nesdev.org/wiki/APU_Frame_Counter) generates the quarter frame clock, these actions occur in order:

1. If the [linear counter reload flag](https://www.nesdev.org/wiki/APU_Triangle#Length_counter_load_value_and_timer_period_upper_3_bits_($400B,_write)) is set, the counter is reloaded with the counter reload value, otherwise, if the counter is non-zero, it is decremented.
2. If the counter control flag (C bit) is clear, the reload flag is cleared.

Note that the counter reload flag is not cleared unless the control flag (C bit) is also clear, so when both are already set a value written to $4008 will be reloaded at the next linear counter clock. It's impossible to disable the linear counter alone and clearing the control flag (C bit) resumes both [length counter](https://www.nesdev.org/wiki/APU_Length_Counter) *and* linear counter at the same time. Consequently this means longer [length counter values](https://www.nesdev.org/wiki/APU_Length_Counter#Length_table) are unusable in practice because the maximum duration that the linear counter allows is shorter.

##### Timer period lower 8 bits ($400A, write)

```
7  bit  0
---- ----
TTTT TTTT
|||| ||||
++++-++++- Lower 8 bits of timer period value
```

##### Length counter load value and timer period upper 3 bits ($400B, write)

```
7  bit  0
---- ----
LLLL LTTT
|||| ||||
|||| |+++- Upper 3 bits of timer period value
++++-+---- Length counter load value
```

Writing to this register sets [linear counter reload flag](https://www.nesdev.org/wiki/APU_Triangle#Linear_counter_control_($4008,_write)) too.

#### Sequencer operation

The [sequencer](https://www.nesdev.org/wiki/APU#Glossary) is clocked by a [timer](https://www.nesdev.org/wiki/APU#Glossary) where the period is the 11-bit value (from [$400A](https://www.nesdev.org/wiki/APU_Triangle#Timer_period_lower_8_bits_($400A,_write)) and [$400B](https://www.nesdev.org/wiki/APU_Triangle#Length_counter_load_value_and_timer_period_upper_3_bits_($400B,_write))) *plus one*. Given "t" as the timer value, the timer counts t, t-1, ..., 0, t, t-1, ..., clocking the waveform generator when it goes *from 0 to t*.

Unlike the [pulse](https://www.nesdev.org/wiki/APU_Pulse) channels, the timer of the triangle channel ticks at the rate of the [CPU clock](https://www.nesdev.org/wiki/Cycle_reference_chart#Clock_rates) rather than the APU (CPU/2) clock. So given the following:

- f<sub>CPU</sub> = the [clock rate](https://www.nesdev.org/wiki/Cycle_reference_chart#Clock_rates) of the CPU
- tval = the value written to the timer high and low registers
- f = the frequency of the wave generated by this channel

The following relationships hold:

- f = f<sub>CPU</sub> ÷ (32 × (tval + 1))
- tval = f<sub>CPU</sub> ÷ (32 × f) - 1

Unlike the [pulse](https://www.nesdev.org/wiki/APU_Pulse) channels, the triangle channel supports frequencies up to the maximum frequency the [timer](https://www.nesdev.org/wiki/APU#Glossary) will allow and **can generate ultrasonic frequency** (f<sub>CPU</sub>/32 = 55.9 kHz in NTSC). Due to [external filtering](https://www.nesdev.org/wiki/APU_Mixer), ultrasonic frequencies are averaged into constant output at roughly half amplitude. A few games "silence" the channel by setting the triangle period to 0, creating a sharp *audible pop* over the transition.

The sequencer is clocked by the timer as long as **both** the [linear counter](https://www.nesdev.org/wiki/APU_Triangle#Linear_counter_control_($4008,_write)) and the [length counter](https://www.nesdev.org/wiki/APU_Length_Counter) are **nonzero**.

The sequencer sends the following looping 32-step sequence of 4-bit values to the [mixer](https://www.nesdev.org/wiki/APU_Mixer):

```
                       
15, 14, 13, 12, 11, 10,  9,  8,  7,  6,  5,  4,  3,  2,  1,  0
 0,  1,  2,  3,  4,  5,  6,  7,  8,  9, 10, 11, 12, 13, 14, 15
```

#### Halting triangle

The triangle channel stops the sequencer *only* when either the [length counter](https://www.nesdev.org/wiki/APU_Length_Counter) or the [linear counter](https://www.nesdev.org/wiki/APU_Triangle#Linear_counter_control_($4008,_write)) is zero.

1. **Write $80 to [$4008](https://www.nesdev.org/wiki/APU_Triangle#Linear_counter_control_($4008,_write))**, which will halt and reload the [linear counter](https://www.nesdev.org/wiki/APU_Triangle#Linear_counter_control_($4008,_write)) with 0 (which will halt the [sequencer](https://www.nesdev.org/wiki/APU#Glossary) because the counter is 0) at the next frame sequence tick. It can be simply resumed by writing $FF to $4008. Note that when using this method, the linear counter control flag and reload flag should be permanently set.
  - Optionally: a write to [$4017](https://www.nesdev.org/wiki/APU_Frame_Counter) after the write to [$4008](https://www.nesdev.org/wiki/APU_Triangle#Linear_counter_control_($4008,_write)) can trigger an immediate frame sequence tick, if the 1/4 frame delay of the frame sequence is undesirable. This has all the other consequences of the frame sequence tick, however.
2. **Use [$4015](https://www.nesdev.org/wiki/APU#Status)** to turn off the channel, which will clear its [length counter](https://www.nesdev.org/wiki/APU_Length_Counter). To resume, turn it back on via [$4015](https://www.nesdev.org/wiki/APU#Status), then write to [$400B](https://www.nesdev.org/wiki/APU_Triangle#Length_counter_load_value_and_timer_period_upper_3_bits_($400B,_write)) to reload the [length counter](https://www.nesdev.org/wiki/APU_Length_Counter).
  - When playing [DPCM](https://www.nesdev.org/wiki/APU_DMC) sample, it may be difficult to manipulate a single bit in [$4015](https://www.nesdev.org/wiki/APU#Status) without risking conflict with the [DPCM](https://www.nesdev.org/wiki/APU_DMC) control.
3. Either the [length counter](https://www.nesdev.org/wiki/APU_Length_Counter) or [linear counter](https://www.nesdev.org/wiki/APU_Triangle#Linear_counter_control_($4008,_write)) can be used to automatically halt the triangle after a period of time.
  - Unfortunately this is limited to very short durations because the [linear counter](https://www.nesdev.org/wiki/APU_Triangle#Linear_counter_control_($4008,_write)) can only go as high as 127 *quarter* frames.

| [V](https://www.nesdev.org/wiki/Template:APU_nav) \| [T](https://www.nesdev.org/w/index.php?title=Template_talk:APU_nav&action=edit&redlink=1) [APU](https://www.nesdev.org/wiki/APU) |  |
|---|---|
| **Concepts** | [Registers](https://www.nesdev.org/wiki/APU) \| [Basics](https://www.nesdev.org/wiki/APU_basics) \| [Period table](https://www.nesdev.org/wiki/APU_period_table) |
| **Channels** | [Pulse 1 and Pulse 2](https://www.nesdev.org/wiki/APU_Pulse) \| Triangle \| [Noise](https://www.nesdev.org/wiki/APU_Noise) \| [DMC](https://www.nesdev.org/wiki/APU_DMC) |
| **Components** | [Envelope](https://www.nesdev.org/wiki/APU_Envelope) \| [Sweep](https://www.nesdev.org/wiki/APU_Pulse) \| [Frame Counter](https://www.nesdev.org/wiki/APU_Frame_Counter) \| [Length Counter](https://www.nesdev.org/wiki/APU_Length_Counter) \| [DMA](https://www.nesdev.org/wiki/DMA) \| [Mixer](https://www.nesdev.org/wiki/APU_Mixer) |
| **Expansion audio** | [2C33 (Disk System)](https://www.nesdev.org/wiki/FDS_audio) \| [MMC5](https://www.nesdev.org/wiki/MMC5_audio) \| [VRC6](https://www.nesdev.org/wiki/VRC6_audio) \| [VRC7](https://www.nesdev.org/wiki/VRC7_audio) \| [Namco 163](https://www.nesdev.org/wiki/Namco_163_audio) \| [Sunsoft 5B](https://www.nesdev.org/wiki/Sunsoft_5B_audio) \| [µPD7756](https://www.nesdev.org/wiki/INES_Mapper_086#Registers) |

<!-- /item: apu__apu-triangle -->

## APU Triangle/Register table

<!-- source: NESdev Wiki:APU Triangle/Register table -->
<!-- item: apu__apu-triangle-register-table -->

**分類:** APU・音源

### 書式

`APU Triangle/Register table`

最終編集: 2026-10-10T13:25:33Z rev 24406。出典: https://www.nesdev.org/wiki/APU_Triangle/Register_table

### 説明

##### Linear counter control ($4008, write)

```
7  bit  0
---- ----
CRRR RRRR
|||| ||||
|+++-++++- Linear counter reload value
+--------- Linear counter control flag and length counter halt flag
```

The **linear counter** is an extra hardware duration timer that provides higher accuracy than the [length counter](https://www.nesdev.org/wiki/APU_Length_Counter). It works completely seperately from length counter.

When the [APU Frame Counter](https://www.nesdev.org/wiki/APU_Frame_Counter) generates the quarter frame clock, these actions occur in order:

1. If the [linear counter reload flag](https://www.nesdev.org/wiki/APU_Triangle/Register_table#Length_counter_load_value_and_timer_period_upper_3_bits_($400B,_write)) is set the counter is reloaded with the counter reload value, otherwise, if the counter is non-zero, it is decremented.
2. If the counter control flag is clear, the linear counter reload flag is cleared.

Note that the counter reload flag is not cleared unless the control flag is also clear, so when both are already set a value written to $4008 will be reloaded at the next linear counter clock.

##### Timer period lower 8 bits ($400A, write)

```
7  bit  0
---- ----
TTTT TTTT
|||| ||||
++++-++++- Lower 8 bits of timer period value
```

##### Length counter load value and timer period upper 3 bits ($400B, write)

```
7  bit  0
---- ----
LLLL LTTT
|||| ||||
|||| |+++- Upper 3 bits of timer period value
++++-+---- Length counter load value
```

Writing to this register sets [linear counter reload flag](https://www.nesdev.org/wiki/APU_Triangle/Register_table#Linear_counter_control_($4008,_write)) too.

<!-- /item: apu__apu-triangle-register-table -->

## APU basics

<!-- source: NESdev Wiki:APU basics -->
<!-- item: apu__apu-basics -->

**分類:** APU・音源

### 書式

`APU basics`

最終編集: 2026-01-19T03:43:58Z rev 23439。出典: https://www.nesdev.org/wiki/APU_basics

### 説明

This tutorial covers basic usage of the APU's four waveform channels on an NTSC NES. It does not cover the DMC or more advanced usage. Any registers unrelated to basic operation are not even mentioned here. A simplified though fully usable model of the APU is presented, one that will serve many programmers.

#### Channels

The APU has five channels: two pulse waves, triangle wave, noise, and DMC (sample playback). Only the first four are covered here.

The channel registers begin at $4000, and each channel has four registers devoted to it. All but the triangle wave have 4-bit volume control (the triangle just has an un-mute flag).

| $4000-$4003 | First pulse wave |
|---|---|
| $4004-$4007 | Second pulse wave |
| $4008-$400B | Triangle wave |
| $400C-$400F | Noise |

In register descriptions below, bits listed as - can have any value written to them, while bits listed as 1 **must** have a 1 written, otherwise other APU features will be enabled, causing the registers to behave differently than described here.

#### Register initialization

Before using the APU, first initialize all the registers to known values that silence all channels.

```
init_apu:
        ; Init $4000-4013
        ldy #$13
@loop:  lda @regs,y
        sta $4000,y
        dey
        bpl @loop
 
        ; We have to skip over $4014 (OAMDMA)
        lda #$0f
        sta $4015
        lda #$40
        sta $4017
   
        rts
@regs:
        .byte $30,$08,$00,$00
        .byte $30,$08,$00,$00
        .byte $80,$00,$00,$00
        .byte $30,$00,$00,$00
        .byte $00,$00,$00,$00
```

The initialization above prepares the APU to a known state, ready to be used by the examples below. In particular, it disables hardware [sweep](https://www.nesdev.org/wiki/APU_Pulse), [envelope](https://www.nesdev.org/wiki/APU_Envelope), and [length](https://www.nesdev.org/wiki/APU_Length_Counter), which this tutorial does not use.

#### Pulse wave channels

*Main article: [APU Pulse](https://www.nesdev.org/wiki/APU_Pulse)*

There are two pulse wave channels, each with pitch, volume, and timbre controls.

| $4000 | $4004 | %DD11VVVV | Duty cycle and volume DD: 00=12.5% 01=25% 10=50% 11=75% VVVV: 0000=silence 1111=maximum |
|---|---|---|---|
| $4002 | $4006 | %LLLLLLLL | Low 8 bits of raw period |
| $4003 | $4007 | %-----HHH | High 3 bits of raw period |

To determine the raw period for a given frequency in Hz, use this formula (round the result to a whole number)::

raw period = 111860.8/frequency - 1

The following code plays a 400 Hz square wave (50% duty) at maximum volume:

```
jsr init_apu

lda #<279
sta $4002

lda #>279
sta $4003

lda #%10111111
sta $4000
```

All parameters can be changed while the tone is playing. To fade a note out, for example, write to $4000 or $4004 with the lower 4 bits decreasing every few frames.

Note that writing to $4003 and $4007 resets the phase, which causes a slight pop. This is an issue when doing vibrato, for example, and beyond the scope of this article.

#### Triangle wave channel

*Main article: [APU Triangle](https://www.nesdev.org/wiki/APU_Triangle)*

The triangle channel allows control over frequency and muting.

| $4008 | %1U------ | Un-mute |
|---|---|---|
| $400A | %LLLLLLLL | Low 8 bits of raw period |
| $400B | %-----HHH | High 3 bits of raw period |
| $4017 | %1------- | Apply un-muting immediately |

For any given period, the triangle channel's frequency is half that of the pulse channel, or a pitch one octave lower. To determine the raw period for a given frequency in Hz, use this formula (round the result to a whole number):

raw period = 55930.4/frequency - 1

The following code plays a 400 Hz triangle wave:

```
jsr init_apu

lda #<139
sta $400A

lda #>139
sta $400B

lda #%11000000
sta $4008
sta $4017
```

The raw period can be changed while the channel is playing.

To silence the wave, write %10000000 to $4008 and then $4017. Writing a raw period of 0 also silences the wave, but produces a pop, so it's not the preferred method.

#### Noise channel

*Main article: [APU Noise](https://www.nesdev.org/wiki/APU_Noise)*

The noise channel allows control over frequency, volume, and timbre.

| $400C | %--11VVVV | Volume VVVV: 0000=silence 1111=maximum |
|---|---|---|
| $400E | %T---PPPP | Tone mode enable, Period |

The following code plays a tone-like noise at maximum volume:

```
jsr init_apu

lda #%10000101
sta $400E

lda #%00111111
sta $400C
```

All parameters can be changed while the noise is playing.

#### Playing a musical note

To easily play a musical note, use the [APU period table](https://www.nesdev.org/wiki/APU_period_table). The following code sets the first pulse wave's frequency based on the note number in the X register:

```
; Set first pulse channel's frequency to note code in X register
lda periodTableHi,x
sta $4003

lda periodTableLo,x
sta $4002

...

; NTSC period table generated by mktables.py
periodTableLo:
  .byte $f1,$7f,$13,$ad,$4d,$f3,$9d,$4c,$00,$b8,$74,$34
  .byte $f8,$bf,$89,$56,$26,$f9,$ce,$a6,$80,$5c,$3a,$1a
  .byte $fb,$df,$c4,$ab,$93,$7c,$67,$52,$3f,$2d,$1c,$0c
  .byte $fd,$ef,$e1,$d5,$c9,$bd,$b3,$a9,$9f,$96,$8e,$86
  .byte $7e,$77,$70,$6a,$64,$5e,$59,$54,$4f,$4b,$46,$42
  .byte $3f,$3b,$38,$34,$31,$2f,$2c,$29,$27,$25,$23,$21
  .byte $1f,$1d,$1b,$1a,$18,$17,$15,$14

periodTableHi:
  .byte $07,$07,$07,$06,$06,$05,$05,$05,$05,$04,$04,$04
  .byte $03,$03,$03,$03,$03,$02,$02,$02,$02,$02,$02,$02
  .byte $01,$01,$01,$01,$01,$01,$01,$01,$01,$01,$01,$01
  .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
  .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
  .byte $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
  .byte $00,$00,$00,$00,$00,$00,$00,$00
```

The triangle plays an octave lower for the same raw period. There are two ways to compensate for this. One way is to halve the value from the above table to get the desired note:

```
; Set triangle frequency to note code in X register
lda periodTableHi,x
lsr a
sta $400B

lda periodTableLo,x
ror a
sta $400A
```

The other way is to read period values one octave later in the table:

```
; Set triangle frequency to note code in X register
lda periodTableHi+12,x
sta $400B

lda periodTableLo+12,x
sta $400A
```

The following full program plays pulse and triangle scales:

[apu_scale.s](http://blargg.8bitalley.com/parodius/nes-code/apu_scale.s)

| [V](https://www.nesdev.org/wiki/Template:APU_nav) \| [T](https://www.nesdev.org/w/index.php?title=Template_talk:APU_nav&action=edit&redlink=1) [APU](https://www.nesdev.org/wiki/APU) |  |
|---|---|
| **Concepts** | [Registers](https://www.nesdev.org/wiki/APU) \| Basics \| [Period table](https://www.nesdev.org/wiki/APU_period_table) |
| **Channels** | [Pulse 1 and Pulse 2](https://www.nesdev.org/wiki/APU_Pulse) \| [Triangle](https://www.nesdev.org/wiki/APU_Triangle) \| [Noise](https://www.nesdev.org/wiki/APU_Noise) \| [DMC](https://www.nesdev.org/wiki/APU_DMC) |
| **Components** | [Envelope](https://www.nesdev.org/wiki/APU_Envelope) \| [Sweep](https://www.nesdev.org/wiki/APU_Pulse) \| [Frame Counter](https://www.nesdev.org/wiki/APU_Frame_Counter) \| [Length Counter](https://www.nesdev.org/wiki/APU_Length_Counter) \| [DMA](https://www.nesdev.org/wiki/DMA) \| [Mixer](https://www.nesdev.org/wiki/APU_Mixer) |
| **Expansion audio** | [2C33 (Disk System)](https://www.nesdev.org/wiki/FDS_audio) \| [MMC5](https://www.nesdev.org/wiki/MMC5_audio) \| [VRC6](https://www.nesdev.org/wiki/VRC6_audio) \| [VRC7](https://www.nesdev.org/wiki/VRC7_audio) \| [Namco 163](https://www.nesdev.org/wiki/Namco_163_audio) \| [Sunsoft 5B](https://www.nesdev.org/wiki/Sunsoft_5B_audio) \| [µPD7756](https://www.nesdev.org/wiki/INES_Mapper_086#Registers) |

<!-- /item: apu__apu-basics -->

## APU period table

<!-- source: NESdev Wiki:APU period table -->
<!-- item: apu__apu-period-table -->

**分類:** APU・音源

### 書式

`APU period table`

最終編集: 2026-01-19T03:44:07Z rev 23440。出典: https://www.nesdev.org/wiki/APU_period_table

### 説明

[APU Pulse](https://www.nesdev.org/wiki/APU_Pulse) and [APU Triangle](https://www.nesdev.org/wiki/APU_Triangle) use "period" values to set the pitch of the note. But some people might not know the [piano key frequencies](https://en.wikipedia.org/wiki/piano_key_frequencies) or how to convert them to periods for the NES. Fortunately, this has been done for you.

#### Lookup table

Here's a lookup table from note numbers to the values to write to the pulse and triangle period registers. For the triangle channel, the first value corresponds to the lowest key on a standard piano (an A). The pulse waves sound one octave higher.

```
; NTSC period table generated by mktables.py
.export periodTableLo, periodTableHi
.segment "RODATA"
periodTableLo:
  .byt $f1,$7f,$13,$ad,$4d,$f3,$9d,$4c,$00,$b8,$74,$34
  .byt $f8,$bf,$89,$56,$26,$f9,$ce,$a6,$80,$5c,$3a,$1a
  .byt $fb,$df,$c4,$ab,$93,$7c,$67,$52,$3f,$2d,$1c,$0c
  .byt $fd,$ef,$e1,$d5,$c9,$bd,$b3,$a9,$9f,$96,$8e,$86
  .byt $7e,$77,$70,$6a,$64,$5e,$59,$54,$4f,$4b,$46,$42
  .byt $3f,$3b,$38,$34,$31,$2f,$2c,$29,$27,$25,$23,$21
  .byt $1f,$1d,$1b,$1a,$18,$17,$15,$14
periodTableHi:
  .byt $07,$07,$07,$06,$06,$05,$05,$05,$05,$04,$04,$04
  .byt $03,$03,$03,$03,$03,$02,$02,$02,$02,$02,$02,$02
  .byt $01,$01,$01,$01,$01,$01,$01,$01,$01,$01,$01,$01
  .byt $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
  .byt $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
  .byt $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
  .byt $00,$00,$00,$00,$00,$00,$00,$00
```

#### Table generator

This Python program generated the above lookup table. You can use it to make a table for a PAL NES, which has a different CPU [clock rate](https://www.nesdev.org/wiki/Cycle_reference_chart#Clock_rates).

```
#!/usr/bin/env python3
#
# Lookup table generator for note periods
# Copyright 2010, 2020 Damian Yerrick
#
# Copying and distribution of this file, with or without
# modification, are permitted in any medium without royalty
# provided the copyright notice and this notice are preserved.
# This file is offered as-is, without any warranty.
#
assert str is not bytes
import sys

lowestFreq = 55.0
ntscOctaveBase = 39375000.0/(22 * 16 * lowestFreq)
palOctaveBase = 266017125.0/(10 * 16 * 16 * lowestFreq)
maxNote = 80

def makePeriodTable(filename, pal=False):
    semitone = 2.0**(1./12)
    octaveBase = palOctaveBase if pal else ntscOctaveBase
    relFreqs = [(1 << (i // 12)) * semitone**(i % 12)
                for i in range(maxNote)]
    periods = [int(round(octaveBase / freq)) - 1 for freq in relFreqs]
    systemName = "PAL" if pal else "NTSC"
    with open(filename, 'wt') as outfp:
        outfp.write("""; %s period table generated by mktables.py
.export periodTableLo, periodTableHi
.segment "RODATA"
periodTableLo:\n"""
                    % systemName)
        for i in range(0, maxNote, 12):
            outfp.write('  .byt '
                        + ','.join('$%02x' % (i % 256)
                                   for i in periods[i:i + 12])
                        + '\n')
        outfp.write('periodTableHi:\n')
        for i in range(0, maxNote, 12):
            outfp.write('  .byt '
                        + ','.join('$%02x' % (i >> 8)
                                   for i in periods[i:i + 12])
                        + '\n')

def makePALPeriodTable(filename):
    return makePeriodTable(filename, pal=True)

tableNames = {
    'period': makePeriodTable,
    'palperiod': makePALPeriodTable
}

def main(argv):
    if len(argv) >= 2 and argv[1] in ('/?', '-?', '-h', '--help'):
        print("usage: %s TABLENAME FILENAME" % argv[0])
        print("known tables:", ' '.join(sorted(tableNames)))
    elif len(argv) < 3:
        print("mktables: too few arguments; try %s --help" % argv[0])
    elif argv[1] in tableNames:
        tableNames[argv[1]](argv[2])
    else:
        print("mktables: no such table %s; try %s --help" % (argv[1], argv[0]))

if __name__=='__main__':
    main(sys.argv)
```

The following are exercises for the reader:

- Adapt to [FDS audio](https://www.nesdev.org/wiki/FDS_audio) and other mapper sound chips by changing `ntscOctaveBase` and the formula for `periods`
  - Hint: `fdsOctaveBase = lowestFreq * 65536 * 64 * 22.0 / 39375000.0` and `octaveBase * freq`
- Adapt to other [musical tuning](https://en.wikipedia.org/wiki/musical_tuning) systems by changing the formula for `relFreqs`
- Adapt to assemblers other than ca65

#### See also

- [Celius' NTSC table](https://www.nesdev.org/wiki/Celius_NTSC_table)
- [Celius' PAL table](https://www.nesdev.org/wiki/Celius_PAL_table)

| [V](https://www.nesdev.org/wiki/Template:APU_nav) \| [T](https://www.nesdev.org/w/index.php?title=Template_talk:APU_nav&action=edit&redlink=1) [APU](https://www.nesdev.org/wiki/APU) |  |
|---|---|
| **Concepts** | [Registers](https://www.nesdev.org/wiki/APU) \| [Basics](https://www.nesdev.org/wiki/APU_basics) \| Period table |
| **Channels** | [Pulse 1 and Pulse 2](https://www.nesdev.org/wiki/APU_Pulse) \| [Triangle](https://www.nesdev.org/wiki/APU_Triangle) \| [Noise](https://www.nesdev.org/wiki/APU_Noise) \| [DMC](https://www.nesdev.org/wiki/APU_DMC) |
| **Components** | [Envelope](https://www.nesdev.org/wiki/APU_Envelope) \| [Sweep](https://www.nesdev.org/wiki/APU_Pulse) \| [Frame Counter](https://www.nesdev.org/wiki/APU_Frame_Counter) \| [Length Counter](https://www.nesdev.org/wiki/APU_Length_Counter) \| [DMA](https://www.nesdev.org/wiki/DMA) \| [Mixer](https://www.nesdev.org/wiki/APU_Mixer) |
| **Expansion audio** | [2C33 (Disk System)](https://www.nesdev.org/wiki/FDS_audio) \| [MMC5](https://www.nesdev.org/wiki/MMC5_audio) \| [VRC6](https://www.nesdev.org/wiki/VRC6_audio) \| [VRC7](https://www.nesdev.org/wiki/VRC7_audio) \| [Namco 163](https://www.nesdev.org/wiki/Namco_163_audio) \| [Sunsoft 5B](https://www.nesdev.org/wiki/Sunsoft_5B_audio) \| [µPD7756](https://www.nesdev.org/wiki/INES_Mapper_086#Registers) |

<!-- /item: apu__apu-period-table -->

## Audio drivers

<!-- source: NESdev Wiki:Audio drivers -->
<!-- item: apu__audio-drivers -->

**分類:** APU・音源

### 書式

`Audio drivers`

最終編集: 2025-08-25T12:10:12Z rev 22924。出典: https://www.nesdev.org/wiki/Audio_drivers

### 説明

An **audio driver** or **replayer** is a program that runs on a game console to play music. An audio driver for NES reads music sequences and instrument definitions from the ROM and writes to the [APU](https://www.nesdev.org/wiki/APU) ports, usually once per frame.

#### Tracker replayers

NSFs exported from FamiTracker and similar trackers contain replayers that can handle all tracker features, but they are not optimized for game use. They use a lot of ROM and RAM, CPU time, and can't handle sound effects. In addition, the embedded replayer may change in size/capability depending on the exported track's features (i.e., expansion audio support, bankswitching)

- [FamiTracker](http://famitracker.com/)
  - Forks (different features / behaviors)
    - [Dn-FamiTracker](https://github.com/Dn-Programming-Core-Management/Dn-FamiTracker)
    - [0CC-FamiTracker](https://github.com/HertzDevil/0CC-FT-NSF-Driver)

- [Musetracker](https://fo.aspekt.fi/)

- [Nerdtracker II](http://nesdev.org/nt2/)

- [PPMCK/MML](http://ppmck.web.fc2.com/ppmck.html)

- [Famistudio](https://famistudio.org/)

#### Game replayers

Replayers intended for use in games have limits on the instrument, effect, and expansion features they can use. Most can't handle expansions at all, as NES games in an unmodified NES cannot use expansion audio. They usually operate by translating a text export into assembly language data files that are included into the game's source code.

##### Famistudio music engine

[Famistudio music engine](http://forums.nesdev.org/viewtopic.php?f=2&t=20825&p=256016) by bleubleu

Famistudio's driver is originally of FamiTone2 genealogy, but has been massively reworked. Some of its key features is being highly configurable to cater for different needs, and extensive expansion audio support.

- Meant to go with its own music tool (Famistudio). Famitracker projects are importable.
- NESASM, CA65, ASM6 versions

Basic features:

- Pulse channels, triangle channel, noise channels
- C0-B7 note range (96 notes)
- Instruments with duty cycle, volume, pitch and arpeggio envelopes
- Absolute and relative pitch envelopes
- Looping sections in envelopes
- Release points for volume envelopes
- Ability to change the speed (FamiTracker tempo mode only)
- Ability to loop over a portion of the song
- Up to 64 instruments per export, an export can consist of as little as 1 song, or as many as 17
- Can enable/disable features to save ROM and RAM
- VRC6, VRC7, FDS, Sunsoft 5B, Namco 163 support (only one at a time)
- PAL/NTSC playback
- DPCM
- Sound effect support (configurable number of streams)
- Blaarg Smooth Vibrato technique to eliminate "pops" on square channels (incompatible with SFX at the moment)
- FamiTracker/FamiStudio tempo mode.
- Volume track
- Fine pitch track
- Slide notes
- Vibrato effect
- Arpeggio effect (not arpeggio envelopes in instruments, which are always available)

##### FamiTone2

[FamiTone2](https://shiru.untergrund.net/code.shtml) by Shiru

- Notes limited to C-1 through D-6
- Instrument: volume, arpeggio, and pitch envelopes. Duty envelopes longer than 1 frame unsupported. Pitch limited to accumulated distance of 63 units in each direction. No release phase.
- No volume column
- DPCM for instrument 0 only
- Limit of 64 instruments, 17 songs, and 16 KiB of DPCM

Effects:

- `Fxx` (speed / tempo)
- `Dxx` (pattern cut / skip to next frame and start at xx)
- `Bxx` (loop / jump to frame)

Requirements:

- 3 bytes ZP
- 186 bytes other RAM
- 1636 bytes ROM (source: README)

##### FamiTone 5.0

[FamiTone 5.0](https://github.com/nesdoug/famitone5.0) by dougeff

Modification of FamiTone2 that adds

- Adds volume column support
- Note range A0 - B7
- Duty cycle envelopes
- Sound effects that are bigger than 256 bytes

and adds effects:

- `1xx` (portamento up)
- `2xx` (portamento down)
- `3xx` (glissando)
- `4xy` (vibrato)
- `Qxx` (slide up to note)
- `Rxx` (slide down to note)

##### GGSound

<https://github.com/gradualgames/ggsound> by Gradual Games

- NESASM3, ASM6, and ca65 syntax supported
- Note range: C0 - B7
- Instrument: volume, arpeggio, pitch, and duty envelopes, all looping
- SFX playback on up to two channels
- Pause / Unpause
- Note cuts
- 128 instruments (each with its own set of envelopes)
- 128 songs
- 128 SFX

Effects:

- `Bxx` (loop / jump to frame).

Difference vs famitracker: Loops each channel individually, so must be placed in all channels for proper song looping.

Requirements:

- 66 bytes ZP (57 without DPCM)
- 168 bytes other RAM (144 without DPCM)
- 3048 bytes ROM (out of date, needs test on current version)

##### Lizard music engine

[Lizard music engine](http://forums.nesdev.org/viewtopic.php?f=2&t=18957&p=239567) by Rainwarrior

Features (subset of Famitracker):

- Volume column supported
- No DPCM
- No Hi-Pitch macros (but regular pitch works)
- Tempo fixed at 150 (use Speed instead)
- SFX on square 1 and/or noise channel

Effects:

- `Bxx` (loop / jump to frame)
- `D00` (Skip to next frame; no row support)
- `F0x` (just speed, not tempo)

Requirements:

- 22 bytes ZP
- 105 bytes other RAM
- 2152 bytes of code and tables
- ~1800 cycles per frame

##### NSD.Lib

[NSD.Lib](https://github.com/Shaw02/nsdlib/) by S.W.

Focuses on providing as many features as possible while providing low CPU and memory usage (including features many other drivers do not support). It should be noted that the driver defaults to A=442 tuning, although a [tuning table generator](https://github.com/pinobatch/little-things-nes/tree/master/nsdl-tune) exists if desired.

Best known for its application in games like *8Bit Music Power*, *Astro Ninja Man*, and *Kira Kira Star Night*.

Features:

- Designed with low CPU usage and small code size in mind.
- Sequence data format optimized to minimize ROM space.
- Library functions callable from both Assembly and C (cc65 __fastcall__ convention).
- Can output either assembly source code for CA65 or NSF music files.
- Includes a C++ MML compiler that converts MML into sequence data usable by the driver.
- Provides a variety of effects and commands for expressive music creation.

Effects:

- Tempo (1-255)
- Note, Rest
- Octave (1-8)
- Volume (0-15)
- Detune(Pitch)
- Voice
- Envelope (Volume, Detune(Pitch), Note, Voice)
- Portamento
- Quantize
- Repeat
- Etc..

##### Penguin

[Penguin](https://github.com/pubby/penguin) by pubby

- Constant cycle count of 790, allowing use in a raster effect
- Plays sound effects without using additional cycles
- Famitracker Exported
- [Allegedly](https://forums.nesdev.org/viewtopic.php?p=205095#p205095) has similar features to FamiTone2, but also has duty envelopes
- No DPCM
- 12 bytes ZP
- 86 bytes other RAM
- Music data not particularly size-optimized
- Sound effects are expensive in terms of size
- Tempo fixed at 150 (use Speed instead)
- Minimum speed of 4

Effects:

- `D00` (terminate pattern)
- Sound effects support all effects

##### PUF (NesFab)

[PUF](https://github.com/pubby/nesfab) by pubby

This audio driver is included with the NesFab programming language, with built-in conversion support. It is likely too difficult to use outside of NesFab. The driver is based on the Penguin driver, also by pubby.

- Low cycle count
- Plays sound effects without using many additional cycles
- Famitracker Exported
- Has similar features to FamiTone2, but also has duty envelopes
- Supports DPCM
- Supports MMC5 and Rainbow (VRC6) expansion audio
- Music data mildly optimized
- Sound effects are expensive in terms of size
- Tempo fixed at 150 (use Speed instead)
- Supports any speed, but speeds below 4 have a processing cost

Effects:

- `D00` (terminate pattern)
- Sound effects support all effects

##### Pently

[Pently](https://github.com/pinobatch/pently) by Damian Yerrick

- Notes limited to A-0 through C-7; changeable at build time
- Instrument: volume, duty, and (absolute) arpeggio envelopes. Pitch envelopes unsupported. The volume envelope can't loop, and the duty and arpeggio envelopes stop at the end of the volume envelope. No release phase.
- Volume column limited to 4 levels
- No DPCM
- Limit of 51 instruments, 25 drums, and 255 patterns
- tempo ("Rows per minute" tempo model allows runtime correction for NTSC, PAL, and Dendy)

Effects:

- `45x` (vibrato)
- `3xx` (portamento)
- `Sxx` grace note / delayed note
- `Gxx` grace note / delayed cut
- legato (change note pitch without restarting envelope)
- `0xy` (arpeggio with 1- or 2-tick scheme)

- and loop (`Bxx`)
- Vibrato and portamento use "linear pitch" model similar to that of [0CC-FamiTracker](https://github.com/HertzDevil/0CC-FamiTracker)

Requirements:

- 32 bytes ZP
- 112 bytes other RAM
- 1918 bytes ROM
- Some effects are space-intensive and can be disabled at build time through a configuration file to reduce ROM and RAM size. [A feature set comparable to FamiTone2](https://forums.nesdev.org/viewtopic.php?p=205093#p205093) uses 1283 bytes of ROM.
- Compatible with ca65. In 2019, an experimental ASM6 port was added. Python 3 is used to preprocess the score and generate the RAM map.

The native input format ("Pently score") is inspired by MML and intended to be familiar to users of PPMCK or LilyPond. Conversion from FT text export is through [ft2pently](https://github.com/NovaSquirrel/ft2pently) by NovaSquirrel. As Pently score was originally intended for human writability, some features don't map well onto FamiTracker features, requiring manual configuration of ft2pently or manual editing of the Pently score it produces:

- Pattern start has row granularity, allowing a pattern such as a drum fill to replace the end of another pattern.
- Pattern length is not fixed, allowing long melodic patterns and short drum loops.
- Patterns are shared among channels. Use this with delayed pattern start for 2-channel echo.
- Patterns can be transposed. Use this for parallel fourths, fifths, or octaves, or for gear changes like that in the *Mermaids of Atlantis* soundtrack.
- Drum channel instead of noise channel. Drums are played as pairs of sound effects that interrupt a note played on the same channel, making Tim Follin-style triangle+noise drums somewhat easier than with the fixed arpeggio that one would use in FT.
- Envelope divided into an attack phase, similar to FT envelopes, and a decay phase with a constant duty and decreasing volume, similar to NerdTracker II envelopes.
- "Attack track" mode, where the attack phase of a note on MMC5 channel 1 temporarily overrides the note on pulse channel 1. Useful for staccato ostinatos and occasionally 1-channel echo.
- Automatic conversion doesn't use the newest features (linear portamento and 2-frame arpeggio) due to converter author's unfamiliarity with 0CC-FamiTracker.

##### OFGS

<http://offgao.net/ofgs/>

##### Sabre

<https://github.com/CutterCross/Sabre> by CutterCross

Features:

- CA65 and ASM6 syntax supported
- Note range: A0-B7 (full pulse/tri note range)
- Note cuts
- Speed and tempo
- DPCM supported for music (not for SFX)
- Instrument envelopes: Volume, arpeggio (absolute), pitch (relative) and duty.
- Loop points for all supported envelope types
- 63 instruments
- 255 unique envelopes total shared between instruments.
- 256 tracks
- 256 SFX
- 128 patterns per track
- 1 pattern per SFX
- NTSC, PAL, Dendy tempo & period adjustments
- Linear counter trill for Triangle channel
- Play / Pause / Stop Track routines
- Mute / Unmute channel routines

Effects supported:

- `Bxx` (loop / skip to frame)
- `C00` (halt / end song)
- `D00` (skip to next frame; specify row not supported)
- `Fxx` (speed / tempo)
- `Zxx` (set DPCM delta counter ($4011); affects tri, noise and DPCM volume)

Requirements:

- 42 bytes ZP
- 121 bytes other RAM
- 1749 bytes ROM

Notable usage notes:

- Instruments share a common envelope set.
- Song format doesn't lay down redundant note period data if the instrument or length changes
- Loop/forward points should be in first channel, rather than all channels

<!-- /item: apu__audio-drivers -->

## EPSM audio

<!-- source: NESdev Wiki:EPSM audio -->
<!-- item: apu__epsm-audio -->

**分類:** APU・音源

### 書式

`EPSM audio`

最終編集: 2026-11-20T11:59:29Z rev 24697。出典: https://www.nesdev.org/wiki/EPSM_audio

### 説明

The **[Expansion Port Sound Module (EPSM)](https://www.nesdev.org/wiki/Expansion_Port_Sound_Module)** consists of a [Yamaha YMF288 (OPN3-L)](https://en.wikipedia.org/wiki/Yamaha_OPN#OPN3), which is a low-power CMOS variant of [Yamaha YM2608 (OPNA)](https://en.wikipedia.org/wiki/Yamaha_YM2608) that removes the ADPCM unit, CSM functionality, configuable clock divider and GPIO pins. It generates six 4-OP FM channels, three [SSG](https://en.wikipedia.org/wiki/General_Instrument_AY-3-8910#Variants) channels and synthesized rhythm channels (often called "Drum Kit"), clocked at **8 MHz** master clock.

| ［画像: [File:画像](https://www.nesdev.org/wiki/File:%E7%94%BB%E5%83%8F)] | This page is in **work-in-progress** state. |
|---|---|

### Registers

*This page focuses on describing the internal registers with operations and the register access method described below is based on [mapper-specific access](https://www.nesdev.org/wiki/Expansion_Port_Sound_Module#Mapper-specific_access). For the other accessing method, see [Expansion Port Sound Module](https://www.nesdev.org/wiki/Expansion_Port_Sound_Module).*

**TODO**: better explaination for the accessing method.

#### Register Select ($401C / $401E, write)

```
7  bit  0
---- ----
AAAA AAAA
|||| ||||
++++-++++- Internal register index
```

This latch specifies the internal register for use with [$401D/$401F](https://www.nesdev.org/wiki/EPSM_audio#dataReg).

Each banks has independent address latches.

- $401C: Bank A address latch
- $401E: Bank B address latch

#### Data Write ($401D / $401F, write)

```
7  bit  0
---- ----
DDDD DDDD
|||| ||||
++++-++++- Write to the internal register selected by the address latch
```

- $401D: Bank A data port
- $401F: Bank B data port

### Internal Registers

The YMF288 provides 235 registers split across two "banks", called "bank A" and "bank B". Bank A has registers for the first three [FM channels](https://www.nesdev.org/wiki/EPSM_audio#fmReg), [SSG registers](https://www.nesdev.org/wiki/EPSM_audio#ssgReg), [Rhythm unit registers](https://www.nesdev.org/wiki/EPSM_audio#rhythmReg) and the [global control registers](https://www.nesdev.org/wiki/EPSM_audio#controlReg), and bank B contains registers for the last three [FM channels](https://www.nesdev.org/wiki/EPSM_audio#fmReg).

All register accesses *including [latching address](https://www.nesdev.org/wiki/EPSM_audio#addrReg)* requires up to 4 M2 cycles to finish their internal operations (some of registers have even longer cycles and noted, see below). Until then, no operations should be performed.

#### SSG Registers (Bank A $00-$0D)

**SSG (Software-controlled Sound Generator)** consists of three square-wave generators, and one noise generator. By manipulating these 14 registers to control the frequency, envelope, and level of the output waveforms, it is possible to produce three square-wave tones and one noise tone simultaneously.

| Register | Bitfield | Description |
|---|---|---|
| $00 | LLLL LLLL | Channel A Period LSB |
| $01 | ---- HHHH | Channel A Period MSB |
| $02 | LLLL LLLL | Channel B Period LSB |
| $03 | ---- HHHH | Channel B Period MSB |
| $04 | LLLL LLLL | Channel C Period LSB |
| $05 | ---- HHHH | Channel C Period MSB |
| $06 | ---P PPPP | Noise Period |
| $07 | --CB Acba | Noise Disable on Channels **C**/**B**/**A**, Tone Disable on Channels **c**/**b**/**a** |
| $08 | ---E VVVV | Channel A Envelope Enable (**E**), Volume (**V**) |
| $09 | ---E VVVV | Channel B Envelope Enable [**E**), Volume (**V**) |
| $0A | ---E VVVV | Channel C Envelope Enable [**E**), Volume (**V**) |
| $0B | LLLL LLLL | Envelope Rate Period LSB |
| $0C | HHHH HHHH | Envelope Rate Period MSB |
| $0D | ---- CAaH | Envelope Reset and Shape: Continue (**C**), Attack (**A**), Alternate (**a**), Hold (**H**) |

For the description of internal operations, see [Sunsoft 5B audio](https://www.nesdev.org/wiki/Sunsoft_5B_audio#Sound). Note that the master clock rate of EPSM's SSG unit is effectively **4 MHz** when compared to the [M2 clock rate](https://www.nesdev.org/wiki/Cycle_reference_chart) used in Sunsoft 5B (and thus the same period will sound 14 semitones higher on EPSM than 5B).

#### Rhythm Unit Registers (Bank A $10-$1D)

The rhythm unit (aka "drum kit") consists of 6 independent hardfixed ADPCM channels. Each channels has unique sample that cannot be changed, for Kick, Snare, Top-cymbals, Hi-hat, Tom and Rim-shot.

These ADPCM channels can pronounce tones of the rhythm musical instruments that the sound making is difficult with easy software in the FM sound source. Moreover, the rhythm tone can comparatively sample easily because of the attenuation sound by a little memory, and secure the envelope from the generation of the sound to the disappearance naturally.

Each tone can individually set the level, the accent processing to say nothing of the balance adjustments of each musical instrument can be freely done. The control registers of the rhythm unit is composed of $10-$1D

| Register | Bitfield | Description |
|---|---|---|
| $10 | D.RT HTSK | Dump (**D**), Rim-shot (**R**), Tom (**T**), Hi-hat (**H**), Top-cymbals (**T**), Snare (**S**), Kick (**K**) Note: Writing to this register requires 41 M2 cycles to finish its internal operation. Program should not perform write operation for anything until then. |
| $11 | ..TT TTTT | Rhythm Unit Master Total Level |
| $18 | LR.T TTTT | Kick **L**eft/**R**ight Channel Enable, Total Level (**T**) |
| $19 | LR.T TTTT | Snare **L**eft/**R**ight Channel Enable, Total Level (**T**) |
| $1A | LR.T TTTT | Top-cymbals **L**eft/**R**ight Channel Enable, Total Level (**T**) |
| $1B | LR.T TTTT | Hi-hat **L**eft/**R**ight Channel Enable, Total Level (**T**) |
| $1C | LR.T TTTT | Tom **L**eft/**R**ight Channel Enable, Total Level (**T**) |
| $1D | LR.T TTTT | Rim-shot **L**eft/**R**ight Channel Enable, Total Level (**T**) |

#### Global Control (Bank A $20-$29)

| Register | Bitfield | Description |
|---|---|---|
| $20 | .... ..NS | "New" Mode (**N**): 0 = YM2608B Compatibility Mode, 1 = YMF288 Mode Standby Mode (**S**) Note 1: Standby mode is only available in "new" mode. Note 2: DO **NOT** ENABLE STANDBY MODE BIT in 2026 or earlier EPSM revisions. Due to hardware design error, this can short a circuit of one pin. |
| $21 | ???? ???? | *LSI Test Register* |
| $22 | .... EFFF | [LFO](https://www.nesdev.org/wiki/EPSM_audio#lfo) Enable (**E**), [LFO](https://www.nesdev.org/wiki/EPSM_audio#lfo) Oscillation Frequency (**F**): Value LFO Speed (Hz) 0 3.98 1 5.56 2 6.02 3 6.37 4 6.88 5 9.63 6 48.1 7 72.2 |
| $24 | LLLL LLLL | [Timer-A](https://www.nesdev.org/wiki/EPSM_audio#timer) Counter Reload Value LSB Interval Period = 72 * (1024 - NA) / f<sub>CLK</sub> NA: 10-bit Timer A Counter Value f<sub>CLK</sub>: YMF288 master clock (**8 MHz** in [EPSM](https://www.nesdev.org/wiki/Expansion_Port_Sound_Module)) |
| $25 | .... ..HH | [Timer-A](https://www.nesdev.org/wiki/EPSM_audio#timer) Counter Reload Value MSB |
| $26 | CCCC CCCC | [Timer-B](https://www.nesdev.org/wiki/EPSM_audio#timer) Counter Reload Value Interval Period = 1152 * (256 - NB) / f<sub>CLK</sub> NB: 8-bit Timer B Counter Value f<sub>CLK</sub>: YMF288 master clock (**8 MHz** in [EPSM](https://www.nesdev.org/wiki/Expansion_Port_Sound_Module)) |
| $27 | .3cC eElL | [3CH](https://www.nesdev.org/wiki/EPSM_audio#3CH) Mode (**3**) [Timer-A/B](https://www.nesdev.org/wiki/EPSM_audio#timer) Reset (**c**/**C**): Clear the timer overflow flag if this bit is written set [Timer-A/B](https://www.nesdev.org/wiki/EPSM_audio#timer) Enable (**e**/**E**): 1 = Set timer overflow flag when timer overflows, 0 = Timer overflow flag unchanged when timer overflows [Timer-A/B](https://www.nesdev.org/wiki/EPSM_audio#timer) Load (**l**/**L**): 1 = Reload timer and enable counting, 0 = Disable counting |
| $28 | 4321 .CCC | [Operator](https://www.nesdev.org/wiki/EPSM_audio#operators) **1**/**2**/**3**/**4** Key On / Off Target Channel (**C**): 0-2 = FM1-FM3, 4-6 = FM4-FM6 Note: Writing to register this register requires 43 M2 cycles to finish its internal operation. Program should not perform write operation for anything until then. |
| $29 | S... ..BA | Enable FM4-FM6 (**S**): 0 = YM2203 Compatibility Mode, 1 = YM2608 Mode Allow [IRQ](https://www.nesdev.org/wiki/IRQ) Generation from [Timer](https://www.nesdev.org/wiki/EPSM_audio#timer)-**A**/**B** Overflow Flag |
| $2A | ???? ???? | *LSI Test Register* |
| $2B | ???? ???? | *LSI Test Register* |
| $2C | ???? ???? | *LSI Test Register* |

#### FM Channels (Bank A/B $30-$B6)

The registers for six [4-OP](https://www.nesdev.org/wiki/EPSM_audio#operators) FM channels are split into the two banks; bank A controls FM1-FM3 and bank B controls FM4-FM6. Each of the FM channels contains 4 [operators](https://www.nesdev.org/wiki/EPSM_audio#operators).

##### Channels (Bank A/B $A0-$B6)

The lowest two bits of the register address bit selects between the three FM channels within the bank, where 0 means FM1/FM4, 1 means FM2/FM5 and 2 for FM3/FM6. Table below describes registers for the first channel of the bank.

| Register | Bitfield | Description |
|---|---|---|
| $A0 | LLLL LLLL | [F-Number](https://www.nesdev.org/wiki/EPSM_audio#F-Number_and_Block) LSB |
| $A4 | ..BB BHHH | [Block](https://www.nesdev.org/wiki/EPSM_audio#F-Number_and_Block) (**B**), [F-Number](https://www.nesdev.org/wiki/EPSM_audio#F-Number_and_Block) MSB (**H**) Note: **Write is not registered** and latched temporary until $A0 is written too. |
| $B0 | ..FF FCCC | Self-Feedback Amount (**F**): Value Modulation Level 0 *Off* 1 π / 16 2 π / 8 3 π / 4 4 π / 2 5 π 6 2 * π 7 4 * π Operator Connection Algorithm (**A**):0: 1: 2: 3: +-----+ +-----+ +-----+ +-----+ \| \| \| \| \| \| \| \| +-[1]-+-[2]-[3]-[4]-- OUT +-[1]-+-+-[3]-[4]-- OUT +-[1]-+-+ +-[1]-+-[2]-+ M M M C M \| M C M +-[4]-- OUT M M +-[4]-- OUT [2]---+ [2]-[3]--+ C [3]-+ C M M M M 4: 5: 6: 7: +-----+ +-----+ +-[2]-+ +--+ +--+ \| \| \| \| \| C \| \| \| \| \| C C C +-[1]-+-[2]-+ +-[1]-+-+-[3]-+-- OUT M [1] \| C [1] \| [2] [3] [4] M C +-- OUT M \| C \| \| \| \| \| \| \| \| [3]---[4]-+ +-[4]-+ +--+ +--+--+---+---+-- OUT M C C \| C C C [2] [3] [4] \| \| \| +---+---+-- OUT M = Modulator Operator C = Carrier Operator |
| $B4 | LRAA .PPP | **L**eft/**R**ight Channel Enable, [Amplitude Modulation](https://www.nesdev.org/wiki/EPSM_audio#Amplitude_Modulation) Depth (**A**): Value AMS Depth (dB) 0 0 1 1.4 2 5.9 3 11.8 [Phase Modulation](https://www.nesdev.org/wiki/EPSM_audio#Phase_Modulation) Depth (**P**): Value PMS Depth (Cents) 0 0 1 3.4 2 6.7 3 10 4 14 5 20 6 40 7 80 |

###### F-Number and Block

The channel pitch is determined by **F-Number** and **Block** where F-Number determines the period within an octave and Block specifies *the* octave. When the period in one octave is made from F-Number, and octave is set through Block, the music scale of eight octaves can be easily made.

With:

- f<sub>note</sub>: Target frequency
- f<sub>CLK</sub>: YMF288 master clock (**8 MHz** in [EPSM](https://www.nesdev.org/wiki/Expansion_Port_Sound_Module))
- B: Block

The formula for getting F-Number is:

- F-Number = (144 * f<sub>note</sub> * 2<sup>20</sup> / f<sub>CLK</sub>) / 2<sup>B-1</sup>

The respective registers set F-Number and the Block data. F-Number is 11-bit a value and Block is a 3-bit value. This data is used as common data to the channel. The four [operators](https://www.nesdev.org/wiki/EPSM_audio#operators) are given the same information (FM3 additionally can have independent frequency registers for the 4 operators, see: *[3CH Mode](https://www.nesdev.org/wiki/EPSM_audio#3CH)*).

###### Amplitude Modulation

A periodic change can be given at operator's output level. The respective register sets depth and the amplitude modulation degree of the modulation of each channel. The effect on the sound at the amplitude modulation caused by LFO is given in operator's role. It becomes a change in the volume, and/or the tone changes in modulator when the carrier is modulated.

In musical term, this is often called a "[Tremolo](https://en.wikipedia.org/wiki/Tremolo)".

###### Phase Modulation

To frequency (phase) value set with [F-Number/Block](https://www.nesdev.org/wiki/EPSM_audio#F-Number_and_Block), by adding LFO, it can add a periodic change to the channel frequency. The respective register sets depth and the phase modulation degree of the modulation of each channel.

In musical term, this is often called a "[Vibrato](https://en.wikipedia.org/wiki/Vibrato)".

##### Operators (Bank A/B $30-$9E)

Each of the FM channels contains 4 operators whose parameters have the same register format across the all operators:

| Register | Bitfield | Description |
|---|---|---|
| $3x | .DDD MMMM | Detune (**D**), Multiplier (**M**) |
| $4x | .TTT TTTT | Total Level |
| $5x | KK.A AAAA | Key Scale (**K**), Attack Rate (**A**) |
| $6x | A..D DDDD | Enable [Amplitude Modulation](https://www.nesdev.org/wiki/EPSM_audio#Amplitude_Modulation) (**A**), Decay Rate (**D**) |
| $7x | ...S SSSS | Sustain Decay (Decay 2) Rate |
| $8x | SSSS RRRR | Sustain Level (**S**), Release Rate (**R**) |
| $9x | .... EAaH | SSG-Type Envelope Enable (**E**) and Shape: Attack (**A**), Alternate (**a**), Hold (**H**) |

Where the lower nybble selects the destination operator of one of the three channels selected by bank:

| Channel | OP1 | OP2 | OP3 | OP4 |
|---|---|---|---|---|
| FM1 (Bank A) FM4 (Bank B) | $x0 | $x8 | $x4 | $xC |
| FM2 (Bank A) FM5 (Bank B) | $x1 | $x9 | $x5 | $xD |
| FM3 (Bank A) FM6 (Bank B) | $x2 | $xA | $x6 | $xE |

##### 3CH Mode (Bank A $27, $A2-$AE)

The FM3 chanenl additionally has a mode that allows each of 4 operators has independent frequency value. It can be turned on using the bit 6 of register [$27](https://www.nesdev.org/wiki/EPSM_audio#controlReg).

When 3CH mode is turned on, each of the frequency value of the FM3 channel's four operators is set using different registers.

| Operators | [F-Number LSB](https://www.nesdev.org/wiki/EPSM_audio#F-Number_and_Block) | [F-Number MSB and Block](https://www.nesdev.org/wiki/EPSM_audio#F-Number_and_Block) |
|---|---|---|
| [OP1](https://www.nesdev.org/wiki/EPSM_audio#operators) | $A9 | $AD |
| [OP2](https://www.nesdev.org/wiki/EPSM_audio#operators) | $AA | $AE |
| [OP3](https://www.nesdev.org/wiki/EPSM_audio#operators) | $A8 | $AC |
| [OP4](https://www.nesdev.org/wiki/EPSM_audio#operators) | *$A2 | *$A6 |

*: Note that the frequency registers of the last [operator](https://www.nesdev.org/wiki/EPSM_audio#operators) borrows the frequency register of FM3 channel.

##### Register Table

Whether it manipulates the first or the last FM 3 channels is determined by bank.

| [Operators](https://www.nesdev.org/wiki/EPSM_audio#operators) Parameters | FM1 / FM4 | FM2 / FM5 | FM3 / FM6 |  |  |  |  |  |  |  |  |  |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| OP1 | OP3 | OP2 | OP4 | OP1 | OP3 | OP2 | OP4 | OP1 | OP3 | OP2 | OP4 |  |
| Detune / Multiplier | $30 | $34 | $38 | $3C | $31 | $35 | $39 | $3D | $32 | $36 | $3A | $3E |
| [Operator](https://www.nesdev.org/wiki/EPSM_audio#operators) Total Level | $40 | $44 | $48 | $4C | $41 | $45 | $49 | $4D | $42 | $46 | $4A | $4E |
| Key Scale / Attack | $50 | $54 | $58 | $5C | $51 | $55 | $59 | $5D | $52 | $56 | $5A | $5E |
| AM Enable / Decay | $60 | $64 | $68 | $6C | $61 | $65 | $69 | $6D | $62 | $66 | $6A | $6E |
| Sustain Decay | $70 | $74 | $78 | $7C | $71 | $75 | $79 | $7D | $72 | $76 | $7A | $7E |
| Sustain Level / Release | $80 | $84 | $88 | $8C | $81 | $85 | $89 | $8D | $82 | $86 | $8A | $8E |
| SSG-Type Envelope | $90 | $94 | $98 | $9C | $91 | $95 | $99 | $9D | $92 | $96 | $9A | $9E |
| [F-Number LSB](https://www.nesdev.org/wiki/EPSM_audio#F-Number_and_Block) | $A0 | $A1 | $A2 |  |  |  |  |  |  |  |  |  |
| [F-Number MSB](https://www.nesdev.org/wiki/EPSM_audio#F-Number_and_Block) / [Block](https://www.nesdev.org/wiki/EPSM_audio#F-Number_and_Block) | $A4 | $A5 | $A6 |  |  |  |  |  |  |  |  |  |
| [3CH](https://www.nesdev.org/wiki/EPSM_audio#3CH) [F-Number LSB](https://www.nesdev.org/wiki/EPSM_audio#F-Number_and_Block) | *n/a* | *$A9 | *$A8 | *$AA | *$A2 |  |  |  |  |  |  |  |
| [3CH](https://www.nesdev.org/wiki/EPSM_audio#3CH) [F-Number MSB](https://www.nesdev.org/wiki/EPSM_audio#F-Number_and_Block) / 3CH [Block](https://www.nesdev.org/wiki/EPSM_audio#F-Number_and_Block) | *n/a* | *$AD | *$AC | *$AE | *$A6 |  |  |  |  |  |  |  |
| Self-Feedback / Algorithm | $B0 | $B1 | $B2 |  |  |  |  |  |  |  |  |  |
| L/R Channel / [AM](https://www.nesdev.org/wiki/EPSM_audio#Amplitude_Modulation), [PM](https://www.nesdev.org/wiki/EPSM_audio#Phase_Modulation) Rate | $B4 | $B5 | $B6 |  |  |  |  |  |  |  |  |  |

*: These registers are only available at bank A.

### Timer Operation

The timer is composed of the timer controller of two kinds of presettable timers and flags, which start, stop, and set the timer values. Timer information sets up“1” in timer flags (D1,D0) of status 0 and 1 when the time set to the timer passes, and generates IRQ for CPU.

### See Also

- [Expansion Port Sound Module](https://www.nesdev.org/wiki/Expansion_Port_Sound_Module): Device Information (Mother Page)
- [[1]](https://theretroweb.com/chip/documentation/ym2608-applicatin-manual-jp-67b9ef528ddcb605215687.pdf): Original Japanese Yamaha YM2608 (OPNA) Application Manual
- [[2]](https://theretroweb.com/chip/documentation/ym2608-data-sheet-jp-67b9ef528c27f117349120.pdf): Original Japanese Yamaha YM2608 (OPNA) Datasheet
- [[3]](https://www.vgmpf.com/Wiki/images/d/de/YM2608_Manual_%28Translated%29.pdf): English-translated YM2608 (OPNA) Application Manual
- [[4]](https://www.quarter-dev.info/archives/yamaha/YMF288.pdf): Original Japanese YMF288 (OPN3-L) Datasheet

<!-- /item: apu__epsm-audio -->

## FDS audio

<!-- source: NESdev Wiki:FDS audio -->
<!-- item: apu__fds-audio -->

**分類:** APU・音源

### 書式

`FDS audio`

最終編集: 2026-11-08T01:29:10Z rev 24639。出典: https://www.nesdev.org/wiki/FDS_audio

### 説明

The **Famicom Disk System audio** is an audio channel generated by the 2C33 chip on the [Famicom Disk System](https://www.nesdev.org/wiki/Family_Computer_Disk_System)'s RAM card and output through the Famicom cart edge connector's expansion audio pins.

This channel rapidly repeats a [wavetable](https://en.wikipedia.org/wiki/wavetable_synthesis) set up by the CPU in a manner similar to channel 3 of the Game Boy but with more sophisticated modulation. By changing the waveform, the program can have it simulate many different instruments, such as in the musical game Otocky.

#### Registers

##### Master I/O enable ($4023)

This register must be written to with bit 1 set for the sound registers to function. The FDS BIOS initializes this by writing $00 followed by $83 to it, so programs should preserve this state at all times.

```
7  bit  0
---------
Wxxx xxSD
|      ||
|      |+- Enable disk I/O registers (1: enable, 0: reset & disable writes)
|      +-- Enable sound I/O registers (1: enable, 0: reset audio)
+--------- Enable DRAM Refresh Watchdog Interrupts (1: enable)
```

###### Audio reset

The audio register toggle merely triggers a reset for the wavetable audio generation.

The wavetable sound output is paused/halted until sound registers are re-enabled (state reflected in $4090-$4097):

- Volume envelope is forced to 0 (likely $4080 = $80?)
- Wave accumulator is reset to 0.
- Mod counter is forced to 0, but can be briefly changed by new writes.
- TODO: Mod table is initialised to all 0s?
- TODO: Mod table writes ($4088) don't work properly?
- TODO: $4095 is gradually forced to $1F?
- TODO: $4096 is forced to $7F? ($3F excluding open bus bits)

TODO: The safe duration for pausing & resuming the audio seems to depend on how long $4023.D1 was set to a given value? Is this analogue decay behavior?

**The remaining audio registers are always mapped/accessible, regardless of the state of this register**:

- Wavetable RAM ($4040-$407F)
- Wave frequency ($4082-$4083)
- Mod envelope ($4084)
- Mod frequency + mod counter halt ($4086-$4087)
- Master volume + wavetable RAM write enable ($4089)
- Envelope speed ($408A)
- Readable audio registers at $4090-$4097

##### Wavetable RAM ($4040-$407F)

The 64-step waveform to be fed to the DAC. Each step consists of an unsigned sample value in the range [0, 63]. However, it cannot be modified unless it is write-enabled, and it cannot be write-enabled while the sound is being played. When writing is disabled ($4089.7), reading anywhere in 4040-407F returns the value at the current wave position. (See also $4089 below.)

```
7  bit  0  (read/write)
---- ----
OOSS SSSS
|||| ||||
||++-++++- Sample
++-------- Returns 01 on read, likely from open bus
```

##### Volume envelope ($4080)

The envelope speed is set by this register whether or not the envelope is enabled by the high bit, but the current volume is set only if the high bit is set.

The volume gain can range from 0 to 63; however, volume values above 32 are clamped to 32 before output.

Changes to the volume envelope only take effect while the wavetable pointer (top 6 bits of wave accumulator) is 0. The volume envelope is a PWM unit, so apparently (wave_addr==0) is its comparator latch signal.

However, muting the volume by directly writing volume gain to 0 takes effect immediately. (The BIOS initializes this register to $80)

Writing to this register immediately resets the clock timer that ticks the volume envelope (delaying the next tick slightly).

```
7  bit  0  (write; read through $4090)
---- ----
MDVV VVVV
|||| ||||
||++-++++- (M=0) Volume envelope speed
||         (M=1) Volume gain and envelope speed.
|+-------- Volume change direction (0: decrease; 1: increase)
+--------- Volume envelope mode (0: on; 1: off)
```

##### Frequency low ($4082)

```
7  bit  0  (write)
---- ----
FFFF FFFF
|||| ||||
++++-++++- Bits 0-7 of frequency
```

##### Frequency high ($4083)

The high bit of this register causes the envelopes (TODO: which ones?) to run 4x faster. It also halts the mod table accumulator.

TODO: Should the waveform halt logic below be moved elsewhere, or removed entirely? This sounds more relevant to $4023.D1 = 0 behavior.

Note that if halted it will output the constant value at $4040, and writes to the volume register $4080 or master volume $4089 will affect the output. The envelopes are not ticked while the waveform is halted.

Bit 6 halts just the volume and mod envelopes without halting the waveform, and also resets both of their timers.

```
7  bit  0  (write)
---- ----
MExx FFFF
||   ||||
||   ++++- Bits 8-11 of frequency
|+-------- Disable volume and mod envelopes (but not the modulation itself)
+--------- When enabled, envelopes run 4x faster. Also halts the mod table accumulator.
```

##### Mod envelope ($4084)

The envelope speed is set by this register whether or not the envelope is enabled by the high bit, but the current mod gain is set only if the high bit is set.

Writing to this register immediately resets the clock timer that ticks the modulator envelope (delaying the next tick slightly).

```
7  bit  0  (write; read through $4092)
---- ----
MDSS SSSS
|||| ||||
||++-++++- (M=0) Mod envelope speed
||         (M=1) Mod gain and envelope speed.
|+-------- Mod envelope direction (0: decrease; 1: increase)
+--------- Mod envelope mode (0: on; 1: off)
```

##### Mod counter ($4085)

This directly sets the 7-bit signed modulator counter that is otherwise controlled by the mod unit.

Because the current playback position of the modulator unit is generally hard to predict while active, it is bad practice to write $4085 unless the mod unit is disabled via $4087, because it will generally result in a detuned note. Bio Miracle Bokutte Upa does this, and it requires cycle-accurate timing to emulate correctly. Some emulators incorrectly treat $4085 as a phase-reset for the mod table, which will obviate this timing issue.

It is generally good practice to write 0 to $4085 to reset the counter after writing the mod table via $4088.

```
7  bit  0  (write)
---- ----
xBBB BBBB
 ||| ||||
 +++-++++- Mod counter (7-bit signed; minimum $40; maximum $3F)
```

##### Mod frequency low ($4086)

If the 12-bit frequency is set to 0, mod table counter is stopped. The freq mod formula of the modulation unit is always in effect, $4084/$4085 still modify the wave frequency.

```
7  bit  0  (write)
---- ----
FFFF FFFF
|||| ||||
++++-++++- Bits 0-7 of modulation unit frequency
```

##### Mod frequency high ($4087)

Setting the high bit of this register resets the mod accumulator by forcing bits 0-12 to 0 (the mod table address in bits 13-17 are unaltered), and allows the mod table to be written via $4088. The first tick is delayed after clearing this bit.

```
7  bit  0  (write)
---- ----
HFxx FFFF
||   ||||
||   ++++- Bits 8-11 of modulation frequency
|+-------- Force a carry out from bit 11 of mod accumulator. Step every clock.
+--------- Reset mod accumulator. (Freq mod formula of modulation unit is always in effect.)
```

On a carry out from bit 11 of the mod accumulator, update the mod counter (increment $4085 with mod table).

##### Mod table write ($4088)

This register has no effect unless the mod unit is disabled via the high bit of $4087.

The mod table is a ring buffer containing 32 entries. Writing to this register replaces an entry at the current mod table playback position with the written value, then advances the playback position to the following entry.

The position of the mod table actually has 64 steps, but the least significant bit is not used to index the 32 entry table. Each entry will get applied twice as the mod table is stepped through.

Writing to this register 32 times will effectively reset the phase of the mod table, having advanced the playback position back to its starting point. You should normally always write all 32 entries at once, since the starting write position is not easily predictable.

Writing $4088 also increments the address (bits 13-17 of wave accumulator) when $4087.7=1.

```
7  bit  0  (write)
---- ----
xxxx xMMM
      |||
      +++- Modulation input
```

##### Wave write / master volume ($4089)

When the high bit is set, the current waveform output is held at its current level until the bit is cleared again. During this time, the wave unit will continue to run, even though the output level is held.

```
7  bit  0  (write)
---- ----
Wxxx xxVV
|      ||
|      ++- Master volume (0: full; 1: 2/3; 2: 2/4; 3: 2/5)
|          Output volume = current volume (see $4080 above) * master volume
+--------- Wavetable write enable
           (0: write protect RAM; 1: write enable RAM and hold channel)
```

##### Envelope speed ($408A)

This sets a clock multiplier for the volume and modulator envelopes. Few FDS NSFs write to this register. The BIOS initializes this to $E8.

```
7  bit  0  (write)
---- ----
SSSS SSSS
|||| ||||
++++-++++- Sets speed of volume envelope and mod envelope
           (0: disable them)
```

##### Volume gain ($4090)

```
7  bit  0  (read; write through $4080)
---- ----
OOVV VVVV
|||| ||||
||++-++++- Current volume gain level
++-------- Returns 01 on read, likely from open bus
```

##### Wave accumulator ($4091)

```
7  bit  0  (read)
---- ----
AAAA AAAA
|||| ||||
++++-++++- Bits 12-19 of the wavetable address accumulator
```

##### Mod gain ($4092)

```
7  bit  0  (read; write through $4084)
---- ----
OOVV VVVV
|||| ||||
||++-++++- Current mod gain level
++-------- Returns 01 on read, likely from open bus
```

##### Mod table address accumulator ($4093)

```
7  bit  0  (read)
---- ----
OAAA AAAA
|||| ||||
|+++-++++- Bits 5-11 of the modtable address accumulator
+--------- Returns 0 on read, likely from open bus
```

##### Mod counter*gain result ($4094)

The mod unit uses a sequential multiplier. By reading $4094 at different times, you can see the result.

```
7  bit  0  (read)
---- ----
MMMM MMMM
|||| ||||
++++-++++- Bits 4-11 of mod counter*gain intermediate result.
```

##### Mod counter increment ($4095)

This shows the mod table contents at its current position, translated to mod counter increment value (0,1,2,3,4,5,6,7 ==> 0,1,2,4,C,C,E,F). In other words, what will be added to the counter (sign extend to 7 bits) on the next address tick.

```
7  bit  0  (read)
---- ----
???? MMMM
|||| ||||
|||| ++++- Next mod counter ($4085) increment.
++++------ Unknown counter
```

##### Wavetable value ($4096)

```
7  bit  0  (read)
---- ----
OOVV VVVV
|||| ||||
||++-++++- Value at current wavetable position, masked by PWM from volume envelope. (What's being fed to the DAC, probably.)
++-------- Returns 01 on read, likely from open bus.
```

##### Mod counter value ($4097)

```
7  bit  0  (read)
---- ----
OCCC CCCC
|||| ||||
|+++-++++- Current mod counter ($4085) value
+--------- Returns 0 from read, likely from open bus.
```

#### Unit tick

##### Envelopes

If enabled, when the volume or mod table envelope is ticked by its timer, it will do one of the following based on $4080/$4084 bit 6:

- Increase: if gain is less than 32, increase it by 1
- Decrease: if gain is more than 0, decrease it by 1

Note that the gains manually can be set higher than 32, but they can no longer be increased at this point. The gain can still be decreased if above 32.

The volume gain's final output will always be clamped to 32, even though the internal gain can be higher. This is because the pulse width modulation has a period of 32 CPU cycles, and the volume gain is applied as the duty cycle. (32/32 = 100%).

Otherwise, the volume and mod envelopes are functionally identical.

Volume gain changes will only take effect when the current wavetable position is 0.

##### Modulation unit

When the modulation unit is ticked, it advances to the next position in its modulation table according to the address value in its accumulator.

The modulation unit is ticked every 16 CPU cycles.

The modulation unit applies the modulation value to the counter when bit 11 of its accumulator carries over (i.e. the first 12 bits gets set back to 0 and bit 12 gets incremented).

Note that because the least significant bit is not used to index the 32 entry modulation table, the same value will always be written twice on consecutive ticks.

Each 3-bit value in the mod table corresponds to one of the following adjustment of the mod counter when ticked:

```
0 = %000 -->  0
1 = %001 --> +1
2 = %010 --> +2
3 = %011 --> +4
4 = %100 --> reset to 0
5 = %101 --> -4
6 = %110 --> -2
7 = %111 --> -1
```

The mod counter is a signed 7-bit value, and will wrap if overflowed, i.e. 63 + 1 = -64 after wrap, and -64 - 1 = 63.

The value of the mod counter will modify the pitch of the wave output unit in a complicated way, described by the following C-style code:

```
// pitch   = $4082/4083 (12-bit unsigned pitch value)
// counter = $4085 (7-bit signed mod counter)
// gain    = $4084 (6-bit unsigned mod gain)

// 1. multiply counter by gain
temp = counter * gain;

// 2. round up to 6 bits only if sign positive (ignoring bit 4)
if((temp & 0x0f) && !(temp & 0x800))
    temp += 0x20;

// 3. drop 4 bits and center to 0x40
temp += 0x400;
temp = (temp >> 4) & 0xff;

// 4. multiply by pitch to get the 20-bit unsigned result
wave_pitch = (pitch * temp) & 0xFFFFF;
```

##### Wave output unit

When this unit is ticked, it advances to the next position in its wave table according to the wave position address value in its accumulator.

The wave output unit is ticked every 16 CPU cycles.

#### Frequency calculation and timing

##### Envelopes

The volume and modulator envelopes tick once after a specific number of CPU cycles, calculated in the following way:

```
c = CPU clocks per tick
e = envelope speed ($4080/4084)
m = master envelope speed ($408A)

c =  8 * (e + 1) * (m + 1)
```

To determine the frequency:

```
f = frequency of tick
n = CPU clock rate (≈1789773 Hz)

f = n / c
```

Writing the envelope control registers for these units will reset the timer for the respective unit, meaning that it will next tick **c** cycles after the write.

##### Wavetables

The wave output accumulates a 6-bit wave position address value by adding the 20-bit modulated pitch result to its accumulator every 16 CPU cycles.

```
      ++++++++--------------- 4091 read (bits 12-19)
      ||||||||
[ AAAAAAXXXXXXXXXXXXXXXXXX ]  Wave accumulator
  ||||||||||||||||||||||||
  ||||++++++++++++++++++++--- +wave_pitch (bits 0-19) add
  ||||||
  ++++++--------------------- wave address (bits 23-18)
```

The initial frequency for wave output **tick** (not period) without modulation can be calculated as follows:

```
f = frequency of wave table tick
n = CPU clock rate (≈1789773 Hz)
p = current pitch value ($4082/$4083)

f = n * p / 16 / 2^12
```

The pitch value for the wave output is **not** simply the 12-bit value from registers $4082/$4083, but is modified by the modulator counter in an obtuse way. See [above](https://www.nesdev.org/wiki/FDS_audio#Modulation_unit) for details.

To calculate the momentary final frequency output:

```
f = frequency of wave table tick
n = CPU clock rate (≈1789773 Hz)
w = wave_pitch as calculated above

f = n * w / 16 / 2^18
```

To calculate for the frequency of the entire **period**, divide the result by 64.

Disabling the wave unit via the high bit of $4083 immediately resets its accumulator, delaying the next tick after they are enabled again until the next overflow.

Consequently, this also resets the wave position to 0 (i.e. the $4040 value).

##### Modulation unit

The modulation unit accumulates a 5-bit mod table address value by adding the 12-bit modulation pitch ($4086/$4087) to its accumulator every 16 CPU cycles.

```
          ++++-+++-------- 4093 read
          |||| |||
[ AAAAA a FFFF ffff ffff ]  Mod accumulator
  ||||| | |||| |||| ||||
  ||||| | |||| ++++-++++-- +freq low (4086[7:0]) add
  ||||| | ++++------------ +freq hi (4087[3:0]) add
  ||||| +----------------- "ghost" modtable address bit(0) makes mod unit step thru each entry twice
  +++++------------------- modtable address
```

The frequency for the modulation unit **tick** (not period) can be calculated as follows:

```
f = frequency of modulation tick
n = CPU clock rate (≈1789773 Hz)
p = current pitch value ($4086/$4087) 

f = n * p / 16 / 2^12
```

To calculate for the frequency of the entire **period**, divide the result by 64.

Disabling the modulation unit via the high bit of $4087 immediately resets its accumulator, in a similar manner to the wave unit.

The modulation table position address (bits 13-17) however does not reset.

#### Mixing

The current wave output value is attenuated by the current volume gain and master volume. This output signal is affected by a filter that attenuates higher frequencies. This filter can be approximated as a 1-pole lowpass with a cutoff of ~2000Hz.

The maximum volume of the FDS signal on a Famicom is roughly 2.4x the maximum volume of the APU square, and the polarity is the same as the 2A03. On other machines, such as the Twin Famicom, the output may be significantly louder.

The DAC output of the waveform is 6-bits (0-63), and ideally should be linear, but recent tests have revealed jagged discontinuities at binary nodes. (More works needs to be done to measure this effect.)

The volume is applied by a pulse width modulation every 32 CPU cycles. The duty cycle is controlled by the volume gain (volume gain / 32). Because this modulation is above the audible threshold (55.930 kHz), it may be emulated simply as a linear volume control.

#### References

- [Modulator unit notes](https://forums.nesdev.org/viewtopic.php?p=232662#p232662) by Loopy
- [FDS decap DAC schematics](https://forums.nesdev.org/viewtopic.php?t=25226) from Yuri213212
- [FDS output notes](https://forums.nesdev.org/viewtopic.php?f=3&t=10233) (from forums)
- [FDS $4023 tests & notes](https://forums.nesdev.org/viewtopic.php?t=26313) by TakuikaNinja
- [FDS Sound](https://nesdev.org/FDS.txt) by Disch
- [Famicom Disk System technical reference](https://nesdev.org/FDS%20technical%20reference.txt) by Brad Taylor (old/outdated)
- [US Patent 4783812 on the FDS sound system](https://nesdev.org/4783812-sound_synth.pdf)

<!-- /item: apu__fds-audio -->

## HT-2880 pinout

<!-- source: NESdev Wiki:HT-2880 pinout -->
<!-- item: apu__ht-2880-pinout -->

**分類:** APU・音源

### 書式

`HT-2880 pinout`

最終編集: 2023-03-31T17:38:19Z rev 20984。出典: https://www.nesdev.org/wiki/HT-2880_pinout

### 説明

**HT-2880** contains 8 pre-programmed audio samples and was used in Casel Zapper (only KEY1 was utilized, as rifle sound).

```
          .---v---.
   GND -- |01   18| <> TEST3
   +5V -> |02   17| <> TEST2
 TEST1 <> |03   16| <- LEVEL HOLD
 AUDIO <- |04   15| -- OSC2 --[R=150k]-+
/AUDIO <- |05   14| -- OSC1 -----------+
  KEY8 -> |06   13| <- KEY1
  KEY7 -> |07   12| <- KEY2
  KEY6 -> |08   11| <- KEY3
  KEY5 -> |09   10| <- KEY4
          `-------`
           HT-2880
```

#### References

- [What's goin on with the Casel Zapper?](https://forums.nesdev.org/viewtopic.php?t=18519) – forums

<!-- /item: apu__ht-2880-pinout -->

## M50805 pinout

<!-- source: NESdev Wiki:M50805 pinout -->
<!-- item: apu__m50805-pinout -->

**分類:** APU・音源

### 書式

`M50805 pinout`

最終編集: 2026-06-21T22:59:25Z rev 23915。出典: https://www.nesdev.org/wiki/M50805_pinout

### 説明

Mitsubishi M50805: 22-pin 0.4" PDIP (Used in [one](https://nescartdb.com/profile/view/3953/family-trainer-3-aerobics-studio) [mapper 3](https://www.nesdev.org/wiki/CNROM) game)

```
                 .--\/--.
           NC -- |01  22| -- NC
           NC -- |02  21| -- NC
           NC -- |03  20| -- NC
    DREQ/TEST <- |04  19| <- /D0
  MODE \  MS1 -> |05  18| <- /D1
SELECT /  MS0 -> |06  17| <- /D2,DTIN
         XOUT <- |07  16| -> BUSY
          XIN -> |08  15| <- /SYNC
          /CE -> |09  14| -> DA1 \ DA
       /RESET -> |10  13| -> DA0 / OUTPUT
          +5V -- |11  12| -- GND
                 '------'
```

Sources: [[1]](https://forums.nesdev.org/viewtopic.php?f=6&t=16129), [[2]](https://forums.nesdev.org/viewtopic.php?f=9&t=9449)

The [die shot](http://seanriddledecap.blogspot.com/2017/07/blog-post.html) shows that pins 1-3 and 20-22 are genuinely no connection - there's nothing to be wire bonded to.

<!-- /item: apu__m50805-pinout -->

## Music

<!-- source: NESdev Wiki:Music -->
<!-- item: apu__music -->

**分類:** APU・音源

### 書式

`Music`

最終編集: 2022-10-03T00:27:39Z rev 19889。出典: https://www.nesdev.org/wiki/Music

### 説明

Music is available for the NES. It is most often stored in NSF files, which package the data for one or more songs along with 6502 machine code to play it back. NSF files can be played on a NES or on a PC with an appropriate player which emulates the NES sound hardware and CPU.

The music from a large number of NES games has been "ripped" into NSF format, and people are actively creating [new NES music](http://www.2a03.org/) with sequencing tools.

Refer to the [Music tools](https://www.nesdev.org/wiki/Tools#Music_tools) wiki page for details.

Some of these general-purpose music engines are designed for making NSFs where the only thing executing is the music player. This means they can be fairly large, and in an [NROM](https://www.nesdev.org/wiki/NROM) game, their features might not justify their size.

If you want to write your own music engine that targets the NES [APU](https://www.nesdev.org/wiki/APU), you'll first need a lookup table for the note periods. This means you'll need the frequencies that correspond to various pitches. See [APU period table](https://www.nesdev.org/wiki/APU_period_table), [Wikipedia:Pitch (music)](https://en.wikipedia.org/wiki/Pitch_(music)), [Wikipedia:Semitone](https://en.wikipedia.org/wiki/Semitone), and [Wikipedia:Equal temperament](https://en.wikipedia.org/wiki/Equal_temperament).

#### NES Audio

- [NES APU](https://www.nesdev.org/wiki/APU)

<!-- /item: apu__music -->

## NSF

<!-- source: NESdev Wiki:NSF -->
<!-- item: apu__nsf -->

**分類:** APU・音源

### 書式

`NSF`

最終編集: 2026-03-10T06:40:54Z rev 23612。出典: https://www.nesdev.org/wiki/NSF

### 説明

The NES Sound Format (.nsf) is used for storing and playing music from the NES and related systems. It is similar to the PSID file format for C64 music/sound, where one rips the music/sound code from an NES game and prepends a small header to the data. An NSF player puts the music code into memory at the proper place, based on the header, prepares sound hardware, then runs it to make music. An NSF can be played on NES/Famicom hardware or in an emulator (NSF player or NES emulator).

There are two extensions of the NSF format:

- [NSFe](https://www.nesdev.org/wiki/NSFe) - Allows a playlist with track titles and times, as well as other metadata.
- [NSF2](https://www.nesdev.org/wiki/NSF2) - A backward compatible extension including NSFe's metadata, IRQ and other features.

#### Header Overview

All 2-byte address and period values are little endian. For example, an NTSC play speed of `FF 40` means $40FF, or 16639 microseconds.

```
offset  # of bytes   Function
----------------------------
$000    5   STRING  'N','E','S','M',$1A (denotes an NES sound format file)
$005    1   BYTE    Version number $01 (or $02 for NSF2)
$006    1   BYTE    Total songs   (1=1 song, 2=2 songs, etc)
$007    1   BYTE    Starting song (1=1st song, 2=2nd song, etc)
$008    2   WORD    (lo, hi) load address of data ($8000-FFFF)
$00A    2   WORD    (lo, hi) init address of data ($8000-FFFF)
$00C    2   WORD    (lo, hi) play address of data ($8000-FFFF)
$00E    32  STRING  The name of the song, null terminated
$02E    32  STRING  The artist, if known, null terminated
$04E    32  STRING  The copyright holder, null terminated
$06E    2   WORD    (lo, hi) Play speed, in 1/1000000th sec ticks, NTSC (see text)
$070    8   BYTE    Bankswitch init values (see text, and FDS section)
$078    2   WORD    (lo, hi) Play speed, in 1/1000000th sec ticks, PAL (see text)
$07A    1   BYTE    PAL/NTSC bits
                bit 0: if clear, this is an NTSC tune
                bit 0: if set, this is a PAL tune
                bit 1: if set, this is a dual PAL/NTSC tune
                bits 2-7: reserved, must be 0
$07B    1   BYTE    Extra Sound Chip Support
                bit 0: if set, this song uses VRC6 audio
                bit 1: if set, this song uses VRC7 audio
                bit 2: if set, this song uses FDS audio
                bit 3: if set, this song uses MMC5 audio
                bit 4: if set, this song uses Namco 163 audio
                bit 5: if set, this song uses Sunsoft 5B audio
                bit 6: if set, this song uses VT02+ audio
                bit 7: reserved, must be zero
$07C    1   BYTE    Reserved for NSF2
$07D    3   BYTES   24-bit length of contained program data.
                If 0, all data until end of file is part of the program.
                If used, can be used to provide NSF2 metadata
                in a backward compatible way.
$080    nnn ----    The music program/data follows
```

Strings are usually encoded in plain ASCII. In most game rips Japanese titles have been romanized into plain ASCII. More rarely NSFs have also used extended characters, the most common of which is [Windows CP-932](https://en.wikipedia.org/wiki/Code_page_932_(Microsoft_Windows)) (Shift-JIS) for Japanese titles. [Windows CP-1252](https://en.wikipedia.org/wiki/Windows-1252) (Latin) encoding examples may also exist.

[NSF2](https://www.nesdev.org/wiki/NSF2) and [NSFe](https://www.nesdev.org/wiki/NSFe) should use UTF-8 instead, or plain ASCII for backward compatibility.

#### Loading a tune into RAM

If file offsets $070 to $077 have $00 in them, then bank switching is *not* used. Data should be read from the file beginning at $080 and loaded contiguously into the 6502 address space beginning at the load address until the end of file is reached.

Some FDS NSFs use a load address below $8000 to fill in the $6000-7FFF range. It is recommended to use bankswitching to accomplish this instead, because it is not universally supported.

##### Bank Switching

If any of the bytes from $070 to $077 in the file header are nonzero then bank switching is used. In this case, take the logical AND of the load address with $0FFF, and the result specifies the number of bytes of padding at the start of the ROM image. The ROM image should consist of a contiguous set of 4k banks, read directly from the NSF file beginning at $080 after inserting the requested number of pad bytes. If the file does not have enough data to fill the last bank completely, it may be padded out.

The 6502's address space is divided into 8 4k bank switchable blocks. For each block the current bank is controlled by writing the bank number to at corresponding register at $5FF8 through $5FFF. The initial bank assignment is determined by bytes $070 through $077 in the file.

```
NSF    Address      Register
====   ==========   ========
$070   $8000-8FFF   $5FF8
$071   $9000-9FFF   $5FF9
$072   $A000-AFFF   $5FFA
$073   $B000-BFFF   $5FFB
$074   $C000-CFFF   $5FFC
$075   $D000-DFFF   $5FFD
$076   $E000-EFFF   $5FFE
$077   $F000-FFFF   $5FFF
```

The initial bank assignment should be done before any call to the *INIT* routine. Once the ROM image has been built from the NSF file, this can be set up simply by writing the 8 values from the file header $070-077 to the corresponding registers $5FF8-$5FFF.

If the *INIT* routine needs to change the bank assignments based on the selected song, it may do so by writing the bank control registers.

###### FDS Bankswitching

If the FDS expansion is enabled, bank switching operates slightly differently. Two additional registers at $5FF6 and $5FF7 control the banks $6000-6FFF and $7000-7FFF respectively, and the initial load values at $076 and $077 now specify the banks used for $6000-7FFF as well as $E000-FFFF (these regions will both be set up to use the same banks before *INIT* is called).

Because the FDS has a RAM area at $8000-DFFF for the disk image to be loaded to, that means this area is writable when the FDS expansion is enabled. Some NSF player implementations will treat this like bankswitched RAM, and some players will treat an FDS bank switch operation as a copy into RAM. Hardware players are more likely to use bankswitched RAM.

This has a number of caveats:

- Writes may be mirrored if the same bank is used in multiple places. Care should be taken to avoid accidental overwrites when the same bank appears more than once in the bankswitch table. In particular, unique banks should be used for memory regions that must be written to.
- Since the FDS itself was incapable of mirrored writes like this and many players will not have them, mirrored writes should not intentionally be used to store the same data in two memory locations. It is a side effect, not a supported feature.
- Writes to the area may or may not persist in the bank written to if it is switched out and then switched back in. This is another side effect that should be accounted for, but not relied upon.
- Writes may or may not persist between songs, depending on whether the NSF player reloads the NSF image when the song is changed. Hardware players are not likely to reload, but software players may.

See also the notes on [multi-chip tunes](https://www.nesdev.org/wiki/NSF#Multi-chip_tunes) below.

###### Example

METROID.NSF will be used for the following explanation.

```
The file is set up like so:  (starting at $070 in the file)

$070: 05 05 05 05 05 05 05 05
$078: 00 00 00 00 00 00 00 00
$080: ... music data goes here...
```

Since $070-$077 are something other than $00, this NSF is using bank switching. The load address given is $8000. The load address AND $0FFF specifies 0 bytes of padding, so we set up our ROM image with contiguous data starting from $080 in the file.

This NSF has 6 4k banks in it, numbered 0 through 5. It specifies that each of the 8 memory regions should be switched to bank 5, which begins at $05 * $1000 bytes in the ROM image.

#### Initializing a tune

The desired song number is loaded into the accumulator register A, and the X register is set to specify specify PAL (X=1) or NTSC (X=0).

Valid song numbers are 0 to one less than the number of songs (specified at $006 in the header). The first selected song is in the header at $007. The NSF player should display to the user song numbers from 1 up to and including the number of songs, and these should correspond to the same number - 1 loaded into register A. Note that when choosing the first song from the value in $007, subtract 1 from it before loading that value into register A.

1. Write $00 to all RAM at $0000-$07FF and $6000-$7FFF.
2. Initialize the sound registers by writing $00 to $4000-$4013, and $00 then $0F to $4015.
3. Initialize the [frame counter](https://www.nesdev.org/wiki/APU_Frame_Counter) to 4-step mode ($40 to $4017).
4. If the tune is bank switched, load the bank values from $070-$077 into $5FF8-$5FFF.
5. Set the A register for the desired song.
6. Set the X register for PAL or NTSC.
7. Call the music *INIT* routine.

The *INIT* routine MUST finish with an RTS instruction before music playback will begin. At this point, the NSF player will begin executing the *PLAY* routine at the specified interval.

If this is a single standard tune (PAL or NTSC but not both) the *INIT* routine MAY ignore the X register. Otherwise, it SHOULD use this value to determine how to set pitches and tempo for the appropriate platform.

The use of the $4017 register is not well supported by existing NSF players. The NSF should not normally clear bit 6 (the IRQ disable bit), though the [Pseudo-IRQ Technique](https://www.nesdev.org/wiki/NSF#Pseudo-IRQ_Technique) relies on being able to do this.

While the NSF1 specification never guaranteed anything for Y on entry to INIT, for better forward compatibility with [NSF2's non-returning INIT](https://www.nesdev.org/wiki/NSF2#Non-Returning_INIT) feature, it is recommended that the player set Y to 0, or at least some value that is not $80 or $81, before calling INIT.

#### Playing a tune

Once the tune has been initialized, it can now be played. To do this, simply call the routine at the *PLAY* address at the rate determined by the file header at $06E-06F (NTSC) or $078-079 (PAL).

The playback rate is determined by this formula:

```
        1000000                  1000000
rate = ---------       period = ---------
        period                    speed
```

Where period is the value you place at $06E-$06F in the file, and rate is how often the *PLAY* routine should be called in Hz.

The following playback rates are common:

- 60.002 Hz (recommended by the original NSF specification, close to APU timer IRQ rate): 16666 ($411A)
- 60.099 Hz (actual NTSC NES [frame rate](https://www.nesdev.org/wiki/Cycle_reference_chart#Clock_rates)): 16639 ($40FF)
- 50.007 Hz (suggested PAL NES frame rate): 19997 ($4E1D)

Nonstandard rates may be difficult for hardware players. If the rate is much faster the *PLAY* routine may not be short enough to execute in the specified amount of time.

The *PLAY* routine will be called at the specified interval. If the X register passed to *INIT* was 1 (PAL), it will be called at the rate specified by $078-079, and if 0 (NTSC), it will use the rate at $06E-06F.

A *PLAY* routine should normally finish with an RTS instruction, but is not required to do so. A non-returning *PLAY* will cause problems for NSF players that use the same CPU to control the user interface and to run the NSF, such as NSF players that run on an NES. It is strongly recommended to return every few frames if at all possible, such as when no PCM is playing. If *PLAY* takes longer to finish than the specified interval, that interval may be skipped and *PLAY* may not be called again until the next one.

Some popular modern NSF engines use a non-returning *PLAY* to implement an output stream of PCM sound (e.g. SuperNSF, MUSE, Deflemask), and this can also be combined with a [Pseudo-IRQ technique](https://www.nesdev.org/wiki/NSF#Pseudo-IRQ_Technique).

#### Sound Chip Support

Byte $07B of the file stores the sound chip flags. If a particular flag is set, those sound registers should be enabled. If the flag is clear, then those registers should be disabled. All I/O registers within $8000-FFFF are *write only* and must not disrupt music code that happens to be stored there. Some audio register addresses have mirrors in their original hardware mappers, but NSF code should use only the lowest address for each register, listed here.

##### APU

- Uses registers $4000-4013, and $4015. See [APU](https://www.nesdev.org/wiki/APU) for more information.
- $4015 is set to 0F on reset by most players. It is better if the NSF does not assume this and initializes this register itself, but there are several existing NSF files that require it (Battletoads, Castlevania and Gremlins 2 are examples).
- The APU interrupts that can be generated via $4015 and $4017 are not reliably available across NSF players, and have usually been considered out of bounds for NSF rips. [NSF2](https://www.nesdev.org/wiki/NSF2) can explicitly allow them, however.
- $4017 has other features that are not consistently supported across NSF players.

##### VRCVI

- Uses registers $9000-9003, $A000-A002, and $B000-B002, write only. See [VRC6 Audio](https://www.nesdev.org/wiki/VRC6_audio) for more information.
- The A0 and A1 lines are flipped on a few games. If you rip the music and it sounds all funny, flip around the xxx1 and xxx2 register pairs. (i.e. 9001 and 9002) Esper2 and Madara will need this change, while Castlevania 3j will not.

##### VRCVII

- Uses registers $9010 and $9030, write only. See [VRC7 Audio](https://www.nesdev.org/wiki/VRC7_audio) for more information.

##### FDS Sound

- Uses registers from $4040 through $4092. See [FDS Audio](https://www.nesdev.org/wiki/FDS_audio) for more information.

Notes:

- $6000-DFFF is assumed to be RAM, since $6000-DFFF is RAM on the FDS. $E000-FFFF is usually not included in FDS games because it is the BIOS ROM. However, it can be used on FDS rips to help the ripper (for modified *PLAY*/*INIT* addresses).
- Bank switching is different if FDS is enabled. $5FF6 and $5FF7 control banks at $6000-6FFF and $7000-7FFF, and the NSF header $076-$077 initialized both $6000-7FFF and $E000-FFFF. See above.

##### MMC5 Sound

- Uses registers $5000-5015, write only as well as $5205 and $5206, and $5C00-5FF5. see [MMC5 Audio](https://www.nesdev.org/wiki/MMC5_audio) for more information.

Notes:

- $5205 and $5206 are a hardware 8 * 8 multiplier. The idea being you write your two bytes to be multiplied into 5205 and 5206 and after doing so, you read the result back out.
- $5C00-5FF5 should be RAM to emulate EXRAM while in MMC5 mode.

##### Namco 163 Sound

- Uses registers $4800 and $F800. See [Namco 163 audio](https://www.nesdev.org/wiki/Namco_163_audio) for more information.

##### Sunsoft 5B Sound

- Audio in the Sunsoft 5B mapper, a variant of the [FME-7](https://www.nesdev.org/wiki/Sunsoft_FME-7), uses registers $C000 and $E000. See [Sunsoft audio](https://www.nesdev.org/wiki/Sunsoft_5B_audio).
- Many players do not implement the noise or envelope capabilities of the 5B, as they were not used in the only 5B game, Gimmick.

##### Multi-chip tunes

Multiple expansion chips can be used at the same time, but because this was not something that was ever supported by an original Famicom games, actual practice with multi-expansion NSF varies.

Some mappers mirror their audio registers at addresses that would conflict. Many NSF players only support the lowest address, which avoids these conflicts, but the following conflicts may need resolution in an attempted hardware multi-chip implementation:

- N163's address port $F800 overlaps a mirror of Sunsoft 5B's data port $E000. This can be avoided by setting Sunsoft 5B's address port $C000 to $0E or $0F (unused internal registers) before writing to the N163.
- VRC6 and VRC7 have a conflict at ports $9010 and $9030, where the VRC6's pulse 1 control port is mirrored.
- VRC7 and N163 each have a mute or reset register at $E000, which conflicts with Sunsoft 5B's data port. Since writing $E000 with bit 6 set will silence either of these, an emulator may wish to ignore writes to $E000 for VRC7/N163 if 5B is also present.
- FDS will make the normally read-only area from $8000-$DFFF writable. This may cause corruption of these areas when writing to VRC6, VRC7, or 5B audio registers. The safest way to avoid this is to make sure your code and data do not fall within these addresses, so that you may safely write to them. NSF player implementations may wish to disable memory writes at these addresses to avoid the conflict.

#### Caveats

- The starting song number and maximum song numbers start counting at 1, while the *INIT* address of the tune starts counting at 0. Remember to pass the desired song number *minus 1* to the *INIT* routine.
- The NTSC speed word is used *only* for NTSC tunes and dual PAL/NTSC tunes. The PAL speed word is used *only* for PAL tunes and dual PAL/NTSC tunes.
- If bit 1 of the PAL/NTSC is set, indicating a dual PAL/NTSC NSF, bit 0 may be interpreted as a preference for PAL or NTSC. Most players do not support this, however, and some older players may have problems if bit 0 is set.
- The length of the text in the name, artist, and copyright fields must be 31 characters or less. There has to be at least a single NULL byte ($00) after the text, between fields.
- If a field is not known (name, artist, copyright) then the field must contain the string "<?>" (without quotes).
- There should be 8K of RAM present at $6000-7FFF. MMC5 tunes need RAM at $5C00-5FF7 to emulate its $EXRAM. $8000-FFFF should be read-only (not writable) after a tune has loaded. The only time this area should be writable is if an FDS tune is being played.
- Do not assume the state of *anything* on entry to the *INIT* routine except A and X. Y can be anything, as can the flags.
- Do not assume the state of *anything* on entry to the *PLAY* routine. Flags, X, A, and Y could be at any state.
- The stack sits at $01FF and grows down. The precise position of the stack on *INIT* or *PLAY* is not guaranteed, as the NSF player may need to use the top area of the stack for its own internal purpose. Make sure the tune does not attempt to modify $01F0-01FF directly. (Armed Dragon Villigust did, and was relocated to 2xx for its NSF.)
- The NSF should not initialize the stack pointer in *INIT* or *PLAY*. These subroutines are called from the player; some software emulators may not have a problem with this, but it will almost certainly cause an error on a hardware player. It is the player's job to initialize the stack pointer, and some hardware players (e.g. [PowerPak](https://www.nesdev.org/wiki/PowerPak)) will place their own variables on the stack.
- RAM should be addressed from $0000-07FF, and should not expect mirror addresses to work. If the tune writes outside this range, e.g. $1400 it should be relocated. (Terminator 3 did this and was relocated to 04xx for NSF.)
- The vector table at $FFFA-FFFF should not be filled with code or data by the NSF. These can be overridden by hardware NSF players.
- Instructions which modify the stack, PLP, PHP, and TXS must be used with great care, as a player may need to rely on being able to store data at the end of the stack. An NSF should use the stack pointer given; the stack past this pointer should remain intact, as it may be needed by the player.
- Instructions CLI, SEI, and BRK are problematic, and should usually be avoided. The NSF itself should generally not attempt to interfere with IRQs, as many NSF players do not have an IRQ implementation. One notable exception is using SEI in a non-returning *PLAY* routine for a [pseudo-IRQ technique](https://www.nesdev.org/wiki/NSF#Pseudo-IRQ_Technique). BRK should generally not be used, as it reads the IRQ routine address from the vector table which is reserved for the player's use.
- PowerPak's NSF play incorrectly does not restore the startup banks when switching tracks, so unless the PLAY routine always leaves with the INIT routine in its starting bank, switching tracks will fail on it.

#### Summary of Addresses

These lists all the addresses which should be readable by the code in the NSF; no other addresses should ever be accessed for reading:

- $0000-$01EF
- $01F0-$01FF (may be used internally by NSF player)
- $0200-$07FF
- $4015
- $4040-$407F (if FDS is enabled)
- $4090 (if FDS is enabled)
- $4092 (if FDS is enabled)
- $4800 (if Namco 163 is enabled)
- $5205-$5206 (if MMC5 is enabled)
- $5C00-$5FF5 (if MMC5 is enabled)
- $6000-$FFF9

These lists all the addresses which should be writable by the code in the NSF; no other addresses should ever be accessed for writing:

- $0000-$01EF
- $01F0-$01FF (may be used internally by NSF player; do not use for non-stack variables)
- $0200-$07FF
- $4000-$4013 (always clear bit7 of $4010)
- $4015
- $4040-$4080 (if FDS is enabled)
- $4082-$408A (if FDS is enabled)
- $4800 (if Namco 163 is enabled)
- $5205-$5206 (if MMC5 is enabled)
- $5C00-$5FF5 (if MMC5 is enabled)
- $5FF6-$5FF7 (if bankswitching and FDS is enabled)
- $5FF8-$5FFF (if bankswitching is enabled)
- $6000-$7FFF
- $8000-$DFFF (if FDS is enabled)
- $9000-$9003 (if VRC6 is enabled)
- $9010 (if VRC7 is enabled)
- $9030 (if VRC7 is enabled)
- $A000-$A002 (if VRC6 is enabled)
- $B000-$B002 (if VRC6 is enabled)
- $C000 (if Sunsoft 5B is enabled)
- $E000 (if Sunsoft 5B is enabled)
- $F800 (if Namco 163 is enabled)

Reading/writing anything other than specified here results in undefined behaviour.

#### Pseudo-IRQ Technique

Some modern NSFs use a trick<sup>[[1]](https://www.nesdev.org/wiki/NSF#cite_note-1)</sup> first made popular by [Deflemask](http://www.delek.com.ar/deflemask), primarily intended to support PCM sample playback. This technique is not universally supported, because it may rely on a lack of conflict with the player's implementation. Some hardware implementations do support it correctly (e.g. [PowerPak](https://www.nesdev.org/wiki/PowerPak)), and it also works with several software NSF players.

The technique uses a non-returning *PLAY* in the following way:

1. Use SEI to mask interrupts.
2. Enable the APU interrupt by writing to $4017.
3. Enter a sample playback loop, polling $4015 to see if an APU IRQ is pending.
4. When the poll registers the APU IRQ flag (occurring at 60 hz on NTSC), temporarily exit the sample playback loop to do other tasks.
5. Return to step 3, never returning from *PLAY*.

#### See also

- [List of NES music composers](https://www.nesdev.org/wiki/List_of_NES_music_composers)
- [Emulation Libraries: NSF Players](https://www.nesdev.org/wiki/Emulation_libraries#NSF_Players)
- [iNES Mapper 031](https://www.nesdev.org/wiki/INES_Mapper_031): Cart mapper with NSF-inspired bankswitching
- [NSFDRV](https://www.nesdev.org/wiki/NSFDRV)
- [TNS-HFC](https://www.nesdev.org/wiki/TNS-HFC) hardware NSF players

#### References

- [Kevtris' Official NSF spec](http://kevtris.org/nes/nsfspec.txt) - the original NSF specification
- [Kevtris' HardNES](http://kevtris.org/Projects/hardnes/index.html) - a hardware NSF player project

1. [↑](https://www.nesdev.org/wiki/NSF#cite_ref-1) [NSF PCM technique (via Deflemask)](http://forums.nesdev.org/viewtopic.php?f=6&t=9296) forum post

<!-- /item: apu__nsf -->

## NSF2

<!-- source: NESdev Wiki:NSF2 -->
<!-- item: apu__nsf2 -->

**分類:** APU・音源

### 書式

`NSF2`

最終編集: 2023-02-13T00:14:37Z rev 20370。出典: https://www.nesdev.org/wiki/NSF2

### 説明

**NSF2** is an extension of the [NSF](https://www.nesdev.org/wiki/NSF) file format, first publicly implemented in 2019, with the following additions:

- Backward compatibility with the original NSF format where the new features are optional.
- Extensible [metadata](https://www.nesdev.org/wiki/NSF2#Metadata) through incorporation of the [NSFe](https://www.nesdev.org/wiki/NSFe) format, of both optional and mandatory varieties.
- A programmable [timer IRQ](https://www.nesdev.org/wiki/NSF2#IRQ_Timer), as well as explicit access to the existing [DMC](https://www.nesdev.org/wiki/APU_DMC) and [Frame Counter](https://www.nesdev.org/wiki/APU_Frame_Counter) IRQ devices.
- An alternative [non-returning INIT](https://www.nesdev.org/wiki/NSF2#Non-Returning_INIT) paradigm for playback.
- All strings contained in NSF2 should be encoded in UTF-8 format.

#### File Format

This header is the same as the original [NSF header](https://www.nesdev.org/wiki/NSF#Header_Overview), but with the following additions:

```
offset  # of bytes   Function
----------------------------
$005    1   BYTE    Version number, equal to 2
$07C    1   BYTE    NSF2 feature flags
                bits 0-3: reserved, must be 0
                bit 4: if set, this NSF may use the IRQ support features
                bit 5: if set, the non-returning INIT playback feature will be used
                bit 6: if set, the PLAY subroutine will not be used
                bit 7: if set, the appended NSFe metadata may contain a mandatory chunk required for playback
$07D    3   BYTES   24-bit length of the NSF program data, allowing metadata to follow the data
```

If a non-zero value appears in $7D-7F, NSFe [metadata](https://www.nesdev.org/wiki/NSF2#Metadata) may be appended to the file immediately following the end of the data.

Non-mandatory metadata is available even in the original [version 1 NSF](https://www.nesdev.org/wiki/NSF) by using these bytes to indicate a data length, but older players will assume that this metadata is part of the program ROM. Since NSF playback is mostly deterministic, it's reasonable to ensure that misinterpreted appended data isn't used by the NSF and won't harm playback. For this reason if the metadata is optional information (e.g. track names), and no other NSF2 features are required, it may be preferable to leave the version as 1.

If the file version is 1, any flags in byte $7C should be ignored.

#### IRQ Support

This bit explicitly allows use of IRQs by the NSF program. It provides its own programmable cycle timed IRQ, but also allows the use of APU IRQs generated by the [DMC](https://www.nesdev.org/wiki/APU_DMC) or [Frame Counter](https://www.nesdev.org/wiki/APU_Frame_Counter).

Using this bit implies a vector overlay provided by the player at $FFFA-$FFFF. The NMI and Reset vectors at $FFFA and $FFFC are reserved for the player implementation (see: [#Non-Returning INIT](https://www.nesdev.org/wiki/NSF2#Non-Returning_INIT)) but the IRQ vector at $FFFE-$FFFF will be provided as RAM. This is an overlay on top of any underlying NSF data, so the NSF program must explicitly write a vector to $FFFE before enabling interrupts.

For convenience, before INIT the host system should initialize the IRQ vector RAM with the starting contents of $FFFE-$FFFF. (Added 2022-12-4)

The first time INIT is called, the IRQ inhibit flag will be set (SEI), and the IRQ timer device will be set to inactive. The NSF program will be responsible for enabling interrupts (CLI). The NSF player will never change the IRQ flag directly, though if used in combination with the non-returning INIT feature the PLAY routine will have an implied SEI via being called from an NMI (see [below](https://www.nesdev.org/wiki/NSF2#Non-Returning_INIT)).

##### IRQ Timer

A cycle counting timer device will be supplied with three readable and writable registers:

```
$401B R/W - Low 8 bits of counter reload.
$401C R/W - High 8 bits of counter reload.
$401D W - Activate with bit 0 set, deactivate with bit 0 clear.
$401D R - Acknowledges IRQ. Bit 7 returns IRQ flag before clearing it. Bit 0 returns active status.
```

If active, every cycle the counter will be decremented. When the counter goes below 0 it will enable its IRQ flag, and be reloaded with the value given at $401B/C.

If inactive it will instead reload the counter on every cycle.

The IRQ line will be asserted whenever the IRQ flag is set as the counter underflows, until it is acknowledged by reading $401D.

Bit 7 read from $401D might be used to distinguish between different IRQ sources, if this is required.

The period of this timer with a reload value of **N** will repeat every **N+1 cycles**. A reload value of 0 means it will repeat every 1 cycle.

The automatic reload allows an IRQ to repeat at a dependable interval of cycles, minimizing jitter.

#### Non-Returning INIT

This bit changes the method of playback to a paradigm where INIT is allowed to run indefinitely, and PLAY will interrupt it as an NMI:

- The INIT routine will be called twice.
- The first call of INIT will be as [NSF](https://www.nesdev.org/wiki/NSF#Initializing_a_tune), but additionally the *Y* register will contain $80. This call must return.
- NMI is be enabled.
- A second call of INIT, with the same 'A' and 'X' as the first call, but *Y* will now contain $81. This call does not have to return.
- PLAY will be called by an NMI wrapper, interrupting the still running INIT function.

The NMI wrapper is implementation-defined, and part of the player. PLAY will not be called directly by the NMI vector, and must end with an RTS, not an RTI.

The NMI wrapper will be responsible for saving and restoring A,X,Y. When PLAY is called, there is an implied SEI by the enclosing NMI, which should be considered if also using the [IRQ feature](https://www.nesdev.org/wiki/NSF2#IRQ_Support). The NMI wrapper should disable and re-enable the NMI signal to prevent re-entry if PLAY runs long.

After PLAY returns, the NMI wrapper may also want to do additional things like check user input or update its UI. An ideal NSF2 player should keep this wrapper as minimal as possible, but for wider compatibility the NSF program should not rely on any specific timing for this.

As with the [IRQ feature](https://www.nesdev.org/wiki/NSF2#IRQ_Support), this also requires a vector memory overlay at $FFFA-FFFF. This replaces any data from the NSF program at that location, and the specific vectors for $FFFA (NMI) and $FFFC (Reset) are reserved to be provided by the player.

The second INIT is allowed to return, in which case the player should fall back to its own infinite loop. (INIT will not be called a third time.)

A Y value other than $80 or $81 can be interpreted as a player that doesn't support this feature, which may be used to create a fallback for compatibility. No existing pre-NSF2 players are known to have used these values for Y on INIT<sup>[[1]](https://www.nesdev.org/wiki/NSF2#cite_note-1)</sup>.

#### Suppressed PLAY

If this bit is set, the PLAY routine will never be called. This is mostly intended for use with the non-returning INIT feature, allowing it to continue uninterrupted.

Hardware player implementations may reserve the need to still execute brief NMI interruptions during non-returning INIT, even if suppressed, to allow its player program to remain responsive to user interaction. Ideally, however, the non-returning INIT should not be interrupted at all if PLAY is disabled.

This bit does not by itself imply NMI-driven PLAY, even though the non-returning INIT does.

#### Metadata

Optional metadata may be appended immediately following the data. It appears at a file offset of the 24-bit data length at $7D-7F (little-endian) plus $80 for the length of the NSF header.

It is identical to the format described at [NSFe](https://www.nesdev.org/wiki/NSFe), but with the following differences:

- There is no 'NSFE' fourCC at the start of the NSF2 metadata. The first byte begins the first contained chunk header.
- Chunks that are already part of the NSF format must not be included. 'INFO', 'DATA', 'BANK' and 'NSF2' chunks should not be used.

The 'RATE' and 'regn' chunks, while partially redundant, may be included to provide additional Dendy region playback information. The fields in the NSF header can supply a backward compatible fallback for this case if the metadata is not parsed.

If bit 7 of header byte $7C is set, parsing the metadata becomes *mandatory*. This means that the appended metadata contains a mandatory chunk, indicated by a fourCC of capital letters, that must be parsed and understood by the player to be able to play back the file.

The mandatory bit is intended for cases where extra information may be needed for correct emulation. Examples:

- A 'VRC7' chunk can be used to substitute VRC7 with the related but not compatible YM2413 chip.
- A chip with embedded sample data could be provided in an appropriate chunk.

This mandatory indication allows future expansion to the format without having to redefine the NSF header.

Metadata should end with an NEND chunk.

#### Players

The following implementations of NSF2 exist:

- [NSFPlay](https://github.com/bbbradsmith/nsfplay/releases) 2.4 beta 9 (2019-3-1)

#### Notes

Though the ideal NSF2 player will not be encumbered by these problems, the are a few suggestions for NSF programs for increased compatibility with potential hardware players that might not be able to provide all features:

- For non-returning INIT use a standard PLAY rate specified in the header. Hardware players may not be able to adjust their NMI timing.
- If using IRQ or non-returning INIT, do not bankswitch $F000. This allows the vector overlay to be applied directly to the NSF data on load instead of requiring an extra decoder.
- Some NSF players already have some IRQ support. Placing the IRQ vector at $FFFE as well as writing to it can be compatible with both NSF1+IRQ and NSF2.
- The older NSF1 had no specification for string encoding. UTF-8 is the standard for NSF2, but for backward compatibility only ASCII should be used for the fields in the header. An NSFe 'auth' chunk can be used to override the header's title/author/copyright with UTF-8 strings.

The vector overlay is not implied by the header version 2, it will only be used if either the IRQ or non-returning INIT features are specified in byte $7C.

#### Reference

- [nes-audio-tests](https://github.com/bbbradsmith/nes-audio-tests) - Test NSF files for NSF2 features
- [nsfe_to_nsf2.py](https://gist.github.com/bbbradsmith/4bc17ae16b10a9be03e80addfbea5009) - Tool for converting NSFe files to NSF + Metadata
- [nsf2_strip.py](https://gist.github.com/bbbradsmith/e225068e750fdb32e59a191a4f6a7e45) - Tool for stripping NSFe metadata from NSF
- [2018 forum discussion](https://forums.nesdev.org/viewtopic.php?f=6&t=17704) - rainwarrior's 2018 NSF2 proposal
- [NSF 2.0 forum discussion](https://forums.nesdev.org/viewtopic.php?f=6&t=7304) - Kevtris' 2010 NSF2 proposal

1. [↑](https://www.nesdev.org/wiki/NSF2#cite_ref-1) [NSF player Y INIT survey](https://forums.nesdev.org/viewtopic.php?p=235576#p235576)

<!-- /item: apu__nsf2 -->

## NSFe

<!-- source: NESdev Wiki:NSFe -->
<!-- item: apu__nsfe -->

**分類:** APU・音源

### 書式

`NSFe`

最終編集: 2023-03-01T00:17:08Z rev 20474。出典: https://www.nesdev.org/wiki/NSFe

### 説明

**NSFe** is the **Extended Nintendo Sound Format** created by Disch and popularized by the [NotSoFatso](https://disch.zophar.net/notsofatso.php) NSF player. It is based on the original [NSF](https://www.nesdev.org/wiki/NSF) file format, but its data is organized differently and is not backward compatible with it.

The primary goal of NSFe was to add easily extensible metadata that the NSF format could not accommodate, such track names and times.

NSFe's chunky metadata has subsequently been incorporated into the [NSF2](https://www.nesdev.org/wiki/NSF2) format.

All integers use a little-endian format.

#### Structure

The NSFe begins with a four byte header, containing the four characters 'NSFE'.

```
offset  # of bytes   Function
----------------------------
$0000   4   FOURCC   'N','S','F','E' (header)
```

After the header, a series of chunks will appear.

UTF-8 encoding is recommended for all strings used by this format.

#### Chunks

All chunks have the same primary structure:

```
offset  # of bytes   Function
----------------------------
$0000   4   DWORD    Length of chunk data (n). Does not include the chunk's 8 byte header.
$0004   4   FOURCC   Four character chunk ID.
$0008   n   ----     Chunk data of specified length.
```

There are three chunks that are required for a well formed NSFe:

- 'INFO' - Similar to an NSF header, must appear before 'DATA' chunk.
- 'DATA' - Raw ROM data.
- 'NEND' - Last NSFe chunk in file.

Note the 'INFO' chunk must precede the 'DATA' chunk, and the 'NEND' chunk marks the end of the file; no further chunks should be read past 'NEND'.

If the first byte of a chunk's FourCC ID is a capital letter (i.e. 'A' to 'Z'), it indicates that this chunk is mandatory, and if the NSFe player cannot read this type of chunk it should not attempt to play the file. All other chunks are considered optional, and may be skipped by the NSFe player if necessary.

The NSFe format does not have a version number. Future revisions of the format, if necessary, can be accomplished with new mandatory chunk types.

##### INFO

This required chunk describes the music data contained. This is similar to the NSF header.

```
offset  # of bytes   Function
----------------------------
$0000   2   WORD    (lo, hi) load address of data ($8000-FFFF)
$0002   2   WORD    (lo, hi) init address of data ($8000-FFFF)
$0004   2   WORD    (lo, hi) play address of data ($8000-FFFF)
$0006   1   BYTE    PAL/NTSC bits
                bit 0: if clear, this is an NTSC tune
                bit 0: if set, this is a PAL tune
                bit 1: if set, this is a dual PAL/NTSC tune
                bits 2-7: not used. they *must* be 0
$0007   1   BYTE    Extra Sound Chip Support
                bit 0: if set, this song uses VRC6 audio
                bit 1: if set, this song uses VRC7 audio
                bit 2: if set, this song uses FDS audio
                bit 3: if set, this song uses MMC5 audio
                bit 4: if set, this song uses Namco 163 audio
                bit 5: if set, this song uses Sunsoft 5B audio
                bit 6: if set, this song uses VT02+ audio
                bit 7: future expansion: *must* be 0
$0008   1   BYTE    Total songs   (1=1 song, 2=2 songs, etc)
$0009   1   BYTE    Starting song (0=1st song, 1=2nd song, etc)
```

Note the following differences from NSF:

- Title, author, and copyright information is not mandatory. See the 'auth' chunk for details.
- If bankswitching is required, it is specified in a subsequent 'BANK' chunk.
- The play routine will be called at the NMI rate for the specified system (NTSC or PAL) unless a 'RATE' chunk is used.
- The first song in the NSFe is 0, unlike NSF which begins with 1.

This chunk must be at least 9 bytes long. If starting song is missing, 0 may be assumed. Any extra data in this chunk may be ignored.

This chunk may not be used in [NSF2](https://www.nesdev.org/wiki/NSF2) metadata.

##### DATA

This chunk contains the raw ROM data. It will be placed at the load address specified by the 'INFO' chunk, unless bankswitched (the same as in NSF). There is no minimum length for this chunk, but data past 1MB is unusable due to the bank switching mechanisms of the NSF mapper.

This chunk may not be used in [NSF2](https://www.nesdev.org/wiki/NSF2) metadata.

##### NEND

This chunk may be any length, but any contained data may be ignored. Typically it will have 0 length.

Any data following the 'NEND' chunk will be ignored.

##### BANK

If the bank chunk is present, this NSFe should use bankswitching, and it contains 8 bytes specifying the 8 banks to initialize with. See [NSF](https://www.nesdev.org/wiki/NSF) for bankswitching details.

If this chunk is less than 8 bytes, presume 0 for the missing bytes. If longer, ignore the extra bytes.

This chunk may not be used in [NSF2](https://www.nesdev.org/wiki/NSF2) metadata.

##### RATE

```
offset  # of bytes   Function
----------------------------
$0000   2   WORD    (lo, hi) Play speed, in 1/1000000th sec ticks, NTSC
$0002   2   WORD    (lo, hi) Play speed, in 1/1000000th sec ticks, PAL (Optional)
$0004   2   WORD    (lo, hi) Play speed, in 1/1000000th sec ticks, Dendy (Optional)
```

This chunk has 4 bytes. If present, the NSFe should use a custom rate for calling the PLAY routine. See equivalent in [NSF](https://www.nesdev.org/wiki/NSF) header at $06E and $078.

If the NSFe uses the default video refresh rates for PLAY, this chunk should be omitted for compatibility with older players.

If the Dendy speed is omitted, any Dendy playback should use the PAL speed. (If the PAL speed is omitted, its default rate should be used.) Use with the **[regn](https://www.nesdev.org/wiki/NSFe#regn)** chunk to enable Dendy playback.

(Added 2018-1-2)

##### NSF2

A 1 byte chunk containing the equivalent of the [NSF2](https://www.nesdev.org/wiki/NSF2) flags byte from its header at offset $7C. This permits the use of NSF2 features from an NSFe file.

This chunk may not be used in [NSF2](https://www.nesdev.org/wiki/NSF2) metadata.

(Added 2019-3-2)

##### VRC7

The first byte designates a variant device replacing the VRC7 at the same register addresses.

- 0 = VRC7
- 1 = YM2413

The next 128 or 152 bytes are optional, and contain a replacement patch set for the device. The first 8 bytes of this patch set are expected to be zero, since on the VRC7 patch 0 is custom-only. The larger 152-byte version of the patch set may additionally customize the rhythm mode instruments of YM2413 (not accessible on VRC7).

If a replacement patch set is not contained in this chunk, an appropriate default patch set should be used for the selected device.

(Added 2019-3-12)

##### plst

This optional chunk specifies the order in which to play tracks. Each byte specifies a track from the NSFe (note that the first track in the NSFe is track 0).

The length of the playlist is specified by the length of this chunk. It is not required to play all tracks, and they may be duplicated.

A player should normally stop when the playlist is finished. It may be useful to allow the user to turn off the playlist and select tracks from the NSFe manually.

##### psfx

This optional chunk contains a tracks which are "sound effects" rather than music. Each byte specifies a track from the NSFe (note that the first track in the NSFe is track 0).

The length of this list is specified by the length of this chunk. Duplicate tracks may appear.

A player implementation may treat this as an optional alternate playlist for sound effects, like the 'plst' chunk above, where the 'plst' is the music only playlist, and 'psfx' is the sound effects playlist. It can also be treated as adding a "sound effect" flag to every listed track. (As a result, the user could be given the option not to listen to sound effects.)

(Added 2018-8-25)

##### time

This optional chunk contains a list of 4 byte signed integers. Each integer represents the length in milliseconds for the corresponding NSFe track. Note this is unrelated to the 'plst' chunk; the times are for the tracks in the NSFe, not the tracks int he playlist. When the track has played for the specified time, it should begin fading out. A time of 0 is valid, and should begin fadeout immediately. A time of less than 0 represents the "default" time, which should be handled accordingly by the player.

This chunk should come after the 'INFO' chunk, so that the number of tracks is already known.

If this chunk is not long enough to specify all tracks in the NSF, a default time should be assumed for these tracks. Any extra data should be ignored.

##### fade

This optional chunk contains a list of 4 byte signed integers. It is like the 'time' chunk, but instead specifies a fadeout length in milliseconds for each track. A fade time of 0 means the track should immediately end rather than fading out. A fade time of less than 0 represents the default fade time.

This chunk should come after the 'INFO' chunk, so that the number of tracks is already known.

If this chunk is not long enough to specify all tracks in the NSF, a default time should be assumed for these tracks. Any extra data should be ignored.

##### tlbl

This optional chunk contains names for each track (tlbl = track label). This contains a series of null-terminated strings, in track order. (Like 'time' and 'fade', this is not related to the 'plst' chunk's playlist.)

This chunk should come after the 'INFO' chunk, so that the number of tracks is already known.

If there are not enough strings for every track, subsequent tracks should receive a default label (or no label) according to the player. Extra strings can be ignored.

##### taut

This optional chunk contains an author name for each track (taut = track author), useful if several composers contributed to this NSF. This contains a series of null-terminated strings, in track order. (Not related to 'plst' order.)

This chunk should come after the 'INFO' chunk, so that the number of tracks is already known.

If there are not enough strings for every track, subsequent tracks should receive an empty author. Extra strings can be ignored.

(Added 2018-8-25)

##### auth

This optional chunk contains four null-terminated strings describing in order:

1. Game title
2. Artist
3. Copyright
4. Ripper

If not all strings are present, a default string (typically "<?>") can be assumed by the player.

##### text

This optional chunk contains a single null-terminated string of any length. This may include a description of the contents, or any message from the author.

Newlines may either be CR+LF or LF, as commonly found in text files.

(Added 2012-12-16)

##### mixe

```
offset  # of bytes   Function
----------------------------
$0000   1   BYTE    Specify output device (see below).
$0001   2   WORD    Signed 16-bit integer specifying millibels (1/100 dB) comparison with APU square volume
```

This optional chunk contains a list of output devices, and mixing information for each of them.

The comparison specifies relatively how loud a square wave played on the device at maximum volume (or other suitable waveform) compared to one at the same frequency from the built-in APU square channel. Any omitted device should instead use a default mix.

The primary use of this is for [N163](https://www.nesdev.org/wiki/Namco_163_audio) games, which mix the expansion audio at different levels on a per-game basis. For other expansion audio there is no evidence of variation on that basis, so this chunk should not be used if the default mix is appropriate for the rip.

The secondary use is for homebrew music, especially multi-chip NSF, where the user may wish to be specific about the mix. For this reason all expansions are accessible here.

Device byte values:

- 0 - APU Squares - Default: 0
- 1 - APU Triangle / Noise / DPCM - Comparison: Triangle - Default: -20
- 2 - VRC6 - Default: 0
- 3 - VRC7 - Comparison: Pseudo-square - Default: 1100
- 4 - FDS - Default: 700
- 5 - MMC5 - Default: 0
- 6 - N163 - Comparison: 1-Channel mode - Default: 1100 or 1900
- 7 - Sunsoft 5B - Comparison: Volume 12 ($C) - Default: -130

Reference test ROMs: <https://github.com/bbbradsmith/nes-audio-tests>

Reference test results: [Forum: Audio levels survey, expansion audio etc.](https://forums.nesdev.org/viewtopic.php?f=2&t=17741)

These comparisons should be done at a matched frequency, close to A440Hz, using a single channel at its maximum volume, playing a square wave if possible. Level comparisons, particularly for non-square waves, are based on RMS amplitude.

- Device 1 (APU triangle / noise / DPCM) uses a triangle instead of a square wave because the nonlinear mix and lack of triangle phase control makes it the most deterministic available volume. For this comparison, noise is silenced and $4011 is set to 0.
- Device 3 (VRC7) uses a "pseudo square" FM instrument with the modulator at a 2:1 ratio and 50% modulation strength with full feedback (instrument data: $22, $21, $20, $07, $F0, $F0, $0F, $0F).
- Device 6 (N163) is compared in 1-channel mode.
- Device 7 (5B) is compared using only volume 12 ($C) due to nonlinearity of its internal amplifier at higher volumes.

All values are relative to the APU squares at their default volume. If you set a different volume for device 0, other devices are still relative to the default volume, not the new one.

(Added 2018-8-6)

##### regn

```
offset  # of bytes   Function
----------------------------
$0000   1   BYTE    Bitfield of supported regions.
                bit 0: NTSC
                bit 1: PAL
                bit 2: Dendy
                bit 3-7: Reserved (always clear)
$0001   1   BYTE    Specifies preferred region if multiple regions are supported. (Optional)
                0 - NTSC
                1 - PAL
                2 - Dendy
```

This chunk adds support for the Dendy region, and the ability to specify which region is preferred (for players that can support multiple regions). This chunk should appear after the INFO chunk, and overrides its region data (byte 6).

If this chunk is present, and Dendy region is chosen by the player, the X register should be set to 2 for the INIT call. If otherwise unspecified, Dendy playback will use the PAL rate (see [RATE](https://www.nesdev.org/wiki/NSFe#RATE) chunk above).

(Added 2018-8-21)

#### Players

- [Audio Overload](https://www.bannister.org/software/ao.htm) - Multi format player. Windows, Mac Linux.
- [Game Emu Player](http://foobar2000.org/components/view/foo_gep) - Multi format player. Foobar2000 plugin.
- [Cog](https://cogx.org/) - Multi format player. Macintosh.
- [VLC Player](https://www.videolan.org/vlc/) - Multi format video and music player. Windows, Mac, Linux, Android, iOS.
- [NSFPlay](https://bbbradsmith.github.io/nsfplay/) - NSF/NSFe player. Windows, Winamp plugin.
- [Mesen](https://www.mesen.ca/) - NES emulator, but can play NSF/NSFe files. Windows, Mac, Linux.
- [NotSoFatso](https://disch.zophar.net/notsofatso.php) - The original NSFe player. Winamp plugin.

#### References

- [NSFe specification by Disch, revision 2. (9/3/2003)](https://web.archive.org/web/20070317084821/http://slickproductions.org/docs/NSF/nsfespec.txt)
- [NSFe Archive](https://disch.zophar.net/nsfe.php) - a collection of NSFe files by Disch.

<!-- /item: apu__nsfe -->

## Namco 163 audio

<!-- source: NESdev Wiki:Namco 163 audio -->
<!-- item: apu__namco-163-audio -->

**分類:** APU・音源

### 書式

`Namco 163 audio`

最終編集: 2026-01-11T07:51:00Z rev 23403。出典: https://www.nesdev.org/wiki/Namco_163_audio

### 説明

The [Namco 163](https://www.nesdev.org/wiki/INES_Mapper_019) offers up to 8 additional sound channels that play wavetable samples while the [175 and 340](https://www.nesdev.org/wiki/INES_Mapper_210) do not. Each waveform can be of a configurable length, and each channel has linear volume control. It has $80 bytes of sound RAM shared by channel registers and wavetable samples; at least $40 bytes are dedicated to samples, with more available if not all channels are used.

The chip is unable to clock every channel at once, so it cycles though channels, updating one every 15 CPU cycles. Because of this, the chip allows the game to configure the number of enabled channels. When fewer channels are enabled, the channels are clocked more often, allowing for higher tones with longer, more detailed waveforms. When more channels are enabled, clocking slows down since each channel has to wait its turn, resulting in lower tones and a high-pitched whining noise at the switching frequency. Most games using this IC used only 4 channels.

#### Registers

##### Sound Enable ($E000-E7FF)

```
7  bit  0
---- ----
.SPP PPPP
 ||| ||||
 |++-++++- Select 8KB page of PRG-ROM at $8000-$9FFF
 +-------- Disables sound if set.
```

Sound is enabled on the 163 by writing a clear bit 6 to this register (0 is sufficient).

##### Address Port ($F800-$FFFF)

```
7  bit  0   (write only)
---- ----
IAAA AAAA
|||| ||||
|+++-++++- Address
+--------- Auto-increment
```

Writing to this register sets the internal address to write to or read from. If the 'I' bit is set, the address will increment on writes and reads to the Data Port ($4800). Despite previous statements, it does **not** wrap, instead stopping at $7F. <sup>[[1]](https://www.nesdev.org/wiki/Namco_163_audio#cite_note-1)</sup>

##### Data Port ($4800-$4FFF)

```
7  bit  0   (read / write)
---- ----
DDDD DDDD
|||| ||||
++++-++++- Data
```

This Port accesses the 163's internal $80 bytes of sound RAM. Which of the $80 bytes is determined by the Address register ($F800). When read, the appropriate byte is returned. When written, the appropriate byte is stored.

**Caution:** Do not read from sound RAM while auto-increment is enabled and [DMC](https://www.nesdev.org/wiki/APU_DMC) is playing. Otherwise, you are likely to miss bytes because of the [DMA multiple-read bug](https://www.nesdev.org/wiki/DMA#Register_conflicts). Writing with auto-increment while DMC is playing behaves as expected.

This RAM is used primarily for wavetables. The sound channel control registers are also set by writing to certain addresses in sound RAM:

###### Sound RAM $78 - Low Frequency

```
7  bit  0
---------
FFFF FFFF
|||| ||||
++++-++++- Low 8 bits of Frequency
```

###### Sound RAM $79 - Low Phase

```
7  bit  0
---------
PPPP PPPP
|||| ||||
++++-++++- Low 8 bits of Phase
```

###### Sound RAM $7A - Mid Frequency

```
7  bit  0
---------
FFFF FFFF
|||| ||||
++++-++++- Middle 8 bits of Frequency
```

###### Sound RAM $7B - Mid Phase

```
7  bit  0
---------
PPPP PPPP
|||| ||||
++++-++++- Middle 8 bits of Phase
```

###### Sound RAM $7C - High Frequency and Wave Length

```
7  bit  0
---------
LLLL LLFF
|||| ||||
|||| ||++- High 2 bits of Frequency
++++-++--- Length of waveform ((64-L)*4 4-bit samples)
```

Equivalently, the waveform length = `256 - %LLLLLL00` samples.

The Namco 129 was never released with a game that used audio. However, on the Namco 129 this register instead only encodes length, supporting any length of waveform and not only multiple of 4 samples. In exchange, the high 2 bits of frequency can't be configured and are effectively always 0.

###### Sound RAM $7D - High Phase

```
7  bit  0
---------
PPPP PPPP
|||| ||||
++++-++++- High 8 bits of Phase
```

The high byte of the 24-bit phase value directly determines the current sample position of the channel. Every time a channel is updated, the 18-bit frequency value is added to the 24-bit phase accumulator, which is stored in these three registers.

The phase registers may be written to immediately set the phase of the wave. It is good practice to set the frequency to 0 before doing so.

###### Sound RAM $7E - Wave Address

```
7  bit  0
---------
AAAA AAAA
|||| ||||
++++-++++- Address of waveform (in 4-bit samples)
```

###### Sound RAM $7F - Volume

```
7  bit  0
---------
.CCC VVVV
 ||| ||||
 ||| ++++- Linear Volume
 +++------ Enabled Channels (1+C)
```

Note 'C' is available on register $7F ONLY. Those bits have no effect in other registers.

- When C=0, only channel 8 enabled
- When C=1, channels 8 and 7 enabled
- When C=2, channels 8, 7, 6 enabled
- etc...

###### Other Channels

Above Sound RAM register descriptions ($78-$7F) are for the 8th channel. The other 7 channels are accessed via the same pattern, but each 8 bytes before the last:

```
Channel 8:  $78-$7F
Channel 7:  $70-$77
Channel 6:  $68-$6F
Channel 5:  $60-$67
Channel 4:  $58-$5F
Channel 3:  $50-$57
Channel 2:  $48-$4F
Channel 1:  $40-$47
```

Again note that the 'C' bits in the final register is only available at address $7F.

When channels are disabled, their registers are unused, and can be used for waveform data instead.

#### Waveform

Each enabled channel cycles through its waveform at a rate determined by the 18-bit frequency value 'F'. Each step in the waveform is 4-bits wide, and the number of steps is determined by the 'L' bits ((64-L)*4). Two samples are stored to a byte, which is little-endian (unlike the Game Boy's wavetable channel).

The 'A' bits dictate where in the internal sound RAM the waveform starts. 'A' is the address in 4-bit samples, therefore a value of $02 would be the low 4 bits of address $01. A value of $03 would be the high 4 bits of address $01.

For a visual example, assume you have the following sound RAM:

```
$00:    00 00 00 A8 DC EE FF FF EF DE AC 58 23 11 00 00
$10:    10 21 53 00 00 00 00 00 00 00 00 00 00 00 00 00
```

And assume a channel has an 'A' value of $06, and an 'L' value of $38. That channel's waveform would be a sine wave, looking like the following:

```
F -       *****
E -     **     **
D -    *         *
C -   *           *
B -
A -  *             *
9 - 
8 - *               *
7 - 
6 -
5 -                  *             *
4 -
3 -                   *           *
2 -                    *         *
1 -                     **     **
0 -                       *****
```

#### Channel Update

Namco's 163 does not internally mix its channels. Instead, each channel is output one at a time. It takes exactly 15 CPU cycles to update and output one channel. When multiple channels are used it will cycle between them. With 6 or fewer channels, the time to update all channels is a rate faster than any audible frequency, and the difference between this serial output and mixing cannot be heard, but for 8 channels it creates a very loud and apparent noise at the update rate. For a Famicom through RF output, this noise is attenuated during demodulation (which performs a lowpass filter), but through A/V output to a TV that does not filter high frequencies, it can be very unpleasant. Only two games used all 8 channels: *King of Kings* and *Erika to Satoru no Yume Bouken*.

| Channels Enabled | Update Rate (NTSC) | Update Rate (PAL) |
|---|---|---|
| 1 | 119.318 kHz | 110.840 kHz |
| 2 | 59.659 kHz | 55.420 kHz |
| 3 | 39.773 kHz | 36.947 kHz |
| 4 | 29.830 kHz | 27.710 kHz |
| 5 | 23.864 kHz | 22.168 kHz |
| 6 | 19.886 kHz | 18.473 kHz |
| 7 | 17.045 kHz | 15.834 kHz |
| 8 | 14.915 kHz | 13.855 kHz |

The following is a speculative version of a single channel update, occurring every 15 CPU cycles:

```
* w[$80] = the 163's internal memory
* sample(x) = (w[x/2] >> ((x&1)*4)) & $0F
* phase = (w[$7D] << 16) + (w[$7B] << 8) + w[$79]
* freq = ((w[$7C] & $03) << 16) + (w[$7A] << 8) + w[$78]
* length = 256 - (w[$7C] & $FC)
* offset = w[$7E]
* volume = w[$7F] & $0F
```

```
phase = (phase + freq) % (length << 16)
output = (sample(((phase >> 16) + offset) & $FF) - 8) * volume
```

The ***output*** will be held until the next channel update. The 24-bit *phase* value will be stored back into *w*[$7D/$7B/$79].

The sample value is biased by -8, meaning that a waveform value of 8 represents the centre voltage. This means that volume changes have no effect on a sample of 8, will tend negative if <8 and positive if >8.

#### Frequency

The wave position is driven by the high 8 bits of a 24-bit accumulator. Every 15 CPU clocks, one channel will add its 18-bit frequency to the accumulator. Because only one channel is updated per tick, the output frequency is thus divided by the number of channels enabled.

```
f = wave frequency
l = wave length
c = number of channels
p = 18-bit frequency value
n = CPU clock rate (≈1789773 Hz)

f = (n * p) / (15 * 65536 * l * c)
```

#### Mixing

The relative volume of the IC varies from game to game, unfortunately. The following samples have been recorded using various test programs.

| Difference between loudest APU square and loudest N163 square in 1-channel mode (dB) |  |  |  |
|---|---|---|---|
| Game | [NewRisingSun](http://forums.nesdev.org/viewtopic.php?f=2&t=16910#p222765) | [jrlepage](http://forums.nesdev.org/viewtopic.php?f=2&t=16910&start=30#p222880) | [Rainwarrior](http://forums.nesdev.org/viewtopic.php?f=2&t=16910&start=15#p222873) |
| Final Lap | 12.7 | 11.2 |  |
| Sangokushi II: Haou no Tairiku | 12.9 |  |  |
| Megami Tensei II | 13.0 | 11.9 |  |
| Rolling Thunder | 16.9 | 16.0 | 16.9 |
| King of Kings | 18.0 | 17.3 |  |
| Mappy Kids | 18.6 |  |  |
| Erika to Satoru no Yume Bouken | 18.8 |  | 18.9 |
| Youkai Douchuu-ki | 18.9 |  |  |
| Sangokushi: Chuugen no Hasha | 19.5 |  |  |

Based on these measurements, the following submappers were allocated:

| [INES Mapper 019 submapper table](https://www.nesdev.org/wiki/INES_Mapper_019/Submapper_table) |  |  |
|---|---|---|
| Submapper # | Meaning | Note |
| 0 | Default | Expansion sound volume unspecified |
| *1* | *Deprecated* | Internal 128b RAM is battery backed, no external PRG-RAM is present. No expansion sound. (Equivalent to submapper 2 with 0 in PRG-NVRAM field.) |
| 2 | No expansion sound |  |
| 3 | N163 expansion sound: **11.0-13.0 dB** louder than NES APU |  |
| 4 | N163 expansion sound: **16.0-17.0 dB** louder than NES APU |  |
| 5 | N163 expansion sound: **18.0-19.5 dB** louder than NES APU |  |

Because the high frequency generated by the channel cycling can be unpleasant, and emulation of high frequency audio can be difficult, it is often preferred to simply sum the channel outputs, and divide the output volume by the number of active channels. For 6 channels or more, where the switching frequency crosses the threshold of audibility, this approximation will become slightly too loud as it fails to compensate for the transferred energy.

#### References

- [Namcot 163 family pinout](https://www.nesdev.org/wiki/Namcot_163_family_pinout) - diagram of the chip
- [Namcot 106 Mapper Information](http://nesdev.org/namco106.txt) by Goroh, ZW4, nori
- [NES Music Format Spec](http://kevtris.org/nes/nsfspec.txt) by Kevin Horton, N106 info by Mamiya

1. [↑](https://www.nesdev.org/wiki/Namco_163_audio#cite_ref-1) <https://forums.nesdev.org/viewtopic.php?p=294940#p294940>

<!-- /item: apu__namco-163-audio -->

## Nerdtracker player in NESASM

<!-- source: NESdev Wiki:Nerdtracker player in NESASM -->
<!-- item: apu__nerdtracker-player-in-nesasm -->

**分類:** APU・音源

### 書式

`Nerdtracker player in NESASM`

最終編集: 2009-06-13T04:22:03Z rev 9127。出典: https://www.nesdev.org/wiki/Nerdtracker_player_in_NESASM

### 説明

```
   .inesprg 2
   .ineschr 0
   .inesmir 0
   .inesmap 0

   .bank 1
   .org $FFFA
   .dw nmi
   .dw reset
   .dw irq

init = $8083
play = $8080
load = $8000

   .bank 0

   .org $8000
   .incbin "song.nsf"

reset:

    lda #0 ; song 0
    ldx #0 ; NTSC speed
    jsr init

   lda #%10000000 
   sta $2000 ; <- enable play after init

loop:
   jmp loop

nmi:
    jsr play
irq:
    rti 
```

<!-- /item: apu__nerdtracker-player-in-nesasm -->

## Nerdy Nights sound

<!-- source: NESdev Wiki:Nerdy Nights sound -->
<!-- item: apu__nerdy-nights-sound -->

**分類:** APU・音源

### 書式

`Nerdy Nights sound`

最終編集: 2023-08-24T20:11:41Z rev 21270。出典: https://www.nesdev.org/wiki/Nerdy_Nights_sound

### 説明

- [Nerdy Nights: APU overview](https://www.nesdev.org/wiki/Nerdy_Nights:_APU_overview)
- [Nerdy Nights: Square 1](https://www.nesdev.org/wiki/Nerdy_Nights:_Square_1)
- [Nerdy Nights: Square 2](https://www.nesdev.org/w/index.php?title=Nerdy_Nights:_Square_2&action=edit&redlink=1)
- [Nerdy Nights: Triangle](https://www.nesdev.org/w/index.php?title=Nerdy_Nights:_Triangle&action=edit&redlink=1)

#### References

- Original version starts at [Nerdy Nights Sound: Part 1](https://nerdy-nights.nes.science/#audio_tutorial) by MetalSlime ([Original link, now broken](http://www.nintendoage.com/forum/messageview.cfm?catid=22&threadid=22484))

#### External links

Future sections to be wikified:

1. [Square 2 and Triangle](http://nintendoage.com/forum/messageview.cfm?catid=22&threadid=22610)
2. [Periods and Lookup Tables](http://nintendoage.com/forum/messageview.cfm?catid=22&threadid=22776)
3. [Starting our sound engine](http://nintendoage.com/forum/messageview.cfm?catid=22&threadid=23024)
4. [Sound data, pointers, and tables](http://www.nintendoage.com/forum/messageview.cfm?catid=22&threadid=23452)
5. [Timing](http://www.nintendoage.com/forum/messageview.cfm?catid=22&threadid=24885)
6. [Envelopes](http://nintendoage.com/forum/messageview.cfm?catid=22&threadid=25253)
7. [Opcodes and looping](http://nintendoage.com/forum/messageview.cfm?catid=22&threadid=25583)
8. [Finite looping, key changes, and chord progressions](http://nintendoage.com/forum/messageview.cfm?catid=22&threadid=26247)
9. [Noise, simple drums](http://nintendoage.com/forum/messageview.cfm?catid=22&threadid=27943)
10. Sound effects (not yet written)

<!-- /item: apu__nerdy-nights-sound -->

## Nerdy Nights: APU overview

<!-- source: NESdev Wiki:Nerdy Nights: APU overview -->
<!-- item: apu__nerdy-nights-apu-overview -->

**分類:** APU・音源

### 書式

`Nerdy Nights: APU overview`

最終編集: 2012-08-20T17:08:55Z rev 9131。出典: https://www.nesdev.org/wiki/Nerdy_Nights:_APU_overview

### 説明

Music and sound effects on the NES are generated by the [APU](https://www.nesdev.org/wiki/APU) (Audio Processing Unit), the sound chip inside the CPU. The CPU "talks" to the APU through a series of I/O ports, much like it does with the PPU and joypads.

- [PPU](https://www.nesdev.org/wiki/PPU_registers): $2000-$2007
- [Joypads](https://www.nesdev.org/wiki/Standard_controller): $4016-$4017
- APU: $4000-$4015, $4017

#### Channels

The APU has 5 channels: Square 1, Square 2, Triangle, Noise and DMC. The first four play waves and are used in just about every game. The DMC channel plays samples (pre-recorded sounds) and is used less often.

##### Square

The [square channels](https://www.nesdev.org/wiki/APU_Pulse) produce square waveforms. A square wave is named for its shape. It looks like this:

```
+-----------+
|           |
|           |
|           |
|           |
| . . . . . | . . . . . |
            |           |
            |           |
            |           |
            |           |
            +-----------+
```

As you can see the wave transitions instantaneously from its high point to its low point (where the lines are vertical). This gives it a hollow sound like a woodwind or an electric guitar.

##### Triangle

The [triangle channel](https://www.nesdev.org/wiki/APU_Triangle) produces triangle waveforms. A triangle wave is also named for its shape. It looks like this:

```
    /\
   /  \
  /    \
 /      \
/ . . . .\ . . . ./
          \      /
           \    /
            \  /
             \/
```

The sound of a triangle wave is smoother and less harsh than a square wave. On the NES, the triangle channel is often used for bass lines (in low octaves) or a flute (in high octaves). It can also be used for drums.

##### Noise

The [noise channel](https://www.nesdev.org/wiki/APU_Noise) has a random generator, which makes the waves it produces sound like.. noise. This channel is generally used for percussion and explosion sounds.

##### DMC

The [delta modulation channel](https://www.nesdev.org/wiki/APU_DMC) plays samples, which are pre-recorded sounds. It is often used to play voice recordings ("Blades of Steel") and percussion samples. Samples take up a lot of ROM space, so not many games make use of the DMC channel.

#### Enabling channels

Before you can use the channels to produce sounds, you need to enable them. Channels are toggled on and off via port $4015:

```
7654 3210  APUFLAGS ($4015)
   | ||||
   | |||+- Square 1 (0: disable; 1: enable)
   | ||+-- Square 2
   | |+--- Triangle
   | +---- Noise
   +------ DMC
```

Here are some code examples using $4015 to enable and disable channels:

```
  lda #%00000001
  sta $4015 ;enable Square 1 channel, disable others

  lda #%00010110
  sta $4015 ;enable Square 2, Triangle and DMC channels.  Disable Square 1 and Noise.

  lda #$00
  sta $4015 ;disable all channels

  lda #$0F
  sta $4015 ;enable Square 1, Square 2, Triangle and Noise channels.  Disable DMC.
            ;this is the most common usage.
```

Try opening up some of your favorite games in FCEUXD SP and set a breakpoint on writes to $4015. Take a look at what values are getting written there. If you don't know how to do this, follow these steps:

1. Open FCEUXD SP
2. Load a ROM
3. Open up the Debugger by pressing F1 or going to Tools->Debugger
4. In the top right corner of the debugger, under "BreakPoints", click the "Add..." button
5. Type "4015" in the first box after "Address:"
6. Check the checkbox next to "Write"
7. Set "Memory" to "CPU Mem"
8. Leave "Condition" and "Name" blank and click "OK"

Now FCEUX will pause emulation and snap the debugger anytime your game makes a write (usually via STA) to $4015. The debugger will tell you the contents of the registers at that moment, so you can check what value will be written to $4015. Some games will write to $4015 every frame, and some only do so once at startup. Try resetting the game if your debugger isn't snapping.

What values are being written to $4015? Can you tell what channels your game is using?

<!-- /item: apu__nerdy-nights-apu-overview -->

## Nerdy Nights: Square 1

<!-- source: NESdev Wiki:Nerdy Nights: Square 1 -->
<!-- item: apu__nerdy-nights-square-1 -->

**分類:** APU・音源

### 書式

`Nerdy Nights: Square 1`

最終編集: 2012-05-28T15:23:43Z rev 9133。出典: https://www.nesdev.org/wiki/Nerdy_Nights:_Square_1

### 説明

#### Square 1 Channel

Let's make a beep. This week we'll learn how to produce a sound on the Square 1 channel. The Square channels are everybody's favorites because you can control the volume and tone and perform sweeps on them. You can produce a lot of interesting effects using the Squares.

Square 1 is controlled via ports $4000-$4003. The first port, $4000, controls the duty cycle (ie, tone) and volume for the channel. It looks like this:

```
7654 3210  SQ1_ENV ($4000)
|||| ||||
|||| ++++- Volume
|||+------ Saw Envelope Disable (0: use internal counter for volume; 1: use Volume for volume)
||+------- Length Counter Disable (0: use Length Counter; 1: disable Length Counter)
++-------- Duty Cycle
```

For our purposes, we will focus on Volume and Duty Cycle. We will set Saw Envelope Disable and Length Counter Disable to 1 and then forget about them. If we leave Saw Envelopes on, the volume of the channel will be controlled by an internal counter. If we turn them off, WE have control of the volume. If WE have control, we can code our own envelopes (much more versatile). Same thing with the Length Counter. If we disable it, we have more control over note lengths. If that didn't make sense, don't worry. It will become clearer later. For now we're just going to disable and forget about them.

Volume controls the channel's volume. It's 4 bits long so it can have a value from 0-F. A volume of 0 silences the channel. 1 is very quiet and F is loud.

Duty Cycle controls the tone of the Square channel. It's 2 bits long, so there are four possible values:

- 00 = a weak, grainy tone. Think of the engine sounds in RC Pro-Am. (12.5% Duty)
- 01 = a solid mid-strength tone. (25% Duty)
- 10 = a strong, full tone, like a clarinet or a lead guitar (50% Duty)
- 11 = sounds a lot like 01 (25% Duty negated)

The best way to know the difference in sound is to listen yourself. I recommend downloading FamiTracker and playing with the different Duty settings in the Instrument Editor.

For those interested, Duty Cycle actually refers to the percentage of time that the wave is in "up" position vs. "down" position. Here are some pictures:

[diagram missing]

Don't sweat it if graphs and waves aren't your thing. Use your ears instead.

Here's a code snippet that sets the Duty and Volume for the Square 1 channel:

```
   lda #%10111111; Duty 10 (50%), volume F (max!)
   sta $4000
```

$4001 controls sweeps for Square 1. We'll skip them for now.

##### Setting the note

$4002 and $4003 control the period of the wave, or in other words what note you hear (A, C#, G, etc). Periods are 11-bits long. $4002 holds the low 8-bits and $4003 holds the high 3-bits of the period. We'll get into more detail in a future tutorial, but for now just know that changing the values written to these ports will change the note that is played.

```
7654 3210  SQ1_LO ($4002)
|||| ||||
++++-++++- Low 8-bits of period

7654 3210  SQ1_HI ($4003)
|||| ||||
|||| |+++- High 3-bits of period
++++-+---- Length Counter
```

The Length Counter, if enabled, controls how long the note is played. We disabled it up in the $4000 section, so we can forget about it for now.

Here is some code that will produce an eternal beep on the Square 1 channel:

```
   lda #%00000001
   sta $4015 ;enable square 1

   lda #%10111111 ;Duty 10, Volume F
   sta $4000

   lda #$C9    ;0C9 is a C# in NTSC mode
   sta $4002
   lda #$00
   sta $4003
   
```

##### Putting it all together

Download and unzip the [square1.zip](http://tummaigames.com/square1.zip) sample files. All the code above is in the square1.asm file. Make sure square1.asm and square1.bat are all in the same folder as NESASM3, then double click square1.bat. That will run NESASM3 and should produce the square1.nes file. Run that NES file in FCEUXD SP to listen to your beep! Edit square1.asm to change the Volume (0 to F), or to change the Duty Cycle for the square wave. Try changing the period to produce different notes.

<!-- /item: apu__nerdy-nights-square-1 -->

## Sunsoft 5B audio

<!-- source: NESdev Wiki:Sunsoft 5B audio -->
<!-- item: apu__sunsoft-5b-audio -->

**分類:** APU・音源

### 書式

`Sunsoft 5B audio`

最終編集: 2026-08-29T18:24:52Z rev 24170。出典: https://www.nesdev.org/wiki/Sunsoft_5B_audio

### 説明

The **Sunsoft 5B** is a superset of the [Sunsoft FME-7](https://www.nesdev.org/wiki/Sunsoft_FME-7). The IC is very close to FME-7, noticeably includes an extra audio. This audio hardware was only used in one game, **[Gimmick!](https://nescartdb.com/profile/view/2695/gimmick)**. Because this game did not use many features of the chip (e.g. noise, envelope), its features are often only partially implemented by emulators.

The audio hardware is a type of [Yamaha YM2149F SSG](https://www.nesdev.org/wiki/YM2149F_pinout), which is itself a variant of the [General Instrument AY-3-8910 PSG](https://www.nesdev.org/wiki/YM2149F_pinout).

#### Registers

The two audio registers on the 5B correspond to writes to the internal YM2149F registers, first selecting the internal register through $C000, then writing to it through $E000.

##### Audio Register Select ($C000-$DFFF)

```
7  bit  0
---- ----
DDDD RRRR
|||| ++++- The 4-bit internal register to select for use with $E000
++++------ Disable writes to $E000 if nonzero (like the original YM2149F)
```

##### Audio Register Write ($E000-$FFFF)

```
7  bit  0
---- ----
VVVV VVVV
++++-++++- The 8-bit value to write to the internal register selected with $C000
```

##### Internal audio registers

The YM2149F has 16 internal audio registers, selected with $C000 and written to with $E000.

| Register | Bitfield | Description |
|---|---|---|
| $00 | LLLL LLLL | Channel A low period |
| $01 | ---- HHHH | Channel A high period |
| $02 | LLLL LLLL | Channel B low period |
| $03 | ---- HHHH | Channel B high period |
| $04 | LLLL LLLL | Channel C low period |
| $05 | ---- HHHH | Channel C high period |
| $06 | ---P PPPP | Noise period |
| $07 | --CB Acba | Noise disable on channels C/B/A, Tone disable on channels c/b/a |
| $08 | ---E VVVV | Channel A envelope enable (E), volume (V) |
| $09 | ---E VVVV | Channel B envelope enable (E), volume (V) |
| $0A | ---E VVVV | Channel C envelope enable (E), volume (V) |
| $0B | LLLL LLLL | Envelope low period |
| $0C | HHHH HHHH | Envelope high period |
| $0D | ---- CAaH | Envelope reset and shape: continue (C), attack (A), alternate (a), hold (H) |
| $0E | ---- ---- | I/O port A (unused) |
| $0F | ---- ---- | I/O port B (unused) |

#### Sound

There are three channels that output a square wave tone. In addition there is one noise generator, and one envelope generator, both of which may be shared by any of the three channels.

The 5B's audio is driven by the [CPU clock](https://www.nesdev.org/wiki/Cycle_reference_chart) (1.789773 MHz). It operates equivalent to a YM2149F with its SEL pin held low (see [datasheet](https://www.nesdev.org/wiki/Sunsoft_5B_audio#References)). This causes the tone and noise channels to operate at half the speed of an AY-3-8190 with an equivalent clock.

To use an AY-3-8910 as a substitute, you would need an external divider to reduce the clock speed by half.

Unlike the [2A03](https://www.nesdev.org/wiki/APU_Pulse) and [VRC6](https://www.nesdev.org/wiki/VRC6_audio) pulse channels' frequency formulas, the formula for 5B does not add 1 to the period. A period value of 0 appears to produce the same result as a period value of 1, for tone<sup>[[1]](https://www.nesdev.org/wiki/Sunsoft_5B_audio#cite_note-1)</sup>, noise and envelope<sup>[[2]](https://www.nesdev.org/wiki/Sunsoft_5B_audio#cite_note-2)</sup>.

Correct behaviour can be implemented as a counter that counts up on every 16th clock cycle until it is equal to or greater than the period register, at which point the output flips and the counter resets to 0. (This means that shortening the period can cause an immediate flip if the phase counter is already past the new new period value.<sup>[[3]](https://www.nesdev.org/wiki/Sunsoft_5B_audio#cite_note-3)</sup>)

None of the various generators (tone, noise, envelope) can be halted. Setting them to volume or disabling their output does not affect their internal continued operation<sup>[[4]](https://www.nesdev.org/wiki/Sunsoft_5B_audio#cite_note-4)</sup>.

##### Tone

The tone generators produce a square wave with a period controlled by the CPU clock and the 12-bit period value in registers $00-05.

- *Frequency* = *Clock* / (32 * *Period*)
- *Period* = *Clock* / (32 * *Frequency*)

This means that the high/low state of the square wave is toggled every 16 clocks.

Register $07 controls the mixing of tone and noise components of each channel. A bit of 0 enables the noise/tone on the specified channel, and a bit of 1 disables it. If both bits are 1, the channel outputs a constant signal at the specified volume. If both bits are 0, the result is the logical and of noise and tone.

If bit 4 of registers $08-$0A is set, the volume of the channel is controlled by the envelope generator (see below). Otherwise, it is controlled by the 4-bit value in bits 3-0 of the same register. Volume 0 is completely silent<sup>[[5]](https://www.nesdev.org/wiki/Sunsoft_5B_audio#cite_note-5)</sup>.

##### Noise

The noise generator produces a 1-bit random output with a period controlled by the CPU clock and the 5-bit period value in register $06.

- *Frequency* = *Clock* / (32 * *Period*)
- *Period* = *Clock* / (32 * *Frequency*)

This produces a new random bit every 32 clocks.

It is implemented as a 17-bit linear feedback shift register with taps at bits 16 and 13.<sup>[[6]](https://www.nesdev.org/wiki/Sunsoft_5B_audio#cite_note-6)</sup>

##### Envelope

The envelope produces a ramp that can be directed up or down, or to oscillate by various shape parameters.

It has a 5-bit series of output levels. Its maximum level 31 corresponds to the 4-bit volume register level 15<sup>[[7]](https://www.nesdev.org/wiki/Sunsoft_5B_audio#cite_note-7)</sup>. Every 2 down from maximum is equivalent to 1 step down in the 4-bit volume register, and finally envelope levels 0 and 1 are both equivalent to volume 0 (silent). The others fall in between at 1.5db logarithmic steps.

| 5-bit envelope | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 | 26 | 27 | 28 | 29 | 30 | 31 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4-bit volume | 0 | 0 |  | 1 |  | 2 |  | 3 |  | 4 |  | 5 |  | 6 |  | 7 |  | 8 |  | 9 |  | 10 |  | 11 |  | 12 |  | 13 |  | 14 |  | 15 |

###### Period

The ramp has a frequency controlled by the CPU clock and the 16-bit period value in registers $0B-0C. Note this formula is the frequency of a single step of the ramp.

- *Frequency* = *Clock* / (16 * *Period*)
- *Period* = *Clock* / (16 * *Frequency*)

The 5B divides each ramp into 32 steps, so for continued ("sawtooth") envelope shapes the resulting frequency will be 1/32 of the step frequency, and for the continued alternating ("triangle") envelope shapes it will sound at 1/64 of the step frequency. Thus the overall period for the continued envelope has a factor of 512 (or 1024 if alternating), rather than just 16.

Because the envelope is primarily intended for low (sub-audio) frequencies, its pitch control is not as accurate in audio frequency ranges as the tone channels.

###### Shape

Writing register $0D resets the envelope<sup>[[8]](https://www.nesdev.org/wiki/Sunsoft_5B_audio#cite_note-8)</sup> and chooses its shape. The shape has four parameters: continue, attack, alternate, and hold.

- Continue specifies whether the envelope continues to oscillate after the attack. If it is 0, the alternate and hold parameters have no effect.

- Attack specifies whether the attack goes from high to low (0) or low to high (1).

- Alternate specifies whether the signal continues to alternate up and down after the attack. If combined with hold it provides an immediate flip after the attack followed by the hold.

- Hold specifies that the value shall be held after the attack. If combined with alternate, the value at the end of the attack will be immediately flipped before holding.

| Value | Continue | Attack | Alternate | Hold | Shape |
|---|---|---|---|---|---|
| $00 - $03 | 0 | 0 | x | x | \_______ |
| $04 - $07 | 0 | 1 | x | x | /_______ |
| $08 | 1 | 0 | 0 | 0 | \\\\\\\\ |
| $09 | 1 | 0 | 0 | 1 | \_______ |
| $0A | 1 | 0 | 1 | 0 | \/\/\/\/ |
| $0B | 1 | 0 | 1 | 1 | \¯¯¯¯¯¯¯ |
| $0C | 1 | 1 | 0 | 0 | //////// |
| $0D | 1 | 1 | 0 | 1 | /¯¯¯¯¯¯¯ |
| $0E | 1 | 1 | 1 | 0 | /\/\/\/\ |
| $0F | 1 | 1 | 1 | 1 | /_______ |

##### Output

The tone channels each produce a 5-bit signal which is then converted to analog with a logarithmic DAC. Note that the least significant bit cannot be controlled by the volume register, it is only used by the YM2149F's double-resolution envelope generator. The logarithmic curve increases by 1.5 decibels for each step in the 5-bit signal. This can easily be implemented as a lookup table.

Some emulator implementations that are based on the AY-3-8190 instead treat it as a 4-bit signal with a 3dB per step curve. Since the only extant 5B game does not use the envelope, the difference is unimportant unless accuracy is desired for homebrew 5B work.

The three output channels are mixed together linearly. The output is mixed with the 2A03 and amplified. It is very loud compared to other audio expansion carts.

The amplifier becomes nonlinear at higher amplitudes, and includes some filtering.<sup>[[9]](https://www.nesdev.org/wiki/Sunsoft_5B_audio#cite_note-9)</sup>

#### References

- YM2149 datasheet: <http://pdf1.alldatasheet.com/datasheet-pdf/view/103366/ETC/YM2149.html>
- GI AY-3-8910 datasheet: <http://www.speccy.org/hardware/datasheet/ay38910.pdf>

1. [↑](https://www.nesdev.org/wiki/Sunsoft_5B_audio#cite_ref-1) [Period 0 verification for tone/noise](https://forums.nesdev.org/viewtopic.php?p=236701#p236701)
2. [↑](https://www.nesdev.org/wiki/Sunsoft_5B_audio#cite_ref-2) [Period 0 verification for envelope](https://forums.nesdev.org/viewtopic.php?p=236672#p236672)
3. [↑](https://www.nesdev.org/wiki/Sunsoft_5B_audio#cite_ref-3) [Phase counting verification](https://forums.nesdev.org/viewtopic.php?p=236734#p236734)
4. [↑](https://www.nesdev.org/wiki/Sunsoft_5B_audio#cite_ref-4) [No halt verification](https://forums.nesdev.org/viewtopic.php?p=236745#p236745)
5. [↑](https://www.nesdev.org/wiki/Sunsoft_5B_audio#cite_ref-5) [Volume 0 silence verification](https://forums.nesdev.org/viewtopic.php?p=236734#p236734)
6. [↑](https://www.nesdev.org/wiki/Sunsoft_5B_audio#cite_ref-6) [LFSR verification](https://forums.nesdev.org/viewtopic.php?p=236703#p236703)
7. [↑](https://www.nesdev.org/wiki/Sunsoft_5B_audio#cite_ref-7) [Envelope-Volume equivalence verification](https://forums.nesdev.org/viewtopic.php?p=236734#p236734)
8. [↑](https://www.nesdev.org/wiki/Sunsoft_5B_audio#cite_ref-8) [Envelope phase reset verification](https://forums.nesdev.org/viewtopic.php?p=236672#p236672)
9. [↑](https://www.nesdev.org/wiki/Sunsoft_5B_audio#cite_ref-9) [Sunsoft 5B amplifier investigation](https://forums.nesdev.org/viewtopic.php?f=2&t=17745) (ongoing)

<!-- /item: apu__sunsoft-5b-audio -->

## UM5100 pinout

<!-- source: NESdev Wiki:UM5100 pinout -->
<!-- item: apu__um5100-pinout -->

**分類:** APU・音源

### 書式

`UM5100 pinout`

最終編集: 2020-02-20T19:24:43Z rev 12109。出典: https://www.nesdev.org/wiki/UM5100_pinout

### 説明

UMC UM5100: 40-pin 0.6" PDIP (Used in an unlicensed reproduction of the only [mapper 86](https://www.nesdev.org/wiki/INES_Mapper_086) [game](http://bootgod.dyndns.org:7777/profile.php?id=1549))

```
                .--\/--.
/WRITE PULSE <- |01  40| -- +5V
         A12 <- |02  39| -> A14
          A7 <- |03  38| -> A13
          A6 <- |04  37| -> A8
          A5 <- |05  36| -> A9
          A5 <- |06  35| -> A11
          A3 <- |07  34| <- /RECORD
          A2 <- |08  33| -> A10
          A1 <- |09  32| -> /READ
          A0 <- |10  31| <> D7
          D0 <> |11  30| <> D6
          D1 <> |12  29| <> D5
          D2 <> |13  28| <> D4
          C1 -- |14  27| <> D3
          R1 -- |15  26| -> TD
      +RESET -> |16  25| -> ANG
       /PLAY -> |17  24| -> /TD
    COMPDATA -> |18  23| -> /ANG
CLOCK DRIVER <- |19  22| <- ENVELOPE
         GND -- |20  21| -> FILTER
                '------'
                     
```

Source: [BBS](https://forums.nesdev.org/viewtopic.php?p=203755#p203755)

<!-- /item: apu__um5100-pinout -->

## WR550400/WR550402 pinout

<!-- source: NESdev Wiki:WR550400/WR550402 pinout -->
<!-- item: apu__wr550400-wr550402-pinout -->

**分類:** APU・音源

### 書式

`WR550400/WR550402 pinout`

最終編集: 2023-02-16T20:09:30Z rev 20415。出典: https://www.nesdev.org/wiki/WR550400/WR550402_pinout

### 説明

```
         .---v---.
   D7 -> |01   18| <- D0
   D1 -> |02   17| ------------[R=750k]-+
   D6 -> |03   16| -> MAIN CLK----------+
   D2 -> |04   15| -- GND
   D5 -> |05   14| -> SONG3 PLAYED
   D3 -> |06   13| -> SONG3 FINISHED STROBE
   D4 -> |07   12| -> DATA
  +5V -  |08   11| -> CLK1 (for audio data ?)
AUDIO <- |09   10| -> CLK2 (for meta data?)
         `-------`
     WR550400/WR550402
```

Notes:

- Those 2 chips were used in bootleg version of *Moe Pro! Saikyou-hen Baseball* [[1]](https://forums.nesdev.org/viewtopic.php?t=17478), along with pirate VRC4 chip. Original game used Jaleco SS88006 along with D7756C ADPCM Speech Chip [[2]](http://bootgod.dyndns.org:7777/profile.php?id=3980)
- Each of those 2 chips contains different set of 8 audio samples, used in game.
- Vendor logo printed on ICs suggest that the manufacturer was Winbond,
- Forcing rising edge on one of its D0..D7 inputs enables playback adequate audio sample
- The output "analog" audio has 32-voltage-levels,
- Along with the analog audio, there is some digital data transmitted on pins 12/11/10
- Pin 14 is high for the whole time when D2 audio sample is played,
- Pin 13 goes high for the last 0.5ms when D2 audio sample is played.

<!-- /item: apu__wr550400-wr550402-pinout -->

## YM2149F pinout

<!-- source: NESdev Wiki:YM2149F pinout -->
<!-- item: apu__ym2149f-pinout -->

**分類:** APU・音源

### 書式

`YM2149F pinout`

最終編集: 2026-12-05T11:31:46Z rev 24770。出典: https://www.nesdev.org/wiki/YM2149F_pinout

### 説明

```
YM2149F / AY-3-8910
                          .--__--. 
                    GND --|01  40|-- VCC 
                     NC --|02  39|-- TEST 
Analog channel B output <-|03  38|-> Analog channel C output 
Analog channel A output <-|04  37|<> DA0 
                     NC --|05  36|<> DA1 
                I/O B 7 <>|06  35|<> DA2 
                I/O B 6 <>|07  34|<> DA3 
                I/O B 5 <>|08  33|<> DA4 
                I/O B 4 <>|09  32|<> DA5 
                I/O B 3 <>|10  31|<> DA6 
                I/O B 2 <>|11  30|<> DA7 
                I/O B 1 <>|12  29|<- BC1 
                I/O B 0 <>|13  28|<- BC2 
                I/O A 7 <>|14  27|<- BDIR 
                I/O A 6 <>|15  26|<- /SEL (YM), TEST2 (AY)
                I/O A 5 <>|16  25|<- A8
                I/O A 4 <>|17  24|<- /A9
                I/O A 3 <>|18  23|<- /RESET 
                I/O A 2 <>|19  22|<- CLK 
                I/O A 1 <>|20  21|<> I/O A 0 
                          '------' 
```

#### Pin overview

- VCC, GND : power supply
- Audio channel outputs : analog outputs for 3 individual channels
- DA0-DA7 : data bus, can be either input, output or high-impedance
- A8, /A9 : additional chip-enable signals **only when latching address**
- BDIR, BC1, BC2 : CP16xx-style data bus control (see below)
- I/O A, I/O B 0-7 : general-purpose I/O pins
- CLK : TTL-level clock input
- /SEL : enable internal ÷2 clock divider when this pin is low, not available in **AY-3-8910**
- /RESET : reset all 16 chip registers to "0" when this pin is pulled to low
- TEST, TEST2 : pins for factory testing, should be left floating

| BDIR | BC2 | BC1 | Action |
|---|---|---|---|
| 0 | 0 | 0 | No action |
| 0 | 0 | 1 | Address |
| 0 | 1 | 0 | No action |
| 0 | 1 | 1 | Read |
| 1 | 0 | 0 | Address |
| 1 | 0 | 1 | No action |
| 1 | 1 | 0 | Write |
| 1 | 1 | 1 | Address |

The data pins function as input in Write, Address mode, output in Read mode and go high-impedance in No action state.

#### Wiring with [Sunsoft FME-7](https://www.nesdev.org/wiki/Sunsoft_FME-7)

For 6502-styled bus, the control pins can be treated like:

```
                I/O B 1 <>|12  29|<- GND
                I/O B 0 <>|13  28|<- A0
                I/O A 7 <>|14  27|<- +CS
                I/O A 6 <>|15  26|<- /SEL (YM), TEST2 (AY)
                I/O A 5 <>|16  25|<- VCC
                I/O A 4 <>|17  24|<- GND
```

Where "A0" selects address latch when the pin is low, data write when the pin is high (this diagram does not consider read mode).

The wiring for AY-3-8910 or YM2149F looks like this:

［画像: [File:画像](https://www.nesdev.org/wiki/File:%E7%94%BB%E5%83%8F)]

[74'27](https://www.nesdev.org/wiki/7427) can be used instead for [74'139](https://www.nesdev.org/wiki/74139):

```
                          74LS27
                         .--__--. 
                        -|01  14|-----------<[VCC]
                        -|02  13|-    
        [CPU A14]>-+-----|03  12|-    
                   +-----|04  11|-----------<[R/W]
                   +-----|05  10|-----------<[/ROMSEL]
                      +--|06  09|-------+
        [GND]>--------|--|07  08|--+    |
                      |  '------'  +--------<[YM BDIR]
                      |                 |
                      +-----------------+
```

[74'157](https://www.nesdev.org/wiki/74157):

```
                          74'157
                         .--__--. 
        [R/W]>-----------|01  16|-----------<[VCC]
                        -|02  15|-----------<[/ROMSEL]
                        -|03  14|- 
                        -|04  13|- 
    [CPU A14]>-----------|05  12|- 
        [GND]>-----------|06  11|- 
    [YM BDIR]>-----------|07  10|- 
        [GND]>-----------|08  09|-
                         '------' 
```

Sources : [YM2149F](https://www.ym2149.com/ym2149.pdf), [AY-3-8910](https://datasheet.datasheetarchive.com/originals/scans/Scans-061/DSA2IH0094116.pdf), [[1]](https://forums.nesdev.org/viewtopic.php?p=168777#p168777)

<!-- /item: apu__ym2149f-pinout -->

## YM2413 pinout

<!-- source: NESdev Wiki:YM2413 pinout -->
<!-- item: apu__ym2413-pinout -->

**分類:** APU・音源

### 書式

`YM2413 pinout`

最終編集: 2026-09-17T04:40:37Z rev 24283。出典: https://www.nesdev.org/wiki/YM2413_pinout

### 説明

Yamaha YM2413 or ??? K-663A: 18-pin 0.3" PDIP (used in [Mapper 515](https://www.nesdev.org/wiki/NES_2.0_Mapper_515)). Also used as a cheaper and similar-sounding substitute for the [VRC7](https://www.nesdev.org/wiki/VRC7_audio) in the [TNS-HFX4](http://www2s.biglobe.ne.jp/~tns/nr26730801.html).

#### Pinout

```
YM2413 / K-663A                     UM3567 / U3567 / HTC-3567 / 3567 clones
         .--\/--.                            .--\/--.
  GND -- |01  18| <> D1               GND -- |01  24| -- n/c
   D2 <> |02  17| <> D0                D2 <> |02  23| <> D1
   D3 <> |03  16| -- +5V               D3 <> |03  22| <> D0
   D4 <> |04  15| -> RHYTHM OUT        D4 <> |04  21| -- +5V
   D5 <> |05  14| -> MELODY OUT       n/c -- |05  20| -- GND
   D6 <> |06  13| <- /RESET            D5 <> |06  19| -> RHYTHM OUT
   D7 <> |07  12| <- /CE               D6 <> |07  18| -> MELODY OUT
  XIN -> |08  11| <- R/W               D7 <> |08  17| -- n/c
 XOUT <- |09  10| <- A0               GND -- |09  16| <- /RESET
         '------'                     XIN -> |10  15| <- /CE
                                     XOUT <- |11  14| <- R/W
                                      n/c -- |12  13| <- A0
                                             '------'
```

#### Signal descriptions

- +5V, GND: power supply
- D0-D7: bi-directional data bus
- /RESET: also called /IC in datasheet, resets all chip registers to 0 when this pin is low
- /CE: chip select
- R/W: also called /WE in datasheet (low = write, high = read)
- A0: address (low) / data write (high) control
- RHYTHM OUT, MELODY OUT: analog audio outputs
- XIN, XOUT: clock in/out

Sources: [[1]](https://forums.nesdev.org/viewtopic.php?t=16124), [[2]](http://www.alldatasheet.pl/datasheet-pdf/pdf/1135013/YAMAHA/YM2413.html), [[3]](https://www.msxpro.com/fm.html)

<!-- /item: apu__ym2413-pinout -->

