/* Example plug-in: counts the game's memory requests, calls a game function and reports every 600 pictures (see aocport.log).
   gcc -O2 -shared -static-libgcc -I<folder with aoc_mod.h> -o plugin.dll plugin.c */
#include "aoc_mod.h"
#include <stdio.h>

static const AocPort *P;
static AocFn game_malloc, game_free;
static volatile long requests;

static void my_malloc(AocCpu *c) {          /* x0 = size */
    __sync_fetch_and_add(&requests, 1);     /* any game thread can get here */
    game_malloc(c);                         /* the original; its result is in x0 */
}

static void frame(AocCpu *c) {
    static int n;
    char line[160];
    uint64_t size = 64, block;
    if (++n % 600) return;
    block = aoc_call(c, game_malloc, 1, &size);          /* a call of our own */
    if (!block) return;
    AOC_AT(P, uint32_t, block) = 0x12345678;             /* game memory */
    snprintf(line, sizeof line, "example: picture %d, %ld memory requests so far, a block at %llx holds %x", n, requests,
             (unsigned long long)block, AOC_AT(P, uint32_t, block));
    P->log(line);
    aoc_call(c, game_free, 1, &block);
}

__declspec(dllexport) int aoc_mod_start(const AocPort *port) {
    P = port;
    if (port->api < 1) return 0;
    game_free = port->find(0x3860);
    game_malloc = port->hook(0x3810, my_malloc);
    if (!game_malloc || !game_free) return 0;
    port->every_frame(frame);
    return 1;
}
