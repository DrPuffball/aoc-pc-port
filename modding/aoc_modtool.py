"""Reads the game files of your own installed port and makes mod files from them. Needs only Python 3.

GAME is the port's game folder (<port install folder>/game/romfs), MOD the romfs folder of your mod.

  aoc_modtool.py list  GAME [ARCHIVE] [TYPE]        every file: id, type, size, archive, place      (0xafbec60c = textures, 0x563bdef1 = models)
  aoc_modtool.py get   GAME ID OUT                  one file, unpacked
  aoc_modtool.py put   GAME MOD ID FILE             FILE takes the place of the game's file ID
  aoc_modtool.py new   GAME MOD ID FILE LIKE        FILE as a new file with the unused id ID, listed as the game's file LIKE is
  aoc_modtool.py tables GAME                        the tables of data/LinkData2.bin: number, size
  aoc_modtool.py table  GAME NUMBER OUT             one table, unpacked
  aoc_modtool.py settable GAME MOD NUMBER FILE      FILE takes the place of table NUMBER
  aoc_modtool.py characters GAME OUT.txt [files_loaded.txt]      every character and model: number, name, its files (half a minute); * = was loaded
  aoc_modtool.py check GAME MODFOLDER               looks for mistakes in a finished mod
  aoc_modtool.py pack  MODFOLDER OUT.zip            ready to share"""
import os, re, struct, sys, zipfile, zlib

LOOSE, ZLIB = 0x10000, 0x100000


class List:
    """asset/NAME.rdb"""
    def __init__(self, path):
        b = open(path, "rb").read()
        if b[:4] != b"_DRK": raise SystemExit(f"{path} is not an archive list")
        o, n = struct.unpack_from("<I4xI", b, 8); self.head = b[:o]; self.e = []
        for _ in range(n):
            o = (o + 3) & ~3; size = struct.unpack_from("<Q", b, o + 8)[0]
            if b[o:o + 4] != b"IDRK": raise SystemExit(f"{path} is damaged at {o:#x}")
            self.e.append(bytearray(b[o:o + size])); o += size

    def save(self, path):
        out = bytearray(self.head); struct.pack_into("<I", out, 16, len(self.e))
        for e in self.e: out += bytes(-len(out) % 4) + e
        write(path, out)


def write(path, data):
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    with open(path, "wb") as f: f.write(data)


def info(e):   # id, type, flags, unpacked size, place
    text, size = struct.unpack_from("<QQ", e, 16); i, t, fl = struct.unpack_from("<III", e, 36)
    return i, t, fl, size, bytes(e[len(e) - text:]).rstrip(b"\0").decode("latin-1") if text else ""


def archives(game): return sorted(f[:-4] for f in os.listdir(os.path.join(game, "asset")) if f.endswith(".rdb"))


def find(game, i):
    for a in archives(game):
        for e in List(os.path.join(game, "asset", a + ".rdb")).e:
            if struct.unpack_from("<I", e, 36)[0] == i: return a, e
    raise SystemExit(f"{i:#x} is in no archive")


def unpack(rec):   # an IDRK record: its header, its content
    size, stored, full = struct.unpack_from("<QQQ", rec, 8); fl = struct.unpack_from("<I", rec, 44)[0]; h, p = rec[:size - stored], rec[size - stored:size]
    if not fl & 0xF00000: return h, p[:full]
    if not fl & ZLIB: raise SystemExit("packed in a way this tool does not know")
    out, o = b"", 0
    while len(out) < full: n = struct.unpack_from("<I", p, o)[0]; out += zlib.decompress(p[o + 4:o + 4 + n]) if n else b""; o += 4 + n
    return h, out


def record(game, i):
    a, e = find(game, i); _, _, fl, _, place = info(e)
    if fl & LOOSE: p, at, n = os.path.join(game, "asset", "data", f"0x{i:08x}.file"), 0, -1
    else:
        m = re.match(r"([0-9a-f]+)@([0-9a-f]+)(?:#([0-9a-f]+)(&[0-9a-f]+)?)?", place)
        if m[4]: raise SystemExit(f"{i:#x} belongs to a DLC archive ({a}.rdb.bin{m[3]}_0 in the DLC's own folder)")
        p, at, n = os.path.join(game, "asset", f"{a}.rdb.bin{m[3] or ''}"), int(m[1], 16), int(m[2], 16)
    with open(p, "rb") as f: f.seek(at); return f.read(n)


def loose(head, raw, i=None):   # a file of its own: the header with its parameters, then the content as it is
    h = bytearray(head); struct.pack_into("<QQQ", h, 8, len(h) + len(raw), len(raw), len(raw)); struct.pack_into("<I", h, 44, 0)
    if i is not None: struct.pack_into("<I", h, 36, i)
    return bytes(h) + raw


def links(folder):
    p = os.path.join(folder, "data"); i = open(os.path.join(p, "LinkInfo2.bin"), "rb").read()
    return [list(struct.unpack_from("<5Q", i, o)) for o in range(0, len(i), 40)], open(os.path.join(p, "LinkData2.bin"), "rb").read()


def table(l, d):
    b = d[l[0]:l[0] + l[2]]
    if not l[3]: return b
    n = struct.unpack_from("<I", b, 4)[0]; sizes = struct.unpack_from(f"<{n}I", b, 12); o = (12 + 4 * n + 127) & ~127; out = b""
    full = struct.unpack_from("<I", b, 8)[0]
    for s in sizes:   # a part that would not get smaller stands there as it is
        out += b[o:o + s] if s == min(65536, full - len(out)) else zlib.decompress(b[o + 4:o + s]); o = (o + s + 127) & ~127
    return out


KINDS = {0x563BDEF1: "model", 0xAFBEC60C: "textures", 0x56D8DEDA: "shader", 0x56EFE45C: "mesh_groups", 0xB340861A: "material_groups", 0x1AB40AE8: "model_links",
         0x8E39AA37: "texture_list", 0x27BC54B7: "rig", 0x5C3E543C: "cloth", 0xE6A3C3BB: "model_extra", 0x6FA91671: "motion", 0x7BCD279F: "sound"}
OBJECTS, TEXLIST, MODEL = 0x20A6A0BB, 0x8E39AA37, 0x563BDEF1


def content(game, known, i, open_files={}):   # like get, for many files
    a, _, place = known[i]; m = re.fullmatch(r"([0-9a-f]+)@([0-9a-f]+)(?:#([0-9a-f]+))?", place)
    if not m: return None if place else unpack(record(game, i))[1]
    p = os.path.join(game, "asset", f"{a}.rdb.bin{m[3] or ''}")
    if p not in open_files: open_files[p] = open(p, "rb")
    open_files[p].seek(int(m[1], 16)); return unpack(open_files[p].read(int(m[2], 16)))[1]


def objects(game, known):   # the game's object lists (KIDSSystemResource): object number -> what it points to
    out = {}
    for i, (a, t, place) in known.items():
        if t != OBJECTS or a != "KIDSSystemResource": continue
        d = content(game, known, i)
        if not d: continue
        o = struct.unpack_from("<I", d, 8)[0]
        while o + 24 <= len(d):
            o = (o + 3) & ~3; size, number, _, n = struct.unpack_from("<4I", d, o + 8)
            if d[o:o + 4] == b"IDOK":   # n properties: type, count, name; then their values
                v, ids = o + 24 + 12 * n, []
                for k in range(n):
                    ty, c, _ = struct.unpack_from("<3I", d, o + 24 + 12 * k)
                    if ty == 5: ids += struct.unpack_from(f"<{c}I", d, v)
                    v += c * {0: 1, 1: 1, 2: 2, 3: 2, 4: 4, 5: 4, 8: 4, 10: 16, 11: 8, 12: 12, 13: 16, 14: 4}[ty]
                out[number] = [x for x in ids if x > 0xFFFF]
            if size < 16: break
            o += size
    return out


def characters(game, out, log=None):
    known = {}
    for a in archives(game):
        for e in List(os.path.join(game, "asset", a + ".rdb")).e: i, t, _, _, place = info(e); known[i] = a, t, place
    obj = objects(game, known); used = {int(l.split()[1], 16) for l in open(log) if re.match(r"\s*[\d.]+\s+0x", l)} if log else set()
    L, D = links(game); names, rows, looks, models = table(L[4052], D), table(L[7510], D), table(L[3556], D), struct.unpack_from("<1200I", table(L[2905], D), 16)
    def name(k):
        if k > 21: return ""   # the names after that are in another order
        p = 16 + 4 * k; p += struct.unpack_from("<I", names, p)[0]; w = [x.strip("_ ") for x in re.split(r"\[.*?\]", re.sub(r"\d_\d_\d_*", "", names[p:names.index(b"\0", p)].decode("utf-8", "replace")))]
        return next((x for x in w if x), "")
    def files(start, inner=None):   # what an object leads to, nearest first; a model's own files come together, under the model
        seen, todo, got, parts = {start}, [start], {}, []
        for x in todo:
            if x in known:
                got.setdefault(known[x][1], []).append(x)
                r = (content(game, known, x) or b"") if known[x][1] == TEXLIST else b""   # pairs: place, object of a texture
                more = struct.unpack(f"<{len(r) // 4}I", r[:len(r) & ~3])[1::2]
            else:
                more = obj.get(x, []); model = [y for y in more if known.get(y, (0, 0))[1] == MODEL]
                if model and x != inner: parts.append((model[0], files(x, x)[0])); continue
            for y in more:
                if y not in seen: seen.add(y); todo.append(y)
        return got, parts
    def show(got, space): return [f"{space}{KINDS[t]:16}" + " ".join(f"0x{i:08x}" for i in got[t]) for t in KINDS if t in got]
    who = {}
    for k in range(1, struct.unpack_from("<I", rows)[0]):   # character -> row of the look table -> up to ten models drawn together, then more it uses
        look = struct.unpack_from("<H", rows, 16 + 100 * k + 18)[0]
        if not 0 < look < 300: continue
        for c, m in enumerate(struct.unpack_from("<30H", looks, 16 + 60 * look)):
            if m and all(k != q for q, _ in who.get(m, [])): who.setdefault(m, []).append((k, f"piece {c + 1}" if c < 10 else "extra"))
    text = ["Character numbers count from 1 here: Link 1, Zelda 2, ... (0 = nobody). A character is made of its pieces, drawn together. Models without a character are clothes, weapons and objects.",
            "The ones further in are weapons and objects its data also names. * = loaded in the run you gave.", ""]; n = 0
    for m, x in enumerate(models):
        if x not in obj: continue
        got, parts = files(x); lit = any(i in used for i, _ in parts); n += 1
        text.append(f"model {m}{' *' if lit else ''}   " + ", ".join(f"character {k} {name(k)}".rstrip() + f" ({c})" for k, c in who.get(m, [])[:12]))
        for k, (_, own) in enumerate(parts): text += show(own, "  " if not k else "      ")
        text += show(got, "  ")
    write(out, "\n".join(text).encode("utf-8")); print(n, "models written")


def check(game, folder):
    bad = 0; rom = os.path.join(folder, "romfs"); known = {}
    def say(t): nonlocal bad; bad += 1; print("PROBLEM:", t)
    for a in archives(game):
        for e in List(os.path.join(game, "asset", a + ".rdb")).e: known[struct.unpack_from("<I", e, 36)[0]] = e
    mine = {}
    for d, _, fs in os.walk(rom):
        for f in fs:
            rel = os.path.relpath(os.path.join(d, f), rom).replace("\\", "/")
            if rel.startswith("asset/") and rel.endswith(".rdb"):
                for e in List(os.path.join(d, f)).e: mine[struct.unpack_from("<I", e, 36)[0]] = e
    for d, _, fs in os.walk(rom):
        for f in fs:
            p = os.path.join(d, f); rel = os.path.relpath(p, rom).replace("\\", "/"); m = re.fullmatch(r"asset/data/0x([0-9a-f]{8})\.file", rel)
            if m:
                i = int(m[1], 16); h = open(p, "rb").read(48)
                if h[:4] != b"IDRK": say(f"{rel} has no IDRK header (make it with put or new)"); continue
                if struct.unpack_from("<Q", h, 8)[0] != os.path.getsize(p): say(f"{rel}: the size in its header is wrong")
                if struct.unpack_from("<I", h, 36)[0] != i: say(f"{rel}: another id stands in its header")
                if i not in known and i not in mine: say(f"{rel}: no archive list has this id (make it with new)")
            elif rel.startswith("asset/data/"): say(f"{rel}: the name must be 0x and eight small hexadecimal digits, .file")
            elif not re.match(r"asset/[^/]+\.rdb|data/Link(Data|Info)2\.bin$|data/LinkData2/\d+\.bin$|movie", rel) and not os.path.exists(os.path.join(game, rel)): say(f"{rel}: the game has no such file")
    if os.path.exists(os.path.join(rom, "data", "LinkInfo2.bin")) != os.path.exists(os.path.join(rom, "data", "LinkData2.bin")): say("LinkInfo2.bin and LinkData2.bin must come together")
    if not os.path.exists(os.path.join(folder, "mod.ini")): say("mod.ini is missing (name = ..., author = ..., version = ..., description = ...)")
    print("no problems found" if not bad else f"{bad} problems")
    return bad


def main(a):
    if not a or a[0] in ("-h", "--help"): print(__doc__); return 0
    c, a = a[0], a[1:]
    if c == "list":
        for n in archives(a[0]) if len(a) < 2 or a[1] == "*" else [a[1]]:
            for e in List(os.path.join(a[0], "asset", n + ".rdb")).e:
                i, t, fl, size, place = info(e)
                if len(a) < 3 or int(a[2], 0) == t: print(f"0x{i:08x} 0x{t:08x} {size:>10} {n} {'asset/data' if fl & LOOSE else place}")
    elif c == "get": write(a[2], unpack(record(a[0], int(a[1], 0)))[1])
    elif c == "put":
        i = int(a[2], 0); write(os.path.join(a[1], "asset", "data", f"0x{i:08x}.file"), loose(unpack(record(a[0], i))[0], open(a[3], "rb").read()))
    elif c == "new":
        i, like = int(a[2], 0), int(a[4], 0); raw = open(a[3], "rb").read(); name, e = find(a[0], like); mine = os.path.join(a[1], "asset", name + ".rdb")
        for n in archives(a[0]):
            if any(struct.unpack_from("<I", x, 36)[0] == i for x in List(os.path.join(a[0], "asset", n + ".rdb")).e): raise SystemExit(f"{i:#x} is used by the game: choose another id")
        l = List(mine if os.path.exists(mine) else os.path.join(a[0], "asset", name + ".rdb")); text = struct.unpack_from("<Q", e, 16)[0]; e = bytearray(e[:len(e) - text])
        struct.pack_into("<QQQ", e, 8, len(e), 0, len(raw)); struct.pack_into("<I", e, 36, i); struct.pack_into("<I", e, 44, LOOSE)
        l.e = [x for x in l.e if struct.unpack_from("<I", x, 36)[0] != i] + [e]; l.save(mine)
        write(os.path.join(a[1], "asset", "data", f"0x{i:08x}.file"), loose(unpack(record(a[0], like))[0], raw, i))
    elif c == "tables":
        for n, l in enumerate(links(a[0])[0]): print(n, l[1])
    elif c == "table": l, d = links(a[0]); write(a[2], table(l[int(a[1])], d))
    elif c == "settable":
        if int(a[2]) >= len(links(a[0])[0]): raise SystemExit("there is no such table")
        write(os.path.join(a[1], "data", "LinkData2", f"{int(a[2])}.bin"), open(a[3], "rb").read())   # the port packs it into its archive
    elif c == "characters": characters(*a[:3])
    elif c == "check": return 1 if check(a[0], a[1]) else 0
    elif c == "pack":
        name = os.path.basename(os.path.abspath(a[0]))
        with zipfile.ZipFile(a[1], "w", zipfile.ZIP_DEFLATED) as z:
            for d, _, fs in os.walk(a[0]):
                for f in fs: z.write(os.path.join(d, f), name + "/" + os.path.relpath(os.path.join(d, f), a[0]))
    else: print(__doc__); return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
