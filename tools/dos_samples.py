"""K44: the DOS game's sample set of the fixed game (docs/study-2026-11-29-dos-sounds.md; the user chose every sound by
ear on 30 Nov 2026).

The DOS game loads its samples once (1000:9448) into an EMS handle of 21 pages: for sample k the name pointer at
DS:8721 + 2k and the place (page, offset) at DS:865D + 4k; the loader reads each file and copies it to its running
offset, starting the next page (offset 0) when the table's page changes; the player (1000:9503) copies the sample's
16 KB page to [88F7h]:C000 and plays from C01A + offset (the VOC data block), so a file must end inside its page.
The table, the pointers and the names are one block, DS:865D-88F4 (664 bytes). Here the fixed copies get short names
(S00-S63: the 49 originals as before, their numbers kept, then the new ones), which leaves room for 64 samples in the
same block (66 at most); the original game keeps its files and names.

The new samples:
* own synthesis or CC0 recordings: 8-bit WAV files in sounds/dos (credits in sounds/SOURCES.md);
* made at Setup from the game's own samples (never shipped): two of the Guardian's death screams (the Amiga's
  programs 66+67 and 68+69 mixed, rendered from FEMSCR by tools/make_amiga_audio.py) and the mudmen's scare voice
  (CHEAP1B 40 % higher, its level flattened and repeated as an even loop). These need numpy.
MUD2's fixed copy is scaled to 40 % (the mudmen's bubbles, id 80).

Usage: python -I tools/dos_samples.py <game dir> <output dir>   (writes <output dir>/SAMPLES/S00-S63)"""
import os, sys, struct, wave
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import make_voc_rates as V

ORIGINALS = list(V.RATES)                        # the game's 49 samples, in its order (DS:8721)
ORIGINAL_SIZES = [6202, 3926, 6666, 7810, 5800, 8220, 9120, 8590, 7518, 5552, 9788, 9788, 2584, 8508, 5482, 4214, 2776,
                  3770, 5652, 1126, 1602, 1856, 2614, 5894, 8264, 8770, 4666, 5134, 6424, 3012, 2994, 3752, 4090, 5286,
                  11334, 10014, 6706, 5328, 5496, 6358, 6762, 7072, 2960, 3968, 3764, 2274, 2070, 3118, 2576]
# the game's own table (DS:865D): hand-made, stretch (45) starts a page though page 19 had room for it
ORIGINAL_TABLE = [(0, 0), (0, 6202), (1, 0), (1, 6666), (2, 0), (2, 5800), (3, 0), (4, 0), (4, 8590), (5, 0), (5, 5552),
                  (6, 0), (6, 9788), (7, 0), (7, 8508), (8, 0), (8, 4214), (8, 6990), (9, 0), (9, 5652), (9, 6778),
                  (9, 8380), (9, 10236), (10, 0), (10, 5894), (11, 0), (11, 8770), (12, 0), (12, 5134), (12, 11558),
                  (13, 0), (13, 2994), (13, 6746), (13, 10836), (14, 0), (15, 0), (16, 0), (16, 6706), (17, 0),
                  (17, 5496), (18, 0), (18, 6762), (19, 0), (19, 2960), (19, 6928), (20, 0), (20, 2274), (20, 4344),
                  (20, 7462)]
ORIGINAL_PAGES = 21
BLOCK, BLOCK_END = 0x865d, 0x88f5                # DS: the page table, the name pointers and the names
NAME_TABLE = 0x8721                              # the game's pointers
PAGE = 16384
MUD2_LEVEL = 0.4                                 # the user's choice (30 Nov 2026): the bubbles at 40 %

# The new samples, in load order (packed into pages 20-28): (name, the sound ids that play it, source). Source
# 'file': sounds/dos/<name>.wav; 'guardian': the Amiga's two programs mixed (rate); 'scare': CHEAP1B's loop;
# 'with': sounds/dos/<name>.wav with another file mixed in (its name, its start in seconds, its level)
NEW = [('guardian_sparks', (78,), 'file'),       # round 1's synthesis C at 9,000 Hz
       ('door_creak', (107,), 'file'),           # "wooden door creak6", Alpaca_Audio, CC0
       ('rope_stretch', (106,), 'file'),         # "Stretch - Short", NearTheAtmoshphere, CC0
       ('menu_click', (156,), 'file'),           # Rebuilt's substitute click (D65), CC0
       ('dragon_growl', (28,), 'file'),          # a pig's growling grunt at 0.7 speed, TheKingOfGeeks360, CC0
       ('troll_club', (135,), 'file'),           # synthesis
       ('hoof', (146,), 'file'),                 # synthesis
       ('guardian_death_2', (66,), ('guardian', (66, 67), 13185)),
       ('guardian_death_3', (68,), ('guardian', (68, 69), 11084)),
       ('trogg_bang', (55,), 'file'),            # synthesis
       ('long_scream', (74,), 'file'),           # "Girl Screaming_01", tomattka, CC0, with three echoes (75-77)
       ('scare_voice', (152,), ('scare', 11025)),
       ('wind', (62,), 'file'),                  # Rebuilt's substitute wind (synthesis), cut to the page
       ('mine', (171,), ('with', 'crush', 0.06, 0.8)),   # "crunchy-explosion1.wav", DeltaCode, CC0, with the crush
       ('crush', (173,), 'file')]                # "Gore Impact - LOT OF HEART", magnuswaker, CC0: a knight crushed
COUNT = len(ORIGINALS) + len(NEW)
SOUNDS_DOS = os.path.join(os.path.dirname(HERE), 'sounds', 'dos')
# the sizes of the made samples (VOC files): fixed by their recipes, checked when they are made
MADE_SIZES = {'guardian_death_2': 5751 + 33, 'guardian_death_3': 5499 + 33, 'scare_voice': 16342 + 33}

def short(k):
    return f'S{k:02d}'

def number(name):
    """A sample's number (its K35 table value) by its name: an original's file name or a new one's name."""
    return ORIGINALS.index(name) if name in ORIGINALS else len(ORIGINALS) + [n for n, _, _ in NEW].index(name)

FILES = [f'SAMPLES/{short(k)}' for k in range(COUNT)] + ['DISKA/CAMEL4']   # what Setup writes into _fixes/fixed

def time_constant(rate):
    return min(212, round(256 - 1_000_000 / rate))

def voc(pcm, rate):
    """8-bit unsigned samples -> a Creative VOC file with one data block (26-byte header, as the game's)."""
    body = bytes([time_constant(rate), 0]) + bytes(pcm)
    return (b'Creative Voice File\x1a' + struct.pack('<HHH', 26, 0x010a, 0x1129) + bytes([1])
            + struct.pack('<I', len(body))[:3] + body + b'\0')

def read_wav8(path):
    with wave.open(path) as w:
        if w.getsampwidth() != 1 or w.getnchannels() != 1:
            raise ValueError(f'{path}: not 8-bit mono')
        return w.readframes(w.getnframes()), w.getframerate()

# the VOC files' sizes of NEW (the data + 33): fixed here, so that the tables (patches.py) need no files; make() and
# tests/test_dos_samples.py check them against the files
NEW_SIZES = [10396, 8853, 6640, 351, 8320, 5147, 2568, 5784, 5532, 4663, 16375, 16375, 16375, 15667, 11779]

def new_sizes():
    return list(NEW_SIZES)

def file_sizes():
    """The sizes NEW's files and recipes give (for the check)."""
    return [len(read_wav8(os.path.join(SOUNDS_DOS, name + '.wav'))[0]) + 33 if src == 'file' or src[0] == 'with'
            else MADE_SIZES[name] for name, _, src in NEW]

def mixed(pcm, rate, other, start, level):
    """8-bit unsigned pcm at rate with the file other (8-bit, its own rate: resampled) mixed in from start seconds at
    level, scaled back to full scale; the length stays pcm's (other must end inside it). No numpy."""
    o, orate = read_wav8(os.path.join(SOUNDS_DOS, other + '.wav'))
    n = int((len(o) - 1) * rate / orate) + 1
    at = round(start * rate)
    if at + n > len(pcm): raise ValueError(f'{other} does not end inside the sample')
    x = [b - 128 for b in pcm]
    for i in range(n):
        t = i * orate / rate; k = int(t); f = t - k
        x[at + i] += level * ((o[k] - 128) * (1 - f) + ((o[k + 1] - 128) * f if k + 1 < len(o) else 0))
    peak = max(abs(v) for v in x) or 1
    return bytes(max(0, min(255, round(128 + v * 127 / peak))) for v in x)

def layout(sizes):
    """(page, offset) of each file packed in order, a new page when the next does not fit; and the pages used."""
    page, off, out = 0, 0, []
    for s in sizes:
        if s > PAGE: raise ValueError('a sample longer than a page')
        if off + s > PAGE: page, off = page + 1, 0
        out.append((page, off)); off += s
    return out, page + 1

def block(table, names):
    """The bytes of DS:865D-88F4: the page table, the name pointers, the names (zero ends), zeros to the end."""
    n = len(table)
    pointers_at = BLOCK + 4 * n
    names_at = pointers_at + 2 * n
    out, pointers, text = bytearray(), bytearray(), bytearray()
    for page, off in table: out += struct.pack('<HH', page, off)
    for name in names:
        pointers += struct.pack('<H', names_at + len(text)); text += name.lower().encode() + b'\0'
    data = bytes(out + pointers + text)
    if len(data) > BLOCK_END - BLOCK: raise ValueError('the sample tables do not fit DS:865D-88F4')
    return data + bytes(BLOCK_END - BLOCK - len(data)), pointers_at

def old_block():
    data, pointers_at = block(ORIGINAL_TABLE, ORIGINALS)   # the game's: the same layout, its pointers at 8721
    if pointers_at != NAME_TABLE: raise ValueError("the game's table is not as this tool knows it")
    return data

def new_block():
    """(block bytes, the name pointers' address, EMS pages) of the fixed set."""
    table, pages = layout(ORIGINAL_SIZES + new_sizes())
    data, pointers_at = block(table, [short(k) for k in range(COUNT)])
    return data, pointers_at, pages

# --- making the samples (Setup; the derived ones need numpy) ---------------------------------------------------------

def _np():
    import numpy as np
    return np

def resample(x, rate_in, rate_out):
    np = _np()
    n = int(len(x) * rate_out / rate_in)
    return np.interp(np.arange(n) * rate_in / rate_out, np.arange(len(x)), x) if n else x

MAX_BYTES = PAGE - 26 - 16                      # the candidates' limit (research/dos-sounds-2026-11-29/candidates.py)

def to_dos(x, rate, fade=0.01):
    """floats -> unsigned 8-bit bytes, full scale, cut to MAX_BYTES with a short fade at the end."""
    np = _np()
    x = np.asarray(x, dtype=np.float64)
    live = np.flatnonzero(np.abs(x) > np.abs(x).max() * 0.004)
    x = x[:live[-1] + 1] if len(live) else x
    x = x[:MAX_BYTES].copy()
    k = min(len(x), max(1, int(fade * rate)))
    x[-k:] *= np.linspace(1, 0, k)
    x = x / max(np.abs(x).max(), 1e-9)
    return bytes(np.clip(np.round(128 + x * 127), 0, 255).astype(np.uint8))

def floats(b):
    np = _np()
    return (np.frombuffer(b, dtype=np.uint8).astype(np.float64) - 128) / 128

def guardian(game, programs, rate):
    """The Amiga's two programs played together with the DOS samples (FEMSCR), mono, at rate."""
    np = _np()
    import make_amiga_audio as A
    sources, progs = A.read_table()
    inst = A.dos_instruments(sources, os.path.join(game, 'SAMPLES'), os.path.join(os.path.dirname(HERE), 'sounds'))
    chans = [(A.Replay(progs[p][0], progs[p][1], inst), A.Paula(), k) for k, p in enumerate(programs)]
    l, r, _ = A.mix(chans, 10.0, 1)
    return to_dos(resample(A.amiga_filter(np.asarray(l) + np.asarray(r)), 44100, rate), rate)

def _even(x, rate, win=0.02):
    np = _np()
    m = int(win * rate)
    c = np.concatenate(([0.0], np.cumsum(x * x)))
    e = np.sqrt(np.maximum((c[m:] - c[:-m]) / m, 1e-12))
    e = np.concatenate((np.full(m // 2, e[0]), e, np.full(len(x) - len(e) - m // 2, e[-1])))
    return x / np.maximum(e, e.max() * 0.05) * np.sqrt((x * x).mean())

def _loop_fill(body, n, k, head):
    np = _np()
    t = np.linspace(0, np.pi / 2, k)
    fin, fout = np.sin(t), np.cos(t)
    out = np.array(head, dtype=np.float64)
    out[-k:] = out[-k:] * fout + body[:k] * fin
    out = np.concatenate((out, body[k:]))
    while len(out) < n:
        out[-k:] = out[-k:] * fout + body[:k] * fin
        out = np.concatenate((out, body[k:]))
    return out[:n]

def scare(game, rate, cheap_rate=22727):
    """CHEAP1B 40 % higher (about the Amiga's 31,388 Hz), its quiet start once, then the rest with its level
    flattened, repeated with 30 ms crossfades to fill the page (DOS plays a sample once; the Amiga loops it)."""
    import make_substitute_sounds as S
    pcm, _ = _voc_pcm(open(os.path.join(game, 'SAMPLES', 'CHEAP1B'), 'rb').read())
    one = resample(floats(pcm), cheap_rate * 1.4, 44100)
    one = resample(S.band(one, 44100, hi=0.45 * rate), 44100, rate)
    cut = int(len(one) * 0.16)
    body = _even(one[cut:], rate); k = int(0.03 * rate)
    np = _np()
    return to_dos(_loop_fill(body, MAX_BYTES, k, np.concatenate((one[:cut], body[:k]))), rate)

def _voc_pcm(data):
    i, pcm, rate = struct.unpack('<H', data[20:22])[0], bytearray(), 11025
    while i < len(data) and data[i] != 0:
        kind, n = data[i], data[i + 1] | data[i + 2] << 8 | data[i + 3] << 16
        b = data[i + 4:i + 4 + n]
        if kind == 1: rate = 1000000 // (256 - b[0]); pcm += b[2:]
        elif kind == 2: pcm += b
        i += 4 + n
    return bytes(pcm), rate

def scaled(voc_data, level):
    """A VOC file with its samples scaled about the middle (128)."""
    out = bytearray(voc_data)
    at = struct.unpack('<H', voc_data[20:22])[0]
    n = voc_data[at + 1] | voc_data[at + 2] << 8 | voc_data[at + 3] << 16
    for i in range(at + 6, at + 4 + n):
        out[i] = max(0, min(255, round(128 + (voc_data[i] - 128) * level)))
    return bytes(out)

def make(game):
    """-> [(file name, bytes)] of the fixed set, from the game's (GOG) files in <game>/SAMPLES."""
    out = []
    for k, name in enumerate(ORIGINALS):
        data = V.fix_rate(open(os.path.join(game, 'SAMPLES', name), 'rb').read(), name)
        if name == 'MUD2': data = scaled(data, MUD2_LEVEL)
        out.append((short(k), data))
    for k, (name, _, src) in enumerate(NEW):
        if src == 'file':
            pcm, rate = read_wav8(os.path.join(SOUNDS_DOS, name + '.wav'))
        elif src[0] == 'with':
            pcm, rate = read_wav8(os.path.join(SOUNDS_DOS, name + '.wav'))
            pcm = mixed(pcm, rate, *src[1:])
        elif src[0] == 'guardian':
            rate = src[2]; pcm = guardian(game, src[1], rate)
        else:
            rate = src[1]; pcm = scare(game, rate)
        data = voc(pcm, rate)
        if name in MADE_SIZES and len(data) != MADE_SIZES[name]:
            raise ValueError(f'{name}: {len(data)} bytes, not the {MADE_SIZES[name]} the tables were made for')
        out.append((short(len(ORIGINALS) + k), data))
    sizes = [len(d) for _, d in out]
    if sizes != ORIGINAL_SIZES + new_sizes():
        raise ValueError('the samples are not the sizes the tables were made for')
    return out

def make_all(game):
    """-> [(path, bytes)] of every fixed sound file (FILES): the samples and K10's DISKA/CAMEL4."""
    camel = V.fix_rate(open(os.path.join(game, 'DISKA', 'CAMEL4'), 'rb').read(), 'CAMEL4')
    return [('SAMPLES/' + name, data) for name, data in make(game)] + [('DISKA/CAMEL4', camel)]

def main(game, out):
    for path, data in make_all(game):
        os.makedirs(os.path.dirname(os.path.join(out, path)), exist_ok=True)
        open(os.path.join(out, path), 'wb').write(data)
    table, pages = layout(ORIGINAL_SIZES + new_sizes())
    print(f'{COUNT} samples in {pages} EMS pages')

if __name__ == '__main__':
    main(*sys.argv[1:3])
