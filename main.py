import os

# One fixed thank-you, written as-is. No randomness, no network, no imports
# beyond the standard library: the same bytes come out on every run.
TEXT = "Thank you. This morning I knelt on the path outside your door with coloured chalk and drew you a sun, round and wide, and one slow wave curling beside it, so your steps home tonight cross something bright. The chalk will fade, but not before your feet find it. Walk over the sun, and let it stay under you a little longer."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
