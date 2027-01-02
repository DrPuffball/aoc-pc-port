/* Program part of a mod for the Age of Calamity PC port: plugin.dll next to mod.ini (see MODDING.md).
   Plain C, no other header of the port is needed. Build it with any 64-bit Windows compiler:
       gcc -O2 -shared -static-libgcc -o plugin.dll plugin.c
   The port calls aoc_mod_start once, after the game's program is in memory and before any of it runs.

   Places in the game are given as offsets in the program of version 1.4.1 (build id E5F275B5...), the same on every PC.
   They stay the same in newer versions of the port. */
#ifndef AOC_MOD_H
#define AOC_MOD_H
#include <stdint.h>
#include <string.h>

#define AOC_MOD_API 1

/* The state of the game thread that runs: the Switch processor's registers. x[31] is the stack pointer.
   Arguments of a game function: x[0]..x[7] for whole numbers and pointers, q[0]..q[7] for floating point numbers. Result: x[0] or q[0].
   A function must keep x[19]..x[31] and the lower half of q[8]..q[15]. */
typedef union AocVec { uint8_t b[16]; uint16_t h[8]; uint32_t s[4]; uint64_t d[2]; float f[4]; double df[2]; } AocVec;
typedef struct AocCpu {
    uint64_t x[32];
    AocVec q[32];
    uint32_t nzcv[4];
    uint64_t internal[9];       /* the port's own; leave as it is */
} AocCpu;
typedef void (*AocFn)(AocCpu *c);

typedef struct AocPort {
    uint32_t api;               /* AOC_MOD_API of the port; newer ones only add fields at the end */
    uint32_t size;              /* sizeof(AocPort) in the port */
    uint8_t *mem;               /* the game's memory: game address A is mem + A here */
    uint64_t base;              /* game address of offset 0 of the game's program */
    const char *mod_folder;     /* this mod's own folder */
    void (*log)(const char *text);                          /* a line in aocport.log */
    /* Puts `mine` in the place of the game function at offset `at`; every call to it then runs `mine`, on whatever game thread calls.
       Returns the function that was there (call it to run the original), or 0 when no function begins at `at`.
       Only inside aoc_mod_start. */
    AocFn (*hook)(uint32_t at, AocFn mine);
    AocFn (*find)(uint32_t at);                             /* the function at offset `at`, to call it; 0 = none begins there */
    void (*call)(AocCpu *c, uint64_t address);              /* calls a game function by game address (a function pointer read from the game) */
    void (*every_frame)(void (*f)(AocCpu *c));              /* f runs on the game's drawing thread, once for each picture. Only inside aoc_mod_start */
} AocPort;

/* Your mod defines this one. Return 1, or 0 when it can't work (the port goes on without it). */
#ifdef __cplusplus
extern "C"
#endif
__declspec(dllexport) int aoc_mod_start(const AocPort *port);

/* ---- helpers ---- */
/* the game's memory as a value: AOC_AT(port, uint32_t, address) = 5; */
#define AOC_AT(port, type, address) (*(type *)((port)->mem + (uint64_t)(address)))

/* Calls a game function with up to 8 whole-number arguments and gives back x[0]; the caller's registers stay as they were. */
static inline uint64_t aoc_call(AocCpu *c, AocFn fn, int n, const uint64_t *args) {
    AocCpu keep = *c; uint64_t r; int i;
    for (i = 0; i < n && i < 8; i++) c->x[i] = args[i];
    c->x[31] = (c->x[31] - 256) & ~(uint64_t)15;
    fn(c); r = c->x[0];
    memcpy(c->x, keep.x, sizeof keep.x); memcpy(c->q, keep.q, sizeof keep.q); memcpy(c->nzcv, keep.nzcv, sizeof keep.nzcv);
    return r;
}
#endif
