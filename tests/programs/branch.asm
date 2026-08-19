ADDI r1, r0, 4
ADDI r2, r0, 0
loop:
ADDI r2, r2, 1
ADDI r1, r1, -1
BEQ  r1, r0, done
BEQ  r0, r0, loop
done:
ST r2, [r0+0]
HALT
