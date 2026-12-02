import struct

SIZES = {0: 1, 1: 1, 2: 2, 3: 2, 4: 4, 5: 4, 6: 4, 7: 1, 10: 8, 11: 8, 12: 8}
FMT = {0: "<B", 1: "<b", 2: "<H", 3: "<h", 4: "<I", 5: "<i", 6: "<f", 7: "<?", 10: "<Q", 11: "<q", 12: "<d"}


def read_meta(path, keep_arrays=()):
    out = {}
    with open(path, "rb") as f:
        if f.read(4) != b"GGUF":
            raise ValueError("not a GGUF file: " + path)
        out["gguf.version"] = struct.unpack("<I", f.read(4))[0]
        out["gguf.tensor_count"] = struct.unpack("<Q", f.read(8))[0]
        n_kv = struct.unpack("<Q", f.read(8))[0]

        def rstr():
            n = struct.unpack("<Q", f.read(8))[0]
            return f.read(n).decode("utf8", "replace")

        def rval(t, key):
            if t == 8:
                return rstr()
            if t == 9:
                at = struct.unpack("<I", f.read(4))[0]
                n = struct.unpack("<Q", f.read(8))[0]
                keep = key in keep_arrays
                vals = []
                for _ in range(n):
                    if at == 8:
                        s = rstr()
                        if keep:
                            vals.append(s)
                    elif keep:
                        vals.append(struct.unpack(FMT[at], f.read(SIZES[at]))[0])
                    else:
                        f.seek(SIZES[at], 1)
                return vals if keep else {"array_len": n}
            return struct.unpack(FMT[t], f.read(SIZES[t]))[0]

        for _ in range(n_kv):
            k = rstr()
            t = struct.unpack("<I", f.read(4))[0]
            out[k] = rval(t, k)
    return out


def token_text(path, ids):
    meta = read_meta(path, keep_arrays=("tokenizer.ggml.tokens",))
    toks = meta["tokenizer.ggml.tokens"]
    return {i: toks[i] for i in ids if i is not None and 0 <= i < len(toks)}
