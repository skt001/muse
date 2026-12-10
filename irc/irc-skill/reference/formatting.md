# 表示書式

出典: 出典: <a href="https://www.rfc-editor.org/rfc/rfc1459.txt">RFC 1459</a>、<a href="https://www.rfc-editor.org/rfc/rfc2812.txt">RFC 2812</a>、<a href="https://modern.ircdocs.horse/">Modern IRC Client Protocol（modern.ircdocs.horse）</a>、<a href="https://ircv3.net/">IRCv3 仕様群（ircv3.net）</a>。このリファレンスは上記原典だけから組み立てたもので、仕様の意味は原典によります。原典に無い細部は補っていません。の各項目の出典欄を参照してください。
原典範囲: IRC リファレンス分類「表示書式」（11 項目）。項目は原典の節の順序です。

## Bold
<!-- slug: formatting-bold -->
**分類:** 表示書式
**出典:** Modern IRC: Formatting https://modern.ircdocs.horse/formatting#bold

### 書式

```
ASCII 0x02
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

This formatting character works as a toggle. It enables bold text (e.g. **bold text**).

### 使用例

原典に記述例はありません。

### 関連項目

- なし

---

## Italics
<!-- slug: formatting-italics -->
**分類:** 表示書式
**出典:** Modern IRC: Formatting https://modern.ircdocs.horse/formatting#italics

### 書式

```
ASCII 0x1D
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

This formatting character works as a toggle. It enables italicized text (e.g. *italicised text*).

### 使用例

原典に記述例はありません。

### 関連項目

- なし

---

## Underline
<!-- slug: formatting-underline -->
**分類:** 表示書式
**出典:** Modern IRC: Formatting https://modern.ircdocs.horse/formatting#underline

### 書式

```
ASCII 0x1F
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

This formatting character works as a toggle. It enables underlined text (e.g. underlined text).

### 使用例

原典に記述例はありません。

### 関連項目

- なし

---

## Strikethrough
<!-- slug: formatting-strikethrough -->
**分類:** 表示書式
**出典:** Modern IRC: Formatting https://modern.ircdocs.horse/formatting#strikethrough

### 書式

```
ASCII 0x1E
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

This formatting character works as a toggle. It enables strikethrough’d text (e.g. strokethrough text).

This character is a relatively new addition, and was defined by Textual. As of right now, at least HexChat, IRCCloud, Konversation, The Lounge and Textual are known to support it.

### 使用例

原典に記述例はありません。

### 関連項目

- なし

---

## Monospace
<!-- slug: formatting-monospace -->
**分類:** 表示書式
**出典:** Modern IRC: Formatting https://modern.ircdocs.horse/formatting#monospace

### 書式

```
ASCII 0x11
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

This formatting character works as a toggle. It enables monospace’d text (e.g. monospace text).

This character is a relatively new addition, and was defined by IRCCloud. However, a number of other clients including TheLounge and Textual now support this as well, and it’s now the defacto formatting character for monospace text.

### 使用例

原典に記述例はありません。

### 関連項目

- なし

---

## Color
<!-- slug: formatting-color -->
**分類:** 表示書式
**出典:** Modern IRC: Formatting https://modern.ircdocs.horse/formatting#color

### 書式

```
ASCII 0x03
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

This formatting character sets or resets colors on the following text.

With this formatting code, colors are represented as ASCII digits.

### 使用例

原典に記述例はありません。

### 関連項目

- なし

---

## Reverse Color
<!-- slug: formatting-reverse-color -->
**分類:** 表示書式
**出典:** Modern IRC: Formatting https://modern.ircdocs.horse/formatting#reverse-color

### 書式

```
ASCII 0x16
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

This formatting character works as a toggle. When reverse color is enabled, the foreground and background text colors are reversed. For instance, if you enable reverse color and then send the line “C3,13Test!”, you will end up with pink foreground text and green background text while the reverse color is in effect.

This code isn’t super well-supported, and mIRC seems to always treat it as applying the reverse of the default foreground and background characters, rather than the current fore/background as set by prior mIRC color codes in the message.

### 使用例

原典に記述例はありません。

### 関連項目

- なし

---

## Reset
<!-- slug: formatting-reset -->
**分類:** 表示書式
**出典:** Modern IRC: Formatting https://modern.ircdocs.horse/formatting#reset

### 書式

```
ASCII 0x0F
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

This formatting character resets all formatting. It removes the bold, italics, and underline formatting, and sets the foreground and background colors back to the default for the client display. The text following this character will use or display no formatting, until other formatting characters are encountered.

### 使用例

原典に記述例はありません。

### 関連項目

- なし

---

## ‘Spoilers’
<!-- slug: formatting-spoilers -->
**分類:** 表示書式
**出典:** Modern IRC: Formatting https://modern.ircdocs.horse/formatting#spoilers

### 書式

```
‘Spoilers’
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

If the background and foreground colors are the same for a section of text, on ‘hovering over’ or selecting this text these colours should be replaced with readable alternatives. For example:

    .spoiler {
        background: #222;
        color: #222;
        font-size: 1.1em;
        padding: 0.2em 0.25em;
    }
    .spoiler:hover {
        color: #f7f7f7;
    }

this is spoilered text

### 使用例

原典に記述例はありません。

### 関連項目

- なし

---

## Hex Color
<!-- slug: formatting-hex-color -->
**分類:** 表示書式
**出典:** Modern IRC: Formatting https://modern.ircdocs.horse/formatting#hex-color

### 書式

```
ASCII 0x04
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

Some clients support an alternate form of conveying colours using hex codes.

Following this character are six hex digits representing the Red, Green and Blue values of the colour to display (e.g. `FF0000` means bright red).

Keep the Forms of Color Codes section above in mind, as this method of formatting keeps these same rules – the exceptions being that `<CODE>` represents the hex color character `(0x04)` and `<COLOR>` represents a six-digit hex value as `RRGGBB`.

This method of formatting is not as widely-supported as the colors above, but clients are fine to parse them without any negative effects.

### 使用例

原典に記述例はありません。

### 関連項目

- なし

---

## Colors 16-98
<!-- slug: formatting-colors-16-98 -->
**分類:** 表示書式
**出典:** Modern IRC: Formatting https://modern.ircdocs.horse/formatting#colors-16-98

### 書式

```
Colors 16-98
```

### 引数

原典に独立した引数の一覧はありません。「説明」にそのまま記載されています。

### 説明

When you receive the color codes 16-98, you should display them using the RGB values in this table:

    .colorcode {
        display: block;
        font-size: 1.1em;
    }
    .hexcode {
        font-size: 0.8em;
    }
    .rgb-table .hexcode::before {
        content: "#";
    }
    .ansi-table .hexcode::before {
        content: "ANSI ";
    }
    .ondark .hexcode::before {
        color: rgba(245, 245, 245, 0.73);
    }
    .onlight .hexcode::before {
        color: rgba(10, 10, 10, 0.73);
    }
    .ondark {
        color: #f7f7f7;
    }
    .onlight {
        color: #131313;
    }
    .color-table {
        text-align: center;
        width: 100%;
    }
    .color-table td {
        padding: 0.2em 0.6em;
    }

    
        
            16
            470000
         | 
        
            17
            472100
         | 
        
            18
            474700
         | 
        
            19
            324700
         | 
        
            20
            004700
         | 
        
            21
            00472c
         | 
        
            22
            004747
         | 
        
            23
            002747
         | 
        
            24
            000047
         | 
        
            25
            2e0047
         | 
        
            26
            470047
         | 
        
            27
            47002a
         | 
    

    
        
            28
            740000
         | 
        
            29
            743a00
         | 
        
            30
            747400
         | 
        
            31
            517400
         | 
        
            32
            007400
         | 
        
            33
            007449
         | 
        
            34
            007474
         | 
        
            35
            004074
         | 
        
            36
            000074
         | 
        
            37
            4b0074
         | 
        
            38
            740074
         | 
        
            39
            740045
         | 
    

    
        
            40
            b50000
         | 
        
            41
            b56300
         | 
        
            42
            b5b500
         | 
        
            43
            7db500
         | 
        
            44
            00b500
         | 
        
            45
            00b571
         | 
        
            46
            00b5b5
         | 
        
            47
            0063b5
         | 
        
            48
            0000b5
         | 
        
            49
            7500b5
         | 
        
            50
            b500b5
         | 
        
            51
            b5006b
         | 
    

    
        
            52
            ff0000
         | 
        
            53
            ff8c00
         | 
        
            54
            ffff00
         | 
        
            55
            b2ff00
         | 
        
            56
            00ff00
         | 
        
            57
            00ffa0
         | 
        
            58
            00ffff
         | 
        
            59
            008cff
         | 
        
            60
            0000ff
         | 
        
            61
            a500ff
         | 
        
            62
            ff00ff
         | 
        
            63
            ff0098
         | 
    

    
        
            64
            ff5959
         | 
        
            65
            ffb459
         | 
        
            66
            ffff71
         | 
        
            67
            cfff60
         | 
        
            68
            6fff6f
         | 
        
            69
            65ffc9
         | 
        
            70
            6dffff
         | 
        
            71
            59b4ff
         | 
        
            72
            5959ff
         | 
        
            73
            c459ff
         | 
        
            74
            ff66ff
         | 
        
            75
            ff59bc
         | 
    

    
        
            76
            ff9c9c
         | 
        
            77
            ffd39c
         | 
        
            78
            ffff9c
         | 
        
            79
            e2ff9c
         | 
        
            80
            9cff9c
         | 
        
            81
            9cffdb
         | 
        
            82
            9cffff
         | 
        
            83
            9cd3ff
         | 
        
            84
            9c9cff
         | 
        
            85
            dc9cff
         | 
        
            86
            ff9cff
         | 
        
            87
            ff94d3
         | 
    

    
        
            88
            000000
         | 
        
            89
            131313
         | 
        
            90
            282828
         | 
        
            91
            363636
         | 
        
            92
            4d4d4d
         | 
        
            93
            656565
         | 
        
            94
            818181
         | 
        
            95
            9f9f9f
         | 
        
            96
            bcbcbc
         | 
        
            97
            e2e2e2
         | 
        
            98
            ffffff
         | 
         | 
    

If displaying this on an ANSI terminal, these ANSI color codes should be used:

    
        
            16
            52
         | 
        
            17
            94
         | 
        
            18
            100
         | 
        
            19
            58
         | 
        
            20
            22
         | 
        
            21
            29
         | 
        
            22
            23
         | 
        
            23
            24
         | 
        
            24
            17
         | 
        
            25
            54
         | 
        
            26
            53
         | 
        
            27
            89
         | 
    

    
        
            28
            88
         | 
        
            29
            130
         | 
        
            30
            142
         | 
        
            31
            64
         | 
        
            32
            28
         | 
        
            33
            35
         | 
        
            34
            30
         | 
        
            35
            25
         | 
        
            36
            18
         | 
        
            37
            91
         | 
        
            38
            90
         | 
        
            39
            125
         | 
    

    
        
            40
            124
         | 
        
            41
            166
         | 
        
            42
            184
         | 
        
            43
            106
         | 
        
            44
            34
         | 
        
            45
            49
         | 
        
            46
            37
         | 
        
            47
            33
         | 
        
            48
            19
         | 
        
            49
            129
         | 
        
            50
            127
         | 
        
            51
            161
         | 
    

    
        
            52
            196
         | 
        
            53
            208
         | 
        
            54
            226
         | 
        
            55
            154
         | 
        
            56
            46
         | 
        
            57
            86
         | 
        
            58
            51
         | 
        
            59
            75
         | 
        
            60
            21
         | 
        
            61
            171
         | 
        
            62
            201
         | 
        
            63
            198
         | 
    

    
        
            64
            203
         | 
        
            65
            215
         | 
        
            66
            227
         | 
        
            67
            191
         | 
        
            68
            83
         | 
        
            69
            122
         | 
        
            70
            87
         | 
        
            71
            111
         | 
        
            72
            63
         | 
        
            73
            177
         | 
        
            74
            207
         | 
        
            75
            205
         | 
    

    
        
            76
            217
         | 
        
            77
            223
         | 
        
            78
            229
         | 
        
            79
            193
         | 
        
            80
            157
         | 
        
            81
            158
         | 
        
            82
            159
         | 
        
            83
            153
         | 
        
            84
            147
         | 
        
            85
            183
         | 
        
            86
            219
         | 
        
            87
            212
         | 
    

    
        
            88
            16
         | 
        
            89
            233
         | 
        
            90
            235
         | 
        
            91
            237
         | 
        
            92
            239
         | 
        
            93
            241
         | 
        
            94
            244
         | 
        
            95
            247
         | 
        
            96
            250
         | 
        
            97
            254
         | 
        
            98
            231
         | 
         |

### 使用例

原典に記述例はありません。

### 関連項目

- なし

---
