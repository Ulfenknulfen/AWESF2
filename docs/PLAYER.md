# The MIDI player

[Back to the start page](../README.md) · [Installation](INSTALL.md) · [FAQ](FAQ.md)

AWESF2 has its own MIDI player. It plays your music files with the SoundFont on the card, in plain DOS.

![The player](../images/player.png)

## What it plays

| File | What it is |
|---|---|
| `.MID` | standard MIDI files, format 0 and 1, up to 64 tracks |
| `.KAR` | karaoke files. You hear the music, the text is not shown |
| `.RMI` | MIDI files of Windows |
| `.XMI` | music of many DOS games (Miles Sound System). If there are several songs in one file, it plays them one after the other |
| `.MUS` | music of Doom and other games with the same format |

## Start it

```
AWESF2 /PLAY                pick a file from a list
AWESF2 /PLAY SONG.MID       play this file
AWESF2 /DEMO                play the demo song
```

Or choose **6 Play MIDI file** in the menu. After a song you are back in the list.

Load a font first. You do not need `AWEGM` for the player, it plays on the card directly.

## What you see

- the title of the song, if the file has one
- how long it takes and how much has been played
- the instrument of every channel, with a bar for each

## Keys

| Key | |
|---|---|
| `Space` | pause and go on |
| `F5` `F6` | less or more reverb |
| `F7` `F8` | less or more chorus |
| `Esc` | stop |

Reverb and chorus change while the song plays. With a mouse driver you can also click on the keys in the bottom line.

## Test a game without the game

```
AWESF2 /PLAY SONG.MID /AWE
```

Now the song takes the same way as the music of a game, through the MIDI port and `AWEGM`. You hear it? Then General MIDI games can play too.

```
AWESF2 /PLAY SONG.MID /WB
```

This one plays on a Wave Blaster on the card, or on whatever is connected to the MIDI port.

## What it cannot do

- MIDI format 2 and files with SMPTE timing. Both are very rare.
- Files that do not fit into the free conventional memory.
- `.MUS` files of other games that use the same ending for something else. The player tells you.
