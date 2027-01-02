AWESF2 v2.0.23 TEST 2 - puts a SoundFont on your AWE32 / SB32 / AWE64, in plain DOS
Copyright 2027 github.com/Ulfenknulfen
License: CC BY-NC-ND 4.0 - free to use and share, no changes, no commercial use
Bugs and questions: https://github.com/Ulfenknulfen/AWESF2/issues

Use AWESF2 at your own risk. There is no warranty, and I am not liable for any
damage, as far as the law allows. Back up your AUTOEXEC.BAT and important files
first.


*** START HERE ***

A SoundFont is a set of instruments. With a good one your games sound better.

YOU NEED
- an AWE32, SB32 or AWE64 with memory for sounds on the card
- best with AWEUTIL.COM from Creative, usually already in C:\SB16. Without it
  AdLib (FM) music is new and not tested on a real card yet.
- a complete General MIDI SoundFont (.SF2 or .SBK), for example TIMGM6MB.SF2

ONCE
Make the folder C:\AWESF2 and copy all files and your SoundFont into it.
Updating? Delete the old AWESF2.COM, AWEGM.COM and HDPMI32I.EXE.

EVERY TIME - type these lines, press Enter after each one:
  CD \AWESF2                      go to the folder
  AWESF2 /WAKE                    wakes the card
  LH AWEGM                        catches the notes of the games
  AWESF2 /LOAD TIMGM6MB.SF2       puts your SoundFont on the card
                                  (with /R:30 /C:70 behind it: reverb, chorus)
  AWESF2 /DEMO                    play a song
Keep this order: AWEGM before the font.
Do you hear music? Then it works. Esc stops it.
You don't like typing? AWESF2 alone shows a menu. And /AUTO, see below, does it
all at every start of the PC.

IN THE GAME
Start the setup program of the game. Choose General MIDI, port 330.
Do NOT choose AWE32: that plays too, but without your SoundFont.
Games with DOS/4GW work too, everything for them is built into AWEGM.
Good old games to start with: The Incredible Machine, Legend of Kyrandia 2,
Betrayal at Krondor, Colonization, The Island of Dr. Brain, Charlie the Duck,
Day of the Tentacle. Not tried with AWEGM yet - please tell me if you do.
Doom runs on a real AWE64.

AUTOMATICALLY AT EVERY START - type this once and press Y:
  AWESF2 /AUTO TIMGM6MB.SF2
To undo it: AWESF2 /AUTO OFF

HELP, IT DOES NOT WORK!
"Bad command or file name"
     Wrong folder, or AWEUTIL is somewhere else: DIR C:\AWEUTIL.COM /S
"No AWE card found"
     Plug and Play cards (AWE64, many others) need CTCM or UNISOUND first, at
     every start of the PC. Is SET BLASTER in AUTOEXEC.BAT right?
"AWEGM needs somebody who tells it about the notes"
     No EMM386, no MFBEN jumper, and HDPMI could not start. See AWEGM below.
"Too large for this card"
     The font does not fit. Take a smaller one.
"No sample RAM on the card"
     The card has no memory for sounds. It needs memory modules.
"MPU-401 ... does not respond"
     Your card uses a different MIDI port. See PORTS below.
"not enough conventional memory"
     Load fewer drivers in CONFIG.SYS and AUTOEXEC.BAT.
The demo plays, but the game is silent
     Type AWESF2 /DEMO /AWE. This plays the song the way a game does. If you
     hear it, check the game: General MIDI, port 330.
The game plays with the old sounds
     Choose General MIDI, not AWE32.
Still stuck? Type AWESF2 /REPORT and send us the file AWESF2.TXT, the address
is at the top. It describes your PC and your card and contains CONFIG.SYS and
AUTOEXEC.BAT. Look through it first: on GitHub everybody can read it.


*** ALL THE DETAILS ***

  AWESF2                 Menu
  AWESF2 /?              Show help
  AWESF2 /WAKE           Start the card if it is asleep
  AWESF2 /INFO           Show card and memory
  AWESF2 /LIST           Show the loaded SoundFont
  AWESF2 /LOAD FILE      Load an SF2 or SBK file, replaces the current one.
                         A name without a path is also looked for in
                         %SOUND%\SFBANK
  AWESF2 /LOAD           Pick the file from a list (also in the menu)
  AWESF2 /CLEAR          Erase the complete sample RAM
  AWESF2 /DEMO           Play the built-in demo song
  AWESF2 /TEST           Play all 128 instruments and the drums
  AWESF2 /PLAY [FILE]    Play a MIDI file, without a name: pick from a list
  AWESF2 /AUTO [FILE]    Load this font at every start (AUTOEXEC.BAT)
  AWESF2 /AUTO OFF       Undo that
  AWESF2 /FM             Set FM (AdLib) music by ear if it sounds wrong
  AWESF2 /REPORT         Write AWESF2.TXT, a description of your PC for help
  /P:300  /E:640         Other MIDI port or AWE port, goes with every command
  /R:50  /C:50           Reverb and chorus: 0 off, 50 as in the game, 100 full
  /VOL:100               MIDI volume in the mixer of the card, 0 to 100
  /AWE  /WB              Who plays General MIDI games: AWE or Wave Blaster

MENU AND MOUSE
Without a command AWESF2 shows a menu. Keyboard: arrow keys and Enter, or the
number. With a mouse driver loaded, all screens work with the mouse too: click
a menu item, double-click a file, click the keys named in the bottom line,
wheel to scroll, right button for Esc. The driver is optional.

Errorlevel: 0 ok, 1 usage, 2 file, 3 no card, 4 memory

WHAT NEEDS WHAT
AWESF2 talks to the AWE through its own port (620h). Loading fonts, the player,
the demo and the instrument test need nothing else: no MIDI port, no jumper,
and a Wave Blaster on the card does not matter.
- General MIDI games send to port 330h or 300h. AWEGM passes that on to the
AWE.
- Games with their own AWE32 support send to 620h themselves and do not need
it.
  They play the ROM sounds or a bank of their own, normally not your font, and
  may overwrite it. Then load it again.

AWEGM.EXE
Replaces AWEUTIL /EM:GM. It has three ways to get the notes of a game and picks
them itself:

  your PC                             old games         DOS/4GW games
  EMM386.EXE of MS-DOS 6 or later     yes               yes
  no memory manager, MFBEN closed     yes               yes
  no memory manager, no jumper        no                yes
  QEMM, 386MAX, JEMM                  no                yes

MFBEN is a jumper on the card (MIDI Feedback Enable). Closed, the card raises
an interrupt (NMI) for every note. Not every card has it, there it is always
on. Do not confuse it with MPUEN. With EMM386 it does not matter.
DOS/4GW games, and games with DOS/32A if EMM386 is not loaded, need HDPMI, the
DPMI host by Japheth. It is built into AWEGM.EXE and starts with it. While such
a game runs, AWEGM switches the NMI off. If a DOS/4GW game hangs all the same,
restart the PC and try AWEGM /H: no NMI at all, old games have no music then.
HDPMI needs HIMEM.SYS, and with EMM386 also VCPI (do not use the NOVCPI
option). If it cannot start, AWEGM says so and old games still work.
A Wave Blaster on the card stays silent as long as AWEGM catches the notes with
EMM386 or HDPMI. With the jumper it may play along.

  AWEGM         start it, best with LH in front
  AWEGM /OFF    let the MIDI port through again (same as AWESF2 /WB)
  AWEGM /ON     catch it again (same as AWESF2 /AWE)
  AWEGM /H      start it without the NMI of the card, for DOS/4GW games only
  AWEGM /R:30   reverb, /C:70 chorus, 0 to 100, at the start or later
It takes about 22 KB, HDPMI included, and 240 KB of XMS. For LH there must be
26 KB of upper memory in one piece while it loads. If MEM /C shows AWEGM below:
load it before the mouse driver and DOSKEY.
The table of the instruments lies on the card behind the samples (about 30 to
100 KB), AWEGM fetches what a song needs. If the font nearly fills the card,
extra drum kits and variations are left out. If it fills the card completely,
use a smaller font or AWEUTIL /EM:GM.
Some fonts have different samples for soft and loud notes (velocity layers).
AWEGM and the player use them, up to four per instrument; more are reduced to
four, and to fewer if the card is nearly full.
Start it before loading the font. AWEGM cannot be removed from memory, only
switched off, and it does not start inside Windows.

REVERB AND CHORUS
AWEGM /R:30 /C:70 sets both, from 0 to 100: 0 is off, 50 is what the game
wants, 100 is full. Above 50 you hear the effect even if the game does not use
it.
AWESF2 /R:30 /C:70 changes the values in a resident AWEGM, too.
In the menu, and while the demo or a MIDI file plays: F5/F6 reverb, F7/F8
chorus.
In the menu you can also click on the bars. Item 7 (AUTOEXEC.BAT) keeps
the setting. This works with AWEGM and in the player. AWEUTIL has settings of
its own. The kind of reverb and chorus is what AWEUTIL /S has set up.

STARTING THE CARD
After power-on the synthesizer of the card sleeps. AWESF2 wakes it when needed:
with AWEUTIL /S if it finds AWEUTIL.COM (%SOUND% or PATH), it does not stay in
memory. Without AWEUTIL it starts the chip itself, and the default reverb and
chorus differ a little. AdLib (FM) music goes through the same chip. Creative
never documented how to switch that on; we watched what AWEUTIL /S sends to a
simulated card, explained it with the EMU8000 guide and wrote our own code.
AWESF2 /WAKE /OWN uses it even if AWEUTIL is there.
If AdLib stays silent on your card, please tell us.
UNISOUND starts the card with AdLib music and without AWEUTIL, says its author.

AT EVERY START
First load the font by hand and check that a game plays. Then menu item 7 or
AWESF2 /AUTO TIMGM6MB.SF2 adds these lines to AUTOEXEC.BAT:
  C:\AWESF2\AWESF2 /WAKE
  LH C:\AWESF2\AWEGM.EXE
  C:\AWESF2\AWESF2 /LOAD C:\AWESF2\TIMGM6MB.SF2
/WAKE uses AWEUTIL /S if it is there, so you do not need a line for it. Old
lines that start AWEUTIL or AWEGM stay in the file, but get "REM AWESF2:" in
front.
AWESF2 /AUTO OFF takes that away again.
If AUTOEXEC.BAT already loads a font, that entry is updated, also one written
by hand. If not, the lines are added behind everything they need (SET BLASTER,
SET SOUND, CTCM, AWEUTIL...) and before Windows. An entry in the wrong place is
moved. AWESF2 shows the lines and asks first; the old file is kept as
AUTOEXEC.AWE. If you have a start menu, the lines go in front of it and work
for every item. If SET BLASTER or CTCM only come later, they go into the part
of the item you started with. Do it again for each item you want.

PORTS
AWESF2 and AWEUTIL take the ports from BLASTER: P330 is the MIDI port, E620 the
AWE port. If your card is set to 300h, change BLASTER before AWEUTIL starts:
  SET BLASTER=A220 I5 D1 H5 P300 E620 T6
/P: and /E: override BLASTER for one AWESF2 command. They do not move the ports
of the card; that is done by a jumper, CTCM or UNISOUND. In the game, select
the same MIDI port.

WAVE BLASTER ON THE SAME CARD
Your font works with a Wave Blaster on the card too. The demo, the test and the
player always use the AWE. For General MIDI games, select who plays:
  AWESF2 /AWE    the AWE with your font (AWEGM must be resident)
  AWESF2 /WB     the Wave Blaster or whatever is connected to MIDI out
You can switch at any time, the font stays loaded. /LOAD switches to the AWE;
add /WB to avoid that.
Tested on a CT3900 with a module on it. If yours plays along in AWE mode,
load EMM386: then the notes no longer reach it.

HOW IT WORKS
AWESF2 uploads and verifies the samples and converts the instruments of the
font into registers of the EMU8000. All instruments and drum kits are used, not
just one. The table lies on the card. AWEGM reads the notes of the game and
plays them with that table. Your files are never changed.

MT-32 GAMES
Load SYNTHMT.SBK of Creative and set the game to MT-32 or Roland, port 330. It
has the instruments in the order of an MT-32, so General MIDI games sound wrong
with it, and MT-32 games sound wrong with any other font.

INSTRUMENTS MISSING IN THE FONT
They are taken from the ROM of the card. For that AWESF2 needs SYNTHGM.SBK, the
list of the ROM sounds. It comes with the drivers of Creative. AWESF2 looks in
%SOUND%\SFBANK, in its own folder, next to AWEUTIL and in C:\SB16\SFBANK. If you
do not have it there, copy it into the folder of AWESF2.
Without it a similar instrument of the font plays, for example another string
sound. If the font has no drums, there are none. AWESF2 /LOAD tells you.
Keys an instrument of the font does not have stay silent.

Loading always replaces the font loaded before. If the new file is damaged or
too large for the card, the old font stays.

The old way still works: AWEUTIL /EM:GM instead of AWEGM, then AWESF2 /LOAD.
AWEUTIL takes up to 70 KB, does not like EMM386 and crashes DOS/4GW games.

FILE LIST
Shows directories, drives and *.SF2 / *.SBK files. Arrow keys, PgUp/PgDn,
Home/End, Enter to open or load, Backspace for the parent directory, a letter
to jump to the next entry starting with it, Esc to cancel. The bars show how
much of the card's RAM a file would take.

DEMO, TEST AND MIDI PLAYER
They play the loaded font on the AWE directly, through 620h. Without a font
they use the ROM sounds. The font file must still be where it was loaded from,
because the instrument data is read from it. The conversion is the same as for
games, so you hear what a game will sound like. Add /AWE to play through the
MIDI port and AWEGM, exactly as a game does - a good test if a game stays
silent. Add /WB for the Wave Blaster or MIDI out.
Player: Space pauses, Esc stops. Test: Left/Right picks an instrument, Up/Down
a group of eight, Space repeats the current one, Esc ends.
Formats: standard MIDI files of format 0 and 1 (MID, KAR), RMI, XMI (music of
the Miles drivers, all songs in the file one after the other) and MUS of Doom.

LIMITS
- Games with native AWE32 support mostly play the ROM sounds, a few load a bank
  of their own. Normally they do not use the font loaded by AWESF2.
- At most 4 zones per note, 30 voices (29 in games, with AWEGM).
- With AWEUTIL /EM:GM velocity layers are ignored, the one for velocity 100 is
  used. AWEGM and the player use them.
- General MIDI and GS drum kits and variations.
- MT-32 only with SYNTHMT.SBK, see above. Sounds a game sends to the MT-32 are
  ignored.
- Key scaling other than 0, 50 or 100 is approximated (sound effects).
- SF2 modulators and 24-bit data are ignored. SF3 is not supported.
- Loading a full GM font needs about 450 KB of free conventional memory.
- Tested with AWEUTIL 1.20.

The name of the font is stored in the top 2 KB of the card's RAM, so it lasts
until the card loses power or is reset. Data loaded by other programs cannot
be detected; /CLEAR erases it too.

If there is no card at the AWE port in BLASTER, 620h-680h are searched.
PnP cards must be configured first (CTCM).

TESTED ON
  CT4520 (AWE64), 28 MB RAM     AWEGM 2.0.13 to 2.0.20, with Doom
  CT3900 (AWE32), 8 MB RAM      AWEGM 2.0.20
  CT4390 (AWE64 Gold), 4 MB RAM AWEGM 2.0.20
  AWE64 Legacy, 28 MB RAM       AWEGM 2.0.20
EMM386 has been tested on real hardware, too. Games with DOS/32A have only
run on a simulated card so far.

CHANGES
2.0.23 TEST 2: Fixed: SBK files made with Awave Studio played nearly all notes
       at the wrong pitch. Thanks to maxtherabbit on VOGONS for the file.
       New: AWESF2 /LOAD FILE also looks in %SOUND%\SFBANK.
2.0.23 TEST 1: Old games without EMM386 on a fast PC: AWEGM waits up to 100
       instead of 32 polls for the byte that raised the NMI.
       Thanks to OttoPS and maxtherabbit on VOGONS for the hint.
2.0.22 Fixed: LH AWEGM often put a part of it into conventional memory, although
       there was enough upper memory. Now it needs about 26 KB of it in one
       piece while loading, 22 KB afterwards. That can give you 12 KB more
       conventional memory.
2.0.21 Fixed: "DPMI_mapPhysicalToLinear() failed" in Blood and other games with
       high resolution (VESA). A game could take all the memory, and nothing was
       left for showing the memory of the graphics card.
2.0.20 Fixed: with 2.0.19 Doom and other DOS/4GW games could hang or crash at
       the first note. Please do not use 2.0.19.
2.0.19 New: the player reads RMI, XMI, KAR and the MUS files of Doom.
       Sounds with a soft start (strings, pads, organs) are darker when played
       softly, as with AWEUTIL. SYNTHMT.SBK: pitch bend of 12 semitones like an
       MT-32, and a hint which music card to choose.
2.0.18 Fixed: without %SOUND%\SFBANK\SYNTHGM.SBK all instruments missing in the
       font were played with its first one, mostly a piano, even the drums. The
       file is now found in other places, too. Without it a similar instrument
       plays.
2.0.17 New: games with the DOS extender DOS/32A play music, too. Before, they
       crashed at the start. Without EMM386 only.
       MEM shows the two parts of AWEGM.EXE as AWEDPMI and AWEGM.
2.0.16 For notes in games that are too quiet, wrong or missing: AWEGM read the
       data of an instrument with a voice of the chip and played with the same
       voice right after that. Now one voice is only for reading (29 play).
       Without EMM386 a MIDI byte could get stuck in the port of the card.
       AWESF2 /REPORT counts MIDI messages that did not arrive completely.
2.0.15 New: /VOL:0 to /VOL:100 sets the MIDI volume of the card's mixer, also
       together with /LOAD and /AUTO. AWESF2 /VOL shows it.
2.0.14 Fixed: 2.0.13 did not notice when only the end of the card RAM worked
       ("Card RAM error near 200040"). Now the card is started again and the
       font loaded once more.
2.0.13 Fixed: Doom hung at "ST_Init: Init status bar" on some PCs. The
       interrupt of the sound card left all interrupts switched off when it
       came while the graphics BIOS was at work.
       Fixed: after the demo the menu could say 0% sample RAM, and a font could
       be called overwritten, because one wrong reading from the card was
       enough.
       Instruments could stay silent in games for the same reason. The size of
       the RAM is now found without writing into the loaded font.
       AWESF2 /REPORT also shows whether the card keeps its data.
2.0.12 Fixed: /WAKE could hang in 2.0.10 and 2.0.11.
2.0.11 AWEUTIL is also found if only AUTOEXEC.BAT knows its directory, even in
       a REM line. AWESF2 /RAM writes AWERAM.TXT if the sample RAM is not
       found.
2.0.10 Fixed: after a restart the card seemed to be awake but without sample
       RAM.
2.0.9  /AUTO and start menus: the lines go in front of the menu if possible, so
       they work for every item. Otherwise each item can have its own lines.
2.0.8  Fixed: Doom hung when its music started. While a DOS/4GW game runs,
       AWEGM switches the NMI of the card off, because DOS/4GW crashes when an
       NMI comes at the wrong moment. Afterwards old games can use it again.
2.0.7  AWEGM /H does not use the NMI of the card at all.
2.0.6  AWEGM shows the bars only when you change something.
       Fixed: AWESF2 /R: alone also set chorus back to 50.
2.0.5  AWEGM /R:30 /C:70 sets reverb and chorus, when it starts and later.
       Fewer messages while loading.
2.0.4  Order of the bars: sample RAM, chorus, reverb.
2.0.3  The menu shows reverb and chorus and can change them (F5 to F8, mouse).
       /AUTO keeps the setting.
       DOS/4GW games run at full speed. Version 2.0.0 to 2.0.2 slowed
       Doom down so much that music and game were too slow on older PCs.
2.0.2  A block that did not arrive on the card is written again. If it fails,
       the message says so (it said that the card was full). /REPORT tests the
       RAM.
2.0.1  Fixed: DOS/4GW games could hang while they read from the hard disk.
2.0.0  AWEGM.EXE replaces AWEUTIL /EM:GM. General MIDI games play your font
       with
       EMM386, without it (MFBEN jumper), and also DOS/4GW games like Doom. It
       takes 12 KB. HDPMI by Japheth is built in, with our corrections.
       Velocity layers: soft and loud notes use the samples meant for them.
       The card is woken up automatically, also without AWEUTIL.
       Reverb and chorus can be set.
       /AUTO writes all the lines a PC needs and finds the right part of
       AUTOEXEC.BAT if there is a start menu.
       /REPORT writes a description of the PC for bug reports.
       /FM sets AdLib music by ear if it whistles or wobbles.
       Test versions 2.1 to 2.8 are older than this one.
1.8  Options /P: and /E: for the MIDI port and the AWE port. The card is found
     even if the AWE port in BLASTER is wrong. /UNLOAD removed, /CLEAR does the
     same and also erases the samples. Full-screen menu, mouse, /AUTO for
     AUTOEXEC.BAT, /WB and /AWE for cards with a Wave Blaster. The player
     drives the AWE directly through 620h, without AWEUTIL and MIDI port.
     First public release.
1.7  Chip start-up removed: AWEUTIL has to run before AWESF2.
1.6  Fixed: AWE64 Gold (CT4390) with 4 MB was reported as 28 MB.
1.5  Fixed: player and test stopped with "No MPU-401" on real cards.
1.4  Demo song, instrument test, MIDI player. Now an EXE file.
1.3  Fixed: when conventional memory ran out while loading, 1.1 and 1.2 could
     delete %SOUND%\SFBANK\SYNTHGM.SBK. Do not use those versions.
     Memory and progress bars. Loading replaces the previous font.
1.2  File list.
1.1  Presets are handed to AWEUTIL, SF2 fonts play in games.

AWESF2.EXE contains parts of the Open Watcom C run-time library, Copyright (c)
Open Watcom Contributors, portions Copyright (c) Sybase, Inc. Its source code
is available under the Sybase Open Watcom Public License 1.0 from
https://github.com/open-watcom/open-watcom-v2
The CC BY-NC-ND license does not apply to these parts.

AWESF2 contains the default effect tables of the EMU8000 from
the "AWE32/EMU8000 Programmer's Guide", Copyright E-mu / Creative Technology
Ltd. 1994-1996. Creative permits their use for AWE32 applications only. The CC
BY-NC-ND license does not apply to them either.

AWEGM.EXE contains a changed HDPMI32I of the HX DOS Extender, Copyright Japheth
1993-2026, used with his permission. The CC BY-NC-ND license does not apply to
it. I built it from the source code of HX 2.24 and changed the start, the
handling of POPF, the return from real mode callbacks and the memory for page
tables. The changed files are in the folder hdpmi at
https://github.com/Ulfenknulfen/AWESF2
Please report problems to me and not to Japheth.
His original: https://github.com/Baron-von-Riedesel/HX

Sound Blaster, AWE32, AWE64 and SoundFont are trademarks of Creative Technology
Ltd. or E-mu Systems. This is a private project, not a Creative product.
AWEUTIL and the SBK files from Creative are not included.

THANK YOU
to Japheth for HDPMI and the HX DOS Extender. Without his work DOS/4GW games
would stay silent here.

I hope you have a lot of fun with AWESF2!
Ulfenknulfen
