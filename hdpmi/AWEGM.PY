"""Changes to the HDPMI source (INIT.ASM, HX 2.24) that make AWEGM.EXE out of it.
AWEGM.EXE = HDPMI32I with these changes + AWEGM.COM behind it + its length + "AWGM"."""
import sys
d = sys.argv[1]
s = open(d + '/init.asm', encoding='cp437', newline='').read().replace('\r\n', '\n')

def r(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a)
    s = s.replace(a, b)

# 1. the command line belongs to AWEGM; HDPMI always becomes resident
r('''	mov si,80h
	lodsb es:[si]
	mov cl,al
nextchar:
''', '''	call awe_first				;other cases do not come back
	or gbl.fMode, FM_RESIDENT
	mov cl,0
	mov si,81h
nextchar:
''')
# 2. HDPMI cannot start here: AWEGM may still work for real mode games
r('''	mov ah,4Ch
	jc done
	@drprintf "start: _initserver_rm returned ok, ax=%X", ax

	push ax	;save exit code
	test gbl.fMode, FM_RESIDENT
	jz @F
	mov dx,offset error6	;"HDPMI now resident"
	call display_string
@@:
''', '''	jnc @F
	mov es,wSegGrp32			;HDPMI cannot start: give its memory back
	mov ah,49h
	int 21h
	jmp awe_alone
@@:
	mov awe_hd,1
''')
# 3. everything is ready for clients: run AWEGM, then go resident
i = s.index(';--- release environment\n')
j = s.index(';--- calculate resident size\n')
k = s.index(';--- close files before going resident.')
e = s.index('mystart endp')
s = s[:i] + ''';--- the stack for the next initial switch to protected mode
	mov es,wHostPSP
	mov v86iret.rSP, 100h
	mov v86iret.rSS, es
	assume es:SEG16

''' + s[j:k] + '''	jmp awe_go
endif
''' + s[e:]
r('''	@ResetTrace

mystart proc
''', '''	@ResetTrace

;--- AWEGM: Copyright 2027 github.com/Ulfenknulfen

;--- Only the first start needs HDPMI, without options or with /R:n /C:n /H.
;--- Otherwise (/ON, /OFF, /?, already there) run AWEGM alone.
;--- ES=PSP

awe_first proc
	assume es:SEG16
	mov si,81h
awe_f0:
	lodsb es:[si]
	cmp al,' '
	jz awe_f0
	cmp al,9
	jz awe_f0
	cmp al,13
	jz awe_f2
	cmp al,'/'
	jz @F
	cmp al,'-'
	jnz awe_alone
@@:
	mov ax,es:[si]
	and al,0DFh
	cmp al,'H'
	jnz @F
	cmp ah,' '
	ja awe_alone
	inc si
	jmp awe_f0
@@:
	cmp ah,':'
	jnz awe_alone
awe_f1:						;behind this option
	lodsb es:[si]
	cmp al,'/'
	jz awe_f3
	cmp al,' '
	ja awe_f1
awe_f3:
	dec si
	jmp awe_f0
awe_f2:
	push es
	mov ax,0D7A6h			;AWEGM resident?
	mov bx,4157h
	int 2Fh
	pop es
	cmp bx,474Dh
	jz awe_alone
	push es
	call IsHDPMIRunning		;HDPMI there already?
	pop es
	jnc awe_alone
	ret
awe_first endp


awe_alone:
	mov dx,10h				;keep the PSP only, until AWEGM has ended

;--- Run AWEGM. This part moves to the end of memory for that, so that AWEGM
;--- comes to lie directly behind the resident part of HDPMI.
;--- DX=size of the resident part incl. PSP in paragraphs

awe_go:
	assume es:nothing
	mov awe_size,dx
	mov ax,wHostPSP
	mov awe_psp,ax
	mov awe_host,cs
	mov ax,5800h
	int 21h
	mov awe_strat,ax
	mov ax,5803h			;this copy is needed for a moment only. With LH it must not
	xor bx,bx				;take the upper memory that AWEGM itself needs right after
	int 21h
	mov ax,5801h
	mov bx,2				;last fit
	int 21h
	mov ah,48h
	mov bx,(AWE_SIZE + AWE_STACK + 16) shr 4
	int 21h
	mov bp,ax
	pushf
	mov ax,5801h
	mov bx,awe_strat
	int 21h
	popf
	jnc @F
	mov dx,offset awe_noload	;can hardly happen, we have just given memory back
	mov ah,9
	int 21h
	cmp awe_hd,0
	mov ax,4C02h
	jz awe_out
	mov dx,awe_size
	mov ax,3100h			;HDPMI cannot simply end here
awe_out:
	int 21h
@@:
	mov awe_tmp,bp
	mov ax,offset awe_begin
	shr ax,4
	sub bp,ax				;same offsets there, starts up to 15 bytes later
	mov es,bp
	mov si,offset awe_begin
	mov di,si
	mov cx,AWE_SIZE
	cld
	rep movsb
	cli
	mov ss,awe_tmp
	mov sp,(AWE_SIZE + AWE_STACK + 16) and 0FFF0h
	sti
	push es
	push offset awe_high
	retf

awe_begin label byte
AWE_STACK	equ 2000h
awe_noload	db "AWEGM.EXE is damaged or memory is full.",13,10,'$'
awe_tail	db 6 dup (0)		;length of AWEGM.COM, "AWGM"
awe_seg		dw 0
awe_strat	dw 0
awe_link	dw 0
awe_size	dw 0
awe_psp		dw 0
awe_host	dw 0
awe_tmp		dw 0
awe_entry	dd 0
awe_hd		db 0				;1=HDPMI has been installed

awe_high:
	push cs
	pop ds
	call awe_load
	jc awe_fail
	mov es,awe_psp			;give back what we do not need
	mov bx,awe_size
	mov ah,4Ah
	int 21h
	call awe_run
	jc awe_fail
	cmp awe_hd,0
	mov ax,4C00h
	jz awe_exit
	mov bx,4				;close files before going resident
@@:
	mov ah,3Eh
	int 21h
	dec bx
	jns @B
	mov dx,awe_size
	mov es,awe_tmp
	mov ah,49h
	int 21h
	mov ax,3100h
awe_exit:
	int 21h

;--- AWEGM is not resident: remove HDPMI as well

awe_fail:
	mov ax,4C02h
	cmp awe_hd,0
	jz awe_exit
	mov es,awe_host
	assume es:GROUP16
	and es:gbl.fMode, not FM_RESIDENT
	assume es:nothing
	mov ax,1687h
	int 2Fh
	mov word ptr awe_entry+0,di
	mov word ptr awe_entry+2,es
	mov ax,awe_tmp			;data of the client: below our stack
	add ax,(AWE_SIZE + 31) shr 4
	mov es,ax
	mov ax,?32BIT
	call dword ptr awe_entry
	mov ax,4C02h
	int 21h

;--- Load AWEGM.COM from the end of this file to the end of memory. C=error
;--- Its final place is only known when the block of HDPMI has been reduced.

awe_load proc
	mov es,awe_psp
	mov es,es:[2Ch]
	xor di,di
	mov al,0
	mov cx,-1
@@:
	repnz scasb
	cmp al,es:[di]
	jnz @B
	lea dx,[di+3]
	push ds
	push es
	pop ds
	mov ax,3D00h
	int 21h
	pop ds
	jc awe_err
	mov awe_file,ax
	mov bx,ax
	mov ax,4202h			;the last 6 bytes
	mov cx,-1
	mov dx,-6
	int 21h
	mov ah,3Fh
	mov cx,6
	mov dx,offset awe_tail
	int 21h
	cmp dword ptr awe_tail+2,"MGWA"
	jnz awe_err
	clc
	ret
awe_err::
	mov dx,offset awe_noload
	mov ah,9
	int 21h
	stc
	ret
awe_file	dw 0
awe_load endp

;--- Run AWEGM.COM as a program in a block of its own. C=it did not stay resident

awe_run proc
	mov ax,5802h			;a program loaded high gets its second part high, too
	int 21h
	mov ah,0
	mov awe_link,ax
	cmp awe_host,0A000h
	jb @F
	mov ax,5803h
	mov bx,1
	int 21h
	mov ax,5801h
	mov bx,80h
	int 21h
@@:
	mov bx,word ptr awe_tail
	add bx,100h+400h+15		;PSP, stack
	shr bx,4
	mov si,bx
	mov ah,48h
	int 21h
	pushf
	push ax
	mov ax,5801h
	mov bx,awe_strat
	int 21h
	mov ax,5803h
	mov bx,awe_link
	int 21h
	pop ax
	popf
	jc awe_err
	mov awe_seg,ax
	add si,ax				;end of the block
	mov bx,awe_file
	mov ax,4202h
	mov cx,-1
	mov dx,-6
	sub dx,word ptr awe_tail
	int 21h
	push ds
	mov cx,word ptr awe_tail
	mov ds,awe_seg
	mov dx,100h
	mov ah,3Fh
	int 21h
	pop ds
	pushf
	push ax
	mov ah,3Eh
	int 21h
	pop ax
	popf
	jc awe_err
	cmp ax,word ptr awe_tail
	jb awe_err
	mov ax,awe_seg			;the block belongs to the new program
	dec ax
	mov es,ax
	inc ax
	mov es:[1],ax
	mov dword ptr es:[8],"GEWA"
	mov dword ptr es:[12],"M"
	mov dx,offset awe_back
	mov ax,2522h
	int 21h
	pushad					;DOS returns to the stack of our last call
	mov dx,awe_seg
	mov ah,55h				;PSP for it, its parent is this program
	int 21h
	mov es,awe_seg
	mov ds,awe_psp
	mov si,80h				;command line
	mov di,si
	mov cx,40h
	cld
	rep movsw
	mov ax,ds:[2Ch]			;the environment is freed over there
	mov es:[2Ch],ax
	mov ds:[2Ch],cx
	mov cx,ax
	jcxz @F
	dec ax
	mov ds,ax
	mov ds:[1],es
@@:
	mov ax,es:[2]
	mov cx,es
	mov ds,cx
	sub ax,cx
	shl ax,4
	cli
	mov ss,cx
	mov sp,ax
	sti
	push 0
	push es
	push 100h
	retf
awe_back:
	push cs
	pop ds
	popad
	cld
	mov ah,4Dh				;how did it end? AH=3: resident
	int 21h
	sub ah,3
	cmp ah,1				;C=0 unless AH was 3
	cmc
	ret
awe_run endp
AWE_SIZE	equ $ - offset awe_begin

mystart proc
''')
open(d + '/init.asm', 'w', encoding='cp437', newline='').write(s.replace('\n', '\r\n'))

# 4. HDPMI.ASM: IOPL=0 has one flaw. PUSHF / CLI / ... / POPF is a common way to
# disable interrupts for a moment, but at IOPL 0 the CPU silently ignores the
# interrupt flag in POPF and IRET. Interrupts stay off and the program waits for the
# timer forever (Doom does). When a CLI follows a PUSHF we therefore step through the
# program until the POPF or IRET that ends it and set the flag ourselves. That is
# slow, so we do it only once for every CLI and note where it ended. From then on a
# breakpoint of the CPU waits there and the program runs at full speed.
s = open(d + '/hdpmi.asm', encoding='cp437', newline='').read().replace('\r\n', '\n')
r('''wEMShandle dw 0
ifdef _DEBUG
''', '''wEMShandle dw 0
dwAweStep	dd 0				;AWEGM: >0 = stepping to a POPF, instructions left
bAweUsed	db 0
ifdef _DEBUG
''')
r('''excvec label R3PROC
''', ''';--- AWEGM: known CLIs and where their sections end
AWESEC struct
lin		dd ?			;linear address behind the CLI, 0=free
sig		dd ?			;the code there
cnt		dd ?			;number of ends, -1=too many, step always
stops	dd 4 dup (?)
AWESEC ends
AWETAB	equ 32
awe_tab		AWESEC AWETAB dup (<0,0,0,<0,0,0,0>>)
;--- sections that wait for their end; more than one if an interrupt comes in between
AWESTK	equ 4
awe_stk		AWESEC AWESTK dup (<0,0,0,<0,0,0,0>>)
awe_depth	dd 0
awe_curX	dd 0			;CLI that is being stepped for the first time
awe_next	dd 0
awe_drok	dd 0			;1=breakpoints work here, -1=they do not (some emulators)
awe_dr7		dd 400h,402h,40Ah,42Ah,4AAh

excvec label R3PROC
''')
r('''intr01 proc
if ?TESTEXC01
''', ''';--- AWEGM: Copyright 2027 github.com/Ulfenknulfen
;--- in: EBP=client's IRET32 frame, interrupts are off in it. If the next instruction
;--- gives the flags back with IF=1 (or comes behind an emulated one or an INT,
;--- where no trap is possible), set IF in the frame and stop stepping.

awe_popf proc
	push ds
	pushad
	lds esi,[ebp].IRET32.rCSIP
	mov eax,ds
	lsl eax,eax
	jnz ap_x
	cmp eax,esi
	jc ap_x
	cld
	xor ecx,ecx
	mov edi,4
ap_pre:
	lodsb
	cmp al,66h
	jnz @F
	xor cl,1
	dec edi
	jnz ap_pre
	jmp ap_x
@@:
	xor edi,edi				;position of the flags on the stack
	mov ebx,[ebp].IRET32.rIP	;the instruction that ends the section
	cmp al,9Dh				;POPF
	jz ap_chk
	cmp al,0CFh				;IRET
	jz ap_iret
	mov edx,esi				;look ahead, but not into the next page
	and edx,0FFFh
	jz ap_x
	cmp edx,0FFEh
	ja ap_x
	cmp al,0CDh				;INT xx
	jz ap_2
	and al,0FCh
	cmp al,0E4h				;IN/OUT with port number
	jz ap_2
	cmp al,0ECh				;IN/OUT with DX
	jnz ap_x
	mov ebx,esi
	cmp byte ptr [esi],9Dh
	jz ap_chk
	jmp ap_x
ap_2:
	lea ebx,[esi+1]
	cmp byte ptr [ebx],9Dh
	jz ap_chk
	jmp ap_x
ap_iret:
	lar eax,[ebp].IRET32.rCSd
	shr eax,22
	xor al,cl
	and eax,1
	lea edi,[eax*4+4]
ap_chk:
	lds esi,[ebp].IRET32.rSSSP
	lar eax,[ebp].IRET32.rSSd
	test eax,400000h
	jnz @F
	movzx esi,si
@@:
	test byte ptr [esi+edi+1],2
	jz ap_x
	or byte ptr [ebp].IRET32.rFL+1,2
	and byte ptr [ebp].IRET32.rFL+1,not 1
	mov ss:[dwAweStep],0
	push _CSALIAS_
	pop ds
	assume ds:GROUP32
	xor eax,eax
	xchg eax,[awe_curX]
	and eax,eax
	jz ap_x
	mov ecx,eax
	push [ebp].IRET32.rCSd
	call getlinaddr
	jc ap_x
	lea edx,[eax+ebx]
	mov eax,ecx
	call awe_learn
ap_x:
	assume ds:nothing
	popad
	pop ds
	ret
awe_popf endp

;--- The section behind the CLI at EAX (linear) ended at EDX (0=with STI). Look for
;--- other places where it may end, too: POPFs behind a PUSH or before a RET. Wrong
;--- guesses do no harm, a breakpoint does not change the code.
;--- DS=GROUP32

awe_learn proc
	assume ds:GROUP32
	pushad
	push es
	push byte ptr _FLATSEL_
	pop es
	mov ecx,[awe_next]
	lea ebx,[ecx+1]
	and ebx,AWETAB-1
	mov [awe_next],ebx
	imul ebx,ecx,sizeof AWESEC
	add ebx,offset awe_tab
	mov [ebx].AWESEC.lin,eax
	mov esi,eax
	mov eax,es:[esi-4]
	mov [ebx].AWESEC.sig,eax
	mov [ebx].AWESEC.stops,edx
	xor eax,eax
	cmp eax,edx
	adc eax,eax
	mov [ebx].AWESEC.cnt,eax
	mov ecx,1500
al_next:
	mov eax,esi
	and eax,0FFFh
	jnz @F
	mov eax,esi				;next page: is it there?
	push edi
	call pm_Linear2PT
	jc al_np
	test byte ptr es:[edi],1
	jnz al_pok
al_np:
	pop edi
	jmp al_x
al_pok:
	pop edi
	xor eax,eax
@@:
	cmp eax,0FFCh
	ja al_cont				;do not look into the next page
	mov al,es:[esi]
	cmp al,9Ch
	jz al_pushf
	cmp al,9Dh
	jnz al_cont
	cmp esi,edx
	jz al_cont
	mov al,es:[esi-1]		;PUSH/POP reg, PUSHA/POPA before it
	sub al,50h
	cmp al,11h
	jbe al_yes
	mov al,es:[esi+1]
	cmp al,0C3h
	jz al_yes
	cmp al,0C2h
	jz al_yes
	cmp al,0CBh
	jz al_yes
	cmp al,0CFh
	jz al_yes
	cmp al,0C9h
	jz al_yes
	cmp al,61h
	jz al_yes
	sub al,58h				;POP reg behind it
	cmp al,7
	jbe al_yes
	cmp word ptr es:[esi-3],75FFh	;PUSH [EBP+x]
	jz al_yes
	cmp word ptr es:[esi-4],74FFh	;PUSH [ESP+x]
	jz al_yes
	cmp word ptr es:[esi-6],35FFh	;PUSH [x]
	jnz al_cont
al_yes:
	mov eax,[ebx].AWESEC.cnt
	cmp eax,4
	jnb al_many
	mov [ebx+eax*4].AWESEC.stops,esi
	inc [ebx].AWESEC.cnt
	jmp al_cont
al_many:
	mov [ebx].AWESEC.cnt,-1
	jmp al_x
al_pushf:					;the next section begins: enough, if we are behind the end
	cmp esi,edx
	jb al_cont
	cmp byte ptr es:[esi+1],0FAh
	jz al_x
	mov al,es:[esi+1]
	sub al,58h
	cmp al,7
	ja al_cont
	cmp byte ptr es:[esi+2],0FAh
	jz al_x
al_cont:
	inc esi
	dec ecx
	jnz al_next
al_x:
	pop es
	popad
	ret
awe_learn endp

;--- Set the breakpoints for the topmost section. DS=GROUP32

awe_load proc
	pushad
	mov ebx,[awe_depth]
	xor eax,eax
	and ebx,ebx
	jz @F
	dec ebx
	imul ebx,sizeof AWESEC
	add ebx,offset awe_stk
	mov eax,[ebx].AWESEC.stops+0
	mov dr0,eax
	mov eax,[ebx].AWESEC.stops+4
	mov dr1,eax
	mov eax,[ebx].AWESEC.stops+8
	mov dr2,eax
	mov eax,[ebx].AWESEC.stops+12
	mov dr3,eax
	mov eax,[ebx].AWESEC.cnt
@@:
	mov eax,[eax*4+awe_dr7]
	mov dr7,eax
	popad
	ret
awe_load endp

;--- Try a breakpoint on ourselves. DS=GROUP32

awe_drtest proc
	pushad
	push es
	push byte ptr _FLATSEL_
	pop es
	mov ebx,ss:[pdGDT.dwBase]
	add ebx,_CSSEL_ and 0F8h
	mov ah,es:[ebx].DESCRPTR.A2431
	mov al,es:[ebx].DESCRPTR.A1623
	shl eax,16
	mov ax,es:[ebx].DESCRPTR.A0015
	add eax,offset adt_here
	mov dr0,eax
	mov [awe_drok],-1
	mov eax,402h
	mov dr7,eax
	jmp adt_here
	align 4
adt_here:
	nop						;intr01 sets awe_drok to 1
	mov eax,400h
	mov dr7,eax
	xor eax,eax
	mov dr6,eax
	pop es
	popad
	ret
awe_drtest endp

;--- A section with interrupts off begins. EBP=client's IRET32 frame, it stands
;--- behind the CLI

awe_enter proc
	pushad
	push ds
	push es
	push _CSALIAS_
	pop ds
	mov ss:[bAweUsed],1
	mov [awe_curX],0
	call awe_popf				;is it over at once?
	test byte ptr [ebp].IRET32.rFL+1,2
	jnz ae_x
	push [ebp].IRET32.rCSd
	call getlinaddr
	jc ae_step
	add eax,[ebp].IRET32.rIP
	push byte ptr _FLATSEL_
	pop es
	mov edx,es:[eax-4]
	mov ebx,offset awe_tab
	mov ecx,AWETAB
@@:
	cmp eax,[ebx].AWESEC.lin
	jnz ae_other
	cmp edx,[ebx].AWESEC.sig
	jz ae_known
	mov [ebx].AWESEC.lin,0		;another program
ae_other:
	add ebx,sizeof AWESEC
	loop @B
	mov [awe_curX],eax
	jmp ae_step
ae_known:
	mov ecx,[ebx].AWESEC.cnt
	cmp ecx,-1
	jz ae_step
	jecxz ae_x					;ends with STI, that works anyway
	cmp [awe_depth],0
	jnz @F
	mov eax,dr7					;does the program use breakpoints itself?
	test al,al
	jnz ae_step
	cmp [awe_drok],0
	jnz @F
	call awe_drtest
@@:
	cmp [awe_drok],1
	jnz ae_step
	cld
	push ds
	pop es
	cmp [awe_depth],AWESTK
	jb @F
	push ebx					;forget the oldest one
	mov edi,offset awe_stk
	lea esi,[edi+sizeof AWESEC]
	mov ecx,(AWESTK-1)*sizeof AWESEC/4
	rep movsd
	dec [awe_depth]
	pop ebx
@@:
	imul edi,[awe_depth],sizeof AWESEC
	add edi,offset awe_stk
	mov esi,ebx
	mov ecx,sizeof AWESEC/4
	rep movsd
	inc [awe_depth]
	call awe_load
	jmp ae_x
ae_step:
	mov ss:[dwAweStep],100000
	or byte ptr [ebp].IRET32.rFL+1,1
ae_x:
	pop es
	pop ds
	popad
	ret
awe_enter endp

;--- A breakpoint has been reached: the POPF or IRET comes next. EBP=client's frame

awe_hit proc
	pushad
	push ds
	xor eax,eax
	mov dr6,eax
	push _CSALIAS_
	pop ds
	or dword ptr [ebp].IRET32.rFL,10000h	;RF: do not stop here again
	mov [awe_curX],0
	test byte ptr [ebp].IRET32.rFL+1,2
	jnz @F
	call awe_popf
	test byte ptr [ebp].IRET32.rFL+1,2
	jz ah_x						;an inner section: go on
@@:
	dec [awe_depth]
	call awe_load
ah_x:
	pop ds
	popad
	ret
awe_hit endp

;--- A program starts or ends: forget everything

awe_clear proc public
	push ds
	push ecx
	push ebx
	push _CSALIAS_
	pop ds
	mov ebx,offset awe_tab
	mov ecx,AWETAB
@@:
	mov [ebx].AWESEC.lin,0
	add ebx,sizeof AWESEC
	loop @B
	mov [awe_curX],ecx
	cmp [awe_depth],ecx
	mov [awe_depth],ecx
	jz @F
	call awe_load
@@:
	pop ebx
	pop ecx
	pop ds
	ret
awe_clear endp
	assume ds:nothing

intr01 proc
	cmp ss:[bAweUsed],0
	jz awe_not
	push eax
	mov eax,dr6
	test al,0Fh
	pop eax
	jz awe_nohit
	test byte ptr [esp].IRET32.rCS,3
	jnz @F
	cmp cs:[awe_drok],-1
	jnz awe_nohit
	push ds					;the breakpoint of awe_drtest
	push eax
	push _CSALIAS_
	pop ds
	assume ds:GROUP32
	mov [awe_drok],1
	assume ds:nothing
	mov eax,400h
	mov dr7,eax
	pop eax
	pop ds
	or dword ptr [esp].IRET32.rFL,10000h
	iretd
@@:
	cmp cs:[awe_depth],0
	jz awe_nohit
	test byte ptr [esp].IRET32.rCS,3
	jz awe_nohit
	push ebp
	lea ebp,[esp+4]
	call awe_hit
	pop ebp
	iretd
awe_nohit:
	test byte ptr [esp].IRET32.rCS,3
	jz awe_ring0
	test byte ptr [esp].IRET32.rFL+1,1
	jnz @F
	cmp ss:[dwAweStep],0	;a POPF that clears TF is still traced
	jz awe_not
	jmp awe_stop
@@:						;TF is set: this program wants to be traced, even if an
	cmp ss:[dwAweStep],0	;interrupt handler has finished its own trace meanwhile
	jnz @F
	mov ss:[dwAweStep],100000
@@:
	dec ss:[dwAweStep]
	jnz @F
	or byte ptr [esp].IRET32.rFL+1,2	;far too long: better on than off forever
	jmp awe_stop
@@:
	test byte ptr [esp].IRET32.rFL+1,2	;on again in some other way?
	jnz awe_stop
	push ebp
	lea ebp,[esp+4]
	call awe_popf
	pop ebp
	iretd
awe_stop:
	mov ss:[dwAweStep],0
	and byte ptr [esp].IRET32.rFL+1,not 1
	iretd
awe_ring0:					;we never step here, but the exception may be late
	cmp ss:[dwAweStep],0
	jz awe_not
	and byte ptr [esp].IRET32.rFL+1,not 1
	iretd
awe_not:
if ?TESTEXC01
''')
r('''	and byte ptr [esp].EMUINSFR.rFL+1, not 2	; reset IF
''', '''	test byte ptr [esp].EMUINSFR.rFL+1, 2
	jz awe_nostep
	cmp esi,8
	jb awe_nostep
	push ecx
	mov ecx,6				;PUSHF shortly before?
@@:
	cmp byte ptr [esi+ecx-8],9Ch
	loopnz @B
	pop ecx
	jnz awe_nostep
	mov [esp].EMUINSFR.rIP, esi
	and byte ptr [esp].EMUINSFR.rFL+1, not 2
	push ebp
	lea ebp,[esp+4].EMUINSFR.rIP
	call awe_enter
	pop ebp
	pop eax
	pop esi
	pop ds
	lea esp,[esp+4+4]		;skip returnaddr + error code
	iretd
awe_nostep:
	and byte ptr [esp].EMUINSFR.rFL+1, not 2	; reset IF
''')
r('''	or byte ptr [esp].EMUINSFR.rFL+1, 2	; set IF
''', '''	or byte ptr [esp].EMUINSFR.rFL+1, 2	; set IF
	cmp ss:[dwAweStep],0
	jz @F
	mov ss:[dwAweStep],0
	and byte ptr [esp].EMUINSFR.rFL+1, not 1
	push ds
	push eax
	push edx
	push _CSALIAS_
	pop ds
	assume ds:GROUP32
	xor eax,eax
	xchg eax,[awe_curX]
	and eax,eax
	jz awe_nolearn
	xor edx,edx
	call awe_learn
awe_nolearn:
	pop edx
	pop eax
	pop ds
	assume ds:nothing
@@:
''')
open(d + '/hdpmi.asm', 'w', encoding='cp437', newline='').write(s.replace('\n', '\r\n'))

# 5. CLIENTS.ASM: forget the learned places when a program starts or ends
s = open(d + '/clients.asm', encoding='cp437', newline='').read().replace('\r\n', '\n')
r('''	inc byte ptr [gbl.cApps]
''', '''	inc byte ptr [gbl.cApps]
	call awe_clear				;AWEGM
''')
r('''	dec byte ptr [gbl.cApps]
''', '''	dec byte ptr [gbl.cApps]
	call awe_clear				;AWEGM
''')
s = s.replace('''_saveclientstate proc''', '''awe_clear proto

_saveclientstate proc''', 1)
open(d + '/clients.asm', 'w', encoding='cp437', newline='').write(s.replace('\n', '\r\n'))

# 6. I31SWT.ASM: back from a real mode callback. DOS/4GW lets the IRQ of the sound card go this
#    way. It takes CS:IP from the frame of the interrupt, but not the flags: it returns the ones
#    from the entry (interrupts off), with only CF and ZF changed. A bug in DOS/4GW, measured:
#    entry 3046, exit 3006, frame 3246. When the IRQ came in the middle of a BIOS call, the BIOS
#    then waited for its clock forever (Doom, "ST_Init", on a real PC). If the frame of that
#    interrupt is still there, its IF counts.
s = open(d + '/i31swt.asm', encoding='cp437', newline='').read().replace('\r\n', '\n')
r('''	mov ss:[edx+0],eax
	mov ss:[edx+4],si
''', '''	cmp ss:[edx+0],eax			;AWEGM
	jnz @F
	test byte ptr ss:[edx+5],2
	jz @F
	or si,200h
@@:
	mov ss:[edx+0],eax
	mov ss:[edx+4],si
''')
open(d + '/i31swt.asm', 'w', encoding='cp437', newline='').write(s.replace('\n', '\r\n'))

# 7. PAGEMGR.ASM, I31MEM.ASM: a game that takes all the memory (Build engine: Blood) left nothing for
#    the page tables that int 31h, ax=800h needs to show the video memory of the graphics card:
#    "DPMI_mapPhysicalToLinear() failed". 32 pages are now kept back: they are not reported as
#    free, and programs do not get them. 32 tables are enough to map 128 MB.
s = open(d + '/pagemgr.asm', encoding='cp437', newline='').read().replace('\r\n', '\n')
r('''	pop ecx
if 0
	test [bEnvFlags],ENVF_NOXMS30	;restrict free mem to 63 MB?
''', '''	pop ecx
	cmp ecx,32					;AWEGM: for page tables
	jae @F
	mov ecx,32
	cmp ecx,eax
	jbe @F
	mov ecx,eax
@@:
if 0
	test [bEnvFlags],ENVF_NOXMS30	;restrict free mem to 63 MB?
''')
r('''pm_CommitRegion proc near public
	mov dl,PTF_PRESENT''', ''';--- AWEGM: the same for memory a program asks for, but leave some for page tables

pm_CommitClient proc near public
	pushad
	call pm_GetNumPhysPages
	sub eax,ecx
	cmp eax,[esp].PUSHADS.rECX
	popad
	jnc pm_CommitRegion
	ret
	align 4
pm_CommitClient endp

pm_CommitRegion proc near public
	mov dl,PTF_PRESENT''')
open(d + '/pagemgr.asm', 'w', encoding='cp437', newline='').write(s.replace('\n', '\r\n'))
s = open(d + '/i31mem.asm', encoding='cp437', newline='').read().replace('\r\n', '\n')
assert s.count('call pm_CommitRegion') == 3
s = s.replace('call pm_CommitRegion', 'call pm_CommitClient')
r('''	include external.inc
''', '''	include external.inc
pm_CommitClient proto near		;AWEGM
''')
open(d + '/i31mem.asm', 'w', encoding='cp437', newline='').write(s.replace('\n', '\r\n'))
