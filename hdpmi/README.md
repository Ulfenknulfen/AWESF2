# The changed HDPMI in AWEGM.EXE

`AWEGM.EXE` contains a changed `HDPMI32I` of the [HX DOS Extender](https://github.com/Baron-von-Riedesel/HX) 2.24, Copyright Japheth 1993-2026, used with his permission. It is not called HDPMI32I, so that nobody takes it for the original. Please report problems with it [to me](https://github.com/Ulfenknulfen/AWESF2/issues), not to Japheth.

| File | What is different |
|---|---|
| `INIT.ASM` | start together with AWEGM. The copy that is needed for a moment while loading goes to conventional memory, so that `LH AWEGM` needs less upper memory |
| `HDPMI.ASM`, `CLIENTS.ASM` | interrupts are switched on again after `POPF` and `IRET`, although games run with IOPL 0 |
| `I31SWT.ASM` | DOS/4GW forgets to switch interrupts on again when the sound card interrupts the BIOS. This is corrected here. Doom hung at "ST_Init" without it |
| `PAGEMGR.ASM`, `I31MEM.ASM` | 32 pages of memory are always kept back for page tables. Otherwise a game that takes all the memory cannot show the memory of the graphics card any more (VESA, function 0800h) |

`AWEGM.PY` makes these changes in the original files of HX 2.24, in the folder `Src/HDPMI` with file names in small letters:

```
python3 AWEGM.PY <folder>
```

All other files are unchanged and not included. The CC BY-NC-ND license of AWESF2 does not apply to this folder.
