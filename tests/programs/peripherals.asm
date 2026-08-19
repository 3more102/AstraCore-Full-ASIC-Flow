# Build MMIO base 0xFFF0: 0xFF80 + 31 + 31 + 31 + 19 = 0xFFF0
LUI  r1, 511
ADDI r1, r1, 31
ADDI r1, r1, 31
ADDI r1, r1, 31
ADDI r1, r1, 19

# r2 = 42
ADDI r2, r0, 21
ADDI r2, r2, 21

# GPIO write
ST   r2, [r1+0]

# Read timer low and expose it through external data memory word 10
LD   r4, [r1+1]
ST   r4, [r0+10]

# UART TX write at 0xFFF3
ADDI r3, r1, 3
ST   r2, [r3+0]
HALT
