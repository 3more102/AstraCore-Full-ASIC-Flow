# AstraCore architecture

AstraCore is a compact 16-bit educational processor used as a credible ASIC-flow vehicle.

- 8 × 16-bit integer registers (`r0` hard-wired to zero)
- 16-bit program counter
- Single-cycle architectural execution model
- External instruction and data-memory interfaces
- Memory-mapped GPIO, timer and UART-TX in `astra_chip`
- Integer ALU, multiply, shifts, load/store, branch, jump-and-link, halt

## ISA

| Opcode | Instruction | Semantics |
|---|---|---|
| 0x0 | NOP | no operation |
| 0x1 | ADD rd,rs1,rs2 | rd=rs1+rs2 |
| 0x2 | SUB | rd=rs1-rs2 |
| 0x3 | AND | bitwise AND |
| 0x4 | OR | bitwise OR |
| 0x5 | XOR | bitwise XOR |
| 0x6 | ADDI rd,rs1,imm6 | signed immediate add |
| 0x7 | LD rd,[rs1+imm6] | load word |
| 0x8 | ST rs,[base+imm6] | store word |
| 0x9 | BEQ rs1,rs2,imm6 | PC-relative branch |
| 0xA | JAL rd,imm9 | link and PC-relative jump |
| 0xB | LUI rd,imm9 | upper-immediate load |
| 0xC | MUL | low 16 bits of product |
| 0xD | SHL | logical left shift |
| 0xE | SHR | logical right shift |
| 0xF | HALT | stop architectural execution |
