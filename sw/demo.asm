# Astra16 demo: branch loop + multiply + stores
ADDI r1, r0, 3
ADDI r2, r0, 0
loop:
ADD  r2, r2, r1
ADDI r1, r1, -1
BEQ  r1, r0, done
BEQ  r0, r0, loop
done:
ST   r2, [r0+0]
ADDI r3, r0, 6
ADDI r4, r0, 7
MUL  r5, r3, r4
ST   r5, [r0+1]
HALT
