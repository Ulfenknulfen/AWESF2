# Installation

[Back to the start page](../README.md) · [FAQ](FAQ.md)

> Use AWESF2 **at your own risk**. There is no warranty, and I am not liable for any damage, as far as the law allows. Back up your `AUTOEXEC.BAT` and important files first.

You only do steps 1 to 3 once. Commands are typed at the DOS prompt, press Enter after each line.

## 1. Check the card

Your card must already work in DOS: you hear sound effects in a game.

- **Plug and Play cards** (AWE64 and many others) need `CTCM` or UNISOUND at every start of the PC, before AWESF2.
- Type `SET` and look for the line that starts with `BLASTER`. It looks like this:

  ```
  BLASTER=A220 I5 D1 H5 P330 E620 T6
  ```

  Remember the number behind `P`. It is the MIDI port, usually 330.

## 2. Copy the files

1. [Download AWESF2-2.0.23-TEST1.zip](../AWESF2-2.0.23-TEST1.zip?raw=true) and unzip it.
2. Make the folder `C:\AWESF2` on the DOS PC:

   ```
   MD C:\AWESF2
   ```

3. Copy all files from the ZIP into it.

You update from an older version? Delete the old `AWESF2.COM`, `AWEGM.COM` and `HDPMI32I.EXE` first, if they are there.

## 3. Get a SoundFont

You need a **complete General MIDI font**, not a single instrument. TimGM6mb is a good first one (6 MB).

- It must fit into the memory of the card.
- DOS file names have eight letters at most, so call it for example `TIMGM6MB.SF2`.
- Copy it into `C:\AWESF2` too.

## 4. Start it

```
CD \AWESF2
AWESF2 /WAKE
LH AWEGM
AWESF2 /LOAD TIMGM6MB.SF2 /C:50 /R:50
```

| Command | What it does |
|---|---|
| `AWESF2 /WAKE` | wakes up the card |
| `LH AWEGM` | starts the part that catches the notes of the games |
| `AWESF2 /LOAD` | puts your font on the card |

`/C` is chorus and `/R` is reverb: 0 is off, 50 is what the game asks for, 100 is full. Change them as you like, or leave them out.

Keep this order. In step 7 you let the PC do it for you.

![AWEGM starts, then the font is loaded](../images/start.png)

These two lines tell you what will work:

| Line | Meaning |
|---|---|
| `Old games: ready` | General MIDI games without a DOS extender |
| `DOS/4GW games: ready` | games like Doom |

If one of them does not say `ready`, look into the [FAQ](FAQ.md#a-line-does-not-say-ready).

## 5. Listen

```
AWESF2 /DEMO
```

![The demo song](../images/player.png)

**You hear music? Then it works.** `Esc` stops it. Now play the same song the way a game does it:

```
AWESF2 /DEMO /AWE
```

It should sound the same.

## 6. Set up your game

1. Start the setup program of the game, often called `SETUP` or `INSTALL`.
2. Choose **General MIDI** as the music card. Not "AWE32"!
3. Choose the MIDI port from step 1, usually **330**.
4. Leave the sound effects as they are.
5. Play.

## 7. Load the font at every start

First check that a game really plays. Then type this once:

```
AWESF2 /AUTO TIMGM6MB.SF2
```

AWESF2 shows what it wants to write into `AUTOEXEC.BAT` and asks first.

![AWESF2 asks before it changes AUTOEXEC.BAT](../images/auto.png)

Press `Y`. Your old file is kept as `AUTOEXEC.AWE`.

You can add reverb, chorus and volume, for example `AWESF2 /AUTO TIMGM6MB.SF2 /R:40 /C:30 /VOL:90`.

## Remove it

```
AWESF2 /AUTO OFF
```

Restart the PC and delete the folder `C:\AWESF2`. Nothing else was changed.
