# コントローラ

出典: NESdev Wiki https://www.nesdev.org/wiki/ (MediaWiki API 経由で取得し項目ごとに再構成)。Wiki の免責ページは投稿情報はパブリックドメインとみなす旨を宣言していますが、既定ライセンスの設定はなく、投稿者によっては個別のライセンス表明があります。権利関係はこの一式の LICENSES.md を参照してください。

出典: NESdev Wiki の記事ページ（40 項目）。項目は題名順です。各項目の冒頭に出典ページと項目スラッグを示します。生成日: 2026-12-13。取得日: 2026-12-12。

## Arkanoid II prototype controller

<!-- source: NESdev Wiki:Arkanoid II prototype controller -->
<!-- item: controller__arkanoid-ii-prototype-controller -->

**分類:** コントローラ

### 書式

`Arkanoid II prototype controller`

最終編集: 2025-06-14T22:29:10Z rev 22723。出典: https://www.nesdev.org/wiki/Arkanoid_II_prototype_controller

### 説明

The Arkanoid II prototype controller is a Famicom expansion port controller that was discovered through a prototype of *Arkanoid II*, which expects a different interface and behavior than that of the production [Arkanoid controller](https://www.nesdev.org/wiki/Arkanoid_controller). This behavior has been inferred purely from software.

#### Summary

The prototype controller has the following known differences compared to the production controller:

- The analog control knob data and button data for both players are returned on different register bits.
- The control knob data is 8 bits instead of 9. Reading past 8 bits returns 1.

It is suspected the prototype controller also has these differences, but they don't matter for the prototype software and thus cannot be confirmed:

- Both players' controllers may be hardwired together rather than using an additional port for daisy chaining.
- The write interface may use OUT0 to latch the shift register and OUT1 to start a conversion, rather than simply using OUT0 to start a conversion and automatically latching when finished.

#### Layout

The prototype controller has the same knob and button controls as the production controller, so it is expected to have a similar layout. It is not known if it contains potentiometers for calibration. It is suspected that the prototype may have had two controllers connected to the same expansion port plug, rather than the daisy chain design of the production Arkanoid II controller. This is because the prototype checks for the presence of controller 1 but not controller 2, while checking for both would make more sense in a daisy chain design.

#### Interface

##### Input ($4016 write)

The write interface for the prototype controller is not known for certain, but it is compatible with the [OUT0 strobe interface](https://www.nesdev.org/wiki/Arkanoid_controller#Input_($4016_write)) used for production Arkanoid controllers and may function the same way. However, like the final version of the game, the prototype also strobes OUT1 after it is done reading both players' inputs, which normally has no effect. Although it is impossible to verify this without access to the controller itself, it is speculated that the prototype may use OUT0 to latch the control knob data into the shift register and OUT1 to start a conversion. In contrast, the production Arkanoid II controller works the same way as the original Arkanoid controller, using OUT0 to start a conversion and automatically loading the result into the shift register when the conversion completes.

##### Output ($4016/$4017 read)

```
$4016 read:
7  bit  0
---- ----
xxxx xxDx
       |
       +- Controller 1 serial control knob data (8-bit, inverted, MSb first, followed by 1's)

$4017 read:
7  bit  0
---- ----
xxxB BxDx
   | | |
   | | +- Controller 2 serial control knob data (8-bit, inverted, MSb first, followed by 1's)
   | +--- Controller 1 fire button
   +----- Controller 2 fire button
```

Notably, the prototype controller appears to only expose an 8-bit control knob conversion value, not 9-bit like the production version. The production controllers connect the least significant bit of the 9-bit conversion value to the shift register's serial input, while the prototype appears to connect this to ground, causing it to return 1. This is inferred from the prototype game replacing the control knob data with $FF if bit 8 is not 1. This was likely done to detect whether the controller is plugged in; if it isn't, this bit is 0.

##### Control knob data

It is not known what the control knob's value range is nor whether there are potentiometers for centering or scaling. However, the *Arkanoid II* prototype expects the following value ranges:

- 1P mode: $26-$B9
- VS player 1: $4C-$D3
- VS player 2: $5D-$E4

Values outside of these ranges are clamped, so the game is playable even if allowing the full 8-bit range.

<!-- /item: controller__arkanoid-ii-prototype-controller -->

## Arkanoid controller

<!-- source: NESdev Wiki:Arkanoid controller -->
<!-- item: controller__arkanoid-controller -->

**分類:** コントローラ

### 書式

`Arkanoid controller`

最終編集: 2026-10-19T07:05:12Z rev 24466。出典: https://www.nesdev.org/wiki/Arkanoid_controller

### 説明

The Arkanoid controller (commonly called the Vaus controller) was included with *Arkanoid* and *Arkanoid II*, and is only used for these and *Taito Chase HQ*. Multiple versions of this controller were produced. The Famicom and NES versions use different joypad bits and must be handled by software separately. The Arkanoid II controller has a [Famicom expansion port](https://www.nesdev.org/wiki/Expansion_port#Famicom) intended for multiplayer using another Famicom Arkanoid controller of either type. No version is compatible with [four player adapters](https://www.nesdev.org/wiki/Four_player_adapters).

#### Layout

The controller has a single fire button and a control knob connected to a potentiometer. Some Arkanoid I controllers have a centering pot accessible under a plastic cover to adjust the control knob's value range; others do not have this pot at all. Arkanoid II controllers have this centering pot and also a scaling pot under this cover that adjusts the size of the control knob's value range, and have a Famicom expansion port next to the cord for connecting a second Arkanoid controller for multiplayer.

```
Arkanoid I controller:
             ,--------------------------------------.   |
             |                  %%                  |   |
             |   ,---.          %%                % |   |
             |  /     \         %%         ,-.   %% |   |
  Control--->| |       |        %%        (   )  %% |<- Fire button
    knob     |  \     /         %%         `-'   %% |   |    
             |   `---'          %%                % |==/
 Centering ->|     ()           %%                  |
 pot cover   `--------------------------------------'

Arkanoid II controller:
             ,--------------------------------------.   |
             |                  %%                  |   |
             |   ,---.          %%                  |==/
             |  /     \         %%       ,-.        |
  Control--->| |       |        %%      (   )       |<- Fire button
    knob     |  \     /         %%       `-'        |
             |   `---'          %%                  |<- Famicom EXP port
Calibration->|    (    )        %%                  |
 pots cover  `--------------------------------------'
```

#### Interface

##### Input ($4016 write)

```
7  bit  0
---- ----
xxxx xxxC
        |
        +- Start ADC
```

When C goes from 0 to 1, a [conversion](https://www.nesdev.org/wiki/Arkanoid_controller#Conversion) is started. The results of this conversion are collected in a counter that is reset while C is 1, so C should be quickly returned to 0. Once the conversion is complete, the [shift register](https://www.nesdev.org/wiki/4021) is automatically loaded with the results of the counter. Additional strobes during a conversion do not restart the conversion. Keeping C at 1 or strobing again before the conversion is complete will negatively shift the result's range (shift it left) based on when during the conversion C was last set to 0.

The analog to digital conversion time depends on the control knob's position; smaller results will convert faster. Experimentally, the conversion takes up to 7 ms, so at least this amount of time should pass between strobes. Strobing again too soon will return bad data.

*Arkanoid II* and *Taito Chase H.Q.* perform a strobe of OUT1, but the controller cannot see this because the pin is not connected, so it has no effect. The reason for this strobe is not known.

##### Output ($4016/$4017 read)

Famicom:

```
$4016:
7  bit  0
---- ----
xxxx xxBx
       |
       +-- Fire button (1: pressed)

$4017:
7  bit  0
---- ----
xxxx xxDx
       |
       +-- Serial control knob data (9-bit, inverted, MSb first)
```

NES:

```
7  bit  0
---- ----
xxxD Bxxx
   | |
   | +---- Fire button (1: pressed)
   +------ Serial control knob data (9-bit, inverted, MSb first)
```

Fire button status is returned directly from the button and is not affected by the strobe.

Control knob data is returned in 9 bits, most-significant-bit first. Each bit's data is returned inverted, but is discussed in this article according to its raw, pre-inverted state. Turning the knob left reduces the value, and turning it right increases the value. The data is stored in an 8-bit [shift register](https://www.nesdev.org/wiki/4021), which latches when a requested conversion completes. The 9th bit is the shift register's serial input, which is latched after the shift register has been read at least once. It is recommended that data be read before sending a strobe pulse.

Outside of a conversion, reading beyond the 9th bit simply repeats the 9th bit, because that bit is the shift register's serial in. During a conversion, the serial in is the current 9th bit according to the in-progress conversion, so each read latches transient conversion state that is returned 8 reads later. Software can use this to determine the rate at which the conversion is counting, which can be useful for calibration.

Because conversions take so long (more than a millisecond), the 8 latched bits can be safely read after strobing the controller and before the new conversion completes. However, because the 9th bit is not initially latched, it is lost if a conversion is started before reading. The licensed games using this controller send a strobe, read 8 bits afterward, and disregard the 9th bit.

##### Control knob data

The control knob range depends on the controller and, if present, on the centering and scaling pot settings. Different games have different expectations. The physical knob has a 180 degree range and the canonical value range is believed to be approximately $140 steps (or $A0 steps for an 8-bit read), though the Arkanoid II controller's scaling pot can change the number of steps. The knob boundaries are set by plastic, so wear or additional force may result in values beyond the norm, and fast clockwise turns have been observed returning values briefly exceeding the maximum.

To avoid requiring adjustment of the centering pot, which is not even present on all versions, new games can attempt to find the edges programmatically. Software can attempt to determine the number of steps by measuring the rate of the inner timer (see [#Conversions](https://www.nesdev.org/wiki/Arkanoid_controller#) below), and can set a range by watching for the leftmost position (smallest value) returned by the controller, because the leftmost edge is more reliable. Another approach is to track the minimum and maximum positions seen and use the middle $A0 steps. Note that values may wrap around, complicating this detection.

Arkanoid I controller 8-bit measurements:

- Centering pot minimum: $0D-AD
- Centering pot maximum: $5C-FC
- Variations in the analog-to-digital conversion components and pot physical range can vary the results slightly.

Software expectations:

- *Arkanoid* 8-bit range: $62-$02
- *Arkanoid II* 8-bit range: $4D-$E2 (normal paddle), $4D-$F2 (tiny paddle)
  - With $A0 steps, the tiny paddle cannot reach right-side warps.

##### Conversion

Conversions use two timers and a 12-bit binary counter. The inner timer runs repeatedly and increments the counter each time it expires, and its duration is determined by the scaling pot. The outer timer controls the length of the conversion, and its duration is determined by the control knob and centering pot. The value contained in the counter is latched by a [shift register](https://www.nesdev.org/wiki/4021) upon completion of the conversion. The conversion completes when the outer timer expires, and the inner timer only runs during the conversion.

From a hardware perspective, each timer works by charging a capacitor from empty up to a voltage threshold, where the pots control the speed at which the capacitor charges. If the timers are modeled using an integer count, this means the pots control the rate at which it increments, rather than the limit it is counting toward. This distinction matters if the pot is rotated during a conversion; the rate changes as the knob is turned, affecting the total accumulation so far. Players regularly turn the control knob while conversions are in progress, so this happens in practice on real hardware, but it may not be relevant for emulation. If the knob is treated as being at a fixed position throughout the conversion, then using a fixed timer length per position is sufficient.

When the outer timer is not running, it holds the inner timer in reset and watches OUT0 for a rising edge. When this edge occurs, both timers begin running. A conversion always runs until completion; toggling OUT0 will not interrupt or restart an in-progress conversion. While OUT0 is 1, the counter is also continuously cleared. This causes the counter to ignore increments while set, and clears the counter if set mid-conversion.

When the conversion ends, the inner timer is put back in reset and bits 8-1 of the counter are latched into the shift register. Bit 0 is the shift register's serial in, so this value is shifted into the shift register on every CPU read. Bit 0 maintains its value while a conversion is not running. During a conversion, it changes each time the counter increments, and reading brings its current value into the shift register. If the CPU repeatedly reads during a conversion, these transient values expose the rate at which the inner timer is incrementing the counter.

Conversions have the following quirks:

- If OUT0 is 1 when a conversion would complete, the conversion instead continues until OUT0 is cleared. In hardware, this is because the timer capacitor's voltage must exceed that of a signal produced from OUT0, which it can't do when OUT0 is set.
- There is a small race condition where a conversion may be able to start while the timer capacitors are discharging at the end of the previous conversion, causing them to start the next conversion with a non-zero value. It is estimated that the length of this race is on the order of 10 cycles for the outer timer and 1 cycle for the inner timer.

#### Arkanoid II expansion port

*Arkanoid II'*s controller has its own [Famicom expansion port](https://www.nesdev.org/wiki/Expansion_port#Famicom). The connected device is able to see OUT0 and Joypad 2 /OE, and its Joypad 1 and 2 D1 outputs are redirected to Joypad 2 D3 and D4. No other signals are passed through. Because of this, any additional devices daisy-chained beyond two Arkanoid II controllers will be unable to send input to the console, but will still receive OUT0 and Joypad 2 /OE.

```
 Arkanoid II EXP |  | Famicom EXP
-----------------+--+-----------------
         GND   1 |--| 1   GND
 Joypad 2 D1   7 |->| 4   Joypad 2 D4
Joypad 2 /OE   9 |<-| 9   Joypad 2 /OE
        OUT0  12 |<-| 12  OUT0
 Joypad 1 D1  13 |->| 5   Joypad 2 D3
          5V  15 |--| 15  5V

(All other Arkanoid II EXP pins not connected)
```

This port is intended to be used with another Arkanoid controller, but is not limited to this. When used with an Arkanoid controller, $4017 works as follows:

```
$4017 read:
7  bit  0
---- ----
xxxD BxDx
   | | |
   | | +-- Controller 1 serial control knob data
   | +---- Controller 2 fire button
   +------ Controller 2 serial control knob data
```

It has been observed that adjustments on one controller's control knob can cause slight changes in the result from the other controller's knob.

Although *Arkanoid II* uses a [Family BASIC Keyboard](https://www.nesdev.org/wiki/Family_BASIC_Keyboard) with [Family BASIC Data Recorder](https://www.nesdev.org/wiki/Family_BASIC_Data_Recorder) for saving and loading custom levels, the device cannot work correctly over the Arkanoid II controller's expansion port because OUT2, a required input, is not connected. Thus, the keyboard must be plugged directly into the console to save and load.

#### DPCM safety

The Arkanoid controller is particularly susceptible to the bugs caused by DMC DMA when using DPCM playback (see [DMA register conflicts](https://www.nesdev.org/wiki/DMA#Register_conflicts) and [DPCM safety](https://www.nesdev.org/wiki/Controller_reading_code#DPCM_Safety) for details). It is not compatible with the common [repeated reads](https://www.nesdev.org/wiki/Controller_reading_code#DPCM_Safety_using_Repeated_Reads) solution because conversions take as long as nearly half a frame to complete, so [reads synced with OAM DMA](https://www.nesdev.org/wiki/Controller_reading_code#DPCM_Safety_using_OAM_DMA) are required. However, even when using synced reads, the controller state may still become corrupted elsewhere. This is because any CPU read in the range $4000-401F can cause DMC DMA to trigger a joypad read, deleting bits from the Arkanoid controller's latched state before the controller reading code can safely access it. These reads are commonly present in sound engines as a side effect of absolute indexed stores (e.g. STA $4000,X). This problem can be worked around in two ways:

- Ensure that only the joypad reading code ever reads from the range $4000-401F. This may require modifying the sound engine or using a different sound engine.
- Ensure that reads from $4000-401F do not occur between the time a conversion completes and when the latched data is read. This can be done by deliberately ordering the code so that these unsafe reads occur after the controller reading code, but before the strobe that starts another conversion. This requires that this unsafe code does not take so long that the conversion may not complete in time for the next controller read, something that is not a problem for most sound engines that are likely the only thing causing these unsafe reads. For most games, the ordering would be: vblank tasks, OAM DMA, synced controller reads, sound engine, controller strobe, game logic.

Software can also attempt to detect and ignore corrupted controller reads by checking for spurious accelerations, where the [second difference](https://en.wikipedia.org/wiki/finite_difference) *x*<sub>*t*</sub> - 2*x*<sub>*t* - 1</sub> + *x*<sub>*t* - 2</sub> exceeds about eight units.

#### Hardware

The controller uses a 556 timer (containing 2 timers), a 4040B 12-bit binary counter, and an 8-bit shift register. One timer repeatedly clocks the binary counter and the other measures the control knob position. A centering pot adjusts the control knob timer and a scaling pot adjusts the counter timer. When OUT0 goes high, the counter clears and the control knob timer starts and releases the counter timer from reset, allowing it to begin incrementing the counter. When the control knob timer expires, it puts the counter timer back into reset and latches bits 8-1 of the counter into the shift register. Bit 0 of the counter connects to the shift register's serial input.

#### Test ROMs

- [Vaus Test](https://forums.nesdev.org/viewtopic.php?t=10662) shows adaptation to trimpot setting, repeated read rate, and first and second differences
- [9-bit results](https://forums.nesdev.org/viewtopic.php?t=23801) shows and visualizes the 9-bit result
- [ADC conversion snooping](https://forums.nesdev.org/viewtopic.php?p=294425#p294425) shows the number of counter toggles detected in a fixed period of time

#### See Also

- [Arkanoid II prototype controller](https://www.nesdev.org/wiki/Arkanoid_II_prototype_controller) - an alternate controller interface observed in a prototype of *Arkanoid II*.

<!-- /item: controller__arkanoid-controller -->

## Bandai Hyper Shot

<!-- source: NESdev Wiki:Bandai Hyper Shot -->
<!-- item: controller__bandai-hyper-shot -->

**分類:** コントローラ

### 書式

`Bandai Hyper Shot`

最終編集: 2026-10-28T06:16:22Z rev 24555。出典: https://www.nesdev.org/wiki/Bandai_Hyper_Shot

### 説明

［画像: [File:BandaiHyperShot BoxFront.jpg](https://www.nesdev.org/wiki/File:BandaiHyperShot_BoxFront.jpg)] Front of box.

［画像: [File:BandaiHyperShot BoxInside.jpg](https://www.nesdev.org/wiki/File:BandaiHyperShot_BoxInside.jpg)] Inside of box.

The Bandai Hyper Shot is a Famicom lightgun peripheral released by Bandai alongside the pack-in game *Space Shadow*. It combines a [Zapper](https://www.nesdev.org/wiki/Zapper) and [standard controller](https://www.nesdev.org/wiki/Standard_controller) into a single [expansion port](https://www.nesdev.org/wiki/Expansion_port) device shaped like a machine gun. The device also mounts a rumble/vibration system and a speaker.

#### Interface

##### Input ($4016 write)

```
7  bit  0
---- ----
xxxx xABS
      |||
      ||+- Controller shift register strobe
      |+-- Body Vibration System/Gun Move (0: off; 1: on)
      +--- Sound System (0: off; 1: on)
```

This controls the device's vibration system (the only component powered by batteries) and speaker output (routed from the expansion port) in addition to the controller strobe.

##### Controller report ($4016 read)

```
7  bit  0
---- ----
xxxx xxEx
       |
       +-- Embedded controller status bit
```

This is a standard controller report through joypad 1 /D1, which is required by *Space Shadow* for ingame actions (e.g. B/sub-trigger to throw grenade). Note that the A button can never be registered as pressed by this device despite the box claiming that the main trigger is mapped to it.

##### Lightgun report ($4017 read)

```
7  bit  0
---- ----
xxxT Wxxx
   | |   
   | +---- Light sensed at the current scanline (0: detected; 1: not detected)
   +------ Trigger (0: released; 1: fully pulled)
```

This is identical to the standard Zapper report *except* for the trigger status; the Bandai Hyper Shot registers 1 when the trigger is *fully pulled* in order to support continuous fire by holding down the trigger. *Space Shadow* and other lightgun games by Bandai appear to rely on this trigger behavior.

Normal Zapper games which expect the half-pulled behavior (0 -> 1 -> 0 transition) will register the trigger for this device when *releasing* the trigger instead.

#### References

- [nocash's documentation](https://problemkaputt.de/everynes.htm#controllerslightgunszapper)

<!-- /item: controller__bandai-hyper-shot -->

## Barcode Battler

<!-- source: NESdev Wiki:Barcode Battler -->
<!-- item: controller__barcode-battler -->

**分類:** コントローラ

### 書式

`Barcode Battler`

最終編集: 2026-12-04T02:22:21Z rev 24736。出典: https://www.nesdev.org/wiki/Barcode_Battler

### 説明

The **[Barcode Battler](https://en.wikipedia.org/wiki/Barcode_Battler)** is a handheld electronic game released by Epoch Co. which uses a barcode scanner to generate ingame characters and items. A successor called the **Barcode Battler II** would later be released in Japan with an output port to interface with video game consoles such as the Famicom and Super Famicom. (This is the version released internationally as the Barcode Battler)

A Famicom [expansion port](https://www.nesdev.org/wiki/Expansion_port) cable was bundled with the game *Barcode World* in order to interface with the device, which is what this page will describe.

#### Input ($4017 Read)

```
7  bit  0
---- ----
xxxx xDxx
      |
      +---- Serial data
```

The transmission format appears to be level-shifted RS232 serial at 1200 baud:

- 1 Start bit (must be 1=LOW)
- 8 Data bits (LSB first, 1=LOW=Zero, 0=HIGH=One)
- 1 Stop bit (must be 0=HIGH)

#### Data format

The data format is a 20-byte ASCII string consisting of a 13-character barcode followed by a 7-character ID.

Known barcode formats:

- [EAN-13](https://en.wikipedia.org/wiki/EAN-13)
- [EAN-8](https://en.wikipedia.org/wiki/EAN-8) (*leading* space padding)
- `ERROR` (*trailing* space padding, denotes scanning error)

An emulator providing barcode inputs should pad smaller codes to 8 or 13 characters by prepending '0's and then treating it as one of the above formats. This allows the [UPC-A](https://en.wikipedia.org/wiki/UPC-A) and [UPC-E](https://en.wikipedia.org/wiki/UPC-E) formats to be used in *Barcode World*, though tests with the Super Famicom interface indicate that UPC-E is not supported by the Barcode Battler hardware.

Known IDs:

- `EPOCH\r\n` - sent by hardware (i.e. CRLF line ending)
- `SUNSOFT` - alternate string accepted by *Barcode World*

#### See Also

- [Barcode Battler II Interface](https://snes.nesdev.org/wiki/Barcode_Battler_II_Interface) for Super Famicom

#### References

- [nocash's documentation](https://problemkaputt.de/everynes.htm#controllersbarcodebattlerbarcodereader) (covers FC & SFC protocols)

<!-- /item: controller__barcode-battler -->

## Coconuts Japan Pachinko Controller

<!-- source: NESdev Wiki:Coconuts Japan Pachinko Controller -->
<!-- item: controller__coconuts-japan-pachinko-controller -->

**分類:** コントローラ

### 書式

`Coconuts Japan Pachinko Controller`

最終編集: 2023-02-19T01:46:53Z rev 20431。出典: https://www.nesdev.org/wiki/Coconuts_Japan_Pachinko_Controller

### 説明

The Coconuts Japan Pachinko Controller (CJPC-102) is a Famicom expansion port controller designed by Hori Electric Co. that combines a standard controller with a large analog dial with a range of about 90 degrees. The dial uses a spring to return it to its rest position. This controller was used in the following games:

- *Pachinko Daisakusen*
- *Pachinko Daisakusen 2*
- *Pachio Kun 4*
- *Pachio Kun 5*

#### Layout

```
    |
,--------.   \-,-------.
|        |    |         |
|       |    |           |
|       |   /|           |
|   +   |  /_|   B   A   /
|        |    |         /
|         `--'         /
|                     /
|  Se St             /
`-------------------'
```

The Pachinko Controller is a thick controller with a front surface that slopes downward. Its button layout matches that of the standard controller, but with the select and start buttons positioned for use with the left hand rather than a more-ambidextrous central location. A large gap runs down most of the center of the controller, and the right half is rounded. On the right half, sandwiched between the front and back plastic shells of the controller is a dial with a slightly larger radius than the controller. On the left of the dial are two angled ridges. The controller is intended to be stabilized or held with the left hand and the dial manipulated with the right hand, using a palm grip that places the right hand's thumb below the larger ridge, index finger to the left of the smaller ridge, and other fingers placed on the dial, allowing clockwise rotation against the spring and counterclockwise rotation with the spring. The dial can also be used with the right index finger when holding the controller as a standard controller, but not as effectively.

#### Interface

##### Input ($4016 write)

```
7  bit  0
---- ----
xxxx xxxS
        |
        +- Strobe controller shift register
```

This matches the normal strobe behavior used by the [standard controller](https://www.nesdev.org/wiki/Standard_controller#Input_($4016_write)).

##### Output ($4016 read)

```
7  bit  0
---- ----
xxxx xxEx
       |
       +-- Controller status bit
```

The controller status is returned in a 16-bit serial report:

```
 Bits
 0-7  - Standard controller
 8    - (Always 1)
 9-15 - 7-bit analog value, inverted (high bits first)

 16+  - (Always 1)
```

Note that the analog value is provided to the CPU inverted. This article will discuss the raw, non-inverted values.

Unlike the [Arkanoid controller](https://www.nesdev.org/wiki/Arkanoid_controller), which starts an analog-to-digital conversion in response to a strobe, the Pachinko Controller converts constantly. The controller has a 7-bit counter that is always counting up at a rate of approximately 20 kHz. A voltage based on all 7 bits of the counter is compared against a voltage based on the dial's potentiometer. When the counter voltage exceeds the potentiometer voltage, the 7 counter bits are simultaneously latched. When the controller is strobed, it is this latched conversion that is latched for the report, so the controller always provides a single complete conversion in its report.

The counter wraps every 128 counts, which takes about 6.4 ms, so conversions will latch at this rate on average. However, conversions will occur faster or slower than this as the dial is turned because the conversion occurs when exceeding the potentiometer voltage, which varies. In fact, if the potentiometer voltage increases faster than the counter voltage, multiple conversions could occur on a single pass, but this may be infeasible in practice because of the limits of human movement speed and capacitors that restrict how quickly the voltages can change.

At power-on, if the dial is in its rest position, the latched value is usually 0, but a conversion may occur immediately, typically producing a value of $01 or $02. Once the dial has been used, its minimum value is $03 and its maximum value is approximately $72-74, depending on mechanical factors. The maximum value is restricted by the plastic components and thus may vary by controller and by elastic deformation of the plastic. On the other hand, the minimum value is restricted by the conversion circuit, and there is a small deadzone around the rest position of the dial where turning does not change the value.

When the potentiometer voltage is sufficiently low, the counter voltage always exceeds it, preventing the conversion latches from taking a new value. Thus, if it is below the voltage that would produce the minimum value of $03, no conversions occur and the stale value continues to be latched. If the dial is returned to rest quickly enough, this means that larger values than the minimum can be latched until the dial is turned far enough to trigger conversions again. For this reason, it is common in normal use for the at-rest value to be $04 rather than the actual minimum of $03, and values as large as $06 have been observed by allowing the spring to freely return the dial to rest from the maximum position. Software should extend the deadzone to accommodate this quirk.

Contemporary software expects a range of $00-63, clamping values above $63. If bit 8 of the report does not match the expected 1, these games ignore the analog value. Note that the controller cannot report values less than $03 under normal operation, so ball launching cannot be completely stopped.

#### Hardware

The controller contains two PCBs, with these chips:

- Two 4021 shift registers
- A 4024 7 bit ripple counter
- A 74HC574 8-bit D register
- A µPC393 dual comparator

One half of the µPC393 is used to form the 20kHz clock, nominally 75kΩ·470pF·2·ln(2). This clock feeds the 4024. The 4024's RESET input is always disabled. The output of the 4024 goes into a binary-weighted DAC, forming a sawtooth wave. The dial angle sets a voltage using a potentiometer. The other half of the µPC393 is used to detect when the sawtooth wave exceeds the voltage from the potentiometer. This latches the current count from the 4024 in the 74HC574. The shift registers are daisy-chained to form a single 16-bit report, like in the early SNES controllers or Virtual Boy controller.

#### Images

##### PCBs

［画像: [File:画像](https://www.nesdev.org/wiki/File:%E7%94%BB%E5%83%8F)] ［画像: [File:画像](https://www.nesdev.org/wiki/File:%E7%94%BB%E5%83%8F)] ［画像: [File:画像](https://www.nesdev.org/wiki/File:%E7%94%BB%E5%83%8F)] ［画像: [File:画像](https://www.nesdev.org/wiki/File:%E7%94%BB%E5%83%8F)]

#### See Also

- [Video demonstrating how the dial maps to gameplay](https://youtu.be/qWbw-9C0fGE?t=606)

<!-- /item: controller__coconuts-japan-pachinko-controller -->

## Controller detection

<!-- source: NESdev Wiki:Controller detection -->
<!-- item: controller__controller-detection -->

**分類:** コントローラ

### 書式

`Controller detection`

最終編集: 2021-05-29T12:21:05Z rev 1795。出典: https://www.nesdev.org/wiki/Controller_detection

### 説明

In some NES programs, it's worthwhile to support multiple controllers. Because different controllers use different protocols, a program supporting multiple controllers should follow a process of elimination to determine what protocol to use. This can be done after reset; real-time controller detection isn't very useful because connecting a controller often causes a voltage sag that freezes the CPU. However, this also means that the player needs to use the same controller for selecting an activity and for actually using it. And when a single cartridge contains activities designed to use different controllers, the menu has to support all of them. For example, the [Action 53](https://www.nesdev.org/wiki/Action_53) menu supports a standard controller or Super NES Mouse in port 1, a standard controller in the Famicom expansion port, and the Zapper in port 2.

The following procedure is intended to distinguish among a [standard controller](https://www.nesdev.org/wiki/Standard_controller), a [Four Score](https://www.nesdev.org/wiki/Four_player_adapters), a Super NES [Mouse](https://www.nesdev.org/wiki/Mouse), an [Arkanoid controller](https://www.nesdev.org/wiki/Arkanoid_controller), a [Zapper](https://www.nesdev.org/wiki/Zapper), and a [Power Pad](https://www.nesdev.org/wiki/Power_Pad).

#### Detection

Much of the detection involves strobing the controller (write 1 then 0 to $4016) and reading nine times. Circuits that ignore the clock will return the same value nine times in a row; circuits that use the clock will return values that vary. So keep track of which bits were 0 throughout and which bits were 1 throughout. In some cases, detection will be inconclusive if the player is holding a button. Repeat the detection each frame until the player releases the button.

##### Four Score

A Four Score or Satellite has four controller ports and produces a 24-bit report. $4016 D0 has eight buttons for player 1, eight buttons for player 3, followed by a signature $10. $4017 D0 has eight buttons for player 2, eight buttons for player 4, and signature $20. The momentary movements of two mice may produce the signature, appearing as if players 3 and 4 held Right, but this is exceedingly unlikely. If player 3 is not pressing Right, and player 4 is not pressing Right, and the signature is present on both ports, **the controllers in both ports are a Four Score.**

The Famicom counterpart to the Four Score is the Hori 4 Players Adapter. It behaves just like a Four Score, with the ports wired so as to swap the signatures: $20 on $4016 D1 and $10 on $4017 D1.

##### Zapper

A Zapper has a photosensor (1=dark) on D3 and a trigger (1=half pulled) on D4. After a few lines into vblank, the photosensor should return dark. Strobe the controller ports and read $4017 nine times. If D3 is constant 1 and D4 is constant 0, **the controller is a Zapper.** A standard controller or mouse will never have D3=1, a correctly calibrated Arkanoid controller will never have D4 constant, and a Power Pad will have D3=1 starting at the ninth read. If both D3 and D4 are constant 1, the controller is either a Zapper with its trigger half pulled or a Power Pad with all buttons held down.

##### Arkanoid controller

An Arkanoid controller for NES has a fire button (1=pressed) on D3 and a control knob (serial) on D4. If D3 is constant 0 and D4 is not constant, **the controller is an Arkanoid controller.** If D3 is constant 1 and D4 is not constant, the controller could be an Arkanoid controller with the fire button held down or a Power Pad with buttons 1-2, 5-7, and 9-11 held down. Wait for the player to let go of the fire button.

##### Power Pad

The Power Pad has 8-bit serial on D3 and 4-bit serial on D4, in both cases followed by constant 1 values. We need not require the player to step off the Power Pad, just to not intentionally press all 12 buttons. If D3 is not constant, D4 is not constant, the bit corresponding to button 4 is 0, and the last 4 of the first 8 bits from D4 are 1, **the controller is a Power Pad.**

##### Mouse

A [Super NES Mouse](https://www.nesdev.org/wiki/Mouse) can be connected with an adapter to port 1 or 2 of an NES or AV Famicom or to the Famicom expansion port. It returns a 32-bit report on D0 or D1 whose 13th through 16th bits are the signature 0001. If this signature is present, **the controller is a SNES mouse.**

##### Standard controller

If D4 and D3 are constant 0, and the controller is not a mouse or Four Score, **it's probably a standard controller.** The hardwired controllers on a Famicom and the 7-pin ports on an NES or AV Famicom are connected to D0. A Famicom expansion port adapter adds two additional controllers on D1. In Famicom games with one or two players, the user expects to be able to use the expansion controllers as players 1 and 2 in case the hardwired controllers are worn.

The bits after the report aren't quite as predictable as they are with the other serial devices. The Super NES controller has four more buttons and four zero bits after the existing buttons. Some clone controllers return a stream of 0 after the report instead of a stream of 1.

#### Confirmation

Just because a controller is connected doesn't mean a player is holding it. Wait for a player to claim ownership of a controller before expecting further input from it.

Standard controller, Four Score Wait for an A (10000000) or Start (00010000) press. Mouse Show a sprite for the mouse pointer and controls for "Start" and the current mouse speed. Wait for the player to move the pointer over a control and press the left mouse button. Clicking the mouse speed changes it to the next setting; clicking Start confirms the mouse. Zapper Once a player pulls the trigger, brighten the screen and count scanlines until the photodiode goes bright. If it doesn't, the player shot offscreen. Arkanoid controller Wait for the fire button to be pressed. Power Pad Wait for button 4 (top right) to be 0 then 1.

<!-- /item: controller__controller-detection -->

## Controller port pinout

<!-- source: NESdev Wiki:Controller port pinout -->
<!-- item: controller__controller-port-pinout -->

**分類:** コントローラ

### 書式

`Controller port pinout`

最終編集: 2026-09-18T06:59:33Z rev 24287。出典: https://www.nesdev.org/wiki/Controller_port_pinout

### 説明

#### Pinout

```
                            +----------< $4017.D3          
                            | +--------< D0                
                            | | +------> OUT0             +------------------ GND
                            | | | +----> CLK              | +--------------<> AUDIO
                            | | | | +--< $4017.D4         | |           +---< D0
        .-                  | | | | |                     | |           |
 GND -- |O\              +-------------+               +-------------------+
 CLK <- |OO\ -- +5V       \ O O O O O /                 \ O O O O O O O O /
 OUT <- |OO| <- D3         \ O O O O /                   \ O O O O O O O /
  D0 -> |OO| <- D4          +-------+                     +-------------+
        '--'                 |   |                         |     |     |
                             |   +------ GND               |     |     +---- +5V
                             +---------- +5V               |     +---------: OUT0
                                                           +---------------> CLK
     NES port           9 pin famiclone port               15 pin famiclone port     
	 
 * Directions are relative to the jack on the from of console
 * $4017.D3/$4017.D4 are available only at port 2 in consoles equipped only with 2x9pin ports
 * AUDIO might not always be available
```

The 15-pin connector is a subset of the standard Famicom [expansion port](https://www.nesdev.org/wiki/Expansion_port).

Official [standard controllers](https://www.nesdev.org/wiki/Standard_controller) usually use a standard coloring for their wires:

| Signal | NES | Famicom player 1 | Famicom player 2 |
|---|---|---|---|
| +5V | **White** | **White** | **Blue** |
| OUT | **Orange** | **Orange** | **Yellow** |
| D0 | **Yellow** | **Red** | **Orange** |
| GND | **Brown** | **Brown** | **Red** |
| CLK | **Red** | **Yellow** | **White** |
| D2 | --- | --- | **Brown** |

#### Protection Diodes

Some PAL region systems have a set of diodes on the inside of the controller port which make it incompatible with NTSC controllers.<sup>[[1]](https://www.nesdev.org/wiki/Controller_port_pinout#cite_note-1)</sup>

```
+5V --|>|-- jack
 D3 --|>|-- jack
 D4 --|>|-- jack
 D0 --|>|-- jack
OUT --|<|-- jack
CLK --|<|-- jack
```

With these diodes, the OUT and CLK lines have to be pulled high by the controller, or else the controller can't receive these signals. See: [Standard controller: PAL](https://www.nesdev.org/wiki/Standard_controller#PAL)

These diodes are also present on the ports of the [Four Score](https://www.nesdev.org/wiki/Four_player_adapters) (NESE-034) accessory for this region.

#### Super NES

The [FC Twin](https://en.wikipedia.org/wiki/FC_Twin) NES/SNES combo clone uses Super NES controllers, whose pinout is as follows:<sup>[[2]](https://www.nesdev.org/wiki/Controller_port_pinout#cite_note-2)</sup>

```
 1 [oooo|ooo) 7  1:+5V  2:Clk  3:Out  4:D0  5:D1  6: I/O  7:Gnd
```

An adapter to use Super NES controllers on an NES (or NES controllers on an FC Twin) could be constructed as follows (leaving D3 and D4 unconnected):

```
        .-
 GND -- |7\
 CLK <- |21\ -- +5V
 OUT <- |3o| -- (D3)
  D0 -> |4o| -- (D4)
        '--'
```

1. Buy two controller extension cables, one for NES and one for Super NES, and cut them apart. Strip the cut ends to reveal a small amount of bare wire.
2. Using [inline splice technique](http://www.instructables.com/id/Master-a-perfect-inline-wire-splice-everytime/?ALLSTEPS), wrap each wire from one cable with the corresponding wire from the other cable.
3. With solder and a soldering iron, glue each wrapped pair together.
4. With electrical tape, wrap each joint to insulate it from the other wires.
5. Apply heat shrink around the whole assembly.

#### Notes

- The signal read by the CPU is logically inverted from the signal input on the D0-4 lines. A low voltage on D0 will be read as a 1 bit from $4016/4017.
- CLK will be low during reads from the CPU, then immediately return to high. This rising edge transition is used to clock the shift register inside the [standard controller](https://www.nesdev.org/wiki/Standard_controller).
- OUT is a signal latched and held from the last CPU write to $4016:0. For standard controller reads, the program will write a 1 to load the shift register, then return to 0 before reading the results.

#### Hardware design

- Famicom and NES controllers use single [4021](https://www.nesdev.org/wiki/4021) 8-step shift register for serial transmission (pressed button is shorted to GND by low-resistance rubber pad; VCC pull-ups are inside 4021)

```
      +-------
      | -----+
 BTN--+----- +-- GND
      | -----+
      +-------
```

- Cascading input is connected to GND, which results in returning 1 for reads greater than 8 (in contrary to most blob pads, where it returns 0).

- Rare model of non-blob IQ502 famiclone joypad uses [UM6582](https://www.nesdev.org/wiki/UM6582_pinout) chip which aggregates both serial encoder and square wave generator (for turbo buttons)

- Most famiclone pads use glob chip which integrates both serial encoder and turbo generator

- Pressing TURBOA (or TURBOB) causes short of A (or B) to the square wave generated by chip (or blob).

```
           TURBO A
            ----
 TURBO >----'  '--+
                  |
            ----  |
   GND -----'  '--+----> !A
             A
             
```

- Some joypads contains also buttons C and TURBO C (whose acts as pressing buttons A and B together); The SMD contact for that button contains three signals

- SNES joypads contain two 4021 or two WR545 chips chained together

```
           ,---v---.                 WR545#1  WR545#2  
       d0->|01   14|--VCC         d0  B       A
     DOUT<-|02   13|<-d1          d1  Y       X
       d4->|03   12|<-d2          d2  SEL     TL
       d5->|04   11|<-d3          d3  ST      TR
       d6->|05   10|<-DIN         d4  U       -
       d7->|06   09|<-CLOCK       d5  D       -
      GND--|07   08|<-STROBE      d6  L       -
           +-------+              d7  R       -
            WR545
```

#### See Also

- [Standard controller](https://www.nesdev.org/wiki/Standard_controller)
- [Expansion port](https://www.nesdev.org/wiki/Expansion_port)

#### References

1. [↑](https://www.nesdev.org/wiki/Controller_port_pinout#cite_ref-1) [Forum post](https://forums.nesdev.org/viewtopic.php?p=238272#p238272): explaining PAL controller diodes and their function.
2. [↑](https://www.nesdev.org/wiki/Controller_port_pinout#cite_ref-2) [superfamicom.org](https://wiki.superfamicom.org/schematics-ports-and-pinouts): Schematics, Ports, and Pinouts.

<!-- /item: controller__controller-port-pinout -->

## Controller reading

<!-- source: NESdev Wiki:Controller reading -->
<!-- item: controller__controller-reading -->

**分類:** コントローラ

### 書式

`Controller reading`

最終編集: 2026-04-25T02:39:38Z rev 23772。出典: https://www.nesdev.org/wiki/Controller_reading

### 説明

NES and Famicom controllers are operated through a register interface that is connected to the [controller port](https://www.nesdev.org/wiki/Controller_port_pinout) and [expansion port](https://www.nesdev.org/wiki/Expansion_port), as well as hardwired controllers on the Famicom.

For most [input devices](https://www.nesdev.org/wiki/Input_devices) a standard procedure is used for reading input:

1. Write 1 to $4016 to signal the controller to poll its input
2. Write 0 to $4016 to finish the poll
3. Read polled data one bit at a time from $4016 or $4017

#### $4016 Write

```
7  bit  0
---- ----
xxxx xEES
      |||
      ||+- Controller port latch bit
      ++-- Expansion port latch bits
```

The low 3 bits written to this register will be latched and held. Its output will be continuously available on the OUT line of the [controller port](https://www.nesdev.org/wiki/Controller_port_pinout), and the [expansion port](https://www.nesdev.org/wiki/Expansion_port).

Other bits are ignored.

On the [standard controller](https://www.nesdev.org/wiki/Standard_controller) this is connected to the parallel/serial control of a 4021 8-bit shift register. Writing 1 to $4016 causes the register to fill its parallel inputs from the buttons currently held. Writing 0 to $4016 returns it to serial mode, waiting to be read out one bit at a time. Most other [input devices](https://www.nesdev.org/wiki/Input_devices) operate in a similar way.

#### $4016 / $4017 Read

```
7  bit  0
---- ----
xxxD DDDD
|||+-++++- Input data lines D4 D3 D2 D1 D0
+++------- Open bus
```

Reading from this register causes a clock pulse to be sent to the [controller port](https://www.nesdev.org/wiki/Controller_port_pinout) CLK line on one controller, and one bit will be read from the connected input lines. $4016 reads only from controller port 1, and $4017 reads only from controller port 2. The read value is inverted: a high signal from the data line will read as 0, and a low signal will read as 1.

For most devices it is necessary to read several times from these registers to collect multiple output bits from the device.

The specific use of each data line depends on the [input device](https://www.nesdev.org/wiki/Input_devices) connected. For the standard controller and [Zapper](https://www.nesdev.org/wiki/Zapper) which commonly came with the NES/Famicom:

| Line | Used by |
|---|---|
| D0 | NES standard controller, Famicom hardwired controller |
| D1 | Famicom expansion port controller |
| D2 | Famicom microphone (controller 2 only) |
| D3 | Zapper light sense |
| D4 | Zapper trigger |

The NES [controller port](https://www.nesdev.org/wiki/Controller_port_pinout) makes only D0, D3 and D4 available for peripherals. The Famicom hardwired controllers connect to D0, and $4016.D2 (microphone) only. Some of the other lines can be connected through the [expansion port](https://www.nesdev.org/wiki/Expansion_port) on the Famicom. The NES expansion port was never used commercially, but connects all 5 data lines to both ports.

The [Four Score](https://www.nesdev.org/wiki/Four_player_adapters#Four_Score) multiplayer adapter for NES only passes D0 from the connected controllers.

##### Clock timing

The CLK line for controller port is *R/W nand (ADDRESS == $4016/$4017)* (i.e., CLK is low only when reading $4016/$4017, since R/W high means read). When this transitions from high to low, the buffer inside the NES latches the output of the controller data lines, and when it transitions from low to high, the shift register in the controller shifts one bit.<sup>[[1]](https://www.nesdev.org/wiki/Controller_reading#cite_note-1)</sup>

##### DPCM conflict

Using DPCM sample playback while trying to read the controller can cause problems because of a [bug in its hardware implementation](https://www.nesdev.org/wiki/Errata#APU_DMC).

If the [DMC](https://www.nesdev.org/wiki/APU_DMC) DMA is running, and happens to start a read in the same cycle that the CPU is trying to read from $4016 or $4017, the values read will become invalid. Since the address bus will change for one cycle, the shift register will see an extra rising clock edge (a "double clock"), and the shift register will drop a bit out. The program will see this as a **bit deletion** from the serial data. Not correcting for this results in spurious presses. On the [standard controller](https://www.nesdev.org/wiki/Standard_controller) this is most often seen as a right-press as a trailing 1 bit takes the place of the 8th bit of the report (right).

This glitch is fixed in the 2A07 CPU used in the PAL NES.

This detail is poorly represented in emulators.<sup>[[2]](https://www.nesdev.org/wiki/Controller_reading#cite_note-2)</sup> Because it is not normally a compatibility issue, many emulators do not simulate this glitch at all.

###### Multiple Read Solution

The standard solution used in most games using DMC will read the controller multiple times and compare the results to avoid this problem. This is not suitable for controllers that can't be reread, such as the [Super NES Mouse](https://www.nesdev.org/wiki/Super_NES_Mouse).

See: [Controller reading code](https://www.nesdev.org/wiki/Controller_reading_code)

###### Synchronized OAM Solution

The APU alternates between "get" and "put" cycles. OAM DMA synchronizes the CPU and APU such that the following cycle (usually an opcode fetch) is a "get". Because reads on a "get" cycle never overlap a glitch, a program on an NTSC NES can miss all the glitches by triggering an OAM DMA as the last thing in vblank just before reading the controller, so long as all $401x reads are spaced an even number of cycles apart.<sup>[[3]](https://www.nesdev.org/wiki/Controller_reading#cite_note-3)</sup> If the execution time of the read routine can span more than one DPCM sample fetch, additional care must be taken to align all CPU writes.<sup>[[4]](https://www.nesdev.org/wiki/Controller_reading#cite_note-4)</sup>

Because this is a relatively new discovery, many current emulated implementations of the DMC glitch may be inadequate for testing this technique.<sup>[[5]](https://www.nesdev.org/wiki/Controller_reading#cite_note-5)</sup> In Mesen 2, set a breakpoint on reading $4016-$4017 with `IsDma` as the condition. Hardware testing is recommended as well.

See: [Controller reading code: DPCM Safety using OAM DMA](https://www.nesdev.org/wiki/Controller_reading_code#DPCM_Safety_using_OAM_DMA)

##### Unconnected data lines and open bus

The behaviour of unconnected lines is more complicated. For the most part, unconnected lines are either pulled to 0, or exhibit [open bus](https://www.nesdev.org/wiki/Open_bus_behavior) behaviour.

|  | NES-001 $4016/$4017 | NES-101 $4016 | NES-101 $4017 | Famicom $4016 | Famicom $4017 |
|---|---|---|---|---|---|
| D0 | 0 if not connected | 0 if not connected | 0 if not connected<sup>[[6]](https://www.nesdev.org/wiki/Controller_reading#cite_note-famicom-pullup-6)</sup> | 0 if not connected<sup>[[6]](https://www.nesdev.org/wiki/Controller_reading#cite_note-famicom-pullup-6)</sup> |  |
| D1 | 0 if not connected | always 0 | 0 if not connected | 0 if not connected |  |
| D2 | 0 if not connected | open bus<sup>[[7]](https://www.nesdev.org/wiki/Controller_reading#cite_note-7)</sup> | always 0 | microphone on controller 2 | 0 if not connected |
| D3 | 0 if not connected | 0 if not connected | open bus | 0 if not connected |  |
| D4 | 0 if not connected | 0 if not connected | open bus | 0 if not connected |  |
| D5 | open bus |  |  |  |  |
| D6 |  |  |  |  |  |
| D7 |  |  |  |  |  |

#### See Also

- [Controller reading code](https://www.nesdev.org/wiki/Controller_reading_code)
- [Standard controller](https://www.nesdev.org/wiki/Standard_controller)
- [Input devices](https://www.nesdev.org/wiki/Input_devices)

#### References

1. [↑](https://www.nesdev.org/wiki/Controller_reading#cite_ref-1) [Forum post:](https://forums.nesdev.org/viewtopic.php?t=4116) DPCM generates extra $4016 read pulse
2. [↑](https://www.nesdev.org/wiki/Controller_reading#cite_ref-2) <http://forums.nesdev.org/viewtopic.php?p=231604#p231604>
3. [↑](https://www.nesdev.org/wiki/Controller_reading#cite_ref-3) [Forum post](https://forums.nesdev.org/viewtopic.php?p=171971): Rahsennor's OAM-synchronized controller read
4. [↑](https://www.nesdev.org/wiki/Controller_reading#cite_ref-4) [Forum post](https://forums.nesdev.org/viewtopic.php?p=231604#p231604): demonstration of how ROL instruction affects alignment for OAM DMA synchronized controller reading.
5. [↑](https://www.nesdev.org/wiki/Controller_reading#cite_ref-5) [Forum post](https://forums.nesdev.org/viewtopic.php?f=2&t=14319&start=15#p172194): as of May 2016, Nintendulator and Nestopia do not accurately emulate OAM-synchronized controller reading.
6. ↑ <sup>[6.0](https://www.nesdev.org/wiki/Controller_reading#cite_ref-famicom-pullup_6-0)</sup> <sup>[6.1](https://www.nesdev.org/wiki/Controller_reading#cite_ref-famicom-pullup_6-1)</sup> Famicom controllers are not user-replacable, however they can be easily disconnected (or even replaced with external connectors) after disassembling the console. In that case, $4016/$4017 D0 reads 0.
7. [↑](https://www.nesdev.org/wiki/Controller_reading#cite_ref-7) [Forum post](https://forums.nesdev.org/viewtopic.php?p=143759#p143759): Riding the open bus (NES-101 D2 behaviour)

<!-- /item: controller__controller-reading -->

## Controller reading code

<!-- source: NESdev Wiki:Controller reading code -->
<!-- item: controller__controller-reading-code -->

**分類:** コントローラ

### 書式

`Controller reading code`

最終編集: 2026-06-27T11:38:05Z rev 23961。出典: https://www.nesdev.org/wiki/Controller_reading_code

### 説明

This page contains example code for reading the [NES controller](https://www.nesdev.org/wiki/Standard_controller).

See also: [Controller reading](https://www.nesdev.org/wiki/Controller_reading)

#### Controller Reading Code

##### Basic Example

This is a tutorial example of the bare minimum needed to read the controller. It will explain the basic principles in detail, but once understood, you may wish to continue to the [Standard Read](https://www.nesdev.org/wiki/Controller_reading_code#Standard_Read_for_2_Controllers_and_Famicom) example that follows, as a more complete and ready-to-use code example.

This code describes an efficient method of reading the [standard controller](https://www.nesdev.org/wiki/Standard_controller) using [ca65](http://cc65.github.io/cc65/) syntax.

The result byte *buttons* should be placed in zero page to save a cycle each time through the loop.

```
; we reserve one byte for storing the data that is read from controller
.zeropage
buttons .res 1
```

When reading from *JOYPAD** what is read might be different from $01/$00 for various reasons. (See [Controller reading](https://www.nesdev.org/wiki/Controller_reading).) In this code the only concern is bit 0 read from *JOYPAD*.*.

```
JOYPAD1 = $4016
JOYPAD2 = $4017
```

This is the end result that will be stored in *buttons*. **1** if the button was pressed, **0** otherwise.

| bit | 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
|---|---|---|---|---|---|---|---|---|
| button | A | B | Select | Start | Up | Down | Left | Right |

This subroutine takes 132 cycles to execute but ignores the Famicom expansion controller. Many controller reading subroutines use the X or Y register to count 8 times through the loop. But this one uses a more clever [ring counter](https://en.wikipedia.org/wiki/Ring_counter) technique: $01 is loaded into the result first, and once eight bits are shifted in, the 1 bit will be shifted out, terminating the loop.

```
; At the same time that we strobe bit 0, we initialize the ring counter
; so we're hitting two birds with one stone here
readjoy:
    lda #$01
    ; While the strobe bit is set, buttons will be continuously reloaded.
    ; This means that reading from JOYPAD1 will only return the state of the
    ; first button: button A.
    sta JOYPAD1
    sta buttons
    lsr a        ; now A is 0
    ; By storing 0 into JOYPAD1, the strobe bit is cleared and the reloading stops.
    ; This allows all 8 buttons (newly reloaded) to be read from JOYPAD1.
    sta JOYPAD1
loop:
    lda JOYPAD1
    lsr a        ; bit 0 -> Carry
    rol buttons  ; Carry -> bit 0; bit 7 -> Carry
    bcc loop
    rts
```

Continue to the next example for a more complete read routine that handles both controllers and the standard Famicom expansion controllers.

##### Standard Read for 2 Controllers and Famicom

Adding support for controllers on the Famicom's DA15 expansion port and for player 2's controller is straightforward. Something similar to the following routine is used in most Famicom games. Even though the expansion port is unused on the NES, the unconnected bit will read as 0, so this solution works safely with both Famicom and NES hardware.

```
.zeropage
buttons: .res 2     ; space for 2 reads

.code
readjoyx2:
    ldx #$00
    jsr readjoyx    ; X=0: read controller 1
    inx
    ; fall through to readjoyx below, X=1: read controller 2

readjoyx:           ; X register = 0 for controller 1, 1 for controller 2
    lda #$01
    sta JOYPAD1
    sta buttons, x
    lsr a
    sta JOYPAD1
loop:
    lda JOYPAD1, x
    and #%00000011  ; ignore bits other than controller
    cmp #$01        ; Set carry if and only if nonzero
    rol buttons, x  ; Carry -> bit 0; but 7 -> Carry
    bcc loop
    rts
```

If playing DPCM samples, there is an additional reread step to prevent errors ([see below](https://www.nesdev.org/wiki/Controller_reading_code#DPCM_Safety_using_Repeated_Reads)).

Note that the **and #%00000011** to ignore bits is mandatory, as the upper bits of JOYPAD1 read are not guaranteed to be 1 or 0<sup>[[1]](https://www.nesdev.org/wiki/Controller_reading_code#cite_note-1)</sup>.

##### Alternative 2 Controllers Read

Alternatively, we could combine both controller reads into 1 loop with a single strobe, though this routine is not safe to use with DPCM samples playing ([see below](https://www.nesdev.org/wiki/Controller_reading_code#DPCM_Safety_using_Repeated_Reads)).

```
.zeropage
buttons: .res 2

.code
readjoy2:
    lda #$01
    sta JOYPAD1
    sta buttons+1 ; player 2's buttons double as a ring counter
    lsr a
    sta JOYPAD1
loop:
    lda JOYPAD1
    and #%00000011
    cmp #$01
    rol buttons+0
    lda JOYPAD2
    and #%00000011
    cmp #$01
    rol buttons+1
    bcc loop
    rts
```

##### DPCM Safety

---

The NTSC CPU has a bug where the [DMA](https://www.nesdev.org/wiki/DMA) that fetches DPCM sample data for the [APU's DMC channel](https://www.nesdev.org/wiki/APU_DMC) can cause extra reads of the joypads. This is fixed on PAL. For standard controllers, this bug results in at least one bit being deleted from the controller's serial report, causing the following buttons to be shifted over and usually resulting in the right direction appearing to be pressed. Software cannot directly detect that this bug has happened, so controller reading code in games using sampled audio has to be resilient against it. There are currently two approaches for dealing with this problem, each with significant pros and cons.

Note that both approaches share some limitations:

- They may become unsafe if interrupted by NMI or IRQ.
- Poor support across most emulators can make it hard to know if the code works correctly on hardware.
- Using third party controllers may make testing harder: official standard controllers shift in 1's on extra reads that cause obvious errant right presses, while third party controllers may shift in 0's.
- It is possible for joypad state to corrupt even if the controller reading code works as intended. Any read from $4000-401F provides an opportunity for DMC DMA to trigger a joypad read, and this can cause controllers with state that is slow or impossible to recover (e.g. [Arkanoid controller](https://www.nesdev.org/wiki/Arkanoid_controller)) to lose that state before the controllers are intentionally read. Some sound engines cause such reads by doing indexed stores to sound registers. For controllers with normal strobe behavior where the full current state is immediately loaded on strobe, this is not a problem.

Neither approach is a one-size-fits-all solution; there are cases where one or the other solution does not work.

###### DPCM Safety using Repeated Reads

Controllers can be read safely by quickly reading a controller twice, checking whether the reads match, and re-reading if they don't until the two most recent reads do match. This method was used by commercial games<sup>[[2]](https://www.nesdev.org/wiki/Controller_reading_code#cite_note-2)</sup> and was the only solution known at the time, though not all implementations of it work properly.

```
readjoy2_safe:
    ldx #$00
    jsr readjoyx_safe  ; X=0: safe read controller 1
    inx
    ; fall through to readjoyx_safe, X=1: safe read controller 2

readjoyx_safe:
    jsr readjoyx
reread:
    lda buttons, x
    pha
    jsr readjoyx
    pla
    cmp buttons, x
    bne reread
    rts
```

Note that the time between the start of one read and the end of the next read must be less than the length of the fastest DMC fetch period minus 4 (428 cycles). This is because multiple bit deletions could cause both passes to result in the same incorrect data. For this reason, it is normal to read controllers one at a time with this method, rather than attempting both at once. (Note: `readjoy2` above takes too long to be suitable.) [*Gimmick!* has such a bug](https://www.nesdev.org/wiki/Game_bugs) resulting from trying to read both at once.

Most often a controller will be read 2 times, and 3 or 4 in the case of a DPCM corruption, or the player pressing a button during the read. With the assistance of tools, a malicious controller input could change the buttons on every read, holding it in this reread loop indefinitely<sup>[[3]](https://www.nesdev.org/wiki/Controller_reading_code#cite_note-3)</sup><sup>[[4]](https://www.nesdev.org/wiki/Controller_reading_code#cite_note-4)</sup>, but this is generally not an important edge case to account for.

This approach to DPCM safety has these benefits:

- The code is easy to understand and modify.
- It is position-independent: branching across page boundaries does not inherently break it, and it can be done at any time in the frame.
- It works in all emulators, even if they don't implement the bug correctly or at all.

It also has these drawbacks:

- Repeated reads cannot be used for controllers that lose state on reads (e.g. [SNES mouse](https://www.nesdev.org/wiki/Super_NES_Mouse)), take a long time before data is available to read again (e.g. [Arkanoid controller](https://www.nesdev.org/wiki/Arkanoid_controller)), or have too much data to read twice within the cycle budget (e.g. [Famicom Network Controller](https://www.nesdev.org/wiki/Famicom_Network_Controller)).
- It can be hard to know if the code is safe:
  - The budget limitations are not obvious because of obscure edge cases with the bug. All joypad reads for 2 complete passes must finish within one DMC period minus 4 (usually 428 cycles). Reading both controllers in a single pass takes too long; they must be handled individually.
  - Hardware differences can make real hardware testing difficult: the bug behaves one way on the AV Famicom and NES, and another way on other Famicom models. The Famicom behavior may mitigate the bug when using repeated reads.
  - Even most accurate emulators don't emulate all the ways repeated reads can fail. Mesen v2 does and is recommended.
- This approach does not prevent the bug, it merely works around it, so other negative side effects of the bug still happen:
  - The sample byte read by the APU can be corrupted when the bug occurs. However, it is difficult to hear this corruption.
  - The APU's frame IRQ may be lost when the bug occurs. However, this feature is very rarely used.
- It makes controller reads take at least twice as long and does not guarantee a maximum runtime. Normally, it will take up to 4 passes.

###### DPCM Safety using OAM DMA

Because halts for DPCM fetches have very specific timing, it is possible to get glitch-free controller reads by timing all **$4016** and **$4017** reads to fall on one cycle parity. This is because the CPU alternates between two kinds of cycles: 'get' and 'put'. DPCM fetches normally occur only on put cycles, and because the first cycle after OAM DMA is normally guaranteed to be a get cycle, timed code can use OAM DMA to ensure the joypad reads land on get cycles. <sup>[[5]](https://www.nesdev.org/wiki/Controller_reading_code#cite_note-5)</sup> This is a relatively new technique and is not supported by several older emulators<sup>[[6]](https://www.nesdev.org/wiki/Controller_reading_code#cite_note-6)</sup>, but generally works in currently-supported emulators. In the following example code, the controller1 and controller2 labels must be in zeropage for the timing to work.

This solution might be ideal, using fewer cycles than doing repeated reads, and taking a consistent amount of time. It can also be adapted for DPCM-conflict free reading of controllers that require a longer report, like [four player adapters](https://www.nesdev.org/wiki/Four_player_adapters) or the [SNES mouse](https://www.nesdev.org/wiki/Super_NES_Mouse) (see notes below).

However, unlike the repeated reads solution, it can't be executed at any time. Instead it must be integrated into your NMI routine to coincide with your sprite OAM DMA once per frame.

```
    lda #OAM
    sta $4014          ; ------ OAM DMA ------
    ldx #1             ; get put          <- strobe code must take an odd number of cycles total
    stx buttons+0      ; get put get      <- buttons must be in the zeropage
    stx $4016          ; put get put get
    dex                ; put get
    stx $4016          ; put get put get
loop:
    lda $4017          ; put get put GET  <- loop code must take an even number of cycles total
    and #3             ; put get
    cmp #1             ; put get
    rol buttons+1, x   ; put get put get put get (X = 0; waste 1 cycle for alignment)
    lda $4016          ; put get put GET
    and #3             ; put get
    cmp #1             ; put get
    rol buttons+0      ; put get put get put
    bcc loop           ; get put [get]    <- this branch must not be allowed to cross a page
```

Note that this example routine only reads two 8-bit controllers and does not take enough time to span more than one DPCM fetch. Routines longer than this must contend with two additional constraints:

- When DMC DMA is delayed by an odd number of cycles, it takes 3 cycles instead of 4, changing the cycle parity. If extending this function to read more bits, care must be taken so that *all* CPU write cycles are aligned. Instructions with a single write cycle must align the write to avoid conflict with the DPCM fetch, and double-write instructions like ROL need to align both writes so that the DPCM fetch falls on the first write.<sup>[[7]](https://www.nesdev.org/wiki/Controller_reading_code#cite_note-7)</sup> If an interrupt can occur during the routine, it must be aligned so the fetch can only fall on the second of the three automatic stack writes.
- When DMC DMA occurs near the end of OAM DMA, it steals an odd number of cycles, inverting the cycle parity. Every DMC period after that, a misaligned DPCM fetch will occur. Care must be taken to ensure this does not land on a joypad read. For longer functions, these misaligned cases can be resynced by landing the DPCM fetch on a single write cycle.

See [DMA](https://www.nesdev.org/wiki/DMA) for detailed information on DMA timing. However, game developers writing synced code may find it easier to consider just the specific case of DMC DMA used for reloading the sample buffer. These timings do not apply to the initial DMC DMA load caused by writing to $4015, and they are not sufficient for emulating DMA timings; emulator authors should refer to [DMA](https://www.nesdev.org/wiki/DMA) for comprehensive information. A DMC DMA reload takes these cycle counts in these cases:

- 4 cycles if it falls on a CPU read cycle
- 3 cycles if it falls on an odd number of CPU write cycles
- 4 cycles if it falls on an even number of CPU write cycles
- An even number of cycles if it occurs during OAM DMA
- An odd number of cycles if it occurs at the end of OAM DMA (changing cycle parity for the following code)

This approach to DPCM safety has these benefits:

- It can support any controller because it only does one pass and has no cycle budget.
- It is nearly as fast as standard reads.
- It avoids the bug and thus does not corrupt the sample byte or interfere with the APU's frame IRQ.

It also has these drawbacks:

- It uses timed code and relies on complicated DMA behavior, so it is harder to understand and modify.
- Moving the code can break it by causing branches to cross a page boundary, changing the timing.
- It must directly follow OAM DMA. Unusual features that skip OAM DMA on gameplay frames are not compatible with this approach. (On lag frames, normally both OAM DMA and controller reads are skipped. This is not a problem for synced reads.)
- It does not work in emulators that emulate the bug but have incorrect DMA timing (e.g. Nestopia). Many modern emulators either don't emulate the bug or have correct-enough DMA timing.
- Synced code that lasts longer than one DMC period minus 4 (usually 428 cycles) is difficult to write correctly. This is because write cycles must also be synced and specific desync cases occur if DMC DMA lands at the end of OAM DMA. However, this is the only approach that supports code of this length.

#### Other Useful Operations

##### Button Flags

It is helpful to define the buttons as a series of bit flags:

```
BUTTON_A      = 1 << 7
BUTTON_B      = 1 << 6
BUTTON_SELECT = 1 << 5
BUTTON_START  = 1 << 4
BUTTON_UP     = 1 << 3
BUTTON_DOWN   = 1 << 2
BUTTON_LEFT   = 1 << 1
BUTTON_RIGHT  = 1 << 0
```

And then buttons can be checked as follows:

```
    lda buttons
    and #BUTTON_A | BUTTON_B
    beq notPressingAorB
    ; Handle presses.
notPressingAorB:
```

##### Calculating Presses and Releases

To calculate newly pressed and newly released buttons by comparing against the last frame's buttons:

```
    ; newly pressed buttons: not held last frame, and held now
    lda last_frame_buttons, x
    eor #%11111111
    and buttons, x
    sta pressed_buttons, x

    ; newly released buttons: not held now, and held last frame
    lda buttons, x
    eor #%11111111
    and last_frame_buttons, x
    sta released_buttons, x
```

##### Directional Safety

Opposing directions (Up+Down and Left+Right) are possible on non-standard controllers, or even on a worn out standard one. Both directions can be tested for at the same time in an efficient bitwise operation:

```
    lda buttons, x
    and #%00001010    ; Compare Up and Left...
    lsr a
    and buttons, x    ; to Down and Right
    beq not_opposing
        ; Use previous frame's directions
        lda buttons, x
        eor last_frame_buttons, x
        and #%11110000
        eor last_frame_buttons, x
        sta buttons, x
    not_opposing:
```

Diagonal directions can also be detected at the same time as opposing ones, by testing if more than 1 directional bit is set. This could be used as part of a 4-way joystick style control scheme:

```
    lda buttons, x
    and #%00001111    ; If A & (A - 1) is nonzero, A has more than one bit set
    beq not_diagonal
    sec
    sbc #1
    and buttons, x
    beq not_diagonal
        ; Use previous frame's directions
        lda buttons, x
        eor last_frame_buttons, x
        and #%11110000
        eor last_frame_buttons, x
        sta buttons, x
    not_diagonal:
```

As an example, the code above rejects the detected cases by using the direction bits from the previous frame, but depending on the situation another response might be more appropriate (e.g. cancel just the opposing bits, or clear all directions).

#### External Examples

- [Forum post:](http://forums.nesdev.org/viewtopic.php?t=4124) Blargg's DMC-fortified controller read routine
- [Forum post:](http://forums.nesdev.org/viewtopic.php?p=171971) Rahsennor's OAM-synchronized controller read
- [Forum post:](http://forums.nesdev.org/viewtopic.php?f=2&t=14197) Drag's bitwise DMC-safe controller reading
- [pads.s:](https://github.com/pinobatch/nrom-template/blob/master/src/pads.s) pinobatch's NROM-template controller read routine

#### References

1. [↑](https://www.nesdev.org/wiki/Controller_reading_code#cite_ref-1) [Controller reading: Unconnected data lines and open bus](https://www.nesdev.org/wiki/Controller_reading#Unconnected_data_lines_and_open_bus)
2. [↑](https://www.nesdev.org/wiki/Controller_reading_code#cite_ref-2) [Super Mario Bros. 3 controller reread method](https://forums.nesdev.org/viewtopic.php?p=151720#p151720)
3. [↑](https://www.nesdev.org/wiki/Controller_reading_code#cite_ref-3) [Ars Technica: How to beat Super Mario Bros. 3 in less than a second](https://arstechnica.com/gaming/2016/07/how-to-beat-super-mario-bros-3-in-less-than-a-second/)
4. [↑](https://www.nesdev.org/wiki/Controller_reading_code#cite_ref-4) <https://tasvideos.org/6466S> Tool-Assisted Speedrun of Super Mario Bros. 3 which first demonstrated abusing controller reread routines.
5. [↑](https://www.nesdev.org/wiki/Controller_reading_code#cite_ref-5) [Forum post:](http://forums.nesdev.org/viewtopic.php?p=171971) Rahsennor's OAM-synchronized controller read
6. [↑](https://www.nesdev.org/wiki/Controller_reading_code#cite_ref-6) [Forum post:](http://forums.nesdev.org/viewtopic.php?f=2&t=14319&start=15#p172099) as of May 2016, Nintendulator and Nestopia do not accurately emulate OAM-synchronized controller reading.
7. [↑](https://www.nesdev.org/wiki/Controller_reading_code#cite_ref-7) [Forum post:](https://forums.nesdev.org/viewtopic.php?p=231604#p231604) demonstration of how ROL instruction affects alignment for OAM DMA synchronized controller reading.

<!-- /item: controller__controller-reading-code -->

## Doremikko Keyboard

<!-- source: NESdev Wiki:Doremikko Keyboard -->
<!-- item: controller__doremikko-keyboard -->

**分類:** コントローラ

### 書式

`Doremikko Keyboard`

最終編集: 2026-10-20T03:57:58Z rev 24479。出典: https://www.nesdev.org/wiki/Doremikko_Keyboard

### 説明

The Doremikko Keyboard is a 36-key piano keyboard released by Konami alongside the pack-in [FDS](https://www.nesdev.org/wiki/Family_Computer_Disk_System) game *DoReMikko*.

The keyboard uses common matrix logic similar to the [Family BASIC Keyboard](https://www.nesdev.org/wiki/Family_BASIC_Keyboard) but with diodes for [N-key rollover](https://en.wikipedia.org/wiki/N-key_rollover) (as typical for musical applications). The keyboard does not contain any sound hardware.

#### Keyboard map

```
 _____________________________________________
|  _________________________________________  |
| | U U U | U U | U U U | U U | U U U | U U | |
| | U U U | U U | U U U | U U | U U U | U U | | Keys
| | | | | | | | | | | | | | | | | | | | | | | |
|_|_|_|_|_|_|_|_|_|_|_|_|_|_|_|_|_|_|_|_|_|_|_|
   F G A B C D E F G A B C D E F G A B C D E    Notes
  |-------><------------><------------><----|   Octaves
    1..7        8..19    |   20..31    32..36   Key Numbers
                         |
                      Middle C
```

(ASCII art courtesy nocash)

There are 21 white keys and 15 black keys for a total of 36 keys spanning two + two-half octaves.

#### Interface

##### Input ($4016 write)

```
7  bit  0
---- ----
xxxx xxRI
       ||
       |+-- Increment row (TODO: 0->1 or 1->0 transition?)
       +--- 1: Reset to first row (TODO: does this also reset the column?)
```

##### Output ($4017 read)

```
7  bit  0
---- ----
xxxK KKKx
   | |||
   +-+++--- Receive key status of currently selected row/column.
```

Reading this register toggles between the two columns. Any key that is held down, will read back as 1.

*DoReMikko* doesn't appear to perform long manual delays during the polling process, so there may not be any parasitic capacitances to account for compared to other devices with common matrix logic.

#### Matrix

This below matrix maps the row/column to their corresponding key number. Blank entries have unknown contents, and rows beyond 6 are yet to be determined.

|  | Column 0 | Column 1 |  |  |  |  |  |  |
|---|---|---|---|---|---|---|---|---|
| $4017 bit | 4 | 3 | 2 | 1 | 4 | 3 | 2 | 1 |
| Row 0 |  |  |  |  |  |  | 2 | 1 |
| Row 1 | 6 | 5 | 4 | 3 |  |  | 8 | 7 |
| Row 2 | 12 | 11 | 10 | 9 |  |  | 14 | 13 |
| Row 3 | 18 | 17 | 16 | 15 |  |  | 20 | 19 |
| Row 4 | 24 | 23 | 22 | 21 |  |  | 26 | 25 |
| Row 5 | 30 | 29 | 28 | 27 |  |  | 32 | 31 |
| Row 6 | 36 | 35 | 34 | 33 |  |  |  |  |

#### References

- [nocash's documentation](https://problemkaputt.de/everynes.htm#controllerspianokeyboards)
- [Forum thread with board photos](https://forums.nesdev.org/viewtopic.php?p=300884)

<!-- /item: controller__doremikko-keyboard -->

## Exciting Boxing Punching Bag

<!-- source: NESdev Wiki:Exciting Boxing Punching Bag -->
<!-- item: controller__exciting-boxing-punching-bag -->

**分類:** コントローラ

### 書式

`Exciting Boxing Punching Bag`

最終編集: 2023-01-19T01:44:02Z rev 20260。出典: https://www.nesdev.org/wiki/Exciting_Boxing_Punching_Bag

### 説明

This punching bag/doll is used in a single game:

- *Exciting Boxing*

It contains 8 sensors, each returned as a single bit when reading $4017:

- Left/Right Hook
- Left/Right Jab
- Left/Right Move
- Straight
- Body

#### Hardware interface

##### Input ($4016 write)

```
7  bit  0
---- ----
xxxx xxAx
       |
       +- Select output sensors (see below)
      
```

##### Output ($4017 read)

```
7  bit  0
---- ----
xxxE DCBx
   | |||
   | ||+-- Left Hook (A = 0), Left Jab (A = 1)
   | |+--- Move Right (A = 0), Body (A = 1)
   | +---- Move Left (A = 0), Right Jab (A = 1)
   +------ Right Hook (A = 0), Straight (A = 1)
```

#### See Also

- [image and English description](https://famicomworld.com/system/controllers/exciting-boxing/)

<!-- /item: controller__exciting-boxing-punching-bag -->

## FAM-NET Keyboard

<!-- source: NESdev Wiki:FAM-NET Keyboard -->
<!-- item: controller__fam-net-keyboard -->

**分類:** コントローラ

### 書式

`FAM-NET Keyboard`

最終編集: 2022-03-07T10:48:44Z rev 19217。出典: https://www.nesdev.org/wiki/FAM-NET_Keyboard

### 説明

The FAM-NET Keyboard is a stripped-down [Family BASIC Keyboard](https://www.nesdev.org/wiki/Family_BASIC_Keyboard) intended for use with the FAM-NET modem. It has only 16 keys and no support for the [Family BASIC Data Recorder](https://www.nesdev.org/wiki/Family_BASIC_Data_Recorder), but is otherwise functionally identical. The mapping from FAM-NET keys to Family BASIC keys is as follows:

```
FAM-NET Keyboard | Family BASIC Keyboard
-----------------+----------------------
            LINE | F1
               ← | ←
               • | .
              EB | F7
               0 | 0
               1 | 1
               2 | 2
               3 | 3
               4 | 4
               5 | 5
               6 | 6
               7 | 7
               8 | 8
               9 | 9
               * | SPACE
               # | RETURN
```

The FAM-NET I and II modems both come with a keyboard. They are believed to be the same, but this has not been confirmed. This information is based on the FAM-NET I version.

<!-- /item: controller__fam-net-keyboard -->

## Famicom Network Controller

<!-- source: NESdev Wiki:Famicom Network Controller -->
<!-- item: controller__famicom-network-controller -->

**分類:** コントローラ

### 書式

`Famicom Network Controller`

最終編集: 2026-06-27T05:39:12Z rev 23959。出典: https://www.nesdev.org/wiki/Famicom_Network_Controller

### 説明

［画像: [File:Nintendo-Famicom-Modem-Controller.jpg](https://www.nesdev.org/wiki/File:Nintendo-Famicom-Modem-Controller.jpg)] Famicom Network Controller

The Famicom Network Controller (HVC-051) is a 23-button controller for use with the [Famicom Network System](https://www.nesdev.org/wiki/Family_Computer_Network_System). It is essentially a [standard controller](https://www.nesdev.org/wiki/Standard_controller) that adds a number pad, and can be used with normal games.

#### Layout

```
 .------------------------------------------.
 | (<)   (>)  (1) (2) (3) (*) (C)           |
 | SEL _ STA                        (END)   |
 |   _| |_    (4) (5) (6) (#) (.)           |
 |  |_   _|                                 |
 |    |_|     (7) (8) (9) (  0  )  (B)  (A) |
 '------------------------------------------'
```

(ASCII art courtesy Nocash)

- The Select button has the additional text 前ぺージ = Previous Page
- The Start button has the additional text 次ページ = Next Page
- The B button has the additional text 目次 = Table of Contents
- The A button has the additional text 実行 = Execute
- The button marked "END" instead has the text 通信終了 = End of Communication

#### Protocol

The protocol looks like a standard Famicom [expansion port](https://www.nesdev.org/wiki/Expansion_port) controller, returning its result via reads from $4016 D1. After the initial eight reads, the following sixteen reads return the following bits in order:

```
 0-7 - see Standard controller
 8 - 0
 9 - 1
10 - 2
11 - 3
12 - 4
13 - 5
14 - 6
15 - 7
16 - 8
17 - 9
18 - *
19 - #
20 - .
21 - C
22 - (Always 0)
23 - 通信終了
```

Like the standard controller, reads after the first 24 read as logic 1.

#### See also

- [Super Famicom NTT Data Keypad](https://www.nesdev.org/wiki/Super_Famicom_NTT_Data_Keypad) - The equivalent Super Famicom controller with a number pad.

#### Sources

- [Raphnet](https://www.raphnet.net/divers/famicom_network_controller_hvc_051/index_en.php)
- [astro187 on the forum](https://forums.nesdev.org/viewtopic.php?p=247107#p247107)

<!-- /item: controller__famicom-network-controller -->

## Family BASIC Keyboard

<!-- source: NESdev Wiki:Family BASIC Keyboard -->
<!-- item: controller__family-basic-keyboard -->

**分類:** コントローラ

### 書式

`Family BASIC Keyboard`

最終編集: 2026-10-20T04:00:15Z rev 24480。出典: https://www.nesdev.org/wiki/Family_BASIC_Keyboard

### 説明

The Family BASIC Keyboard (**HVC-007**) is a peripheral that was released with the *Family BASIC* package in 1984. With the [data recorder](https://www.nesdev.org/wiki/Family_BASIC_Data_Recorder) that could be attached to it, it allowed the [Famicom](https://www.nesdev.org/wiki/Family_Computer) to have the abilities of the average home computer of around that time (including using cassette tape to load/store data in supported games). It is a generic 72 button keyboard (using common matrix logic) which is connected to the Famicom's [expansion port](https://www.nesdev.org/wiki/Expansion_port#Famicom).

#### Keyboard map

［画像: [File:Famicom keyboard.jpg](https://www.nesdev.org/wiki/File:Famicom_keyboard.jpg)] Top-down photo of keyboard layout

［画像: [File:画像](https://www.nesdev.org/wiki/File:%E7%94%BB%E5%83%8F)]

In text format:

```
F1  F2  F3  F4  F5  F6  F7  F8
 1 2 3 4 5 6 7 8 9 0 - ^ ¥ STOP    CH* INS DEL
ESC Q W E R T Y U I O P @ [ RETURN     UP
CTR A S D F G H J K L ; : ] KANA   LEFT RIGHT
SHIFT Z X C V B N M , . / _ SHIFT     DOWN
       GRPH   SPACE

* CH = CLR HOME
```

If you have proper font support, with full-width spaces (i.e. "=" is above "-"):

```

　　　Ｆ１　　　　　　Ｆ２　　　　　　Ｆ３　　　　　　Ｆ４　　　　　　Ｆ５　　　　　　Ｆ６　　　　　　Ｆ７　　　　　　Ｆ８

　　　　！　　　＂　　　＃　　　＄　　　％　　　＆　　　＇　　　（　　　）　　　　　　　＝
　　　１　ァ　２　ィ　３　ゥ　４　ェ　５　ォ　６　　　７　　　８　　　９　　　０　　　－　　　＾　　　￥　　　 STOP
　　　　ア　　　イ　　　ウ　　　エ　　　オ　　　ナ　　　ニ　　　ヌ　　　ネ　　　ノ　　　ラ　　　リ　　　ル　　　　　　　　ＣＬＲ
　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　ＩＮＳ　ＤＥＬ
　ＥＳＣ　Ｑ　　　Ｗ　　　Ｅ　　　Ｒ　　　Ｔ　　　Ｙ　パ　Ｕ　ピ　Ｉ　プ　Ｏ　ペ　Ｐ　ポ　＠　　　［　「　ＲＥＴＵＲＮ　　 HOME
　　　　　　カ　　　キ　　　ク　　　ケ　　　コ　　　ハ　　　ヒ　　　フ　　　ヘ　　　ホ　　　レ　　　ロ

　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　＋　　　＊　　　　　　　　　　　　　　　　　▲
　　ＣＴＲ　Ａ　　　Ｓ　　　Ｄ　　　Ｆ　　　Ｇ　　　Ｈ　　　Ｊ　　　Ｋ　　　Ｌ　　　；　　　：　　　］　」　 カナ
　　　　　　　サ　　　シ　　　ス　　　セ　　　ソ　　　マ　　　ミ　　　ム　　　メ　　　モ　　　ー　　　。

　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　〈　　　〉　　　？　　　␣　　　　　　　　　　　　　◀　　　　　　　▶
ＳＨＩＦＴ　　Ｚ　　　Ｘ　　　Ｃ　　　Ｖ　　　Ｂ　　　Ｎ　　　Ｍ　　　，　　　．　　　／　　　　　　　　ＳＨＩＦＴ
　　　　　　　　タ　　　チ　　　ツ　　　テ　　　ト　　　ヤ　　　ユ　　　ヨ　　　ワ　　　ヲ　　　ン
　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　　▼

　　　　　　　　　　　 GRPH ［．．．．．．．．．．．．ＳＰＡＣＥ．．．．．．．．．．．．］
```

Mind that the DEL key function is actually that of *Backspace* we all know and love.

#### Hardware interface

##### Input ($4016 write)

```
7  bit  0
---- ----
xxxx xKCR
      |||
      ||+-- Reset the keyboard to the first row.
      |+--- Select column, row is incremented if this bit goes from high to low.
      +---- Enable keyboard matrix (if 0, all voltages inside the keyboard will be 5V, reading back as logical 0 always)
```

Incrementing the row from the (keyless) 10th row will cause it to wrap back to the first row.

##### Output ($4017 read)

```
7  bit  0
---- ----
xxxK KKKx
   | |||
   +-+++--- Receive key status of currently selected row/column.
```

Any key that is held down, will read back as 0.

($4016 reads from the data recorder.)

Similar to the [Family Trainer Mat](https://www.nesdev.org/wiki/Power_Pad), there are parasitic capacitances that the program must wait for to get a valid result. Family BASIC and the [FDS BIOS](https://www.nesdev.org/wiki/FDS_BIOS#Other_BIOS_calls) wait at least 12 cycles (16 if load instructions are considered) between resetting the keyboard and reselecting column 0, and approximately 50 cycles after selecting each column before assuming the output is valid.

#### Usage

Family BASIC and the FDS BIOS read the keyboard state with the following procedure:

1. Write $05 to $4016 (reset to row 0, column 0), followed by 6 NOPs (12 cycles)
2. Write $04 to $4016 (select column 0, next row if not just reset), followed by a delay of ~50 cycles
3. Read column 0 data from $4017
4. Write $06 to $4016 (select column 1), followed by a delay of ~50 cycles
5. Read column 1 data from $4017
6. Repeat steps 2-5 eight more times

Differences between Family BASIC and the FDS BIOS:

- The FDS BIOS terminates the routine early if all keys are pressed on column 0 of any row (it determines that the keyboard is disconnected). Family BASIC always reads all rows/columns.
- The FDS BIOS writes to $4016 with bit 2 clear at the end of the routine (thus disabling the keyboard matrix), but Family BASIC does not.

There are currently no known commercial [FDS](https://www.nesdev.org/wiki/Family_Computer_Disk_System) games which use the BIOS routine for keyboard reading<sup>[[footnotes 1]](https://www.nesdev.org/wiki/Family_BASIC_Keyboard#cite_note-1)</sup>.

#### Matrix

|  | Column 0 | Column 1 |  |  |  |  |  |  |
|---|---|---|---|---|---|---|---|---|
| $4017 bit | 4 | 3 | 2 | 1 | 4 | 3 | 2 | 1 |
| Row 0 | ] | [ | RETURN | F8 | STOP | ¥ | RSHIFT | KANA |
| Row 1 | ; | : | @ | F7 | ^ | - | / | _ |
| Row 2 | K | L | O | F6 | 0 | P | , | . |
| Row 3 | J | U | I | F5 | 8 | 9 | N | M |
| Row 4 | H | G | Y | F4 | 6 | 7 | V | B |
| Row 5 | D | R | T | F3 | 4 | 5 | C | F |
| Row 6 | A | S | W | F2 | 3 | E | Z | X |
| Row 7 | CTR | Q | ESC | F1 | 2 | 1 | GRPH | LSHIFT |
| Row 8 | LEFT | RIGHT | UP | CLR HOME | INS | DEL | SPACE | DOWN |

#### Hardware

The Family BASIC Keyboard is implemented using a CD4017 decade counter (to scan the rows of the keyboard matrix), a CD4019 quad AND-OR gate, and one sixth of a CD4069 hex inverter. The latter two are combined to make a quad 1-of-2 selector, equivalent to a CD4519 or a 74'157. (Another three inverters are used to interface to the Family BASIC Data Recorder)

#### Miscellaneous

- Unlike the PC keyboard, but similar to the Commodore 64 keyboard, the sixteen keys corresponding to ASCII $2C-$3B all specify the ASCII code point should be XORed with $10 when the SHIFT key is pressed. This can be used to simplify the keyboard decoding logic in your program.
- There is no backslash key, however, historical reasons have given to using the yen key and symbol for the same meaning.
- The kana are arranged in (grid) alphabetical order, not in the way that modern Japanese computers are.

#### Keyboard detection in other games

*Lode Runner* allows saving level data to tape by pressing Select during Edit Mode, but will only provide that option if it detects the Family BASIC Keyboard. The detection procedure (CPU $E9B8) selects the tenth row and expects $4017 AND $1E to return $1E, then writes $00 to $4016 to disable the keyboard and expects $4017 AND $1E to return $00.

#### See Also

- Standalone Family BASIC Keyboard tests:
  - [Key status report only](http://rdev.php.xdomain.jp/makimura/archive/homebrew/keyboard-input-test)
  - [Key status report + display](http://rdev.php.xdomain.jp/makimura/archive/homebrew/keyboard-input-test2)
  - [FDS keyboard test](https://www.romhacking.net/homebrew/124/) (single key display, uses BIOS routine)

#### Notes

1. [↑](https://www.nesdev.org/wiki/Family_BASIC_Keyboard#cite_ref-1) [Forum post:](https://forums.nesdev.org/viewtopic.php?p=301835#p301835) The NES version of *Zanac* reuses the FDS BIOS keyboard reading routine for its debug mode, but the FDS version does not appear to use it.

#### References

- Reverse-engineered schematics by [Enri](http://cmpslv3.stars.ne.jp/):
  - <http://cmpslv3.stars.ne.jp/Famic/Fambas.htm>
  - Also available [here](https://web.archive.org/web/20141124200942/http://atariusa.com/Famicom_Schematics/FC%20Family%20Basic%20Keyboard%20and%20Sound%20Circuit%20Schematic.png) and [here](https://web.archive.org/web/20141124200941/http://atariusa.com/Famicom_Schematics/FC%20Keyboard%20Key%20Schematic.png)
- Photographs of the keyboard by [Evan-Amos](https://commons.wikimedia.org/wiki/File:Nintendo-Famicom-Family-Basic-Keyboard-wCart.jpg)
- [Stylized keycaps diagram](http://www.pfu.fujitsu.com/hhkeyboard/kb_collection/images/hvc-007.gif) from [PFU's Happy Hacking Keyboard keyboard history library](http://www.pfu.fujitsu.com/hhkeyboard/kb_collection/)

<!-- /item: controller__family-basic-keyboard -->

## Four player adapters

<!-- source: NESdev Wiki:Four player adapters -->
<!-- item: controller__four-player-adapters -->

**分類:** コントローラ

### 書式

`Four player adapters`

最終編集: 2025-10-13T23:52:51Z rev 23127。出典: https://www.nesdev.org/wiki/Four_player_adapters

### 説明

Four player adapters are devices that plug into controller or expansion ports and provide additional ports. These ports can be used as alternatives to hardwired controllers or for multiplayer with more than 2 simultaneous players. Contemporary adapters allow some consoles to interface with up to 8 controllers. These adapters come in multiple forms, each with their own interfaces and limitations.

### Adapters

#### "Simple" Famicom adapters

Because the Famicom only has one expansion port, a device such as the **JoyPair** or **Twin Adapter** is required to attach multiple controllers to it. Standard expansion controllers respond on D1 of $4016, and these passive multi-port devices redirect the second port to D1 of $4017. These may be used as players 3 and 4. In 1- or 2-player games for the Famicom, though, it is common to OR together the D1 and D0 bits of a joypad read to allow players to use external controllers as substitutes for the hardwired ones.

The expansion ports on these multi-port devices do not pass through all of the signals and thus are limited in functionality compared to the console's expansion port. Because of this, many controllers are not compatible with these adapters.

##### Pinout

```
     JoyPair CN1 |  | Famicom EXP
-----------------+--+-----------------
         GND  01 |--| 01  GND
        OUT0  12 |<-| 12  OUT0
Joypad 1 /D1  13 |->| 13  Joypad 1 /D1
Joypad 1 /OE  14 |<-| 14  Joypad 1 /OE
          5V  15 |--| 15  5V

     JoyPair CN2 |  | Famicom EXP
-----------------+--+-----------------
         GND  01 |--| 01  GND
        OUT0  12 |<-| 12  OUT0
Joypad 1 /D1  13 |->| 07  Joypad 2 /D1
Joypad 1 /OE  14 |<-| 09  Joypad 2 /OE
          5V  15 |--| 15  5V

(All other JoyPair pins not connected)
```

#### Hori 4 Players Adapter

The **Hori 4 Players Adapter** is a Famicom expansion port device that provides 4 ports, usable in 2- and 4-controller modes selected using a switch. In 2-controller mode, ports 1 and 2 on the adapter function exactly like a "simple" Famicom adapter, and ports 3 and 4 are disabled. In 4-controller mode, ports 1 and 3 are multiplexed onto $4016 D1 and ports 2 and 4 onto $4017 D1. The first 8 reads from an address provide the joypad 1 D1 report from the first controller, the next 8 reads the joypad 1 D1 report from the second controller, and the next 8 reads a signature unique to that address. The read counter is reset as long as OUT0 is 1. The same connection limitations of the "simple" adapters still apply in 4-controller mode, which combined with the 8 read limit restricts the set of usable contemporary controllers to those compatible with the standard controller.

##### Protocol

###### Input ($4016 write)

```
7  bit  0
---- ----
xxxx xxxS
        |
        +- Controller read strobe
```

This matches the normal strobe behavior used by the [standard controller](https://www.nesdev.org/wiki/Standard_controller#Input_.28.244016_write.29) and strobes all 4 at once.

###### Output ($4016/$4017 read)

```
7  bit  0
---- ----
xxxx xxDx
       |
       +-- Serial controller data
```

###### Report

```
$4016 read D1:
  0-7  - Joypad 1 D1 bits 0-7 from controller #1
  8-15 - Joypad 1 D1 bits 0-7 from controller #3
 16-17 - (Always 0)
 18    - (Always 1)
 19-23 - (Always 0)

 24+   - (Always 1)

$4017 read D1:
  0-7  - Joypad 1 D1 bits 0-7 from controller #2
  8-15 - Joypad 1 D1 bits 0-7 from controller #4
 16-18 - (Always 0)
 19    - (Always 1)
 20-23 - (Always 0)

 24+   - (Always 1)
```

Note: *Joypad 1* and *joypad 2* are names used on the controller-side [Famicom expansion port](https://www.nesdev.org/wiki/Expansion_port#Famicom) pin interface, as compared to $4016 and $4017 on the CPU side. While joypad 1 normally connects to $4016, this adapter routes each controller's joypad 1 /D1 to $4016 or $4017 as needed.

#### Four Score

［画像: [File:NES-Four-Score.jpg](https://www.nesdev.org/wiki/File:NES-Four-Score.jpg)] NES Four Score

The Four Score is an adapter that plugs into both NES controller ports and provides 4 ports, usable in 2- and 4-controller modes. This device is nearly identical to the Hori 4 Players Adapter, differing in that D0 is used instead of D1 and the addresses' signatures are swapped. This device also provides two turbo switches.

##### Protocol

###### Input ($4016 write)

```
7  bit  0
---- ----
xxxx xxxS
        |
        +- Controller read strobe
```

This matches the normal strobe behavior used by the [standard controller](https://www.nesdev.org/wiki/Standard_controller#Input_.28.244016_write.29) and strobes all 4 at once.

###### Output ($4016/$4017 read)

```
7  bit  0
---- ----
xxxx xxxD
        |
        +- Serial controller data
```

###### Report

```
$4016 read D0:
  0-7  - Joypad D0 bits 0-7 from controller #1
  8-15 - Joypad D0 bits 0-7 from controller #3
 16-18 - (Always 0)
 19    - (Always 1)
 20-23 - (Always 0)

 24+   - (Always 1)

$4017 read D0:
  0-7  - Joypad D0 bits 0-7 from controller #2
  8-15 - Joypad D0 bits 0-7 from controller #4
 16-17 - (Always 0)
 18    - (Always 1)
 19-23 - (Always 0)

 24+   - (Always 1)
```

Note: *Joypad D0* refers to the data normally available on $4016 or $4017 bit 0. Unlike the Famicom expansion port, NES controller port wiring is relative to the port used, so while a controller normally chooses which data inputs to use, it does not choose whether those are joypad 1 or joypad 2.

##### Turbo

The Four Score includes separate turbo enables intended for the A and B buttons. Each of these applies universally to all attached controllers and in both 2- and 4-controller modes. These turbos force their respective bits to 0 at a fixed rate by ANDing with a mask that alternates between 0 and 1, making a held button appear as though it is being rapidly pressed and released. After a strobe, the A turbo applies to the first read of each controller's report and the B turbo to the second read. In 2-controller mode, each turbo also applies again after every 32 additional reads, causing toggles in the stream of 1's that follow the report from official controllers.

The toggle rate is based on the Four Score's internal clock and is approximately 2 frames.

#### NES Satellite

［画像: [File:NES-Satellite.jpg](https://www.nesdev.org/wiki/File:NES-Satellite.jpg)] NES Satellite

The NES Satellite is a 4-controller wireless adapter similar to the Four Score. Specific details are not yet known. Instead of a mode switch for 2 or 4 controllers, the NES Satellite has a mode switch selecting between standard controllers and the Zapper. Like the Four Score, it also features A and B turbo switches.

### Hardware

Inside the Four Score and 4 Players Adapter is a 22-pin DIP labeled [FPA-S01](https://www.nesdev.org/wiki/FPA-PAL-S01_pinout). This IC consists of a decoder and one set of shift register, 5-bit counter, and multiplexer per joypad address, allowing each address to return the 8-bit contents of joypads 1 and 3 or 2 and 4 in series, followed by the signature byte.

In case you want to build a four player adapter into an arcade cabinet or some other permanent installation, you don't need to use a Four Score or other adapter: you just need six total shift registers. The inputs to these shift registers are parallel, so you need separate wires for each signal, like from SMS or ZX Spectrum controllers.

### 5+ controllers

These adapters can be used in combination with each other on the AV Famicom for up to 8 controllers, or on the Famicom with the hardwired controllers for up to 6. Because nonstandard controllers are not compatible with 4-controller modes, using them reduces the maximum possible controller count, but if a single nonstandard controller such as a mouse is desired, it can be used with a "simple" adapter alongside up to 6 standard controllers on an AV Famicom using a Four Score in the NES controller ports, a "simple" adapter in the expansion port, and a Hori 4 Players Adapter with controllers in ports 1 and 3 in the other "simple" adapter port.

### Compatible Games

Games known to support 3 or more simultaneous controllers:

| Game | Hori 4-player Adapter | Four Score | Simple |
|---|---|---|---|
| A Nightmare on Elm Street | yes | yes | ? |
| Bomber Man II (J) | no | no | yes |
| Bomberman II (U) | no | yes | ? |
| Downtown Nekketsu Koushinkyoku: Soreyuke Daiundoukai | yes | yes | yes |
| Gauntlet II | no | yes | no |
| Greg Norman's Golf Power | yes | yes | ? |
| Harlem Globetrotters | no | yes | ? |
| Ike Ike! Nekketsu Hockey Bu: Subette Koronde Dai Rantou | no | ? | yes |
| Indy Heat | yes | yes | ? |
| Kings of the Beach | yes | yes | ? |
| Kunio-kun no Nekketsu Soccer League | no | unlikely | yes |
| M.U.L.E. | no | yes | ? |
| Magic Johnson's Fast Break | yes | yes | ? |
| Millionaire (Sachen) | no | no | yes |
| Moero TwinBee: Cinnamon-hakase o Sukue! | no | ? | yes |
| Monster Truck Rally | no | yes | ? |
| NES Play Action Football | yes | yes | ? |
| Nekketsu Kakutou Densetsu | no | ? | yes |
| Nekketsu Koukou Dodge Ball Bu | no | ? | yes |
| Nekketsu Street Basket: Ganbare Dunk Heroes | no | ? | yes |
| Nintendo World Cup (U) | yes | yes | ? |
| R.C. Pro-Am II | yes | yes | ? |
| Rackets and Rivals | no | yes | ? |
| Roundball: 2-on-2 Challenge | no | yes | ? |
| Smash T.V. (twin-stick for 2 players) | no | yes | ? |
| Spot | yes | yes | no |
| Super Jeopardy! | yes | yes | ? |
| Super Off Road | yes | yes | no |
| Super Spike V'Ball | everywhere but title screen | everywhere but title screen | yes |
| Swords and Serpents | no | yes | ? |
| Top Players' Tennis | yes | yes | ? |
| U.S. Championship V'Ball | only during 3+player gameplay | only during 3+player gameplay | yes |
| Wit's | yes | yes | yes |

Homebrew games:

- *Double Action Blaster Guys* becomes *Quadruple Action Blaster Guys* when Four Score is connected (NES)
- *Micro Mages* (NES and Famicom)
- *NESert Golfing* (NES and Famicom)
- *Spacey McRacey* (NES)
- *Super PakPak* (NES and Famicom)

Tech demos:

- *Eighty* (NES and Famicom)
- *allpads* (NES and Famicom)

Hacks:

- *Battle City - 4 Players v1.3 Ti* (NES and Famicom)
- *Battle City Mario - 4 players v1.0 NesDraug* (NES and Famicom)
- *Battletoads - 4 players v2.2 NakeuD2007* (emulator only)
- *Battletoads & Double Dragon - 4 players v0.9 NakeuD2007* (emulator only)
- *Super Dodge Ball - 4 Player Hack v1.00 akatranslations* (Famicom)

### Incompatible Games

This section lists games that provide four player game modes without supporting a four player adapter. They are explicitly enumerated here because various lists, including one in Wikipedia, frivolously keep listing (and re-adding after an edit to remove them) these games as supporting a four player adapter.

- *Championship Bowling*: Manual clearly states "Players One and Three use Control Pad 1, and Players Two and Four use Control Pad 2".
- *Jeopardy!* series: Players 1 and 3 share controller 1.

### References

- [Forum post](https://forums.nesdev.org/viewtopic.php?p=237997#p237997): Analysis of Wit's controller reading, and speculation about the Hori 4 Players adapter.
- [NintendoAge forum thread](http://nintendoage.com/forum/messageview.cfm?catid=22&threadid=65237): Photos of Four Score PCB and hardware discussion.
- [Famicom World forum post](https://www.famicomworld.com/forum/index.php?topic=12543.15): List of Famicom games and their behaviour with Hori 4 Players adapter.
- [Forum post](https://forums.nesdev.org/viewtopic.php?p=238168#p238168): Discussion of Hori 4 Players support in *Micro Mages*.

<!-- /item: controller__four-player-adapters -->

## Hori Track

<!-- source: NESdev Wiki:Hori Track -->
<!-- item: controller__hori-track -->

**分類:** コントローラ

### 書式

`Hori Track`

最終編集: 2026-10-29T11:08:32Z rev 24564。出典: https://www.nesdev.org/wiki/Hori_Track

### 説明

［画像: [File:Hori-track.png](https://www.nesdev.org/wiki/File:Hori-track.png)] Top view of trackball

The Hori Track (**TRK-7**) is a [Famicom](https://www.nesdev.org/wiki/Family_Computer) trackball controller released by Hori. A prototype U.S. version was [exhibited behind glass in Nintendo World](https://forums.nesdev.org/viewtopic.php?f=2&t=15184&p=183787#p183787), but it never reached stores.

Supported games:

- *Big Challenge! Go! Go! Bowling* (FDS)
- *Moero!! Pro Soccer*
- *Operation Wolf* (also supports the [zapper](https://www.nesdev.org/wiki/Zapper))
- *Putt Putt Golf* (FDS)
- *Quarter Back Scramble*
- *US Championship V'Ball*

#### Protocol

Report byte 1 is the embedded [standard controller](https://www.nesdev.org/wiki/Standard_controller).

Byte 2, MSB first:

```
7654 3210
|||| ++++- Axis 2, signed 4 bit, XOR with $F
++++------ Axis 1, signed 4 bit, XOR with $F
```

Byte 3, MSB first:

```
7654 3210
|||| ++++- Unknown (read and unused by games)
||++------ ID bits (1 or 2 depending on version)
|+-------- Speed switch (0: Hi, 1: Lo)
+--------- Rotation mode switch (0: R, 1: L)
```

In rotation mode L, Up on the Control Pad points up, axis 1 points down, and axis 2 points right. In rotation mode R, Up on the Control Pad points right, axis 1 points left, and axis 2 points down.

Unlike the rotation mode switch, the speed switch will alter the axis values before they are presented to the console.

The ID bits are in the same place as those of the [Four Score](https://www.nesdev.org/wiki/Four_player_adapters) hub, which is also based on a Hori design. It is speculated that axis 2 can be used to distinguish them.

#### See Also

- [Hori Tracker](https://github.com/TakuikaNinja/HoriTracker) - Input display program.
- [Video demonstrating the Hori Track in *Operation Wolf*](https://youtu.be/GSIAxqK0UgE)

#### References

- [Forum discussion](https://forums.nesdev.org/viewtopic.php?t=25358)
- [nocash's documentation](https://problemkaputt.de/everynes.htm#controllerstrackballandmouse)

<!-- /item: controller__hori-track -->

## Infrared controllers

<!-- source: NESdev Wiki:Infrared controllers -->
<!-- item: controller__infrared-controllers -->

**分類:** コントローラ

### 書式

`Infrared controllers`

最終編集: 2025-04-26T13:13:13Z rev 22637。出典: https://www.nesdev.org/wiki/Infrared_controllers

### 説明

A few famiclones are equipped with infrared receiver and are paired with additional battery powered wireless joypad(s) with infrared transmitters. Most of them can be configured to work as P1/P2 or even execute special functions (console restart, power down). They use special proprietary chips to handle the communication, whose protocols are not compatible with each other.

#### UA6580 + UA6581

```
          ,---V---.                                                          
     VCC--|01   18|->!LED                                                    
          |02   17|<-!RIGHT                ,---V---.                         
          |03   16|<-!LEFT        !RESET?  |01   14|->VCC                    
 !P1!/P2->|04   15|<-!DOWN         delay?  |02   13|->P2 inactivity pulse?   
   XTAL1->|05   14|<-!UP            XTAL1->|03   12|->P1 inactivity pulse?   
   XTAL2->|06   13|<-!START         XTAL2->|04   11|->P2_D0                  
          |07   12|<-!SELECT       P1_CLK->|05   10|<-P2_CLK                 
      IR<-|08   11|<-!A             P1_D0<-|06   09|<-OUT0
     GND--|09   10|<-!B               GND -|07   08|<-IR
          `-------`                        `-------`                         
        UA6580 (transmitter)            UA6581 (receiver)                    
```

They can be found in *Bentech Computer Game Machine* console and *DR Super* joypad.

- More info: <https://forums.nesdev.org/viewtopic.php?f=9&t=16872>

#### FLY046 + FLY047

```
            ,---V---.                                                        
       !UP->|01   20|<-!DOWN
    !START->|02   19|<-!LEFt                                                 
   !SELECT->|03   18|<-!RIGHT                ,---V---.                       
        !B->|04   17|<-!2P/1P        P1_CLK->|01   14|
        !A->|05   16|--VCC           P2_CLK->|02   13|<-OUT0
 !TURBO_ON->|06   15|<-!OFF/ON               |03   12|<-IR
     XTAL1->|07   14|--GND                   |04   11|-VCC 
     XTAL2->|08   13|--VCC              GND--|05   10|<-XTAL2
   !REDLED<-|09   12|->IR2            P1_D0<-|06   09|<-XTAL1
       GND--|10   11|->IR1            P2_D0  |07   08|
            `-------`                        `-------`
 		FLY046 (transmitter)          FLY047 (receiver)
```

They can be found in *Micro Genius IQ1000* console and *Micro Genius TIJ-309* joypad.

- More info: <https://forums.nesdev.org/viewtopic.php?f=9&t=18984>

#### FLY-826A + FLY-827A

```
           ,---v---.
 !REDLED <-|01   20|-- +5V                                   ,---v---.
 !SLOW   ->|02   19|-> !IR                         IRLED   ->|01   18|-> ?
 !LEFT   ->|03   18|-- XTAL2                           ?   --|02   17|-- ?
 !UP     ->|04   17|-- XTAL1 (455 kHZ)   XTAL1 455k (sine) ->|03   16|<- !RESET
 !RIGHT  ->|05   16|<- !SELECT           XTAL2 455k (sq)   <-|04   15|-- ?
 !DOWN   ->|06   15|<- !START                power strobe  <-|05   14|-- +5V
 TURBOB  <-|07   14|<- !A                          P2 D0   <-|06   13|<- P1 CLK
 TURBOA  <-|08   13|<- !B                          P2 CLK  ->|07   12|<- OUT0
 !2P/1P  ->|09   12|-- GND                   reset strobe  <-|08   11|-> P1 D0
 !FUN    ->|10   11|-- ?                               ?   --|09   10|-- GND
           +-------+                                         +-------+
        FLY-826A (transmitter)                             FLY-827A (receiver) 
```

They can be found in *Micro Genius IQ2000* console and *Micro Genius TIJ-325* joypad.

- More info: <https://forums.nesdev.org/viewtopic.php?f=9&t=18984>

#### RTS703 + RTS702 + RTS705

```
         ,---V---.                        ,---V---.                        ,---V---.          
 !P2/P1->|01   16|--VCC            RESET->|01   16|->B             P2_CLK->|01   16|<-P1_CLK
    !UP->|02   15|->LED           ? TEST--|02   15|->A              XTAL1->|02   15|->LED
  !DOWN->|03   14|->IR             XTAL1->|03   14|->SELECT         XTAL2->|03   14|          
    GND--|04   13|->TURBO          XTAL2->|04   13|->START                 |04   13|->P2_D0
 !RIGHT->|05   12|<-!B               GND--|05   12|->UP                    |05   12|->P1_D0
  !LEFT->|06   11|<-!A                IR->|06   11|->DOWN                  |06   11|--GND
  XTAL1->|07   10|<-!SELECT          VCC--|07   10|->P1/P2             IR->|07   10|          
  XTAL2->|08   09|<-!START          LEFT<-|08   09|->RIGHT          +4.3V->|08   09|<-OUT0
         `-------`                        `-------`                        `-------`          
     RTS703 (transmitter)          RTS702 (parallel receiver)        RTS705 (serial receiver)  
```

RTS705 - pins: 4,5,6,10,14 has no internal connection inside (multimeter diode test to VCC/GND)

- More info: [[1]](https://forums.nesdev.org/viewtopic.php?f=18&t=17105), [[2]](https://forums.nesdev.org/viewtopic.php?p=283868#p283868)

#### ?? + 74126

Receiver is integrated with *Gameinis Ping Pong* cartridge and transmitter is believed to be part of a ping pong rocked-shaped joypad.

- More info:
  - <https://forums.nesdev.org/viewtopic.php?t=16657>
  - <http://zc-infinity.blogspot.com/2018/01/knockoff-console-corner-virtual-station.html>

#### ?? (DIP16) from StarFox famiclone

```
           ,---V---.
  P2? LED<-|01   16|<-$4017 D0
      GND--|02   15|->P1? LED
           |03   14|<-$4016 D0
    XTAL1->|04   13| 
    XTAL2->|05   12|    
      VCC--|06   11|<-$4016 clk
       IR->|07   10|<-OUT0
$4017 clk->|08   09|<-OUT0
           `-------`
           (receiver)
```

- More info: <https://forums.nesdev.org/viewtopic.php?t=25986>

<!-- /item: controller__infrared-controllers -->

## Jissen Mahjong controller

<!-- source: NESdev Wiki:Jissen Mahjong controller -->
<!-- item: controller__jissen-mahjong-controller -->

**分類:** コントローラ

### 書式

`Jissen Mahjong controller`

最終編集: 2020-04-20T00:39:56Z rev 6116。出典: https://www.nesdev.org/wiki/Jissen_Mahjong_controller

### 説明

This is a 21-button controller used by the following Capcom games:

- *Ide Yousuke Meijin no Jissen Mahjong*
- *Ide Yousuke Meijin no Jissen Mahjong 2*

#### Button layout

| A | B | C | D | E | F | G | H | I | J | K | L | M | Ⓝ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|  | SEL | ST | カン | ポン | チー | リーチ | ロン |  |  |  |  |  |  |

The [カン (kan)](https://en.wikipedia.org/wiki/Japanese_Mahjong#Kan), [ポン (pon)](https://en.wikipedia.org/wiki/Japanese_Mahjong#Pon), [チー (chii)](https://en.wikipedia.org/wiki/Japanese_Mahjong#Ch.C4.AB), [リーチ (riichi)](https://en.wikipedia.org/wiki/Japanese_Mahjong#R.C4.ABchi) and [ロン (ron)](https://en.wikipedia.org/wiki/Japanese_Mahjong#Winning) buttons are Mahjong-related.

#### Hardware interface

##### Input ($4016 write)

```
7  bit  0
---- ----
xxxx xRRS
      |||
      ||+- Strobe
      |+-- Row selection (bit 0)
      +--- Row selection (bit 1)
```

##### Output ($4017 read)

```
7  bit  0
---- ----
xxxx xxDx
       |
       +- Serial data
```

Reading the buttons is very similar to the [standard controller](https://www.nesdev.org/wiki/Standard_controller), but one of three rows is selected for loading values *into* the shift register depending on the contents of the two Row selection pins while the Strobe bit is high.

After toggling the strobe bit from 1 to 0, the controller will return 8 bits worth of data (1 bit per read) based on the "row selection" bits.

```
Row 3 returns: <empty>, ロン, リーチ, チー, ポン, カン, Start, Select
Row 2 returns: H, G, F, E, D, C, B, A
Row 1 returns: <empty>, <empty>, N, M, L, K, J, I
Row 0 returns the bitwise OR of rows 1 and 2.
```

Like the standard controller, buttons return 1 when extant and held down, 0 otherwise.

The buttons are arranged as a 3x8 keyboard matrix similar to the Famicom keyboard. A variety of diodes, resistors, and an NPN BJT pull one of the rows low; the eight columns are then loaded into the same 4021 shift register as used on the standard controller. <sup>[[1]](https://www.nesdev.org/wiki/Jissen_Mahjong_controller#cite_note-reverse-1)</sup> The Serial Input to the 4021 is tied to ground; all subsequent reads beyond the first eight should return 0V (logic 1 due to the 74368 inside the Famicom).

Like the [Family BASIC Keyboard](https://www.nesdev.org/wiki/Family_BASIC_Keyboard), there are no diodes to prevent [ghosting](https://en.wikipedia.org/wiki/Rollover_(key)#Key_jamming_and_ghosting), and pressing three buttons simultaneously could cause the incorrect detection of a 4th button press.

There are (at least) two hardware revisions of the PCB inside, [[1]](http://archive.is/r170z) but no behavioral differences between the two are known nor any believed to exist.

#### References

1. [↑](https://www.nesdev.org/wiki/Jissen_Mahjong_controller#cite_ref-reverse_1-0) [(?whose?) reverse engineered schematic](http://archive.is/k6jkR)

- [EveryNES§Jissen Mahjong controller specs](http://problemkaputt.de/everynes.htm#controllerskeypads)
- [Koi-Koi's pictures on the forum](https://forums.nesdev.org/viewtopic.php?p=245593#p245593)

<!-- /item: controller__jissen-mahjong-controller -->

## Konami Hyper Shot

<!-- source: NESdev Wiki:Konami Hyper Shot -->
<!-- item: controller__konami-hyper-shot -->

**分類:** コントローラ

### 書式

`Konami Hyper Shot`

最終編集: 2026-10-23T01:11:11Z rev 24493。出典: https://www.nesdev.org/wiki/Konami_Hyper_Shot

### 説明

The Konami Hyper Shot is a pair of 2-button controllers released by Konami. It is required by the following games, both released in 1985:

- *Hyper Olympic*
- *Hyper Sports*

#### Hardware interface

##### Input ($4016 write)

```
7  bit  0
---- ----
xxxx xEFx
      ||
      |+- 0=Enable Player 1 Buttons
      +-- 0=Enable Player 2 Buttons
```

##### Output ($4017 read)

```
7  bit  0
---- ----
xxxD CBAx
   | |||
   | ||+-- Player 1 Run
   | |+--- Player 1 Jump
   | +---- Player 2 Run
   +------ Player 2 Jump
```

The Run button is on the side of the controller closer to the cord. The Jump/Run bits for a player will always be 0 if the corresponding enable bit in $4016 is set.

#### Trivia

The Joyball controller released by HAL Laboratory provides support for the Konami Hyper Shot by setting the turbo switch to the middle position (i.e. between the > and >> symbols).<sup>[[1]](https://www.nesdev.org/wiki/Konami_Hyper_Shot#cite_note-1)</sup> In this mode, the B button is treated as player 1 jump and the A button as player 1 run with 20Hz turbo.

#### See Also

- [video of outside, teardown, and game play](https://youtu.be/6PSbI03aGKc)
- [SG-1000 version](https://segaretro.org/HyperShot)

1. [↑](https://www.nesdev.org/wiki/Konami_Hyper_Shot#cite_ref-1) [YouTube video](https://youtu.be/97x70Pf8znU): Investigation of the Joyball's turbo switch (Japanese, 33 minutes)

<!-- /item: controller__konami-hyper-shot -->

## Macro Winners Mouse

<!-- source: NESdev Wiki:Macro Winners Mouse -->
<!-- item: controller__macro-winners-mouse -->

**分類:** コントローラ

### 書式

`Macro Winners Mouse`

最終編集: 2025-09-30T17:58:30Z rev 23034。出典: https://www.nesdev.org/wiki/Macro_Winners_Mouse

### 説明

A mouse that came with cartridges and keyboard famiclones manufactured by *Macro Winners*, also known as *Belsonic*, usually using their *GameStar* branding. *GameStar*-branded cartridges that did not come bundled with a keyboard famiclone tend to use the [Subor Mouse](https://www.nesdev.org/wiki/Subor_Mouse) instead.

Example games:

- *Smart Genius*
- *Магистр Гений 2 Говорящий Картридж*
- *Мооспирв Обучающий Компьютер 2000* (a.k.a. Educational Computer 2000, though there are others with that title)

The *Mega Book* Mouse is virtually identical to the Macro Winners Mouse; the only difference is that the two bits that indicate the "byte number" are in a different bit position.

##### Input ($4016 write)

```
7  bit  0
---- ----
xxxx xxxS
        |
        +- Strobe
```

##### Output ($4017 read)

```
7  bit  0
---- ----
xxxx xxxD
        |
        +- Serial data (bit 7->bit 6->...->bit 0)
```

The mouse returns either 1-byte or 3-byte responses based on the size of the x/y axis movement since the last read. If the movement value for both the X and Y axis is between -1 and 1 (inclusively), the mouse returns a 1-byte response. Otherwise, a 3-byte response is sent. In this case, the strobe bit must be toggled 3 times in a row to read the entire response (e.g read $4017 8 times, toggle strobe bit, read 8 more times, etc.)

###### 1-byte response format

Macro Winners:

```
LRXXYY00
||||||||
||||||++- Always 0
||||++--- Y movement (0: no movement, 1 or 2 = went down 1 unit, 3 = went up 1 unit)
||++----- X movement (0: no movement, 1 or 2 = went right 1 unit, 3 = went left 1 unit)
|+------- Right mouse button (1: pressed)
+-------- Left mouse button (1: pressed)
```

The mouse button order is opposite that of the [Super NES Mouse](https://www.nesdev.org/wiki/Super_NES_Mouse).

Mega Book:

```
LR00XXYY
||||||||
||||||||
||||||++--- Y movement (0: no movement, 1 or 2 = went down 1 unit, 3 = went up 1 unit)
||||++----- X movement (0: no movement, 1 or 2 = went right 1 unit, 3 = went left 1 unit)
||++----- Always 0
|+------- Right mouse button (1: pressed)
+-------- Left mouse button (1: pressed)
```

###### 3-byte response format

Macro Winners:

**Byte 1**

```
LRSXTY01
||||||||
||||||++- Always 01
|||||+--- Y movement (Bit 4)
||||+---- Y movement direction (1: up, 0: down)
|||+----- X movement (Bit 4)
||+------ X movement direction (1: left, 0: right)
|+------- Right mouse button (1: pressed)
+-------- Left mouse button (1: pressed)
```

**Byte 2**

```
--XXXX10
  ||||||
  ||||++- Always 10
  ++++--- X movement (Bits 0-3)
```

**Byte 3**

```
--YYYY11
  ||||||
  ||||++- Always 11
  ++++--- Y movement (Bits 0-3)
```

Mega Book:

**Byte 1**

```
LR01SXTY
||||||||
||||||||
|||||||+--- Y movement (Bit 4)
||||||+---- Y movement direction (1: up, 0: down)
|||||+----- X movement (Bit 4)
||||+------ X movement direction (1: left, 0: right)
||++----- Always 01
|+------- Right mouse button (1: pressed)
+-------- Left mouse button (1: pressed)
```

**Byte 2**

```
--10XXXX
  ||||||
  ||||||
  ||++++--- X movement (Bits 0-3)
  ++------- Always 10
```

**Byte 3**

```
--11YYYY
  ||||||
  ||||||
  ||++++--- Y movement (Bits 0-3)
  ++------- Always 11
```

#### References

- [Nocash's EveryNES documentation](http://problemkaputt.de/everynes.htm#controllerstrackballandmouse) (incorrectly calls it the "Subor Mouse")

<!-- /item: controller__macro-winners-mouse -->

## Miracle Piano

<!-- source: NESdev Wiki:Miracle Piano -->
<!-- item: controller__miracle-piano -->

**分類:** コントローラ

### 書式

`Miracle Piano`

最終編集: 2026-10-20T04:03:16Z rev 24482。出典: https://www.nesdev.org/wiki/Miracle_Piano

### 説明

The Miracle Piano is a 49-key MIDI synthesizer built by Antex on behalf of The Software Toolworks with options for using RS-232 serial and a synchronous clocked-bit protocol as MIDI transport. It is part of [The Miracle Piano Teaching System](https://en.wikipedia.org/wiki/The_Miracle_Piano_Teaching_System), which had software implementations for at least the NES, SNES, Genesis, PC, and Macintosh.

The NES implementation of the software expects the "Miracle Cable" to be connected to controller port 1 and a standard controller to port 2, which is what this page will discuss.

#### Interface

##### Input ($4016 write)

```
7  bit  0
---- ----
xxxx xxxS
        |
        +- Transfer direction/MIDI serial data to keyboard
```

The transfer direction is dictated by the strobe signal's duration, see protocol details below.

##### Output ($4016 read)

```
7  bit  0
---- ----
xxxx xxxM
        |
        +- MIDI serial data from keyboard
```

Reading this register clocks the next bit in the current transfer for either direction.

#### Transmission protocol

The keyboard interface is bi-directional, and appears to be via clocked shift registers. Data is comprised of octets sent and received **MSB**-first.

Data is polled from the keyboard by raising OUT0 for 12 CPU cycles (about 6.7 μSec), lowering it, and clocking a bit in by reading $4016.D0. May need to burn six cycles (about 3.3 μSec) before clocking the bit in. If this bit is set, there are an additional eight (inverted) bits to clock in. This process strobes OUT0 as usual, so polling the status of a controller connected to the other port is possible at this time.

Data is sent to the keyboard by raising OUT0 for about 79 CPU cycles (about 44.1 μSec) (from OUT0 raised to OUT0 set with the first data bit). After this, eight data bits are sent by setting OUT0 to each bit and clocking the bits out by reading $4016.

Inter-bit time for transmission is about 16 cycles (about 8.9 μSec). Inter-bit time for reception is about 18 cycles (about 10 μSec).

#### References

- [nocash's documentation](https://problemkaputt.de/everynes.htm#controllerspianomiraclepianocontrollerport) (contains information on MIDI messages and instrument patches)
- <http://weltenschule.de/TableHooters/Mindscape_MiraclePiano.html> (has some description of features and a review of the hardware).
- <http://www.pianoeducation.org/pnompfqn.html> (has some manual scans, schematics for two circuit boards in the piano itself, link for information on building replacement "miracle cables", and a FAQ).

<!-- /item: controller__miracle-piano -->

## Mouse

<!-- source: NESdev Wiki:Mouse -->
<!-- item: controller__mouse -->

**分類:** コントローラ

### 書式

`Mouse`

最終編集: 2025-08-19T16:34:32Z rev 22894。出典: https://www.nesdev.org/wiki/Mouse

### 説明

Five controllers analogous to a computer **mouse** are known to be compatible with software for the NES or FC, either directly or through a simple adapter.

- [Super NES Mouse](https://www.nesdev.org/wiki/Super_NES_Mouse)
- [Hori Track](https://www.nesdev.org/wiki/Hori_Track)
- [Macro Winners Mouse](https://www.nesdev.org/wiki/Macro_Winners_Mouse)
- [Subor Mouse](https://www.nesdev.org/wiki/Subor_Mouse)
- [裕兴 (Yùxìng) Mouse](https://www.nesdev.org/wiki/Yuxing_Mouse)

<!-- /item: controller__mouse -->

## NES Classic Controller for Wii

<!-- source: NESdev Wiki:NES Classic Controller for Wii -->
<!-- item: controller__nes-classic-controller-for-wii -->

**分類:** コントローラ

### 書式

`NES Classic Controller for Wii`

最終編集: 2012-12-18T20:11:20Z rev 8435。出典: https://www.nesdev.org/wiki/NES_Classic_Controller_for_Wii

### 説明

This tutorial will instruct you in how to build yourself a Mayflash NES/SNES-to-Wiimote controller adapter with a full fledged standard 7-pin NES connector instead of the provided DE-9 pin connector.

#### Background

In late 2009, a Chinese peripheral manufacturer called Mayflash released an interesting controller adapter for the Wii. With this adapter, one could use NES or Super NES controllers on the Wii by connecting them to the adapter and then the adapter to a Wii Remote, essentially fooling the Wii into thinking these older controllers are in fact the Wii Classic Controller.

Using NES or Super NES controllers on a Wii is really a matter of preference and nostalgia. Holding the Wii Remote on its side emulates the style of control that the NES provided. Holding a real NES controller is a lot more satisfying. If you didn't grow up with an NES, getting used to the brick design can be difficult. For you guys, I recommend the NES2 Dogbone. These are more difficult to find, but definitely more comfortable. The Wii Classic Controller is basically a dumbed down copy of the SNES pad with two thumbsticks attached. Most games that support the Classic Controller do not need either thumbstick and they just sort of get in the way. Most retro gamers agree that the original SNES controller is one of the best ever designed, so why wouldn't you want to use it on the Wii?

The idea is to allow you to plug in your oldschool controllers both on the Wii and their original hardware. But unfortunately, A: Unfortunately, Mayflash designed their adapter to use a [DE-9](https://en.wikipedia.org/wiki/D-subminiature) pin connector for NES controller functionality. In Asia, most clones of the NES hardware (commonly called Famiclones) use this type of controller connector. In America, Europe and even Japan, the Nintendo hardware used a NES 7-pin connector instead.

In the 1980s, many videogame systems including the Atari 2600, Commodore 64 and even Sega Genesis used a standard nine pin controller port called a DE-9, which had a simple parallel interface for the buttons. This meant that many controllers were interchangeable with each other, allowing gamers to use Genesis controllers to play Atari games.

However, the Nintendo Entertainment System (NES) used a proprietary 7-pin controller plug with an SPI-like serial interface. The two plugs are shaped very differently. This mod project involves replacing the DE-9 pin connector with a standard NES 7-pin.

The Retroports that Retrozone sell are marketed as NES & SNES to Wii adapters, but they are in reality only NES & SNES to Gamecube adapters. This means that they work on all Gamecube games that support digital control, but on the Wii they only work with games that alllow the use of Gamecube controllers. Increasingly, more games are being released on the Wii that support the Wii Remote on its side and Classic Controller only, such as Tetris, Dr. Mario, Mega Man 9, and Mega Man 10. Also, since the Mayflash adapter plugs into the Wii Remote and not the Wii itself, it sort of makes the NES/SNES wired controllers wireless, preventing trip hazards.

The Mayflash SNES controller has the correct size and pinout and does not need replacing.

#### Materials

You'll need a Wii console, a Wii Remote, and Mayflash NES/SNES to Wii adapter - various online stores, ebay NES and SNES controller - check your local used game stores. eBay has them, but be careful of knock-offs. Always look for Nintendo's logo. The design patents for the controllers have expired, but knock-offs will never have Nintendo written on them.

salvaged female NES 7pin controller plug - Out of an old front-loading NES or a Four Score accessory. The ideal place to find one is if you have or know someone who has a dead/unwanted NES. Alternatively, check ebay for the part itself that someone has already removed or buy an NES for parts. Getting it out of the system is real easy - Simply remove the screws holding the case together, remove the RF shield and simply unplug one of the controller ports. Finally unscrew both screws on the black plastic piece that keeps the 7pin connectors in place.

small star screwdriver - your garage/junk drawer/hardware store. soldering iron - hardware store. desoldering pump/braid - hardware store. scissors - your kitchen/department store glue - may not be needed, depending on your skill. a sharp work knife - your kitchen/craft store. small pair of pliers - garage/hardware store.

#### Procedure

- Disclaimer: Following this tutorial should allow you to achieve desirable results, but that being said I take no responsibility for following my advice here. By continuing to read this you take full responsibility of damaging your hardware, burning or cutting yourself. Don't be a jackass and you should be fine.

1. Take your Mayflash NES/SNES to Wii adapter apart by removing the four screws on the back. Set aside the top part of the shell along with the four small screws and the turbo fire button in a safe place, preferably in a bowl so you don't lose anything.

2. Unhook the cord and remove the PCB from the bottom tray. Place bottom tray in bowl with the other side and the screws.

3. Carefully examine the PCB. You'll notice that the Famiclone DE-9 plug is connected to the PCB using all nine pins, even though Famicom/NES controllers only use five pins. On the real hardware, the two extra pins to make of the 7pin connector were only used by specialty controllers such as the Zapper or PowerGlove. You will notice a pattern that looks like this:

```
    _________
1 \ o o o o o / 5
   \ o o o o /
   6 `"""""' 9
```

Note that this diagram shows the correct pins that face away from the PCB. In other words, the pins that are normally visible and plug into DE-9 controllers.

4. Use a soldering iron and soldering pump/braid to heat and remove the solder that holds the DE-9 pin plug. This is a slow process, be patient: Don't try to forcefully remove the pins as that will most likely result in damaging the entire PCB.

5. Once you have the old DE-9 pin adapter removed, either discard or keep for a future project. Either way, you're done with the stock DE-9 pin connector for now.

6. Prepare your salvaged NES 7pin adapter. If you're using one taken from an old NES, you can easily finish this project just by soldering the correctly colored wires. Wires may be different for third party NES female plugs, I'm not sure.

I number the [controller pins](https://www.nesdev.org/wiki/Controller_port_pinout) this way, with, the wire color and the job each does:

```
      .-
GND - |1\
CLK - |32\ - +5V
OUT - |54| - D3
 D0 - |76| - D4
      '--'
```

1. Brown Ground
2. White 5 Volts
3. Red Clock
4. Purple Not Used on standard controllers.
5. Orange Latch/Strobe
6. Blue Not Used on standard controllers.
7. Yellow Data

You will need only the brown, white, red, orange and yellow wires. Clip the blue and purple (used for expansion controllers like the [Zapper](https://www.nesdev.org/wiki/Zapper) and [Power Pad](https://www.nesdev.org/wiki/Power_Pad)) right out of the way so you don't get confused by them.

7. Back where the DE-9 pin adapter was, remove any excess solder and ensure you can place wires in each small hole. Here is the DE-9 standard layout for most Famiclone DE-9 connectors, including the Mayflash:

1. N/A
2. DATA
3. LATCH/STROBE
4. CLOCK
5. N/A
6. +5V
7. N/A
8. GND
9. N/A

Reading the pins of a DE-9 is simple. The top row is 1-5 and the bottom is 6-9.

DE-9 pins you need to solder to are in represented by "o". "x" shows pins that you can leave disconnected.

```
    __________
1 \ x o o o x / 5
   \ o x o x /
    6 `"""' 9
```

Just to double check specifically, solder the NES wires to these places:

- 2 Yellow
- 3 Orange
- 4 Red
- 6 White
- 8 Brown

8. Simply solder away. Take your time. Remember to solder on the underside only.

9. Before reassembly, try it out. Your oldschool NES controllers should now work perfectly.

10. Depending on where you want to place the NES 7pin connector, use your knife to cut away plastic in the way and possibly glue it in place. On my adapter I simply cut away enough plastic for the new NES connector to fit snugly in place and tightened up the screws to hold it in place. No plug, no mess.

11. Boot up your favorite NES, TurboGrafx, Select Genesis WiiWare or Wii games including both Megaman 9 and 10 and enjoy them using an authentic NES controller - that will still also work with the real NES!

#### Video

<http://www.youtube.com/watch?v=WYWVrFq3Cu4>

#### References

- [SatoshiMatrix's post on BBS](http://forums.nesdev.org/viewtopic.php?p=60109#p60109)
- [Newer version of tutorial; please import pictures](http://satoshimatrix.wordpress.com/2010/04/25/160/)

<!-- /item: controller__nes-classic-controller-for-wii -->

## Oeka Kids tablet

<!-- source: NESdev Wiki:Oeka Kids tablet -->
<!-- item: controller__oeka-kids-tablet -->

**分類:** コントローラ

### 書式

`Oeka Kids tablet`

最終編集: 2026-05-21T09:07:49Z rev 23824。出典: https://www.nesdev.org/wiki/Oeka_Kids_tablet

### 説明

The Oeka Kids tablet is a Famicom accessory from Bandai that resembles a drawing tablet, and plugs into the expansion port. There are two known games that use this peripheral, using [iNES Mapper 096](https://www.nesdev.org/wiki/INES_Mapper_096), both of which contain a variety of activities, such as painting, drawing lessons, hiragana lessons, and a variety of minigames such as mazes and sliding puzzles.

Very little information about this accessory is available, and only [basic reverse engineering](http://forums.nesdev.org/viewtopic.php?p=19454#19454) has been performed so far. As such, this information **may be incorrect**, but it seems to be acceptable for the two commercial games that use it and two test ROMs.<sup>[[1]](https://www.nesdev.org/wiki/Oeka_Kids_tablet#cite_note-1)</sup><sup>[[2]](https://www.nesdev.org/wiki/Oeka_Kids_tablet#cite_note-little_things_oekakids-2)</sup>

##### Input ($4016 write)

```
7  bit  0
---- ----
xxxx xxAS
       ||
       |+- Strobe (0 = Latch, 1 = Read mode)
       +-- Advance to next bit
```

Bits can be read only while S is 1. It advances to the next bit when S is 1 and A transitions from 0 to 1.

It works to write $01 then $00, read the [standard controllers](https://www.nesdev.org/wiki/Standard_controller), and then write $01 before reading the tablet.

##### Output ($4017 read)

```
7  bit  0
---- ----
xxxx DSxx
     ||
     |+--- 1 if strobe is 0 or advance is 1, 0 otherwise
     +---- 0 if strobe is 0, inverted report bit otherwise
```

To read one bit, the program must turn on advance ($4016=$03), wait for $4017 bit 2 to become 0, turn off advance ($4016=$01), and wait for $4017 bit 2 to become 1. If the game does not wait for the tablet's slow microcontroller to acknowledge each edge, the data is incorrect. The MCU can take upwards of 200 cycles to acknowledge each edge, and reading all 18 bits takes about 67 scanlines.<sup>[[2]](https://www.nesdev.org/wiki/Oeka_Kids_tablet#cite_note-little_things_oekakids-2)</sup><sup>[[3]](https://www.nesdev.org/wiki/Oeka_Kids_tablet#cite_note-3)</sup>

The serial data is returned *most significant bit first*, and inverted (including the touch and click bits).

```
$4017.3
   ^
   |  <-- <-- <-- <--
   XXXXXXXXYYYYYYYYBA
   ||||||||||||||||||
   |||||||||||||||||+- Click (gray "space bar" at bottom of tablet is held)
   ||||||||||||||||+-- Stylus is touching tablet
   ||||||||++++++++--- Stylus Y, scaled to 0-255
   ++++++++----------- Stylus X, scaled to 0-239
```

The fact that X and Y are scaled backwards is *not* an error - the games which use this mapper rescale the coordinates by multiplying X by 256/240 and multiplying Y by 240/256.

Note that the Stylus X and Y values are nonsense when the stylus is not touching the tablet.

Small Y coordinates (less than $20 or so) correspond to regions under the bezel, with 7 demarcated touch regions. The exact bounding boxes have not yet been verified to be consistent across multiple different instances of the hardware.<sup>[[4]](https://www.nesdev.org/wiki/Oeka_Kids_tablet#cite_note-4)</sup>

#### References

1. [↑](https://www.nesdev.org/wiki/Oeka_Kids_tablet#cite_ref-1) ["keytest" by Zorchenhimer](https://github.com/zorchenhimer/keytest/blob/master/tablet.asm)
2. ↑ <sup>[2.0](https://www.nesdev.org/wiki/Oeka_Kids_tablet#cite_ref-little_things_oekakids_2-0)</sup> <sup>[2.1](https://www.nesdev.org/wiki/Oeka_Kids_tablet#cite_ref-little_things_oekakids_2-1)</sup> ["Oeka Kids test" by Damian Yerrick](https://github.com/pinobatch/little-things-nes/tree/master/oekakids)
3. [↑](https://www.nesdev.org/wiki/Oeka_Kids_tablet#cite_ref-3) ["Oeka Kids tablet test"](https://forums.nesdev.org/viewtopic.php?p=308617#p308617) by tepples et al. on NESdev
4. [↑](https://www.nesdev.org/wiki/Oeka_Kids_tablet#cite_ref-4) <https://forums.nesdev.org/viewtopic.php?p=299893#p299893>

<!-- /item: controller__oeka-kids-tablet -->

## Partytap

<!-- source: NESdev Wiki:Partytap -->
<!-- item: controller__partytap -->

**分類:** コントローラ

### 書式

`Partytap`

最終編集: 2023-01-19T02:59:46Z rev 20273。出典: https://www.nesdev.org/wiki/Partytap

### 説明

The Partytap is used in the following games:

- *Casino Derby*
- *Gimmi a Break - Shijou Saikyou no Quiz OuKetteisen*
- *Gimmi a Break - Shijou Saikyou no Quiz OuKetteisen 2*
- *Project Q*

It consists of 6 separate 1-button controllers (labelled buttons 1 to 6 below).

#### Hardware interface

##### Input ($4016 write)

```
7  bit  0
---- ----
xxxx xxxS
        |
        +- Controller shift register strobe
```

##### Output ($4017 read)

```
7  bit  0
---- ----
xxxC BAxx
   | ||
   | |+- Serial data (Button 1, Button 4)
   | +-- Serial data (Button 2, Button 5)
   +---- Serial data (Button 3, Button 6)
```

The first read returns the state of buttons 1 to 3, the 2nd read gives buttons 4 to 6. The third read apparently returns a detection value ($14).

The device supposedly requires a relatively large number of cycles between writes/reads (games wait up to 80-500 cycles in-between some operations).

#### References

- [nocash's NES documentation](http://problemkaputt.de/everynes.htm#controllerspushbuttons)
- [Forums - Party Tap](https://forums.nesdev.org/viewtopic.php?t=903) (in Japanese)

<!-- /item: controller__partytap -->

## Port test controller

<!-- source: NESdev Wiki:Port test controller -->
<!-- item: controller__port-test-controller -->

**分類:** コントローラ

### 書式

`Port test controller`

最終編集: 2023-03-22T18:10:55Z rev 20893。出典: https://www.nesdev.org/wiki/Port_test_controller

### 説明

The port test controller is a test device with two standard controllers that also provides a fixed signature on D3 and D4 of both joypads via an NES-INP-01 board. The device plugs into both controller ports using a single two-plug connector, like the [Four Score](https://www.nesdev.org/wiki/Four_player_adapters). It was used in factories for validating NES controller port input.

#### Input ($4016 write)

```
7  bit  0
---- ----
.... ...S
        |
        +- Controller shift register strobe
```

This matches the normal strobe behavior used by the [standard controller](https://www.nesdev.org/wiki/Standard_controller#Input_.28.244016_write.29) and applies to all shift registers in the device.

#### Output ($4016/4017 read)

```
$4016:
7  bit  0
---- ----
xxx4 3xxD
   | |  |
   | |  +- Joypad 1 standard controller status bit
   | +---- Joypad 1 D3 signature
   +------ Joypad 1 D4 signature

$4017:
7  bit  0
---- ----
xxx4 3xxD
   | |  |
   | |  +- Joypad 2 standard controller status bit
   | +---- Joypad 2 D3 signature
   +------ Joypad 2 D4 signature
```

The results from the device's two standard controllers are returned in bit 0 of the corresponding register, as normal. Bits 3 and 4 of each register return a signature from a shift register. The 4 signatures use only 2 shift registers in total, with 1 shift register handling each joypad register. D4 taps the last bit, Q8, of the shift register as normal, while D3 taps Q6, causing it to skip the first two bits, returning now what D4 will return two reads later.

```
Joypad 1 signature:
0  - (Always 1)  <-- D4 starts here
1  - (Always 0)
2  - (Always 1)  <-- D3 starts here
3  - (Always 0)
4  - (Always 1)
5  - (Always 0)
6  - (Always 1)
7  - (Always 0)

8+ - (Always 1)

Joypad 2 signature:
0  - (Always 0)  <- D4 starts here
1  - (Always 1)
2  - (Always 0)  <- D3 starts here
3  - (Always 1)
4  - (Always 0)
5  - (Always 1)
6  - (Always 0)
7  - (Always 1)

8+ - (Always 0)
```

#### References

[Forum post:](https://forums.nesdev.org/viewtopic.php?f=2&t=8438) Port Test Cart - How does this work?

<!-- /item: controller__port-test-controller -->

## Power Pad

<!-- source: NESdev Wiki:Power Pad -->
<!-- item: controller__power-pad -->

**分類:** コントローラ

### 書式

`Power Pad`

最終編集: 2025-10-13T05:06:45Z rev 23122。出典: https://www.nesdev.org/wiki/Power_Pad

### 説明

［画像: [File:NES-power-pad.jpg](https://www.nesdev.org/wiki/File:NES-power-pad.jpg)] Side A of the NES Power Pad

The **Power Pad** (**Family Fun Fitness** in Europe) exercise mat for the Nintendo Entertainment System has twelve sensors arranged in a 3x4 grid, which the player steps on to control the action on the screen. It can be used in either [controller port](https://www.nesdev.org/wiki/Controller_port_pinout), though most games will only allow you to use it in controller port #2, leaving port #1 for a standard controller used for navigating through options.

The **Family Trainer Mat** is the equivalent exercise mat for the [Family Computer](https://www.nesdev.org/wiki/Family_Computer), with the exception of its [input protocol](https://www.nesdev.org/wiki/Power_Pad#Family_Trainer_Mat).

The **Tap-tap Mat** used for the game *Super Mogura Tataki!! - Pokkun Moguraa* uses the same protocol as the Family Trainer Mat.

#### Pad Layouts

The sensors on the Power Pad are spaced at 252 mm across by 285 mm front and back. Most games used side B, with the numbers on top. A few games turned the pad over to side A, whose markings lack numerals and lack markings for spaces 1, 4, 9, and 12 entirely (but they still send a signal).

```
          |                        |
,---------+---------.    ,---------+---------.
| POWER PAD  side B |    | POWER PAD  side A |
|  (1) (2) (3) (4)  |    |      (O) (O)      |
|                   |    |                   |
|  (5) (6) (7) (8)  |    |  (O) (X) (X) (O)  |
|                   |    |                   |
|  (9) (10)(11)(12) |    |      (O) (O)      |
|                   |    |                   |
`-------------------'    `-------------------'
```

The Tap-tap Mat is smaller but uses a layout equivalent to side A of the Power Pad:

```
 _________.-------------._________
|         |// Tap-tap   |  igs    |
|         |/    Mat     |         |
|---------'============='---------|
|  .---.   .---.   .---.   .---.  |   <--- Tap-tap numbering is identical
| (dragn) (BANG!) (croco) (BANG!) |        to SIDE A of the Power Pad, i.e.
|  '---'   '---'   '---'   '---'  |                 4  3  2  1
|  .---.   .---.   .---.   .---.  |                 8  7  6  5
| (BANG!) (monky) (BANG!) (chick) |                12 11 10  9
|  '---'   '---'   '---'   '---'  |
|  .---.   .---.   .---.   .---.  |
| (frank) (BANG!) (shark) (BANG!) |
|  '---'   '---'   '---'   '---'  |
|_________________________________|
```

There is a third possible configuration, which no official game used, but which may be useful for homebrew dance simulation games in the style of *Dance Dance Revolution*: side B rotated 90 degrees anticlockwise, placing sensors 4, 8, and 12 toward the display.

```
| ,---------------.           | ,---------------.
| |  SIDE B       |           | |  SIDE DDR     |
| |  (4) (8) (12) |           | | (Sel)    (St) |
| |               |           | |               |
| |  (3) (7) (11) |    ____   | |  (X) (U) (O)  |
`-+               |    ____   `-+               |
  |  (2) (6) (10) |             |  (L)     (R)  |
  |               |             |               |
  |  (1) (5) (9)  |             |      (D)      |
  |               |             |               |
  `---------------'             `---------------'
```

#### Pinout

The Power Pad uses pins D3 and D4.

```
        .-               
 GND -- |O\             
 CLK <- |OO\ -- +5V    
 OUT <- |OO| <- D3
  D0 xx |OO| <- D4     
        '--'          
                        
     NES port          
	 
 * Directions are relative to the jack on the from of console
```

Standard wire colors:

| Signal | Power Pad |
|---|---|
| +5V | **White** |
| OUT | **Orange** |
| D3 | **Blue** |
| D4 | **Yellow** |
| GND | **Brown** |
| CLK | **Red** |

#### Hardware interface

##### Input ($4016 write)

```
7  bit  0
---- ----
xxxx xxxS
        |
        +- Controller shift register strobe
```

Writing 1 to this bit will record the state of each button. Writing 0 afterwards will allow the buttons to be read back, two at a time.

##### Output ($4016/$4017 read)

```
7  bit  0
---- ----
xxxH Lxxx
   | |
   | +---- Serial data from buttons 2, 1, 5, 9, 6, 10, 11, 7
   +------ Serial data from buttons 4, 3, 12, 8 (following 4 bits read as H=1)
```

The first 8 reads will indicate which buttons are pressed (1 if pressed, 0 if not pressed); all subsequent reads will return H=1 and L=1.

Remember to save *both* bits that you get from each read. If you're playing [samples](https://www.nesdev.org/wiki/APU_DMC), beware of [bit deletions](https://www.nesdev.org/wiki/Standard_controller).

#### Family Trainer Mat

The Family Trainer Mat looks similar to the Power Pad, but has an entirely different protocol that took advantage of the greater number of digital outputs on the [Famicom expansion port](https://www.nesdev.org/wiki/Expansion_port). The Tap-tap Mat uses the same interface as the Family Trainer Mat.

##### Input ($4016 write)

```
7  bit  0
---- ----
xxxx xABC
      |||
      ||+-- 1: Ignore bottom row, 0: include bottom row (buttons 9-12)
      |+--- 1: Ignore middle row, 0: include middle row (buttons 5-8)
      +---- 1: Ignore top row, 0: include top row (buttons 1-4)
```

##### Output ($4017 read)

```
7  bit  0
---- ----
xxxD EFGx
   | |||
   | ||+-- right-most column (buttons 4,8,12)
   | |+--- right-center column (buttons 3,7,11)
   | +---- left-center column (buttons 2,6,10)
   +------ left-most column (buttons 1,5,9)
```

If a button is pressed in the currently selected rows, then the output returns 0. If no button is pressed, the output for that column is 1.

The matrix must be manually scanned in software; additionally it seems that there are quite large parasitic capacitances on the Family Trainer Mat which may require waiting a whole millisecond before going on to the next row.

The Family Trainer Mat does have the needed diodes for n-key-rollover. [[1]](https://forums.nesdev.org/viewtopic.php?t=24649)

#### Programs

- [Controller test](https://forums.nesdev.org/viewtopic.php?p=184266#p184266) by Damian Yerrick (Supports NES version)
- [powerpadgesture](https://forums.nesdev.org/viewtopic.php?t=24192) by Damian Yerrick
- [powerpd.zip](https://www.nesdev.org/powerpd.zip) by Tennessee Carmel-Veilleux, 1999

#### References

- [powerpad.txt](https://www.nesdev.org/powerpad.txt) - documentation by Tennessee Carmel-Veilleux, 2000
- <https://problemkaputt.de/everynes.htm#controllersmats> - documentation by nocash

<!-- /item: controller__power-pad -->

## R.O.B.

<!-- source: NESdev Wiki:R.O.B. -->
<!-- item: controller__r-o-b -->

**分類:** コントローラ

### 書式

`R.O.B.`

最終編集: 2025-10-14T00:34:23Z rev 23128。出典: https://www.nesdev.org/wiki/R.O.B.

### 説明

［画像: [File:NES-ROB.jpg](https://www.nesdev.org/wiki/File:NES-ROB.jpg)] NES R.O.B.

> **R.O.B.** (Robotic Operating Buddy) is a toy robot accessory for the Nintendo Entertainment System (NES). It was launched in July 1985 as the Family Computer Robot in Japan, and October 1985 as R.O.B. in North America. Its short lifespan yielded only two games in the Robot Series: *Gyromite* and *Stack-Up*.

> The R.O.B. unit's height is 24 cm (9.6 in). It has a head movement range of a 45° horizontally centered tilt. The arm movement range is 240° left and right with five stopping points, 7 cm (2.75 in) up and down with six stopping points, and 7 cm (2.75 in) between hands when open. The unit has five accessory slots around the hexagonal base, numbered clockwise, starting at the rear-left from the robot's point of view; and notches on the hands allow for specialized parts to be attached for each game. The tinted filter can be optionally attached over the eyes like sunglasses, to compensate for bright televisions or sunlight. The unit is powered by four AA batteries.

- from [Wikipedia](https://en.wikipedia.org/wiki/R.O.B.)

R.O.B. operates by using light sensors to receive commands from supported games via screen flashes, and responds by slowly moving various parts to accomplish tasks such as:

- Spinning and placing tops to press the A/B buttons on controller 2 for in-game actions (*Gyromite*)
- Stacking circular blocks to solve puzzles provided in-game (*Stack-Up*)

#### Interface

The protocol consists of a series of screen flashes, one bit per vertical sync. Black denotes a 0 bit, and a bright color denotes a 1 bit (official games use $0F black and $2A green respectively).

It takes 13 bits (or possibly 14—if Z is 1, the following bit must be 0<sup>[[1]](https://www.nesdev.org/wiki/R.O.B.#cite_note-1)</sup>) to send a command:

```
000101w1x1y1z
```

Ten commands are known to exist:

| wxyz | Command |
|---|---|
| 0101 | Up 2 steps |
| 1100 | Up 1 step |
| 0010 | Down 1 step |
| 1101 | Down 2 steps |
| 0100 | Turns the body left |
| 1000 | Turns the body right |
| 0110 | Close the arms |
| 1010 | Open the arms |
| 1001 | Turn the head LED on permanently |
| 0001 | Reset = turn LED off, open arms, seek rightmost/upmost, then go back to center. |

The other six possible messages have no result.

Additionally, an endless stream of 25 or 30 Hz flashes will cause the LED to blink when R.O.B. sees light from the TV. This helps with aiming the head.

It is not known how wide R.O.B.'s field of view is, but the light sensor is the same as the [Zapper](https://www.nesdev.org/wiki/Zapper)'s.

#### See Also

- [Controlling R.O.B. with a microcontroller](https://learn.adafruit.com/controlling-a-classic-nintendo-r-o-b-robot-using-circuit-playground-express?view=all)

#### References

- [Nocash's EveryNES § R.O.B.](http://problemkaputt.de/everynes.htm#robroboticoperatingbuddy)
- [R.O.B. Firmware](https://www.nesdev.org/wiki/R.O.B._Firmware) disassembly by nocash, based on a dump from [Sean Riddle](http://www.seanriddle.com/sm590/)

1. [↑](https://www.nesdev.org/wiki/R.O.B.#cite_ref-1) [AtariAge forum post](https://atariage.com/forums/topic/177286-any-interest-in-nes-rob-homebrews/?tab=comments#comment-2217299): Any interest in NES ROB homebrews?

<!-- /item: controller__r-o-b -->

## R.O.B. Firmware

<!-- source: NESdev Wiki:R.O.B. Firmware -->
<!-- item: controller__r-o-b-firmware -->

**分類:** コントローラ

### 書式

`R.O.B. Firmware`

最終編集: 2019-12-08T03:55:38Z rev 10879。出典: https://www.nesdev.org/wiki/R.O.B._Firmware

### 説明

```
                 ;R.O.B. firmware disassembly, nocash 2019
                 ;------------------
                 ;dumping info:
                 ;http://www.seanriddle.com/sm590/
                 ;http://www.seanriddle.com/sm590/sm590dump.txt
                 ;------------------
                 ;Component list
                 ;base, with mainboard "(C)1985 Nintendo, RFC-03-CPU"
                 ; IC1 16pin "RFC-CPU10, Nintendo JAPAN, 8644 A" (CPU SM590)
                 ; IC2 8pin  "IR2C25, SHARP 8638 A" motor driver
                 ; IC3 8pin  "IR2C25, SHARP 8638 A" motor driver
                 ; IC4 8pin  "IR2C25, SHARP 8638 A" motor driver
                 ; x   2pin  "CSB455" 455kHz resonator
                 ; SW  5pin  Power switch (on/off)
                 ; Batteries 4x AA
                 ;head, with daughterboard "RFC-03-AMxxx?"
                 ; IC? 9pin  "IR3T07 JAPAN, SHARP 8637 B"
                 ; x   xpin  "43PI" light sensor ;unknown if there is lens, too?
                 ; x   2pin  LED (on separate tiny PCB)
                 ;motors
                 ; There are three motors, each can run forward/back or stop,
                 ;  each motor has a gear with a series of 5 big/small wheels
                 ;  (to reduce the fast spinning motors to slower rotations).
                 ; The left/right motor is in the base, the up/down and
                 ;  open/close motors are in the shoulders.
                 ; The up/down and left/right motors are bundled with switches
                 ;  (for sensing the six up/down and five left/right notches).
                 ; The open/close motor has no such feedback mechanism.
                 ;------------------
                 ;PORT usage
                 ;---
PORT[0].0 in     light_sensor
PORT[0].1 in     notch switch (for sensing five left/right step positions)
PORT[0].2 in     notch switch (for sensing six up/down step positions)
PORT[0].3 out    LED
PORT[1].0 out    move down
PORT[1].1 out    move up
PORT[1].2 out    arm close
PORT[1].3 out    arm open
PORT[2].0 out    rotate right
PORT[2].1 out    rotate left
PORT[2].2 -      -
PORT[2].3 -      -             ;(no external pin; 18pin/20pin package only)
PORT[3].0 out    debug         ;(no external pin; 18pin/20pin package only)
PORT[3].1 out    debug         ;(no external pin; 20pin package only)
PORT[3].2 -      -             ;(no external pin; 20pin package only)
PORT[3].3 clock? -
                 ;------------------
                 ;RAM usage
                 ;---
[00h]            command_buffer_msb  (first 4bit)
[01h]            command_buffer_mid  (middle 4bit)
[02h]            command_buffer_lsb  (last 4bit)
[03h]                   ;\delay count's
[04h]                   ;/
[05h]            -   ;unused
[06h]            -   ;unused
[07h]            -   ;unused
[08h]            -   ;unused
[09h]            -   ;unused
[0Ah]            another_step (0=no, 1=down, 2=up)
[0Bh]            some offhold ... for LED
[0Ch]            -   ;unused
[0Dh]            led_flag (bit0)  ;and another somewhat unused flag in bit1
[0Eh]                       ;\offhold for led-blink test command
[0Fh]                       ;/
[10h]            -   ;unused
[11h]            -   ;unused
[12h]            -   ;unused
[13h]            -   ;unused
[14h]            -   ;unused
[15h]            -   ;unused
[16h]            -   ;unused
[17h]            -   ;unused
[18h]            -   ;unused
[19h]            -   ;unused
[1Ah]            -   ;unused
[1Bh]            -   ;unused
[1Ch]            lopcount_for_calibration_steps
[1Dh]            lopcount for move/grab
[1Eh]                     ;\lopcount
[1Fh]                     ;/
                 ;------------------
                 reset_entrypoint:
0000 (000) 48     clr    c              ;uh, what for?
                 ;- - - - - --------
                 standy_entrypoint:
0001 (040) 74     mov    h,00                           ;\
0002 (060) 20     mov    l,00                           ;
0003 (070) 7D 00  call   0100 ;zerofill_up_to_16_nibbles; clear 32 ram nibbles
0005 (07C) 75     mov    h,01                           ;
0006 (07E) 7D 00  call   0100 ;zerofill_up_to_16_nibbles;/
                 ;- - - - - --------
                 softreset_entrypoint:
0008 (05F) 22     mov    l,02                           ;\
0009 (06F) 30     mov    a,00                           ;
                 @@clear_port_lop:                      ; clear port 2,1,0
000A (077) 46     out    [l],a  ;PORT[2,1,0]=0          ;
000B (07B) 53     decsk  l                              ;
000C (07D) F7      jmp   000A ;@@clear_port_lop         ;/
                 ;- - -
000D (03E) 75     mov    h,01                           ;\
000E (01F) 2C     mov    l,0C                           ;
000F (04F) 3C     mov    a,0C  ;aka -4 (num steps)      ;
                 @@rightmost_lop:                       ; rotate 4x to rightmost
0010 (067) 4A     mov    [hl],a ;[1Ch]                  ; (and up/open)
0011 (073) 3A     mov    a,0A                   ;\up    ; (until hitting four
0012 (079) 21     mov    l,01                   ; open  ; horizontal notches)
0013 (03C) 46     out    [l],a  ;PORT[1]=2+8    ;/      ;
0014 (05E) 7D 51  call   012E ;move_right               ; this is doing 4 steps
0016 (057) F5      jmp   0018 ;@@notyet_rightmost       ; (albeit tiny steps if
0017 (06B) C3     jmp    001D ;@@rightmost_timeout      ; it was already at
                 ;---                                   ; rightmost position)
                 @@notyet_rightmost:                    ;
0018 (075) 75     mov    h,01                           ;
0019 (03A) 2C     mov    l,0C                           ;
001A (01D) 40     mov    a,[hl] ;[1Ch]                  ;
001B (00E) 01     addsk  a,01                           ;
001C (007) E7      jmp   0010 ;@@rightmost_lop          ;
                 @@rightmost_timeout:                   ;/
                 ;- - -
001D (043) 75     mov    h,01                           ;\
001E (061) 2C     mov    l,0C                           ;
001F (030) 3E     mov    a,0E  ;aka -2 (num steps)      ;
                 @@center_lop:                          ; rotate 2x to center
0020 (058) 4A     mov    [hl],a ;[1Ch]                  ; (and up/open)
0021 (06C) 3A     mov    a,0A                   ;\up    ; (until hitting two
0022 (076) 21     mov    l,01                   ; open  ; horizontal notches)
0023 (03B) 46     out    [l],a  ;PORT[1]=2+8    ;/      ;
0024 (05D) 7D 28  call   012F ;move_left                ; uhm, this is doing
0026 (017) E5      jmp   0028 ;@@notstill_rightmost     ; only 2 steps (enough
0027 (04B) A3     jmp    002D ;@@center_timeout         ; to rotate to center)
                 ;---                                   ; (but probably not
                 @@notstill_rightmost:                  ; enough to reach top;
0028 (065) 75     mov    h,01                           ; unless up/down was
0029 (032) 2C     mov    l,0C                           ; already near top)
002A (019) 40     mov    a,[hl] ;[1Ch]                  ;
002B (00C) 01     addsk  a,01                           ;
002C (046) D8      jmp   0020 ;@@center_lop             ;
                 @@center_timeout:                      ;/
                 ;- - -
002D (023) 20     mov    l,00                           ;\
002E (051) 55     in     a,[l]  ;PORT[0]                ;
002F (028) 66     testsk a.2    ;bit2:PORT[0]           ;
0030 (054) 8D      jmp   0034 ;@@notyet_topmost         ; up 1x more
0031 (06A) 7D 1C  call   015F ;initial_move_up          ;
0033 (01A) 00      nop                                  ;
                 @@notyet_topmost:                      ;/
0034 (00D) 74     mov    h,00                           ;\
0035 (006) 2D     mov    l,0D                           ;
0036 (003) 60     testsk [hl].0 ;[0Dh]      ;LED.flag   ; LED
0037 (041) E8      jmp   003A ;@@do_not_enable_led      ;
0038 (020) 7D 2D  call   0166 ;set_port_0_to_8          ;
                 @@do_not_enable_led:                   ;/
                 ;- - - - - - ------
                 want_fresh_command:   ;MAINLOOP for NEW command
003A (068) 74     mov    h,00                           ;\
003B (074) 22     mov    l,02                           ; clear command buffer
                 @@clear_cmdbuf_lop:                    ; [02h,01h,00h]=F:F:F
003C (07A) 3F     mov    a,0F                           ;
003D (03D) 43     xchgsk a,[hl-] ;[02h,01h,00h]=Fh      ;
003E (01E) FA      jmp   003C ;@@clear_cmdbuf_lop       ;/
                 ;- - - - - - ------
                 want_next_cmd_bit:   ;MAINLOOP for NEXT command BIT
003F (00F) 24     mov    l,04
0040 (047) 30     mov    a,00      ;inner.lopcount
0041 (063) 43     xchgsk a,[hl-] ;[04h], L=3, and do NOT skip
0042 (071) 33      mov   a,03      ;outer.lopcount
                 @@scan_light_outer_lop:                ;\
                 @@scan_light_inner_lop:                ;
0043 (038) 4A     mov    [hl],a ;[03h] or [04h]         ;
0044 (05C) 23     mov    l,03              ;\DEBUG info ;
0045 (06E) 32     mov    a,02              ; 20pin chip ;
0046 (037) 46     out    [l],a  ;PORT[3]=2 ;/only       ;
0047 (05B) 7D EC  call   01A1 ;skip_if_dark             ; --> and TEST LIGHT
0049 (036) A5      jmp   0054 ;@@got_light              ;
004A (01B) 24     mov    l,04                           ;
004B (04D) 40     mov    a,[hl] ;[04h]  ;inner.lopcount ;
004C (026) 0F     addsk  a,0F                           ;
004D (013) A4      jmp   004F ;@@scan_light_inner_done  ;
004E (049) B8     jmp    0043 ;@@scan_light_inner_lop   ;
                 ;---                                   ;
                 @@scan_light_inner_done:               ;
004F (024) 43     xchgsk a,[hl-] ;[04h], L=3            ;
0050 (052) 40      mov   a,[hl] ;[03h]  ;outer.lopcount ;
0051 (029) 0F     addsk  a,0F                           ;
0052 (014) A2      jmp   006A ;@@got_no_light           ;
0053 (04A) B8     jmp    0043 ;@@scan_light_outer_lop   ;
                 ;---                                   ;
                 @@got_light:                           ;/
                 @@wait_till_end_of_light:              ;\
0054 (025) 7D EC  call   01A1 ;skip_if_dark             ; wait until dark again
0056 (009) A5      jmp   0054 ;@@wait_till_end_of_light ;/
0057 (004) 24     mov    l,04                           ;\
0058 (042) 3B     mov    a,0B                           ;
0059 (021) 43     xchgsk a,[hl-] ;[04h], L=3            ;
005A (010) 33      mov   a,03                           ; post-light delay
                 @@afterlight_outer_delay:              ;
                 @@afterlight_inner_delay:              ;
005B (048) 4A     mov    [hl],a ;[03h] or [04h]         ;
005C (064) 7D EC  call   01A1 ;skip_if_dark  ;\delay    ;
005E (039) 00      nop                       ;/dummy    ;
005F (01C) 24     mov    l,04                           ;
0060 (04E) 40     mov    a,[hl] ;[04h]                  ;
0061 (027) 0F     addsk  a,0F                           ;
0062 (053) B4      jmp   0064 ;@@afterlight_inner_done  ;
0063 (069) C8     jmp    005B ;@@afterlight_inner_delay ;
                 ;---                                   ;
                 @@afterlight_inner_done:               ;
0064 (034) 23     mov    l,03                           ;
0065 (05A) 40     mov    a,[hl] ;[03h]                  ;
0066 (02D) 0F     addsk  a,0F                           ;
0067 (016) C5      jmp   0069 ;@@afterlight_outer_done  ;
0068 (00B) C8     jmp    005B ;@@afterlight_outer_delay ;
                 ;---                                   ;
                 @@afterlight_outer_done:               ;/
0069 (045) 49     set    c                              ;<-- set LIGHT flag
                 @@got_no_light:  ;in: cy=light
006A (022) 74     mov    h,00
006B (011) 23     mov    l,03                     ;\
006C (008) 54     testsk c                        ; output DEBUG info
006D (044) 30      mov   a,00                     ; (18pin/20pin chip only)
006E (062) 31     mov    a,01                     ; (none such in 16pin retail)
006F (031) 46     out    [l],a  ;PORT[3]=0/1      ;/
0070 (018) 22     mov    l,02
                 @@shift_cmdbuf_lop:              ;\
0071 (04C) 40     mov    a,[hl]  ;[02h,01h,00h]   ; left-shift RAM[02h,01h,00h]
0072 (066) 72     adc    a,[hl]  ;[02h,01h,00h]   ; with carry-in = LIGHT
0073 (033) 43     xchgsk a,[hl-] ;[02h,01h,00h]   ;
0074 (059) CC      jmp   0071 ;@@shift_cmdbuf_lop ;/
0075 (02C) 79 A7  jmp    01E1 ;process_cmd_if_any ;------>
                 ;------------------
0077 (02B) 00     nop           ;\
0078 (055) 00     nop           ;
0079 (02A) 00     nop           ;
007A (015) 00     nop           ; unused (8 bytes)
007B (00A) 00     nop           ;
007C (005) 00     nop           ;
007D (002) 00     nop           ;
007E (001) 00     nop           ;/
                 ;------------------
007F (07F) 80     jmp    0000
                 ;------------------
                 ;unused, unless this is wakeup vector for standby?
0080 (080) 78 40  jmp    0001 ;standy_entrypoint
                 ;------------------
                 ;unused, unless this is another exception vector?
0082 (0E0) 78 5F  jmp    0008 ;softreset_entrypoint
                 ;------------------
                 not_0010_1011_1110_cont:  ;in: HL=01h
0084 (0F8) 3F     mov    a,0F       ;0010_1111_1110     ;\
0085 (0FC) 45     cmpsk  a,[hl] ;[01h]                  ;
0086 (0FE) 87      jmp   009C ;@@not_0010_1111_1110     ;/
0087 (0BF) DA     jmp    00E5 ;@@to_want_next_cmd_bit   ;--> CMD_0010_1111_1110 --> N/A
                 ;------------------
                 not_0010_xxxx_1110_cont:  ;in: HL=02h
0088 (0DF) 3A     mov    a,0A       ;0010_xxxx_1010
0089 (0EF) 45     cmpsk  a,[hl] ;[02h]
008A (0F7) A2      jmp   00EA ;@@not_0010_xxxx_1010
008B (0FB) 21     mov    l,01
                 ;mov    a,0A       ;0010_1010_1010
008C (0FD) 45     cmpsk  a,[hl] ;[01h]
008D (0BE) CF      jmp   008F ;@@not_0010_1010_1010
008E (09F) DA     jmp    00E5 ;@@to_want_next_cmd_bit   ;--> CMD_0010_1010_1010 --> N/A
                 @@not_0010_1010_1010:
008F (0CF) 3E     mov    a,0E       ;0010_1110_1010                    ;\
0090 (0E7) 45     cmpsk  a,[hl] ;[01h]                                 ; check
0091 (0F3) 3B      mov   a,0B       ;0010_1011_1010                    ; if 0Eh
0092 (0F9) 45     cmpsk  a,[hl] ;[01h]                                 ; or 0Bh
0093 (0BC) 8E      jmp   009B ;@@not_0010_1110_1010_nor_0010_1011_1010 ;/
0094 (0DE) 1E     cmpsk  a,0E   ;this is either 0Eh or 0Bh             ;\
0095 (0AF) 32      mov   a,02   ;CMD_0010_1011_1010 --> turn left      ; move
0096 (0D7) 31     mov    a,01   ;CMD_0010_1110_1010 --> turn right     ; left
0097 (0EB) 7D 54  call   0130 ;move_left_or_right                      ; right
0099 (0BA) 00      nop                                                 ;/
009A (09D) D1     jmp    00AE ;set_led_and_want_fresh_command
                 ;---
                 @@not_0010_1110_1010_nor_0010_1011_1010:
009B (08E) 3F     mov    a,0F       ;0010_1111_1010
                 @@not_0010_1111_1110:
009C (087) 3A     mov    a,0A       ;0010_1010_1110
009D (0C3) 45     cmpsk  a,[hl] ;[01h]
009E (0E1) 83      jmp   00B6 ;@@not_0010_1111_1010_nor_0010_1010_1110
                 ;- -
                 ;CMD_0010_1111_1010 --> up small step
                 ;CMD_0010_1010_1110 --> down small step
009F (0B0) 1F     cmpsk  a,0F           ;\direction
                 ;- - - - - - - ----    ;
                 move_down:             ;       ;\
                 @@move_down_lop:       ;       ;
00A0 (0D8) 31      mov   a,01           ;       ;
                 move_up:               ;       ;
                 @@move_up_lop:         ;       ;
00A1 (0EC) 32     mov    a,02           ;/      ;
00A2 (0F6) 7D 27  call   0161 ;move_up_or_down  ;
00A4 (0DD) 00      nop                          ;
00A5 (0AE) 74     mov    h,00                   ;
00A6 (097) 2A     mov    l,0A                   ;
00A7 (0CB) 30     mov    a,00                   ;
00A8 (0E5) 41     xchg   a,[hl] ;[0Ah]          ; <-- test if another_step
00A9 (0B2) 0F     addsk  a,0F                   ;
00AA (099) D1      jmp   00AE ;set_led_and_want_fresh_command   ;--> no, done
00AB (08C) 0F     addsk  a,0F                   ; <-- direction of another_step
00AC (0C6) D8      jmp   00A0 ;@@move_down_lop  ;
00AD (0A3) EC     jmp    00A1 ;@@move_up_lop    ;/
                 ;---
                 set_led_and_want_fresh_command:
00AE (0D1) 74     mov    h,00
00AF (0A8) 2D     mov    l,0D
00B0 (0D4) 6C     set    [hl].0 ;[0Dh]         ;LED.flag
00B1 (0EA) 6D     set    [hl].1 ;[0Dh]
                 ;- - -
                 set_led_temporarily_and_want_fresh_command:
00B2 (0B5) 7D 2D  call   0166 ;set_port_0_to_8
00B4 (08D) 78 68  jmp    003A ;want_fresh_command
                 ;---
                 @@not_0010_1111_1010_nor_0010_1010_1110:
00B6 (083) 2D     mov    l,0D
00B7 (0C1) 6D     set    [hl].1 ;[0Dh]           ??????????
00B8 (0A0) DA     jmp    00E5 ;@@to_want_next_cmd_bit
                 ;---
                 not_0_0010_xxxx_xxxx_cont:
00B9 (0D0) 20     mov    l,00
00BA (0E8) 35     mov    a,05       ;0101_xxxx_xxxx
00BB (0F4) 45     cmpsk  a,[hl] ;[00h]
00BC (0FA) 3A      mov   a,0A       ;1010_xxxx_xxxx
00BD (0BD) 45     cmpsk  a,[hl] ;[00h]
00BE (09E) C2      jmp   00D8 ;@@not_0101_xxxx_xxxx_nor_1010_xxxx_xxxx
00BF (08F) 52     incsk  l      ;L=1 (and no skip)
00C0 (0C7) 45     cmpsk  a,[hl] ;[01h]     ;1010_1010_xxxx or 0101_0101_xxxx
00C1 (0E3) C2      jmp   00D8 ;@@not_0101_0101_xxxx_nor_1010_1010_xxxx
00C2 (0F1) 52     incsk  l      ;L=2 (and no skip)
00C3 (0B8) 45     cmpsk  a,[hl] ;[02h]     ;1010_1010_1010 or 0101_0101_0101
00C4 (0DC) C2      jmp   00D8 ;@@not_0101_0101_0101_nor_1010_1010_1010
                 ;- - -
                 ;CMD_0101_0101_0101   ;\aka bits toggle on/off repeatedly
                 ;CMD_1010_1010_1010   ;/
00C5 (0EE) 2E     mov    l,0E                                            ;\
00C6 (0B7) 48     clr    c                                               ;
00C7 (0DB) 3F     mov    a,0F                                            ;
00C8 (0ED) 72     adc    a,[hl]  ;[0Eh]                                  ;
00C9 (0B6) 42     xchgsk a,[hl+] ;[0Eh], L=0Fh, and do not skip...       ;
00CA (09B) 31     mov    a,01       ;uhm, why this? that will ADC 1+cy ? ;
00CB (0CD) 72     adc    a,[hl]  ;[0Fh]                                  ;
00CC (0A6) 4A     mov    [hl],a  ;[0Fh]                                  ;
00CD (093) 54     testsk c                                               ;
00CE (0C9) DA      jmp   00E5 ;@@to_want_next_cmd_bit                    ;/
00CF (0A4) 7D 11  call   016B ;set_0Bh_to_zero  ;[0Bh]=0
00D1 (0A9) 2D     mov    l,0D
00D2 (094) 68     clr    [hl].0  ;[0Dh]         ;LED.flag
00D3 (0CA) 20     mov    l,00
00D4 (0A5) 55     in     a,[l]  ;PORT[0]
00D5 (092) 08     addsk  a,08      ;bit3 to cy (LED)
00D6 (089) B5      jmp   00B2 ;set_led_temporarily_and_want_fresh_command
00D7 (084) D3     jmp    00E2 ;@@clr_led_temporarily_and_want_next_cmd_bit
                 ;---
                 @@not_0101_0101_0101_nor_1010_1010_1010:
00D8 (0C2) 2B     mov    l,0B
00D9 (0A1) 40     mov    a,[hl]  ;[0Bh]    ;offhold ?
00DA (090) 01     addsk  a,01
00DB (0C8) B4      jmp   00E4 ;@@apply_increased_led_offhold_and_want_next_cmd_bit  ;in: L=0Bh, and A=[0Bh]+1
00DC (0E4) 4A     mov    [hl],a  ;[0Bh]
00DD (0F2) 2D     mov    l,0D
00DE (0B9) 6D     set    [hl].1  ;[0Dh]
00DF (09C) 60     testsk [hl].0  ;[0Dh]         ;LED.flag
00E0 (0CE) D3      jmp   00E2 ;@@clr_led_temporarily_and_want_next_cmd_bit
00E1 (0A7) 96     jmp    00E7 ;@@set_led_temporarily_and_want_next_cmd_bit
                 ;---
                 @@clr_led_temporarily_and_want_next_cmd_bit:
00E2 (0D3) 7D 16  call   0167 ;set_port_0_to_0   ;out: L=0, A=0
                 ;- - -
                 @@apply_increased_led_offhold_and_want_next_cmd_bit:
00E4 (0B4) 4A     mov    [hl],a ;[00h]=0 ... OR ... [0Bh]=increased   ;uhm?
                 @@to_want_next_cmd_bit:
00E5 (0DA) 78 0F  jmp    003F ;want_next_cmd_bit
                 ;---
                 @@set_led_temporarily_and_want_next_cmd_bit:
00E7 (096) 7D 2D  call   0166 ;set_port_0_to_8
00E9 (0C5) DA     jmp    00E5 ;@@to_want_next_cmd_bit
                 ;---
                 @@not_0010_xxxx_1010:
00EA (0A2) 3B     mov    a,0B       ;0010_xxxx_1011
00EB (091) 45     cmpsk  a,[hl] ;[02h]
00EC (088) DA      jmp   00E5 ;@@to_want_next_cmd_bit ;@@not_0010_xxxx_1011
00ED (0C4) 21     mov    l,01
00EE (0E2) 63     testsk [hl].3 ;[01h]  ;0010_1xxx_1011                     ;\
00EF (0B1) DA      jmp   00E5 ;@@to_want_next_cmd_bit ;@@not_0010_1xxx_1011 ; verify fixed bits
00F0 (098) 61     testsk [hl].1 ;[01h]  ;0010_1x1x_1011                     ;
00F1 (0CC) DA      jmp   00E5 ;@@to_want_next_cmd_bit ;@@not_0010_1x1x_1011 ;/
00F2 (0E6) 79 B6  jmp    01C9 ;is_0010_1x1x_1011        ;-->
                 ;------------------
00F4 (0D9) 00     nop           ;\
00F5 (0AC) 00     nop           ;
00F6 (0D6) 00     nop           ;
00F7 (0AB) 00     nop           ;
00F8 (0D5) 00     nop           ; unused (11 bytes)
00F9 (0AA) 00     nop           ;
00FA (095) 00     nop           ;
00FB (08A) 00     nop           ;
00FC (085) 00     nop           ;
00FD (082) 00     nop           ;
00FE (081) 00     nop           ;/
                 ;------------------
00FF (0FF) 80     jmp    0080
                 ;------------------
                 zerofill_up_to_16_nibbles:   ;in: HL=dest, out: L=0
                 @@lop:               ;fill [xxh..0Fh] or [xxh..1Fh]
0100 (100) 30     mov    a,00
0101 (140) 42     xchgsk a,[hl+]  ;[xxh]
0102 (160) 80      jmp   0100 ;@@lop
0103 (170) 4C     ret
                 ;------------------
                 cmd_open_arms:
0104 (178) 38     mov    a,08   ;open
                 ;- - - - - --------
                 cmd_close_arms:
0105 (17C) 34     mov    a,04   ;close
0106 (17E) 21     mov    l,01                   ;\apply motor direction
0107 (13F) 46     out    [l],a  ;PORT[1]=4/8    ;/
0108 (15F) 75     mov    h,01                   ;\
0109 (16F) 2D     mov    l,0D                   ;
010A (177) 3D     mov    a,0D                   ;
                 @@arm_delay_lop:               ;
010B (17B) 4A     mov    [hl],a ;[1Dh]          ; delay
010C (17D) 7D 3A  call   0119 ;do_long_delay    ;
010E (11F) 75     mov    h,01                   ;
010F (14F) 2D     mov    l,0D                   ;
0110 (167) 40     mov    a,[hl] ;[1Dh]          ;
0111 (173) 01     addsk  a,01                   ;
0112 (179) FB      jmp   010B ;@@arm_delay_lop  ;/
                 ;- - - - - --------
                 stop_all_motors:
0113 (13C) 30     mov    a,00                   ;\
0114 (15E) 21     mov    l,01                   ;
0115 (12F) 46     out    [l],a  ;PORT[1]=0      ; stop ALL motors
0116 (157) 22     mov    l,02                   ;
0117 (16B) 46     out    [l],a  ;PORT[2]=0      ;/
0118 (175) 4C     ret
                 ;------------------
                 do_long_delay:
0119 (13A) 7D 16  call   0167 ;set_port_0_to_0          ;-
011B (10E) 75     mov    h,01                           ;\init ONE nibble of TWO-nibble-delay count
011C (107) 2F     mov    l,0F ;[1Fh]                    ; uhm, but don't init [1Eh] here?
011D (143) 7D 00  call   0100 ;zerofill_up_to_16_nibbles;/
                 @@lop1:       ;100h cycles             ;\
011F (130) 24     mov    l,04  ;0Ch cycles     ;\       ;
                 @@lop2:                       ;        ;
0120 (158) 30     mov    a,00              ;\  ;        ;
                 @@lop3:       ;10h cycles ;   ;        ;
0121 (16C) 01     addsk  a,01              ;   ;        ;
0122 (176) EC      jmp   0121 ;@@lop3      ;/  ;        ; long delay
0123 (13B) 52     incsk  l                     ;        ; (loop 100h*0Ch*10h)
0124 (15D) D8      jmp   0120 ;@@lop2          ;/       ;
0125 (12E) 2E     mov    l,0E                       ;\  ;
                 @@carry_to_msb_lop:                ;   ;
0126 (117) 40     mov    a,[hl]  ;[1Eh,1Fh]         ;   ;
0127 (14B) 01     addsk  a,01                       ;   ;
0128 (165) C6      jmp   012C ;@@no_carry           ;   ;
0129 (132) 42     xchgsk a,[hl+] ;[1Eh,1Fh]         ;   ;
012A (119) 97      jmp   0126 ;@@carry_to_msb_lop   ;/  ;
012B (10C) 4C     ret                       ;--> done   ;
                 ;---                                   ;
                 @@no_carry:                            ;
012C (146) 4A     mov    [hl],a  ;[1Eh,1Fh]             ;
012D (123) B0     jmp    011F ;@@lop1                   ;/
                 ;------------------
                 move_right:
012E (151) 31     mov    a,01   ;direction (right)
                 ;- - - - - - ------
                 move_left:
012F (128) 32     mov    a,02   ;direction (left)
                 ;- - - - - - ------
                 move_left_or_right:
0130 (154) 49     set    c      ;input bit   (for left/right)
0131 (16A) 22     mov    l,02   ;output port (for left/right)
                 ;- - - - - - ------
                 move_up_or_down_or_left_or_right:          ;in: A,L,Cy
0132 (135) 46     out    [l],a  ;PORT[1/2]=1/2  ;-run in desired direction
0133 (11A) 7D 3A  call   0119 ;do_long_delay    ;-delay <---- this helps to
0135 (106) 75     mov    h,01                   ;\            get AWAY from
0136 (103) 2D     mov    l,0D                   ;             the CURRENT notch
0137 (141) 34     mov    a,04          ;lopcount;
                 @@test_notch_lop:              ; now run until NEXT notch...
0138 (120) 4A     mov    [hl],a ;[1Dh] ;lopcount;
0139 (150) 7D 80  call   0180 ;test_notch_switch; --> test notch switch
013B (174) CD      jmp   014B ;@@reached_notch  ;
013C (17A) 75     mov    h,01                   ;
013D (13D) 2D     mov    l,0D                   ;
013E (11E) 40     mov    a,[hl] ;[1Dh] ;lopcount;
013F (10F) 01     addsk  a,01                   ;
0140 (147) A0      jmp   0138 ;@@test_notch_lop ;/
                 ;- - -
                 ;oops, timeout (this may happen if the mechanics are blocked,
                 ;or perhaps if batteries are too low to move the motor)...
0141 (163) 30     mov    a,00                   ;\
0142 (171) 21     mov    l,01                   ;
0143 (138) 46     out    [l],a  ;PORT[1]=0      ; stop (timeout)
0144 (15C) 22     mov    l,02                   ;
0145 (16E) 46     out    [l],a  ;PORT[2]=0      ;/
0146 (137) 74     mov    h,00                   ;\
0147 (15B) 2A     mov    l,0A                   ; prevent another_step
0148 (16D) 68     clr    [hl].0 ;[0Ah]          ; upon timeout
0149 (136) 69     clr    [hl].1 ;[0Ah]          ;/
014A (11B) 4D     retsk                         ;-return and skip upon timeout
                 ;---
                 @@reached_notch:
014B (14D) 54     testsk c                      ;\
014C (126) B4      jmp   0164 ;@@motor_port_1   ; set L=1/2
014D (113) 22     mov    l,02         ;port_2   ;
                 @@this_motor_port:             ;/
014E (149) 55     in     a,[l]  ;PORT[1/2]      ;\
014F (124) 64     testsk a.0                    ; output REVERSE (to move back
0150 (152) 31      mov   a,01                   ; to center of notch?)
0151 (129) 32     mov    a,02                   ;
0152 (114) 46     out    [l],a  ;PORT[1/2]=1/2  ;/
0153 (14A) 20     mov    l,00  ;outer lopcount  ;\
0154 (125) 30     mov    a,00  ;inner lopcount  ;
                 @@reverse_delay1: ;10h times   ;
                 @@reverse_delay2: ;10h times   ;
0155 (112) 00     nop                           ; delay (10h*10h)
0156 (109) 00     nop                           ;
0157 (104) 00     nop                           ;
0158 (142) 00     nop                           ;
0159 (121) 00     nop                           ;
015A (110) 01     addsk  a,01                   ;
015B (148) 92      jmp   0155 ;@@reverse_delay2 ;
015C (164) 52     incsk  l                      ;
015D (172) 92      jmp   0155 ;@@reverse_delay1 ;/
015E (139) BC     jmp    0113 ;stop_all_motors  ;-clear PORT 1/2 and RET
                 ;------------------
                 initial_move_up:
015F (11C) 32     mov    a,02  ;up
0160 (14E) 31      mov   a,01  ;down <-- blah/unused
                 ;- - - - - --------
                 move_up_or_down:   ;in; A=1/2
0161 (127) 48     clr    c    ;input bit   (for up/down)
0162 (153) 21     mov    l,01 ;output port (for up/down)
0163 (169) B5     jmp    0132 ;move_up_or_down_or_left_or_right
                 ;------------------
                 @@motor_port_1:
                 ;(weirdly, this two opcodes are part of the function at 0132)
0164 (134) 21     mov    l,01
0165 (15A) C9     jmp    014E ;@@this_motor_port
                 ;------------------
                 set_port_0_to_8:
0166 (12D) 38     mov    a,08
                 ;- - - - - --------
                 set_port_0_to_0:
0167 (116) 30     mov    a,00
0168 (10B) 20     mov    l,00
0169 (145) 46     out    [l],a  ;PORT[0]=0/8    ;LED
016A (122) 4C     ret
                 ;------------------
                 set_0Bh_to_zero:  ;[0Bh]=0   ;in: H=0
016B (111) 2B     mov    l,0B
016C (108) 30     mov    a,00
016D (144) 4A     mov    [hl],a ;[0Bh]=0
016E (162) 4C     ret
                 ;------------------
016F (131) 00     nop           ;\
0170 (118) 00     nop           ;
0171 (14C) 00     nop           ;
0172 (166) 00     nop           ;
0173 (133) 00     nop           ;
0174 (159) 00     nop           ;
0175 (12C) 00     nop           ; unused (16 bytes)
0176 (156) 00     nop           ;
0177 (12B) 00     nop           ;
0178 (155) 00     nop           ;
0179 (12A) 00     nop           ;
017A (115) 00     nop           ;
017B (10A) 00     nop           ;
017C (105) 00     nop           ;
017D (102) 00     nop           ;
017E (101) 00     nop           ;/
                 ;------------------
                 ;hmmm, why is this different as than at 007F/00FF/01FF, and,
                 ;does the rom-dump-self-test even allow to read xx7F/xxFF ?
017F (17F) FF     jmp    017F
                 ;------------------
                 test_notch_switch:    ;in: Cy=motor (0=up/down, 1=left/right)
0180 (180) 75     mov    h,01
0181 (1C0) 2E     mov    l,0E
0182 (1E0) 30     mov    a,00
0183 (1F0) 42     xchgsk a,[hl+] ;[1Eh]=0, L=Fh, which will not skip...
0184 (1F8) 30     mov    a,00
                 @@outmost_test_lop:
0185 (1FC) 4A     mov    [hl],a  ;[1Fh,1Eh]
0186 (1FE) 30     mov    a,00         ;number of switch-hits
                 @@test_retry_again:
0187 (1BF) 5C     mov    x,a          ;number of switch-hits
0188 (1DF) 20     mov    l,00                           ;\
0189 (1EF) 55     in     a,[l]  ;PORT[0]                ;
018A (1F7) 54     testsk c                              ; test port, bit1/bit2
018B (1FB) E1      jmp   019E ;@@test_bit2    ;cy=0 --> ; --> test bit2 (up/dn)
018C (1FD) 65     testsk a.1    ;bit1:PORT[0] ;cy=1 --> ; --> test bit1 (lt/rt)
018D (1BE) 9D      jmp   019A ;@@test_hit               ;
                 @@cont_next:                           ;/
                 ;- - - - -
                 @@outer_delay:                         ;\
018E (19F) 3D     mov    a,0D                   ;\3x    ; 16x
                 @@inner_delay:                 ; inner ; outer
018F (1CF) 01     addsk  a,01                   ; delay ; delay
0190 (1E7) CF      jmp   018F ;@@inner_delay    ;/      ;
0191 (1F3) 52     incsk  l                              ;
0192 (1F9) 9F      jmp   018E ;@@outer_delay            ;/
0193 (1BC) 2E     mov    l,0E                           ;\
                 @@carry_to_msb_lop:                    ;
0194 (1DE) 40     mov    a,[hl]  ;[1Fh,1Eh]             ; raise 2x4bit
0195 (1AF) 01     addsk  a,01                           ; lopcount
0196 (1D7) FC      jmp   0185 ;@@outmost_test_lop       ;
0197 (1EB) 42     xchgsk a,[hl+] ;[1Fh,1Eh]             ;
0198 (1F5) DE      jmp   0194 ;@@carry_to_msb_lop       ;/
0199 (1BA) 4D     retsk         ;RET with SKIP
                 ;---
                 @@test_hit:
019A (19D) 5D     xchg   x,a          ;number of switch-hits
019B (18E) 01     addsk  a,01         ;increase
019C (187) BF      jmp   0187 ;@@test_retry_again   ;not yet 16 switch-hits
019D (1C3) 4C     ret           ;RET without SKIP   ;okay got 16 switch-hits
                 ;---
                 @@test_bit2:
019E (1E1) 66     testsk a.2    ;bit2:PORT[0]
019F (1B0) 9D      jmp   019A ;@@test_hit
01A0 (1D8) 9F     jmp    018E ;@@cont_next
                 ;------------------
                 skip_if_dark:         ;out: Cy,Skip,FixedExecutionTiming
01A1 (1EC) 20     mov    l,00
01A2 (1F6) 55     in     a,[l]  ;PORT[0]        ;\
01A3 (1BB) 64     testsk a.0                    ;
01A4 (1DD) 97      jmp   01A6 ;@@has_light_1    ;
01A5 (1AE) BD     jmp    01BD ;@@got_dark_1     ;
                 ;---                           ;
                 @@has_light_1:                 ;/
01A6 (197) 55     in     a,[l]  ;PORT[0]        ;\
01A7 (1CB) 64     testsk a.0                    ;
01A8 (1E5) 99      jmp   01AA ;@@has_light_2    ;
01A9 (1B2) 9E     jmp    01BE ;@@got_dark_2     ;
                 ;---                           ;
                 @@has_light_2:                 ;/
01AA (199) 55     in     a,[l]  ;PORT[0]        ;\
01AB (18C) 64     testsk a.0                    ;
01AC (1C6) D1      jmp   01AE ;@@has_light_3    ;
01AD (1A3) 8F     jmp    01BF ;@@got_dark_3     ;
                 ;---                           ;
                 @@has_light_3:                 ;/
01AE (1D1) 55     in     a,[l]  ;PORT[0]        ;\
01AF (1A8) 64     testsk a.0                    ;
01B0 (1D4) B5      jmp   01B2 ;@@has_light_4    ;
01B1 (1EA) C7     jmp    01C0 ;@@got_dark_4     ;
                 ;---                           ;
                 @@has_light_4:                 ;/
01B2 (1B5) 55     in     a,[l]  ;PORT[0]        ;\
01B3 (19A) 64     testsk a.0                    ;
01B4 (18D) 83      jmp   01B6 ;@@has_light_5    ;
01B5 (186) E3     jmp    01C1 ;@@got_dark_5     ;
                 ;---                           ;
                 @@has_light_5:                 ;/
01B6 (183) 55     in     a,[l]  ;PORT[0]        ;\
01B7 (1C1) 64     testsk a.0                    ;
01B8 (1A0) E8      jmp   01BA ;@@has_light_6    ;
01B9 (1D0) F1     jmp    01C2 ;@@got_dark_6     ;
                 ;---                           ;
                 @@has_light_6:                 ;/
01BA (1E8) 00     nop         ;delay
01BB (1F4) 49     set    c    ;CY=1 (light) (continous light on seen 6 times)
01BC (1FA) 4C     ret         ;ret without skip
                 ;--- --- ---
                 @@got_dark_1:
01BD (1BD) 3A     mov    a,0A   ;delay count -6
                 @@got_dark_2:
01BE (19E) 3B     mov    a,0B   ;delay count -5
                 @@got_dark_3:
01BF (18F) 3C     mov    a,0C   ;delay count -4
                 @@got_dark_4:
01C0 (1C7) 3D     mov    a,0D   ;delay count -3
                 @@got_dark_5:
01C1 (1E3) 3E     mov    a,0E   ;delay count -2
                 @@got_dark_6:
01C2 (1F1) 3F     mov    a,0F   ;delay count -1
                 @@got_dark_delay:              ;\delay (to maintain
01C3 (1B8) 01     addsk  a,01                   ; fixed execution time)
01C4 (1DC) B8      jmp   01C3 ;@@got_dark_delay ;/
01C5 (1EE) 48     clr    c    ;CY=0 (dark)
01C6 (1B7) 4D     retsk       ;SKIP
                 ;------------------
01C7 (1DB) 00     nop           ;\unused (2 bytes)
01C8 (1ED) 00     nop           ;/
                 ;------------------
                 is_0010_1x1x_1011:
01C9 (1B6) 60     testsk [hl].0 ;[01h]  ;0010_1x11_1011
01CA (19B) 92      jmp   01D5     ;@@not_0010_1x11_1011
01CB (1CD) 62     testsk [hl].2 ;[01h]  ;0010_1111_1011
01CC (1A6) A9      jmp   01D1     ;@@not_0010_1111_1011
                  ;CMD_0010_1111_1011 --> down large step
01CD (193) 2A     mov    l,0A
01CE (1C9) 6C     set    [hl].0 ;[0Ah] ;nonzero=request another_step (value=1=down)
01CF (1A4) 78 D8  jmp    00A0 ;move_down
                 ;---
                 @@not_0010_1111_1011:  ;aka is 0010_1011_1011
                  ;CMD_0010_1011_1011 --> up large step
01D1 (1A9) 2A     mov    l,0A
01D2 (194) 6D     set    [hl].1 ;[0Ah] ;nonzero=request another_step (value=2=up)
01D3 (1CA) 78 EC  jmp    00A1 ;move_up
                 ;---
                 @@not_0010_1x11_1011:  ;aka is 0010_1x10_1011
01D5 (192) 62     testsk [hl].2 ;[01h]  ;0010_1110_1011
01D6 (189) C8      jmp   01DB     ;@@not_0010_1110_1011
                 ;CMD_0010_1110_1011 --> turn LED on permanently
01D7 (184) 2D     mov    l,0D
01D8 (1C2) 6C     set    [hl].0 ;[0Dh]         ;LED.flag
01D9 (1A1) 78 0F  jmp    003F ;want_next_cmd_bit
                 ;---
                 @@not_0010_1110_1011:  ;aka is 0010_1010_1011
                 ;CMD_0010_1010_1011 --> reset
01DB (1C8) 2D     mov    l,0D
01DC (1E4) 6C     set    [hl].0 ;[0Dh]         ;LED.flag
01DD (1F2) 78 5F  jmp    0008 ;softreset_entrypoint
                 ;------------------
01DF (19C) 00     nop           ;\unused (2 bytes)
01E0 (1CE) 00     nop           ;/
                 ;------------------
                 process_cmd_if_any:
01E1 (1A7) 20     mov    l,00
01E2 (1D3) 54     testsk c                              ;\test 13th bit
01E3 (1E9) DA      jmp   01E5 ;@@is__0_xxxx_xxxx_xxxx   ; (aka carry-out from
01E4 (1B4) 82     jmp    01FD ;@@not_0_xxxx_xxxx_xxxx   ; 3x4bit cmd buffer)
                 @@is__0_xxxx_xxxx_xxxx:                ;/
01E5 (1DA) 32     mov    a,02       ;0010_xxxx_xxxx     ;\
01E6 (1AD) 45     cmpsk  a,[hl] ;[00h]                  ; check start bits
01E7 (196) 82      jmp   01FD ;@@not_0010_xxxx_xxxx     ;/
01E8 (18B) 22     mov    l,02                           ;-now end bits
01E9 (1C5) 3E     mov    a,0E       ;0010_xxxx_1110     ;\
01EA (1A2) 45     cmpsk  a,[hl] ;[02h]                  ;
01EB (191) 8A      jmp   01FB ;@@not_0010_xxxx_1110     ;/
01EC (188) 21     mov    l,01                           ;-now middle bits
                 ;mov    a,0E       ;0010_1110_1110     ;\
01ED (1C4) 45     cmpsk  a,[hl] ;[01h]                  ;
01EE (1E2) E6      jmp   01F2 ;@@not_0010_1110_1110     ;/
01EF (1B1) 7D 78  call   0104 ;cmd_open_arms            ;--> CMD_0010_1110_1110 --> open arms
01F1 (1CC) AB     jmp    01F7 ;@@to_set_led_and_want_fresh_command
                 ;---
                 @@not_0010_1110_1110:  ;in: HL=01h
01F2 (1E6) 3B     mov    a,0B       ;0010_1011_1110     ;\
01F3 (1B3) 45     cmpsk  a,[hl] ;[01h]                  ;
01F4 (1D9) AA      jmp   01F9 ;@@not_0010_1011_1110     ;/
01F5 (1AC) 7D 7C  call   0105 ;cmd_close_arms           ;--> CMD_0010_1011_1110 --> close arms
                 @@to_set_led_and_want_fresh_command:
01F7 (1AB) 78 D1  jmp    00AE ;set_led_and_want_fresh_command
                 ;---
                 @@not_0010_1011_1110:  ;in: HL=01h
01F9 (1AA) 78 F8  jmp    0084 ;not_0010_1011_1110_cont
                 ;---
                 @@not_0010_xxxx_1110:  ;in: HL=02h
01FB (18A) 78 DF  jmp    0088 ;not_0010_xxxx_1110_cont
                 ;---
                 @@not_0_xxxx_xxxx_xxxx:
                 @@not_0010_xxxx_xxxx:
01FD (182) 78 D0  jmp    00B9 ;not_0_0010_xxxx_xxxx_cont
                 ;------------------
01FF (1FF) 80     jmp    0180
                 ;------------------
```

<!-- /item: controller__r-o-b-firmware -->

## SNES controller

<!-- source: NESdev Wiki:SNES controller -->
<!-- item: controller__snes-controller -->

**分類:** コントローラ

### 書式

`SNES controller`

最終編集: 2024-01-18T05:26:01Z rev 21551。出典: https://www.nesdev.org/wiki/SNES_controller

### 説明

［画像: [File:SNES-Controller-Flat.jpg](https://www.nesdev.org/wiki/File:SNES-Controller-Flat.jpg)] Standard SNES controller

The **Super NES Controller** (SHVC-005, SNS-005, SNS-102) is very similar to the NES's [standard controller](https://www.nesdev.org/wiki/Standard_controller), with a collection of digital inputs that are latched and read in series. With a [suitable adapter](https://www.nesdev.org/wiki/Controller_port_pinout), reading the SNES controller is like reading an NES controller with 4 extra buttons.

The 16 bit report will read, in order:

```
 0 - B
 1 - Y
 2 - Select
 3 - Start
 4 - Up
 5 - Down
 6 - Left
 7 - Right
```

```
 8 - A
 9 - X
10 - L
11 - R
12 - 0
13 - 0
14 - 0
15 - 0
```

Note that the first 8 values map directly to the original NES controller's 8 inputs (SNES **B** = NES **A**, and SNES **Y** = NES **B**). The [Virtual Boy controller](https://www.nesdev.org/wiki/Virtual_Boy_controller) likewise returns button states in nearly the same order, with the right Control Pad corresponding to ABXY on the Super NES.

The last 4 bits will always read 0 from a standard SNES controller. Other values here may indicate other devices,<sup>[[1]](https://www.nesdev.org/wiki/SNES_controller#cite_note-1)</sup> such as a [mouse](https://www.nesdev.org/wiki/Mouse) or a Virtual Boy controller.

After the 16 bit report, subsequent bits will read as 1.

#### Games

An incomplete list of NES games with special support for SNES controllers:

- *Spook-O-Tron*
- *Nova the Squirrel*<sup>[[2]](https://www.nesdev.org/wiki/SNES_controller#cite_note-2)</sup>
- *Full Quiet*<sup>[[3]](https://www.nesdev.org/wiki/SNES_controller#cite_note-3)</sup>

#### See also

- [Controller port pinout](https://www.nesdev.org/wiki/Controller_port_pinout)
- [Controller reading](https://www.nesdev.org/wiki/Controller_reading)

#### References

[Standard controller](https://snes.nesdev.org/wiki/Standard_controller) at SNESdev Wiki

1. [↑](https://www.nesdev.org/wiki/SNES_controller#cite_ref-1) [FullSNES:](http://problemkaputt.de/fullsnes.htm#snescontrollershardwareidcodes) SNES Controller Hardware ID Codes
2. [↑](https://www.nesdev.org/wiki/SNES_controller#cite_ref-2) [Nova the Squirrel (WIP)](https://forums.nesdev.org/viewtopic.php?p=198552#p198552) - forum post discussing SNES controller support.
3. [↑](https://www.nesdev.org/wiki/SNES_controller#cite_ref-3) [Tweet by E.C. Myers](https://twitter.com/ecmyers/status/1600574149092589569)

<!-- /item: controller__snes-controller -->

## Standard controller

<!-- source: NESdev Wiki:Standard controller -->
<!-- item: controller__standard-controller -->

**分類:** コントローラ

### 書式

`Standard controller`

最終編集: 2026-01-28T10:13:35Z rev 23466。出典: https://www.nesdev.org/wiki/Standard_controller

### 説明

［画像: [File:NES-Controller-Flat.jpg](https://www.nesdev.org/wiki/File:NES-Controller-Flat.jpg)] Standard NES controller

All NES units come with at least one standard controller - without it, you wouldn't be able to play any games!

Standard controllers can be used in both controller ports, or in a [Four score](https://www.nesdev.org/wiki/Four_player_adapters) accessory.

*For code examples, see: [Controller reading code](https://www.nesdev.org/wiki/Controller_reading_code)*

#### Report

The standard NES controller will report 8 bits on its data line:

```
0 - A
1 - B
2 - Select
3 - Start
4 - Up
5 - Down
6 - Left
7 - Right
```

After 8 bits are read, all subsequent bits will report 1 on a standard NES controller, but third party and other controllers may report other values here.

If using DPCM audio samples, read conflicts must be corrected with a software technique. The most common symptom of this is spurious Right presses as the DPCM conflict deletes one bit of the report, and an extra 1 bit appears in the Right press position. See: [Controller reading: DPCM conflict](https://www.nesdev.org/wiki/Controller_reading#DPCM_conflict).

#### Input ($4016 write)

```
7  bit  0
---- ----
xxxx xxxS
        |
        +- Controller shift register strobe
```

While S ([strobe](https://www.nesdev.org/wiki/Glossary)) is high, the shift registers in the controllers are continuously reloaded from the button states, and reading $4016/$4017 will keep returning the current state of the first button (A). Once S goes low, this reloading will stop. Hence a 1/0 write sequence is required to get the button states, after which the buttons can be read back one at a time.

(Note that bits 2-0 of $4016/write are stored in internal latches in the 2A03/07.)

#### Output ($4016/$4017 read)

```
7  bit  0
---- ----
xxxx xMES
      |||
      ||+- Primary controller status bit
      |+-- Expansion controller status bit (Famicom)
      +--- Microphone status bit (Famicom, $4016 only)
```

Though both are polled from a write to $4016, controller 1 is read through $4016, and controller 2 is separately read through $4017.

Each read reports one bit at a time through D0. The first 8 reads will indicate which buttons or directions are pressed (1 if pressed, 0 if not pressed). All subsequent reads will return 1 on official Nintendo brand controllers but may return 0 on third party controllers such as the [U-Force](https://www.nesdev.org/w/index.php?title=U-Force&action=edit&redlink=1).

Status for each controller is returned as an 8-bit report in the following order: A, B, Select, Start, Up, Down, Left, Right.

In the NES and Famicom, the top three (or five) bits are not driven, and so retain the bits of the previous byte on the bus. Usually this is the most significant byte of the address of the controller port—0x40. Certain games (such as Paperboy) rely on this behavior and require that reads from the controller ports return exactly $40 or $41 as appropriate. *See: [Controller reading: unconnected data lines](https://www.nesdev.org/wiki/Controller_reading#Unconnected_data_lines_and_open_bus).*

When no controller is connected, the corresponding status bit will report 0. This is due to the presence of internal pull-up resistors, and the internal inverter. (See: [Controller reading](https://www.nesdev.org/wiki/Controller_reading))

##### Famicom

［画像: [File:Nintendo-Famicom-Controller-II-FL.jpg](https://www.nesdev.org/wiki/File:Nintendo-Famicom-Controller-II-FL.jpg)] Famicom second-player controller

The original [Famicom](https://www.nesdev.org/wiki/Family_Computer)'s hard-wired second controller (II) is missing the Select and Start buttons. Its corresponding bits will read as 0, so Famicom games must not rely on the second player being able to push Start or Select.

This hard-wired second controller also contains a microphone, which gives an immediate 1-bit report at $4016 D2 whenever it is read. It was common for Famicom games to track when the report changes its state (0 to 1 and vice versa), rather than relying on a specific state representing microphone activity. (TODO: There appears to have been cases where the report was inverted on some units, possibly due to the microphone being installed backwards?) As a result, the microphone report is most useful for detecting noisy audio sources such as a player blowing into the microphone. The microphone audio itself is mixed with the [APU](https://www.nesdev.org/wiki/APU) output before being sent to the [cartridge edge](https://www.nesdev.org/wiki/Cartridge_connector#Pinout_of_60-pin_Famicom_consoles_and_cartridges). (i.e. before [expansion audio](https://www.nesdev.org/wiki/List_of_games_with_expansion_audio) is mixed in by the cartridge)

The later AV Famicom used detachable controllers, with connectors identical to the NES. Its second controller was the same as the first, with Select and Start present, and no microphone.

The expansion port of the Famicom could be used to connect external controllers. These gave the same standard 8-bit report, but through D1 instead of D0. It was common for Famicom games to combine D1 and D0 (logical OR) when reading to permit players to use expansion controllers instead, though several games do not support this<sup>[[1]](https://www.nesdev.org/wiki/Standard_controller#cite_note-1)</sup>. Alternatively, these could be used as extra controllers for [4-player](https://www.nesdev.org/wiki/Four_player_adapters) games.

#### Hardware

The [4021 IC](https://www.nesdev.org/wiki/4021) is an 8-bit parallel-to-serial shift register. This allows the 8 button states to be latched into the register simultaneously (parallel), then read out one bit at a time (serial).

From the [controller port pinouts](https://www.nesdev.org/wiki/Controller_port_pinout):

- **OUT** ($4016:0) controls the 4021's **Parallel/Serial Control**. When this goes high, the current state of the 8 buttons are read into the 4021's 8-bit register.
- **CLK** controls the 4021's **Clock** input. On a low-to-high transition this will shift each bit of the register to the next higher bit. This is normally held high, and becomes low during a read of $4016 or $4017. When the read is finished, it returns high, triggering the shift to prepare for the next bit to be read.
- **D0** reads the 4021's **Q8** output. This is the current state of the last bit in the register. Note that the NES will invert this signal, so for the 4021 unpressed buttons are stored as 1, but will read to the NES CPU as 0.
- **+5V** powers the 4021 through its **Vcc** pin.
- **GND** provides ground to the 4021 through **Vss** but is also connected to its **Serial In** input, which will shift a 0 into each empty bit as the 4021 is clocked. This is why (after inversion) the standard controller will read back all 1s once the 8 buttons have been read.

Each of the 8 **PI** parallel input pins is connected to **+5V** through its own pull-up resistor (~10k), keeping it high normally. When a button is pressed, it connects the input to ground, bypassing the pull-up, creating a low signal when latched. **PI-8** corresponds to the first button read: the **A** button.

If using DPCM audio samples, read conflicts may occur requiring a software technique to correct for them. See: [Controller reading: DPCM conflict](https://www.nesdev.org/wiki/Controller_reading#DPCM_conflict).

##### PAL

Some PAL region consoles (for example FRA, HOL, NOE) have internal diodes on their controller port. (See: [Controller port pinout: Protection Diodes](https://www.nesdev.org/wiki/Controller_port_pinout#Protection_Diodes))

These diodes prevent the Clock and Latch signals from functioning unless they are pulled high. PAL controllers for these regions (model NES-004E) each contain a 3.6KΩ resistor between these two inputs and 5V.<sup>[[2]](https://www.nesdev.org/wiki/Standard_controller#cite_note-2)</sup>

On these systems, only PAL controllers with the pull-ups can be read. NTSC systems, along with early PAL market systems (at least SCN) can read controllers of either type. Modifying the internal controller port to bypass these diodes will make the PAL system compatible with both. Conversely, modifying a controller to add the pull-up resistors makes it compatible with both types of systems.

This also extends to the 4-score peripheral: Model NESE-034 ver1.1 is also diode protected and will require pull-up-equipped controllers.

##### Schematic

```
                     .-----\/-----.
*--------- A Button -|PI-8     Vcc|- 5V
                  x -|Q6      PI-7|- B Button -------*
   +------------ D0 -|Q8      PI-6|- Select Button --*
*--|----- Up Button -|PI-4    PI-5|- Start Button ---*
*--|--- Down Button -|PI-3      Q7|- x                    |\
*--|--- Left Button -|PI-2   SerIn|- GND             GND -|o\
*--|-- Right Button -|PI-1   Clock|---+------------- CLK -|oo|- 5V
   |            GND -|Vss    Latch|---|--+---------- OUT -|oo|- D3 --x
   |                 .____4021____.   |  |  +-------- D0 -|oo|- D4 --x
   |                                  |  |  |             .__.
   +----------------------------------|--|--+            (Port)
                                      |  |
8 x *--+--[ 10k ]-- 5V                |  | (PAL pullups)
       |                              +--|--[ 3.6k ]--+-- 5V
       |   __+__ (Button)                |            |
       +---o   o--- GND                  +--[ 3.6k ]--+
```

#### Turbo

A **turbo controller** such as the NES Max or NES Advantage is read just like a standard controller, but the user can switch some of its buttons to be toggled by an oscillator. Such an oscillator turns the button on and off at 15 to 30 Hz, producing rapid fire in games.

A controller should not toggle the button states on each strobe pulse. Doing so will cause problems for games that poll the controller in a loop until they get two identical consecutive reads (see DMC conflict above). The game may halt while the turbo button is held, or crash, or cause other unknown behaviour.

#### See also

- [Controller reading](https://www.nesdev.org/wiki/Controller_reading)
- [Controller detection](https://www.nesdev.org/wiki/Controller_detection)
- [Controller port pinout](https://www.nesdev.org/wiki/Controller_port_pinout)
- [Four Score](https://www.nesdev.org/wiki/Four_player_adapters) 4-player adapter
- [SNES controller](https://www.nesdev.org/wiki/SNES_controller) has backward compatible protocol with the NES

#### References

1. [↑](https://www.nesdev.org/wiki/Standard_controller#cite_ref-1) [Famicom World forum post](https://www.famicomworld.com/forum/index.php?topic=6701.msg167005#msg167005): Famicom games that do not work with pads connected through the expansion port.
2. [↑](https://www.nesdev.org/wiki/Standard_controller#cite_ref-2) [Forum post](https://forums.nesdev.org/viewtopic.php?p=238272#p238272): explaining PAL controller diodes and their function.

- [Forum post:](https://forums.nesdev.org/viewtopic.php?f=9&t=8848) Famicom controller PCB and exterior photographs
- [Hori controller schematic](https://wiki.console5.com/wiki/File:Hori_HJ-12_Schematic.png) - Third party controller similar to the NES or Famicom controller, and contains the Clock/Latch pull-ups needed for PAL compatibility.

<!-- /item: controller__standard-controller -->

## Subor Mouse

<!-- source: NESdev Wiki:Subor Mouse -->
<!-- item: controller__subor-mouse -->

**分類:** コントローラ

### 書式

`Subor Mouse`

最終編集: 2025-10-11T15:18:45Z rev 23109。出典: https://www.nesdev.org/wiki/Subor_Mouse

### 説明

The **Subor Mouse** is a third party accessory, used not only by Subor themselves for their later educational cartridges, but also by a number of third-party titles by other developers. It responds to the same strobe signal as a [standard controller](https://www.nesdev.org/wiki/Standard_controller), and the first eight bits returned are defined such that a standard controller's response will be that of a mouse that returns a movement amount of 1. As a result, the mouse pointer can be moved with a standard controller, and the movement of the Subor Mouse will be seen by non-mouse-aware programs as an equivalent standard controller response.

##### Input ($4016 write)

```
7  bit  0
---- ----
xxxx xxxS
        |
        +- Strobe
```

##### Output ($4016 or $4017 read)

```
7  bit  0
---- ----
xxxx xxxD
        |
        +- Serial data (bit 23->bit 22->...->bit 0)
```

##### 24-bit response

```
222211111111110000000000
321098765432109876543210
------------------------
lrE.UDLR.XXXXXXX.YYYYYYY
||| |||| ||||||| +++++++- absolute amount of Y movement (0-127) if E=1
||| |||| +++++++--------- absolute amount of X movement (0-127) if E=1
||| |||+----------------- positive X movement detected (right)
||| ||+------------------ negative X movement detected (left)
||| |+------------------- positive Y movement detected (down)
||| +-------------------- negative Y movement detected (up)
||+---------------------- 1: movement amount greater than 1 or lesser than -1 detected, X/Y bits must be interpreted
|+----------------------- 1: right mouse button pressed
+------------------------ 1: left mouse button pressed
```

##### Notes

- *GameStar Fun Educator꞉ 32-in-1* will only recognize mouse button presses if the E bit is set. This suggests that some models of the Subor Mouse may have that bit set all the time.

<!-- /item: controller__subor-mouse -->

## Super Famicom NTT Data Keypad

<!-- source: NESdev Wiki:Super Famicom NTT Data Keypad -->
<!-- item: controller__super-famicom-ntt-data-keypad -->

**分類:** コントローラ

### 書式

`Super Famicom NTT Data Keypad`

最終編集: 2023-02-22T01:48:47Z rev 20440。出典: https://www.nesdev.org/wiki/Super_Famicom_NTT_Data_Keypad

### 説明

The Super Famicom NTT Data Keypad (NDK10) is intended to be used in conjunction with the Super Famicom NTT Data Communication Modem. It adds 15 buttons to an otherwise-normal SNES controller.

#### Protocol

This controller extends the [SNES controller](https://www.nesdev.org/wiki/SNES_controller) protocol to 32 bits to support the additional buttons. Bits 0-15 match the [SNES controller](https://www.nesdev.org/wiki/SNES_controller) except with a different signature, while bits 16-31 match the last 16 bits of a [Famicom Network Controller](https://www.nesdev.org/wiki/Famicom_Network_Controller#Protocol).

```
 0 - B
 1 - Y
 2 - ᐊ / 前ページ (Previous page)
 3 - ᐅ / 次ページ (Next page)
 4 - Up
 5 - Down
 6 - Left
 7 - Right
 8 - A
 9 - X
10 - L
11 - R
12 - (Always 0)
13 - (Always 1)
14 - (Always 0)
15 - (Always 0)
16 - 0
17 - 1
18 - 2
19 - 3
20 - 4
21 - 5
22 - 6
23 - 7
24 - 8
25 - 9
26 - *
27 - #
28 - .
29 - C
30 - (Always 0)
31 - 通信終了 (End communication)

32+ - (Always 1)
```

#### Links

[NTT Data Keypad](https://snes.nesdev.org/wiki/NTT_Data_Keypad) at SNESdev Wiki

<!-- /item: controller__super-famicom-ntt-data-keypad -->

## Super NES Mouse

<!-- source: NESdev Wiki:Super NES Mouse -->
<!-- item: controller__super-nes-mouse -->

**分類:** コントローラ

### 書式

`Super NES Mouse`

最終編集: 2026-06-27T19:04:34Z rev 23962。出典: https://www.nesdev.org/wiki/Super_NES_Mouse

### 説明

［画像: [File:SNES-Mouse-and-Pad.jpg](https://www.nesdev.org/wiki/File:SNES-Mouse-and-Pad.jpg)] SNES mouse

The **Super NES Mouse** (SNS-016) is a peripheral for the Super NES that was originally bundled with *Mario Paint*. It can be used with an NES through an adapter, made from an NES controller extension cord and a Super NES controller extension cord, that [connects the respective power, ground, clock, latch, and data pins](https://www.nesdev.org/wiki/Controller_port_pinout). The **Hyper Click Retro Style Mouse** by Hyperkin is an optical mouse mostly compatible with software for the Super NES Mouse, with some behavior quirks.

As with the [standard controller](https://www.nesdev.org/wiki/Standard_controller), the mouse is read by turning the latch ($4016.d0) on and off, and then reading bit 0 or bit 1 of $4016 or $4017 several times, but its report is 32 bits long as opposed to 8 bits.

On an NES or AV Famicom, the mouse may be connected to bit 0 through the front controller ports. On the original Famicom, it would normally have to be connected to bit 1 instead through the expansion port.

#### Report

The report is divided functionally into four bytes. The most significant bit is delivered first:

```
76543210  First byte
++++++++- Always zero: 00000000

76543210  Second byte
||||++++- Signature: 0001
||++----- Current sensitivity (0: low; 1: medium; 2: high)
|+------- Left button (1: pressed)
+-------- Right button (1: pressed)

76543210  Third byte
|+++++++- Vertical displacement since last read
+-------- Direction (1: up; 0: down)

76543210  Fourth byte
|+++++++- Horizontal displacement since last read
+-------- Direction (1: left; 0: right)
```

After the fourth byte, subsequent bits will read as all 1, though the Hyperkin clone mouse instead reads a single 1 then all 0s. <sup>[[1]](https://www.nesdev.org/wiki/Super_NES_Mouse#cite_note-1)</sup>

The Hyper Click mouse will not give a stable report if it is read too fast. Between each read and the next, there should be at least 14 CPU cycles. Between the 2nd and 3rd byte (16th and 17th bit) of the report should be at least 28 CPU cycles. Reading faster than this will result in corrupted values.<sup>[[2]](https://www.nesdev.org/wiki/Super_NES_Mouse#cite_note-2)</sup>.

#### Motion

Motion of the mouse is given as a displacement since the last mouse read, delivered in the third and fourth bytes of the report.

The displacements are in [sign-and-magnitude](https://en.wikipedia.org/wiki/Signed_number_representations#Sign-and-magnitude_method), not [two's complement](https://en.wikipedia.org/wiki/Signed_number_representations#Two.27s_complement). For example, $05 represents five mickeys (movement units) in one direction and $85 represents five mickeys in the other. To convert these to two's complement, use [negation](https://www.nesdev.org/wiki/Synthetic_instructions#Negate_A):

```
  ; Convert to two's complement
  lda third_byte
  bpl :+
  eor #$7F
  sec
  adc #$00
:
  sta y_velocity

  lda fourth_byte
  bpl :+
  eor #$7F
  sec
  adc #$00
:
  sta x_velocity
```

When the magnitude of motion is 0, the reported sign will repeat the last used sign value for that coordinate.

#### Sensitivity

The mouse can be set to low, medium, or high sensitivity.

On the original SNES mouse this can be changed by sending a clock while the latch ($4016.d0) is turned on:

```
  ldy #1
  sty $4016
  lda $4016
  dey
  sty $4016
```

Some revisions of the mouse's microcontroller power up in an unknown state and may return useless values before the sensitivity is changed for the first time.<sup>[[3]](https://www.nesdev.org/wiki/Super_NES_Mouse#cite_note-fullsnes-3)</sup>

The Hyper Click mouse will not cycle its sensitivity this way. Instead it has a manual button on the underside that must be pressed by the user to cycle sensitivity. It will always report 0 for sensitivity, regardless of its manual setting. For this reason, it is not advised to use the software sensitivity cycling to automatically detect the presence of a mouse.<sup>[[4]](https://www.nesdev.org/wiki/Super_NES_Mouse#cite_note-4)</sup>

On the original SNES mouse, sensitivity setting 0 responds linearly to motion, at a rate of 50 counts per inch<sup>[[5]](https://www.nesdev.org/wiki/Super_NES_Mouse#cite_note-5)</sup>. Values range from 0 to 63, but values higher than 25 are increasingly difficult to produce. <sup>[[6]](https://www.nesdev.org/wiki/Super_NES_Mouse#cite_note-6)</sup>

Sensitivity settings 1 and 2 appear to remap the equivalent setting 0 values 0-7 to a table, and clamping at the highest value. (Rarely, however, other values may be seen in settings 1 and 2.)

| Sensitivity | Value |  |  |  |  |  |  |  |  |  |  |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | ... |
| 1 | 0 | 1 | 2 | 3 | 8 | 10 | 12 | 21 | 21 | 21 | ... |
| 2 | 0 | 1 | 4 | 9 | 12 | 20 | 24 | 28 | 28 | 28 | ... |

The Hyper Click's two manually selected sensitivities both scale linearly with motion speed. Low sensitivity produces 0-31, and high sensitivity produces 0-63. The magnitude of the result is not dependent on the rate of polling, so it appears to report the current speed rather than the distance travelled since the last poll. The maximum value (31/63) at either sensitivity appears to correspond roughly to a speed of 8 inches per second. (This mouse should be used on a surface with a visible texture.)<sup>[[7]](https://www.nesdev.org/wiki/Super_NES_Mouse#cite_note-7)</sup>

#### Other notes

Using more than two mice on an AV Famicom is not recommended for two reasons:

- A mouse draws 50 mA, which is much more current than the standard controller draws. Drawing too much current is likely to cause the voltage regulator to overheat.
- Changing player 1's sensitivity also affects player 3's, and changing player 2's sensitivity also affects player 4's.

Some documents about interfacing with the mouse recommend reading the first 16 bits at one speed, delaying a while, and reading the other 16 bits at another speed, following logic analyzer traces from a Super NES console. However, these different speeds are merely an artifact of the main loop of *Mario Paint*, and the authentic mouse will give a correct report when read at any reasonable speed. For example, a program could read 8 bits, wait a couple thousand cycles, and then read the other 24. The Hyper Click needs a delay after the first 16 bits, though not nearly as much as these documents recommend.

#### DPCM-safe code

[Reading controllers while DPCM is playing](https://www.nesdev.org/wiki/Controller_reading_code#DPCM_Safety) can result in bits being lost on non-PAL consoles. This is often solved by [reading the controller repeatedly](https://www.nesdev.org/wiki/Controller_reading_code#DPCM_Safety_using_Repeated_Reads), but this solution is not compatible with the mouse because the mouse returns a delta since its last read, so reading it changes its state. The mouse also cannot be read fast enough to work with repeated reads. Therefore, DPCM-safe mouse reads require that the [reads be synced with OAM DMA](https://www.nesdev.org/wiki/Controller_reading_code#DPCM_Safety_using_OAM_DMA) so that they never occur on the same cycle as DMC DMA. See [DMA](https://www.nesdev.org/wiki/DMA) and especially [register conflicts](https://www.nesdev.org/wiki/DMA#Register_conflicts) for more information.

The following code can safely read both the mouse (official or Hyperkin) and either an NES or SNES controller. It requires 5 or 6 zero page variables and its branches must not cross a page boundary. This code must not be interrupted by an NMI or IRQ.

```
CONFIG_JOYPAD_SIZE = 2        ; Report size in bytes. 1 for NES controller or 2 for SNES controller.
CONFIG_MOUSE_SENSITIVITY = 1  ; 1: Allow mouse sensitivity to be clocked. 0: Disable.

; This code assumes fixed ports for the mouse and joypad. You can swap them here. If you want to be able
; to support both in the same game, it's recommended to make two copies of this function, one for each
; configuration, and then call the correct copy for the configuration you detected. These must not be
; the same register.
CONFIG_JOYPAD_REGISTER = $4016
CONFIG_MOUSE_REGISTER = $4017

; These zero page variables MUST be in zero page; the code relies on zero page timing.
.segment "ZEROPAGE"

mouse: .res 4 + CONFIG_JOYPAD_SIZE
  kMouseZero = 0  ; The mouse's 0 signature is written here. Can be replaced with joypad 1 state after.
  kMouseButtons = 1
  kMouseY = 2
  kMouseX = 3
joypad1_down := mouse+4  ; This must immediately follow the mouse variables.

; This mask tells the code which register bit to use for reading the mouse. The idea is that the game
; will detect which bit the mouse is using at power-on and then set that bit to 1 in here, with all the
; other bits 0. When using an NES controller port, this will normally have just bit 0 set (#$01). When
; using a Famicom expansion port, this will normally have just bit 1 set (#$02).
mouse_mask: .res 1

.segment "BSS"

.if CONFIG_MOUSE_SENSITIVITY <> 0
; If non-zero, tells the mouse reading code to clock the mouse sensitive once. The variable is then
; cleared. Sensitivity clocking works with the official mouse, but not the Hyperkin mouse.
advance_sensitivity: .res 1
.endif  ; CONFIG_MOUSE_SENSITIVITY

.segment "CODE"

; Performs OAM DMA and reads a mouse and one controller.
.proc OamDmaAndJoypads
  ; Strobe the joypads.
  ldx #$00
  ldy #$01
  sty mouse
  sty JOYPAD1

 .if CONFIG_MOUSE_SENSITIVITY <> 0
  ; Clock official mouse sensitivity.
  lda advance_sensitivity
  beq :+
  lda CONFIG_MOUSE_REGISTER
  stx advance_sensitivity
 :
 .endif  ; CONFIG_MOUSE_SENSITIVITY

  stx JOYPAD1

  ; Do OAM DMA.
  lda #>oam_buffer
  sta OAM_DMA

  ; Desync cycles: 432, 576, 672, 848, 432*2-4 (860)

  ; DMC DMA:                  ; PUT GET PUT GET        ; Starts: 0

mouse_loop:
  lda mouse_mask              ; get put get*     *576  ; Starts: 4, 158, 312, 466, [620]
  and CONFIG_MOUSE_REGISTER   ; put get put GET
  cmp #$01                    ; put get
  rol mouse, x                ; put get put get* PUT GET  *432
  bcc mouse_loop              ; put get (put)          ; Must not cross page boundary.

  inx                         ; put get
  cpx #$04                    ; put get
  sty mouse, x                ; put get put GET
  bne mouse_loop              ; put get (put)          ; Must not cross page boundary.

standard_loop1:
  lda CONFIG_JOYPAD_REGISTER  ; put get put GET        ; Starts: 619
  and #$03                    ; put get*         *672
  cmp #$01                    ; put get
  rol joypad1_down            ; put get put get put    ; This can desync, but we finish before it matters.
  bcc standard_loop1          ; get put (get)          ; Must not cross page boundary.

  ; Next cycle: 746

  ; For the SNES controller, we read another byte.
 .if CONFIG_JOYPAD_SIZE > 1
  sty joypad1_down+1          ; get put get
  nop                         ; put get
standard_loop2:
  lda CONFIG_JOYPAD_REGISTER  ; put get* put GET *848  ; Starts: 751, [879]
  and #$03                    ; put get
  cmp #$01                    ; put get
  rol joypad1_down+1          ; put get put get put    ; This can desync, but we finish before it matters.
  bcc standard_loop2          ; get* put (get)   *860  ; Must not cross page boundary.

  ; Next cycle: 878
 .endif  ; CONFIG_JOYPAD_SIZE

  ; -- Reads are finished and we no longer need to be synced. Now we can calculate button presses here. --
  
  rts
.endproc
```

#### Example games

Games

- *[Thwaite](https://www.nesdev.org/wiki/User:Tepples/Thwaite)*
- *[Sliding Blaster](https://www.nesdev.org/wiki/Action_53)*
- *[NESert Golfing](https://rainwarrior.itch.io/nesert-golfing)*
- *[NESCape!](https://khangames.itch.io/nescape)*
- *[Steel Moons](https://mazionach.itch.io/stee)*
- *[Cronela's Mansion](https://straynus.itch.io/cronelasmansion)*
- *[Famidash](https://kandowontu.itch.io/famidash)*
- *[Summer Island Battle Tactics](https://ninjadynamics.itch.io/summer-island)*
- *[Former Dawn](https://somethingnerdy.com/former-dawn-playable-demo-downloads/)*
- *[Maniac Mansion ROM hack](https://www.romhacking.net/hacks/7718/)*
- *[Shadowgate ROM hack](https://www.romhacking.net/hacks/7742/)*

Applications

- *[Theremin](https://www.nesdev.org/wiki/Action_53)*
- [Pently Sound Effects Editor](https://www.nesdev.org/wiki/Audio_drivers#Pently)
- The menu of any *[Action 53](https://www.nesdev.org/wiki/Action_53)* volume including a game or application with mouse support

Tests

- [Meece](https://github.com/pinobatch/little-things-nes/tree/master/meece), the first
- [allpads](https://www.nesdev.org/wiki/Emulator_tests#Input_Tests)
- [240p Test Suite](https://github.com/pinobatch/240p-test-mini)

#### References

[Mouse](https://snes.nesdev.org/wiki/Mouse) at SNESdev Wiki

1. [↑](https://www.nesdev.org/wiki/Super_NES_Mouse#cite_ref-1) [forum post](https://forums.nesdev.org/viewtopic.php?p=231607#p231607): Hyperkin SNES mouse investigation
2. [↑](https://www.nesdev.org/wiki/Super_NES_Mouse#cite_ref-2) [forum post](https://forums.nesdev.org/viewtopic.php?p=236484#p236484): Hyperkin mouse reads have a speed limit
3. [↑](https://www.nesdev.org/wiki/Super_NES_Mouse#cite_ref-fullsnes_3-0) Martin Korth. "[Fullsnes: SNES Controllers Mouse Two Button Mouse](https://problemkaputt.de/fullsnes.htm#snescontrollersmousetwobuttonmouse)".
4. [↑](https://www.nesdev.org/wiki/Super_NES_Mouse#cite_ref-4) [forum post](https://forums.nesdev.org/viewtopic.php?p=231600#p231600): Hyperkin SNES Mouse cannot software-cycle sensitivity
5. [↑](https://www.nesdev.org/wiki/Super_NES_Mouse#cite_ref-5) [FullSNES](http://problemkaputt.de/fullsnes.htm#snescontrollersmousetwobuttonmouse) - Nocash SNES Mouse documentation
6. [↑](https://www.nesdev.org/wiki/Super_NES_Mouse#cite_ref-6) [forum post](https://forums.nesdev.org/viewtopic.php?p=232667#p232667): SNES Mouse sensitivity measurements
7. [↑](https://www.nesdev.org/wiki/Super_NES_Mouse#cite_ref-7) [forum post](https://forums.nesdev.org/viewtopic.php?p=232668#p232668): Hyperkin Mouse sensitivity measurements

<!-- /item: controller__super-nes-mouse -->

## TV-NET Rank 2 controller

<!-- source: NESdev Wiki:TV-NET Rank 2 controller -->
<!-- item: controller__tv-net-rank-2-controller -->

**分類:** コントローラ

### 書式

`TV-NET Rank 2 controller`

最終編集: 2022-09-07T09:34:32Z rev 19711。出典: https://www.nesdev.org/wiki/TV-NET_Rank_2_controller

### 説明

The TV-NET Rank 2 controller is an expansion port device intended for use with the TV-NET Rank 2 MC-4800 modem. It is compatible with software expecting the [TV-NET controller](https://www.nesdev.org/wiki/TV-NET_controller) and provides 8 additional buttons, though some button labels do not match those of any TV-NET controller variant. It is suspected the extra buttons are used for software built into the modem. The P/T switch on the back signals to software whether to dial using pulse or Touch-Tone. This controller can be used alongside the TV-NET MCP-24 printer, which also connects through the Famicom expansion port, by using a multi-port adapter believed to have been bundled with the printer.

#### Input ($4016 write)

```
7  bit  0
---- ----
xxxx xxxS
        |
        +- Controller shift register strobe
```

This matches the normal strobe behavior used by the [standard controller](https://www.nesdev.org/wiki/Standard_controller#Input_.28.244016_write.29).

#### Output ($4016 read)

```
7  bit  0
---- ----
xxxx xxSx
       |
       +- Controller status bit
```

#### Protocol

Button state is returned in a 32-bit report across 32 reads. The first 24 bits match those of the [TV-NET controller](https://www.nesdev.org/wiki/TV-NET_controller).

```
 0 - P/T switch (1 if T)
 1 - • / 終了 (End)
 2 - 後退 (Backspace) / F3
 3 - (Always 1)
 4 - F1
 5 - 番組 (Program) / F2
 6 - 印字 (Typing) / F4
 7 - 取消 (Cancel) / F5
 8 - 1
 9 - 4
10 - 7
11 - (Always 1)
12 - 2
13 - 3
14 - 5
15 - 6
16 - *
17 - Left
18 - # / 実行 (Run)
19 - Right
20 - 8
21 - 9
22 - 0
23 - ,
24 - 入力 (Input)
25 - Up
26 - Down
27 - 文字 (Character)
28 - 機能 (Function)
29 - 切替 (Exchange) / F6
30 - 再送 (Resend) / F7
31 - 停再 (Stop again) / F8

32+ - (Always 1)
```

<!-- /item: controller__tv-net-rank-2-controller -->

## TV-NET controller

<!-- source: NESdev Wiki:TV-NET controller -->
<!-- item: controller__tv-net-controller -->

**分類:** コントローラ

### 書式

`TV-NET controller`

最終編集: 2022-12-06T11:18:05Z rev 20078。出典: https://www.nesdev.org/wiki/TV-NET_controller

### 説明

The TV-NET controller is an expansion port device intended for use with TV-NET MC-1200 modem software. It comes in at least 4 variations that differ only in how the buttons are labeled. It has 21 buttons and 1 switch, all of which function independently. The P/T switch on the back signals to software whether to dial using pulse or Touch-Tone.

#### Input ($4016 write)

```
7  bit  0
---- ----
xxxx xxxS
        |
        +- Controller shift register strobe
```

This matches the normal strobe behavior used by the [standard controller](https://www.nesdev.org/wiki/Standard_controller#Input_.28.244016_write.29).

#### Output ($4016 read)

```
7  bit  0
---- ----
xxxx xxEx
       |
       +- Controller status bit
```

#### Protocol

Button state is returned in a 24-bit report across 24 reads. The different variations are all functionally identical, but use different naming for several buttons.

##### TV-NET

```
 0 - P/T switch (1 if T)
 1 - 終了 (End)
 2 - F3
 3 - (Always 1)
 4 - F1
 5 - F2
 6 - F4
 7 - F5
 8 - 1
 9 - 4
10 - 7
11 - (Always 1)
12 - 2
13 - 3
14 - 5
15 - 6
16 - *
17 - Left
18 - 実行 (Run)
19 - Right
20 - 8
21 - 9
22 - 0
23 - .

24+ - (Always 1)
```

##### Piste

```
 0 - P/T switch (1 if T)
 1 - 終了 (End)
 2 - Memory
 3 - (Always 1)
 4 - Menu
 5 - 投票 (Vote)
 6 - Submenu
 7 - Clear
 8 - 1
 9 - 4
10 - 7
11 - (Always 1)
12 - 2
13 - 3
14 - 5
15 - 6
16 - Up
17 - Left
18 - 実行 (Run)
19 - Right
20 - 8
21 - 9
22 - 0
23 - Down

24+ - (Always 1)
```

##### Nikko no Home Trade One

```
 0 - P/T switch (1 if T)
 1 - 終了 (End)
 2 - 口座入力 (Account entry)
 3 - (Always 1)
 4 - Menu
 5 - Submenu
 6 - #
 7 - 項目消去 (Item deletion)
 8 - 1
 9 - 4
10 - 7
11 - (Always 1)
12 - 2
13 - 3
14 - 5
15 - 6
16 - *
17 - Left
18 - 実行 (Run)
19 - Right
20 - 8
21 - 9
22 - 0
23 - .

24+ - (Always 1)
```

##### Daiwa no My Trade, Universal no My Trade

```
 0 - P/T switch (1 if T)
 1 - 終了 (End)
 2 - ᐊ / 前ページ (Previous page)
 3 - (Always 1)
 4 - Menu
 5 - Submenu
 6 - ᐅ / 次ページ (Next page)
 7 - C
 8 - 1
 9 - 4
10 - 7
11 - (Always 1)
12 - 2
13 - 3
14 - 5
15 - 6
16 - *
17 - #
18 - ◎ / 実行 (Run)
19 - Right
20 - 8
21 - 9
22 - 0
23 - .

24+ - (Always 1)
```

#### Sources

- [Re: TV-NET MC-1200](https://forums.nesdev.org/viewtopic.php?p=248486#p248486)

<!-- /item: controller__tv-net-controller -->

## Top Rider Bike

<!-- source: NESdev Wiki:Top Rider Bike -->
<!-- item: controller__top-rider-bike -->

**分類:** コントローラ

### 書式

`Top Rider Bike`

最終編集: 2026-11-24T16:33:26Z rev 24707。出典: https://www.nesdev.org/wiki/Top_Rider_Bike

### 説明

The Top Rider Bike is a Famicom motorcycle controller released by Varie that is used for the pack-in game *Top Rider*. It is an inflatable motorcycle with a handlebar controller attached to it.

Note that the bike is not strictly necessary for playing *Top Rider*, as the game provides a cheat code to use a [standard controller](https://www.nesdev.org/wiki/Standard_controller) instead. (A, B, Right, Down, Left, Up, Right, B, A on Controller 2 at the title screen)

#### Hardware interface

##### Input ($4016 write)

```
7  bit  0
---- ----
xxxx xxCS
       ||
       |+- Controller strobe?
       +-- Start conversion?
```

The original code has some delays. It's unclear why.

1. Write $03 to $4016.
2. Delay for at least 10 cycles. (but was supposed to wait for 60?)
3. Write $01 to $4016.
4. Delay for at least 12 cycles.
5. Write $00 to $4016.
6. Proceed with $4017 reads.

A disassembly of the handlebars showed only one relevant wire inside; only one of these two signals could be the relevant one but we don't know which.

This programmers' interface is basically identical to the [Power Pad](https://www.nesdev.org/wiki/Power_Pad) but with all the buttons shuffled.

##### Output ($4017 read)

```
7  bit  0
---- ----
xxxS Txxx
   | |
   | +---- Throttle, Start, Select report
   +------ Steering, Brake, Gear switch, Wheelie report
```

```
Bit 3 report:
 0   Turbo Throttle
 1   (always 0)
 2   (always 0)
 3   (always 0)
 4   Fast Throttle
 5   Slow Throttle
 6   Start
 7   Select
 
 8+  Unknown/Unused
```

At most one of the three throttle positions is enabled at a time.

```
Bit 4 report:
 0   (always 1)
 1   Tilt Right
 2   Tilt Left
 3   Steer Right
 4   Steer Left
 5   Brake
 6   Gear Switch (0: Lo; 1: Hi)
 7   Wheelie (0: neutral or tilted forward; 1: wheelie)
 
 8+  Unknown/Unused
```

#### References

- <https://problemkaputt.de/everynes.htm#controllersinflatablecontrollers>
- <https://forums.nesdev.org/viewtopic.php?t=17986>

<!-- /item: controller__top-rider-bike -->

## Virtual Boy controller

<!-- source: NESdev Wiki:Virtual Boy controller -->
<!-- item: controller__virtual-boy-controller -->

**分類:** コントローラ

### 書式

`Virtual Boy controller`

最終編集: 2022-03-03T13:26:53Z rev 19189。出典: https://www.nesdev.org/wiki/Virtual_Boy_controller

### 説明

The Virtual Boy controller has an NES-compatible protocol, and has been used in homebrew games.

- *Spook-O'-Tron*
- *Candelabra - Estoscerro*

After strobing the controller, the following 16 bits can be read from the data line:

```
 0 - Right D-pad Down
 1 - Right D-pad Left
 2 - Select
 3 - Start
 4 - Left D-pad Up
 5 - Left D-pad Down
 6 - Left D-pad Left
 7 - Left D-pad Right
```

```
 8 - Right D-pad Right
 9 - Right D-pad Up
10 - L (rear left trigger)
11 - R (rear right trigger)
12 - B
13 - A
14 - Always 1
15 - Battery voltage; 1 = low voltage
```

This is very analogous to the [SNES controller](https://www.nesdev.org/wiki/SNES_controller), which reports its 4 face buttons where the VB reports its right d-pad. However, the last 4 bits (B, A, 1, battery) have no correspondence in the SNES controller report. Use this 1 to distinguish the Virtual Boy controller from that controller or a [mouse](https://www.nesdev.org/wiki/Mouse).

#### References

- [VB Sacred Tech Scroll](https://web.archive.org/web/20190319100353/perfectkiosk.net/stsvb.html#hardwaregamepad): Virtual Boy Specifications
- [PlanetVB](https://www.planetvb.com/modules/tech/?sec=docs): Documents
- [Sly Dog Studios](https://slydogstudios.org/): Candelabra - Estoscerro demo available
- [Forum post](https://forums.nesdev.org/viewtopic.php?f=22&t=15677): Spook-o'-tron - Virtual Boy Controller Fun

<!-- /item: controller__virtual-boy-controller -->

## Yuxing Mouse

<!-- source: NESdev Wiki:Yuxing Mouse -->
<!-- item: controller__yuxing-mouse -->

**分類:** コントローラ

### 書式

`Yuxing Mouse`

最終編集: 2025-08-19T16:33:22Z rev 22892。出典: https://www.nesdev.org/wiki/Yuxing_Mouse

### 説明

The **裕兴 (Yùxìng) Mouse** is a nearly bog-standard serial mouse that can be connected to either controller port. The only difference is that the X and Y axes are swapped compared to the normal serial mouse protocol, most likely for purposes of vendor lock-in.

##### Input ($4016 write)

```
7  bit  0
---- ----
xxxx xxxS
        |
        +- Inverted strobe
```

The mouse is read by first writing 0, then 1, to $4016 -- the opposite of what is written to read a standard controller.

##### Output ($4016 or $4017 read)

```
7  bit  0
---- ----
xxxx xxxD
        |
        +- Inverted serial data
```

##### Response

The serial data consists of three nine-bit packets: one 0 start bit, seven data bits, one 1 stop bit.

```
#1 [0 1LRXXYY 1]
    | ||||||| +- Stop bit
    | |||||++--- Y movement, bits 7..6
    | |||++----- X movement, bits 7..6
    | ||+------- 1: right mouse button pressed
    | |+-------- 0: left mouse button pressed
    | +--------- Synchronization, indicates first of three packets
    +----------- Start bit

#2 [0 0YYYYYY 1]
    |  |||||| +- Stop bit
    |  ++++++--- Y movement, bits 5..0
    +----------- Start bit

#3 [0 0XXXXXX 1]
    |  |||||| +- Stop bit
    |  ++++++--- X movement, bits 5..0
    +----------- Start bit
```

<!-- /item: controller__yuxing-mouse -->

## Zapper

<!-- source: NESdev Wiki:Zapper -->
<!-- item: controller__zapper -->

**分類:** コントローラ

### 書式

`Zapper`

最終編集: 2026-10-19T08:43:07Z rev 24469。出典: https://www.nesdev.org/wiki/Zapper

### 説明

［画像: [File:Nintendo-Entertainment-System-NES-Zapper-Gray-R.jpg](https://www.nesdev.org/wiki/File:Nintendo-Entertainment-System-NES-Zapper-Gray-R.jpg)] NES Zapper (gray)

［画像: [File:Family-Computer-Kousenjuu-Series-Gun-L.jpg](https://www.nesdev.org/wiki/File:Family-Computer-Kousenjuu-Series-Gun-L.jpg)] Famicom Kousenjuu Series Gun

The **Zapper** is a light gun, often associated with the game *Duck Hunt*. It reads light from a CRT SDTV and sends the brightness of the area where it is pointed on the controller port.

The Zapper can be used in either [controller port](https://www.nesdev.org/wiki/Input_devices), though most games will only allow you to use it in controller port #2, leaving port #1 for a standard controller used for navigating through options, moving the view, changing weapons, etc.

The Famicom Zapper is logically compatible, but can only be plugged into the [Famicom expansion port](https://www.nesdev.org/wiki/Expansion_port) and so only read from $4017 (i.e. controller port #2). The Vs. System Zapper is not compatible<sup>[[1]](https://www.nesdev.org/wiki/Zapper#cite_note-1)</sup> (see below).

##### Output ($4016/$4017 read)

```
7  bit  0
---- ----
xxxT WxxS
   | |  |
   | |  +- Serial data (Vs.)
   | +---- Light sensed at the current scanline (0: detected; 1: not detected) (NES/FC)
   +------ Trigger (0: released or fully pulled; 1: half-pulled) (NES/FC)
```

There are three hardware variants:

NES Light sense and trigger are output on bit 3 and 4 of $4016 or $4017, depending on the port. Famicom Light sense and trigger are output on bit 3 and 4 of $4017, as if the Zapper were plugged into port 2 of the NES. The pins for bits 3 and 4 in an AV Famicom's controller ports are normally not connected, but there is a published hardware modification to use an NES Zapper. Vs. System This Zapper communicates with the same protocol as the [standard controller](https://www.nesdev.org/wiki/Standard_controller), returning an 8-bit report after being strobed: 0, 0, 0, 0, 1, 0, Light sense (inverted), Trigger The "light sense" status corresponds to Left and the "trigger" to Right, and Up is always pressed. Unlike the NES/Famicom Zapper, the Vs. Zapper's "light sense" is 1 when detecting and 0 when not detecting.

Tests in the Zap Ruder test ROM show that the photodiode stays on for about 26 scanlines with pure white, 24 scanlines with light gray, or 19 lines with dark gray. For an emulator developer, one useful model of the light sensor's behavior is that luminance is collected as voltage into a capacitor, whose voltage drains out exponentially over the course of several scanlines, and the light bit is active while the voltage is above a threshold.

The official Zapper's trigger returns 0 while the trigger is fully open, 1 while it is halfway in, and 0 again after it has been pulled all the way to where it goes clunk. The large capacitor (10µF) inside the Zapper when combined with the 10kΩ pullup inside the console means that it will take approximately 100ms to change to "released" after the trigger has been half-pulled.

Some clone zappers, like the Tomee Zapp Gun implement a simpler switch that returns 1 while the trigger is not pulled, and 0 when it is pulled. This works with most existing zapper games which usually fire on a transition from 1 to 0.

##### Light Sensor

The light sensor in the NES Zapper has a filter tuned approimately to the CRT scanline frequency (~15 kHz). This helps filter out more slowly changing light signals (e.g. light bulbs), but unfortunately will strongly attenuate the light signal from many modern televisions (e.g. LCD based). Some clone zappers (e.g. Tomee Zapp Gun, or Simba's Jr) have a much weaker filter that responds more readily to these slower changing light sources.

Light gun games also tend to expect no effective delay from the CRT, allowing the sensor to give a reading immediately as the picture is being drawn on the TV screen. This is also a problem for most modern televisions, which tend to have inherent delay (display lag).

A combination of clone hardware with a weaker filter, and a software patch to compensate for the display lag delay can be effective for getting some zapper games to work with a modern television.<sup>[[2]](https://www.nesdev.org/wiki/Zapper#cite_note-2)</sup>

##### Sequence of operations

The common way to implement Zapper support in a game is as follows:

1. Each frame, check if the player has pulled the trigger. Keep running the game loop and remain in this step until the trigger is pulled.
2. During vertical blanking, verify that the light gun is *not* detecting light, to ensure that the player is actually pointing the gun at the screen. If bit 3 is false during vblank, a [standard controller](https://www.nesdev.org/wiki/Standard_controller) is probably plugged in. Do this near the end of your vertical blank code to let the light "drain out" if the gun happens to be pointed near the bottom of the screen. If you are using sprite 0 hit, a good time to read it is right after the sprite 0 hit flag turns off.
3. Optional: Turn the entire screen white or display white boxes on all targets, and use timed code or a scanline IRQ handler to wait for the Zapper to start detecting light in order to see how far down the screen the Zapper is pointed. This can narrow the set of targets that must be checked in the next step.
4. For each target the player may hit, display a black screen with a single white ($20) or light colored ($31-$3C) box at the target's location. Wait the entire frame to check if the light sense bit goes low. The sensor may turn on and off in 10 to 25 scanlines, so continue to check throughout a whole frame. If any of the targets is hit, register a 'hit' within the game; if not, move on to the next target or, if there are no additional targets, register a 'miss'.
5. Restore the screen to its original state.

#### Trivia

In *Wild Gunman* (mode: GAME A: 1 OUTLAW), game's engine does not check what light gun is pointing at but just the time when trigger is pressed. As a result, this title is good choice nowadays for (partial) test of Zapper, where analog CRT TVs are quite rare to find.

#### External Links

- [Forum post:](https://forums.nesdev.org/viewtopic.php?f=9&t=13021) Zapper test ROMs
- [Forum post:](https://forums.nesdev.org/viewtopic.php?t=8108) Zap Ruder: The Zapper test ROM project
- [Forum post:](https://forums.nesdev.org/viewtopic.php?f=3&t=11169) Zapruder calibration
- [Forum post:](https://forums.nesdev.org/viewtopic.php?t=10138) Detecting screen (X,Y) location for the NES Zapper

#### References

1. [↑](https://www.nesdev.org/wiki/Zapper#cite_ref-1) [Forum post:](https://forums.nesdev.org/viewtopic.php?f=3&t=9917) VS zapper info?
2. [↑](https://www.nesdev.org/wiki/Zapper#cite_ref-2) [NES zapper + LCD](https://forums.nesdev.org/viewtopic.php?p=225882#p225882): forum thread discussing the "NES LCD Mod" project.

<!-- /item: controller__zapper -->

