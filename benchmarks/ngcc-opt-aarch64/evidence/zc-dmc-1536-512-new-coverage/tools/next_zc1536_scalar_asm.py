"""24-lane scalar resident fixed rounds; rho column shifts rename registers."""
from next_zc1536_banked_asm import assembly as banked
from next_zc1536_model import RC


def assembly(symbol):
    result = banked(symbol)
    initial = list(range(3, 18))+list(range(19, 28))
    for rounds in (6, 12):
        name = symbol+f"_{rounds}"
        lines = ["#ifdef __APPLE__", f"#define FIXED _{name}", "#else",
                 f"#define FIXED {name}", "#endif", ".p2align 4", ".globl FIXED", "FIXED:",
                 "    sub sp, sp, #96"]
        for i in range(6):
            lines.append(f"    stp x{19+2*i}, x{20+2*i}, [sp, #{i*16}]")
        for i in range(0, 24, 2):
            lines.append(f"    ldp x{initial[i]}, x{initial[i+1]}, [x0, #{i*8}]")
        rows = [initial[:8], initial[8:16], initial[16:]]
        for rc in RC[12-rounds:]:
            lines += [f"    mov x28, #{rc}", f"    eor x{rows[0][0]}, x{rows[0][0]}, x28"]
            for x in range(8):
                for a, b, c in ((rows[0][x], rows[1][x], rows[2][x]),
                                (rows[1][x], rows[2][x], rows[0][x]),
                                (rows[2][x], rows[0][x], rows[1][x])):
                    lines += [f"    bic x28, x{c}, x{b}", f"    eor x{a}, x{a}, x28"]
            def rho():
                for a in rows[1]:
                    lines.append(f"    ror x{a}, x{a}, #61")
                rows[1] = [rows[1][(x+5) % 8] for x in range(8)]
                rows[2] = [rows[2][(x+3) % 8] for x in range(8)]
            rho()
            lines += [f"    eor x28, x{rows[0][7]}, x{rows[1][7]}",
                      f"    eor x28, x28, x{rows[2][7]}"]
            for x in range(8):
                previous, current = (28, 29) if x % 2 == 0 else (29, 28)
                lines += [
                    f"    eor x{current}, x{rows[0][x]}, x{rows[1][x]}",
                    f"    eor x{current}, x{current}, x{rows[2][x]}",
                    f"    ror x30, x{previous}, #44",
                    f"    eor x30, x30, x{previous}, ror #8"]
                for y in range(3):
                    a = rows[y][x]
                    lines.append(f"    eor x{a}, x{a}, x30")
            rho()
        final = sum(rows, [])
        for i in range(0, 24, 2):
            lines.append(f"    stp x{final[i]}, x{final[i+1]}, [x0, #{i*8}]")
        for i in range(6):
            lines.append(f"    ldp x{19+2*i}, x{20+2*i}, [sp, #{i*16}]")
        lines += ["    add sp, sp, #96", "    ret", "#undef FIXED", ""]
        result += "\n"+"\n".join(lines)
    return result
