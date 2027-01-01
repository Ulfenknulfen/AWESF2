# Questions and answers

[Back to the start page](../README.md) · [Installation](INSTALL.md)

**No sound**
[The game is silent](#the-game-is-silent) ·
[Nothing plays at all](#nothing-plays-at-all) ·
[The old sounds play](#the-game-plays-but-with-the-old-sounds) ·
[An instrument is missing](#an-instrument-is-missing-or-sounds-wrong) ·
[Too quiet](#the-music-is-too-quiet)

**Messages**
[A line does not say "ready"](#a-line-does-not-say-ready) ·
[No AWE card found](#no-awe-card-found) ·
[No sample RAM](#no-sample-ram-on-the-card) ·
[Too large](#too-large-for-this-card) ·
[Card RAM error](#card-ram-error) ·
[MPU-401](#mpu-401-does-not-respond) ·
[Not enough memory](#not-enough-conventional-memory)

**Games and PC**
[A game hangs](#a-game-hangs-or-crashes) ·
[EMM386](#do-i-need-emm386) ·
[MFBEN](#what-is-the-mfben-jumper) ·
[DOS/32A](#what-about-dos32a) ·
[Wave Blaster](#i-have-a-wave-blaster-on-the-card) ·
[Windows](#does-it-work-in-windows)

**Fonts**
[Which font?](#which-soundfont-should-i-take) ·
[Several fonts](#can-i-load-more-than-one-font) ·
[MT-32 games](#can-i-play-mt-32-games) ·
[After a restart](#is-the-font-still-there-after-a-restart)

**About AWESF2**
[AWEUTIL](#do-i-still-need-aweutil) ·
[Memory](#how-much-memory-does-it-take) ·
[What is allowed](#what-am-i-allowed-to-do-with-it) ·
[Source code](#where-is-the-source-code) ·
[Report a problem](#how-do-i-report-a-problem)

---

## No sound

### The game is silent

Type `AWESF2 /DEMO /AWE`. It plays the demo the way a game does.

- **You hear it:** the setup of the game is wrong. Choose **General MIDI** and the port behind `P` in your `BLASTER` line, usually 330.
- **You hear nothing, but `AWESF2 /DEMO` plays:** the notes do not reach `AWEGM`. Restart the PC, type the three commands of the [installation, step 4](INSTALL.md#4-start-it) again and read what `AWEGM` says about "Old games" and "DOS/4GW games".

`AWEGM` must be started **before** the font is loaded.

### Nothing plays at all

Not even `AWESF2 /DEMO`? Then check the volume of the card first: `AWESF2 /VOL:80`. After that type `AWESF2 /INFO`. It shows whether the card is found and how much memory it has.

### The game plays, but with the old sounds

The game is set to "AWE32". It then plays the sounds built into the card. Choose **General MIDI**.

Some games with AWE32 support load a bank of their own and overwrite your font. Then load it again.

### An instrument is missing or sounds wrong

After loading, look at the line `Presets:`.

- **"all 128 GM programs and the drums are in this font":** nothing is missing. Some instruments have no sound for very high or very low keys, those notes stay silent.
- **"the rest from the ROM":** your font has gaps, the sounds built into the card fill them.
- **"Similar ones play the rest":** your font has gaps, and AWESF2 did not find `SYNTHGM.SBK`. This file tells where the sounds in the ROM of the card are. It comes with Creative's drivers, in the folder `SFBANK`. Copy it into `C:\AWESF2` and load the font again.

### The music is too quiet

- `AWESF2 /VOL` shows the MIDI volume of the card, `AWESF2 /VOL:90` changes it. After power-on it is not at full volume.
- Look into the sound menu of the game. In Doom the music is only at half volume by default.
- `/VOL` only changes the MIDI volume. The master volume of the card is set by `MIXERSET` from Creative's drivers or another mixer program. If you load it in `AUTOEXEC.BAT`, put it before AWESF2.

---

## Messages

### A line does not say "ready"

| Your PC | Old games | DOS/4GW games |
|---|---|---|
| EMM386 of MS-DOS 6 or later | yes | yes |
| No memory manager, jumper MFBEN closed | yes | yes |
| No memory manager, no jumper | no | yes |
| QEMM, 386MAX, JEMM | no | yes |

- **Old games:** load EMM386, or close the jumper [MFBEN](#what-is-the-mfben-jumper).
- **DOS/4GW games:** `HIMEM.SYS` must be loaded. With EMM386, do not use its option `NOVCPI`.

### No AWE card found

Plug and Play cards need `CTCM` or UNISOUND at every start of the PC, before AWESF2. Also check `SET BLASTER` in `AUTOEXEC.BAT`: the number behind `E` is the port of the AWE, usually 620.

### No sample RAM on the card

Some cards have no memory for sounds, they need memory modules. If you are sure that there is some, switch the PC off and on again. Still nothing? Type `AWESF2 /RAM` and [send me](#how-do-i-report-a-problem) the file `AWERAM.TXT`.

### Too large for this card

The font needs more memory than the card has. Take a smaller one. The file list of AWESF2 shows how much of the card each font takes. AWE cards can use 28 MB at most.

### Card RAM error

The data did not arrive on the card correctly. Switch the PC off and on and try again. If it comes back, the memory module may be loose or broken: take it out, clean the contacts, put it back in.

### MPU-401 does not respond

Your card uses another MIDI port, probably 300. Change the part behind `P` in the `SET BLASTER` line of `AUTOEXEC.BAT` and keep your own values for the rest:

```
SET BLASTER=A220 I5 D1 H5 P300 E620 T6
```

Choose 300 in the game too. This line only tells the programs where to look. The port itself is set on the card, with a jumper, `CTCM` or UNISOUND.

### Not enough conventional memory

Loading a complete font needs about 450 KB of free conventional memory. Type `MEM` to see how much you have, and load fewer drivers in `CONFIG.SYS` and `AUTOEXEC.BAT`.

---

## Games and PC

### A game hangs or crashes

1. Does it run without AWESF2? Restart the PC and try it.
2. DOS/4GW game: restart, then start everything as usual, but with `LH AWEGM /H` instead of `LH AWEGM`. Older games have no music in this mode, but DOS/4GW games do.
3. Still hangs? Please [report it](#how-do-i-report-a-problem).

Up to version 2.0.12, Doom could hang at `ST_Init: Init status bar`. Take a newer version.

Blood or another game stops with `DPMI_mapPhysicalToLinear() failed`? Take version 2.0.21 or newer, or choose a resolution without VESA in the setup of the game.

### Do I need EMM386?

No. With EMM386, `AWEGM` catches the notes of old games through it. Without EMM386, the card itself must report them, see [MFBEN](#what-is-the-mfben-jumper).

### What is the MFBEN jumper?

"MIDI Feedback Enable", a jumper on many AWE cards. Closed, the card tells the PC about every note a game sends. `AWEGM` needs that for old games if EMM386 is not loaded. Some cards do not have the jumper, there it is always on.

Do not confuse it with MPUEN, which switches the MIDI port itself on and off.

### What about DOS/32A?

Some people replace DOS/4GW with DOS/32A. That works since version 2.0.17, as long as EMM386 is not loaded. With EMM386 such games will probably stay silent.

### I have a Wave Blaster on the card

You can choose who plays General MIDI games:

```
AWESF2 /AWE      the AWE with your font
AWESF2 /WB       the Wave Blaster
```

The font stays loaded. Tested on a CT3900 with a module on the Wave Blaster connector. If yours plays along quietly in AWE mode, load EMM386. Then the notes of the game no longer reach the module. This can only happen with old games and without EMM386, never with DOS/4GW games.

### Does it work in Windows?

No. AWESF2 is made for plain DOS, `AWEGM` does not start inside Windows.

---

## Fonts

### Which SoundFont should I take?

A complete **General MIDI** font with all 128 instruments and drums. A single instrument, such as one piano, is not enough. If you do not know any, start with TimGM6mb.

`.SF2` and `.SBK` work. `.SF3` is compressed and does not.

### Can I load more than one font?

No. A new font always replaces the old one.

### Can I play MT-32 games?

Yes, with `SYNTHMT.SBK` from Creative's drivers (folder `SFBANK`). Load it and set the game to **MT-32** or **Roland**, port 330. It has the instruments in the order of an MT-32. With any other font MT-32 games play the wrong instruments, and General MIDI games sound wrong with `SYNTHMT.SBK`.

Many MT-32 games send sounds of their own to the MT-32. AWESF2 ignores them, so some of these games will not sound right.

### Is the font still there after a restart?

Not after the PC was switched off. Let AWESF2 load it at every start: `AWESF2 /AUTO TIMGM6MB.SF2`.

---

## About AWESF2

### Do I still need AWEUTIL?

You no longer need `AWEUTIL /EM:GM`. `AWEGM` does that job, and it also works with EMM386 and DOS/4GW games.

Keep `AWEUTIL.COM` on the disk anyway. AWESF2 uses it for a moment to wake up the card. Without it AWESF2 wakes the card itself. This is newer and less tested, especially for AdLib music.

### How much memory does it take?

About 22 KB while you play, in upper memory if there is room. While loading, `LH AWEGM` needs about 26 KB of upper memory in one piece. If `MEM /C` shows `AWEGM` in conventional memory, load it before the mouse driver and DOSKEY. In `MEM` you see two names, `AWEGM` and `AWEDPMI`. Both belong together. The instruments themselves are on the card.

### What am I allowed to do with it?

| | |
|---|---|
| Use it, also in videos and for your own music | yes |
| Pass on the unchanged ZIP for free, with my name and the license | yes |
| Share a changed version | no |
| Sell it, or add it to something you sell | no |

This is only the short version, the [license](../LICENSE) counts. You have something else in mind? [Ask me](https://github.com/Ulfenknulfen/AWESF2/issues).

### Where is the source code?

AWESF2 and `AWEGM` are freeware, but their source code is not published. The files I changed in HDPMI are in the folder [hdpmi](../hdpmi).

### How do I report a problem?

1. Do what goes wrong once more.
2. Do not restart. Type `AWESF2 /REPORT`.
3. It writes the file `AWESF2.TXT`. It describes your PC and your card, and contains your `CONFIG.SYS` and `AUTOEXEC.BAT`. Look through it first, everybody can read it on GitHub.
4. [Open an issue](https://github.com/Ulfenknulfen/AWESF2/issues/new/choose) and attach the file. A photo of the screen helps too. English and German are both fine.
