# AstraCore 16-bit ISA

AstraCore uses fixed-width 16-bit instructions and eight architectural registers (`r0`-`r7`). `r0` is hardwired to zero. Arithmetic wraps modulo 2^16.

## Instruction formats

### R-type

```text
15          12 11       9 8        6 5        3 2      0
+-------------+-----------+----------+----------+--------+
|   opcode    |    rd     |   rs1    |   rs2    |  000   |
+-------------+-----------+----------+----------+--------+
```

Used by `ADD SUB AND OR XOR MUL SHL SHR`.

### I6-type

```text
15          12 11       9 8        6 5                  0
+-------------+-----------+----------+--------------------+
|   opcode    |    rd     |   rs1    | signed imm6        |
+-------------+-----------+----------+--------------------+
```

Used by `ADDI LD ST BEQ`. For `ST`, the `rd` field is the source register. For `BEQ`, the `rd` and `rs1` fields are the two compare operands.

### I9-type

```text
15          12 11       9 8                               0
+-------------+-----------+---------------------------------+
|   opcode    |    rd     | signed imm9 / unsigned LUI imm |
+-------------+-----------+---------------------------------+
```

Used by `JAL` and `LUI`.

## Opcode map

| Opcode | Mnemonic | Operation |
|---:|---|---|
| `0x0` | NOP | no operation |
| `0x1` | ADD | `rd = rs1 + rs2` |
| `0x2` | SUB | `rd = rs1 - rs2` |
| `0x3` | AND | `rd = rs1 & rs2` |
| `0x4` | OR | `rd = rs1 | rs2` |
| `0x5` | XOR | `rd = rs1 ^ rs2` |
| `0x6` | ADDI | `rd = rs1 + sext(imm6)` |
| `0x7` | LD | `rd = MEM[rs1 + sext(imm6)]` |
| `0x8` | ST | `MEM[rs1 + sext(imm6)] = rd` |
| `0x9` | BEQ | branch if `rd == rs1` |
| `0xA` | JAL | `rd = PC+1`; PC-relative jump by signed imm9 |
| `0xB` | LUI | `rd = imm9 << 7` |
| `0xC` | MUL | low 16 bits of `rs1 * rs2` |
| `0xD` | SHL | `rd = rs1 << rs2[3:0]` |
| `0xE` | SHR | logical `rd = rs1 >> rs2[3:0]` |
| `0xF` | HALT | stop architectural execution |

## Addressing and branch semantics

- Instruction addresses are 16-bit word addresses.
- Data accesses are 16-bit word accesses at the core interface.
- `LD`/`ST` use `rs1 + signed imm6`.
- `BEQ` and `JAL` offsets are relative to the instruction after the branch/jump: `target = PC + 1 + offset`.
- The reference test memory is 256 words and therefore aliases the low 8 address bits; that is a verification harness property, not an ISA requirement.

## Memory-mapped peripherals in `astra_chip`

| Address | Register | Access |
|---:|---|---|
| `0xFFF0` | GPIO[7:0] | R/W |
| `0xFFF1` | timer[15:0] | R |
| `0xFFF2` | timer[31:16] | R |
| `0xFFF3` | UART TX data | W |
| `0xFFF4` | UART busy status bit 0 | R |

## Assembly examples

```asm
ADDI r1, r0, 7
ADDI r2, r0, 6
MUL  r3, r1, r2
ST   r3, [r0+1]
BEQ  r1, r2, equal
JAL  r7, subroutine
HALT
```
