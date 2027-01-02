# AWESF2

> [!NOTE]
> **This is a test version, 2.0.23 TEST 2.** New since 2.0.22:
> - SBK files made with Awave Studio now play at the right pitch (new in TEST 2)
> - `AWESF2 /LOAD FILE` also looks in `%SOUND%\SFBANK` (new in TEST 2)
> - For old real mode games without EMM386, AWEGM waits up to 100 instead of 32 polls for the MIDI byte that raised the NMI. That can help on fast PCs.
>
> **[Download AWESF2-2.0.23-TEST2.zip](https://github.com/Ulfenknulfen/AWESF2/raw/nmi-test/AWESF2-2.0.23-TEST2.zip)** and replace `AWESF2.EXE` and `AWEGM.EXE`. Thanks to maxtherabbit and OttoPS on VOGONS!
>
> The normal version is on the [main page](https://github.com/Ulfenknulfen/AWESF2).

[![Visitors](https://hits.sh/github.com/Ulfenknulfen/AWESF2.svg?label=visitors&color=0a7ea4)](https://hits.sh/github.com/Ulfenknulfen/AWESF2/)

**Give your old Sound Blaster AWE a new set of instruments – in plain DOS, without Windows.**

AWESF2 loads a SoundFont (`.SF2` or `.SBK`) onto an AWE32, SB32 or AWE64. Your General MIDI games then play with it.

![Menu](images/menu.png)

## What it does

- Loads complete SF2 and SBK fonts, up to the 28 MB an AWE card can use
- Plays them in General MIDI games: old ones, and DOS/4GW games like Doom
- Works with EMM386 or without it
- Checks every block it writes to the card
- Has a demo song and an instrument test, so you can hear a font before you play
- Has a [MIDI player](docs/PLAYER.md) for MID, KAR, RMI, XMI and Doom's MUS files
- Sets reverb, chorus and MIDI volume
- Can load your font at every start of the PC

## Get it

**[Download AWESF2-2.0.23-TEST2.zip](AWESF2-2.0.23-TEST2.zip?raw=true)**, then follow the **[installation guide](docs/INSTALL.md)**. It takes about five minutes.

The short version, for the impatient:

```
CD \AWESF2
AWESF2 /WAKE
LH AWEGM
AWESF2 /LOAD TIMGM6MB.SF2 /C:50 /R:50
AWESF2 /DEMO
```

`/C` is chorus and `/R` is reverb: 0 is off, 50 is what the game asks for, 100 is full. Change them as you like, or leave them out.

Do you hear music? Then set your game to **General MIDI, port 330**.

Something wrong? The **[FAQ](docs/FAQ.md)** has the answers to the usual questions.

## What you need

| | |
|---|---|
| Sound card | Sound Blaster AWE32, SB32 or AWE64 |
| Memory on the card | enough for your font. AWESF2 shows how much there is |
| PC | 386 or better, MS-DOS, `HIMEM.SYS` |
| SoundFont | a complete General MIDI font, for example TimGM6mb (6 MB) |
| `AWEUTIL.COM` | from Creative's drivers. Recommended, not required |
| `SYNTHGM.SBK` | from Creative's drivers. Only for fonts that do not have all instruments: the ROM of the card fills the gaps |

## Which games?

| Your PC | Old games | DOS/4GW games |
|---|---|---|
| EMM386 of MS-DOS 6 or later | yes | yes |
| No memory manager, jumper MFBEN closed | yes | yes |
| No memory manager, no jumper | no | yes |
| QEMM, 386MAX, JEMM | no | yes |

The game must be set to **General MIDI**, not to "AWE32". Games that only know AdLib or Sound Blaster cannot use a SoundFont. For MT-32 games see the [FAQ](docs/FAQ.md#can-i-play-mt-32-games).

## Tested cards

| Card | Memory | Version | Result |
|---|---|---|---|
| CT4520 (AWE64) | 28 MB | 2.0.20 | works, also with Doom |
| CT3900 (AWE32) | 8 MB | 2.0.20 | works, also switching between the AWE and a Wave Blaster module |
| CT4390 (AWE64 Gold) | 4 MB | 2.0.20 | works |
| AWE64 Legacy | 28 MB | 2.0.20 | works |

EMM386 has been tested on real hardware, too. Games with DOS/32A have only run on a simulated card so far.

It works on your card? [Tell me](https://github.com/Ulfenknulfen/AWESF2/issues/new/choose) and I add it to the list.

## Video

Ernie (PC-Sound-Legacy) shows AWESF2 on a real PC. Click on the picture to watch it on YouTube:

[![Finally! AWESF2 let you load and use your favourite soundfonts in pure DOS](https://img.youtube.com/vi/bOqMwSC2XAU/maxresdefault.jpg)](https://www.youtube.com/watch?v=bOqMwSC2XAU)

## Pictures

| Pick a font | Demo and MIDI player | Instrument test |
|---|---|---|
| ![File list](images/files.png) | ![Player](images/player.png) | ![Instrument test](images/test.png) |

*Taken in DOSBox with a simulated card.*

## More

- [Installation, step by step](docs/INSTALL.md)
- [The MIDI player](docs/PLAYER.md)
- [Questions and answers](docs/FAQ.md)
- [README.TXT](README.TXT): all commands and details, also in the ZIP
- [Report a problem or a working card](https://github.com/Ulfenknulfen/AWESF2/issues/new/choose), in English or German

## Thank you

**Japheth** for [HDPMI and the HX DOS Extender](https://github.com/Baron-von-Riedesel/HX). A changed HDPMI is built into `AWEGM.EXE`, with his permission. Without it, DOS/4GW games would stay silent here. The changed files are in [hdpmi](hdpmi).

**Ernie** for testing on real cards and for his [video](https://www.youtube.com/watch?v=bOqMwSC2XAU).

## Buy me a coffee

AWESF2 is free. If you use it and like it, I'd be happy about a coffee or two:

**[☕ ko-fi.com/ulfenknulfen](https://ko-fi.com/ulfenknulfen)**

It goes into parts, boards and test hardware. It is voluntary and does not buy features or support.

## License

AWESF2 is freeware under [CC BY-NC-ND 4.0](LICENSE): use it and pass it on unchanged, for free. Please do not sell it and do not share changed versions. HDPMI, the Open Watcom run-time library and Creative's effect tables have their own terms, see [LICENSE](LICENSE).

Use AWESF2 **at your own risk**. There is no warranty, and I am not liable for any damage, as far as the law allows. Back up your `AUTOEXEC.BAT` and important files first.

Sound Blaster, AWE32, AWE64 and SoundFont are trademarks of Creative Technology Ltd. or E-mu Systems. This is a private project, not a Creative product. Nothing from Creative's drivers is included.
