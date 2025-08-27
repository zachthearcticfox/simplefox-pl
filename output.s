
ldi r0 5
str 0x7f r0
ldi r0 0
ldi r0 3
str 0x80 r0
ldi r0 0
ldi r0 5
ldi r1 3
add r2 r0 r1
str 0x81 r2
ldi r0 0
ldi r1 0
ldi r2 0
ld 0x81 r7
hlt