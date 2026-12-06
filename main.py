import os

line = "WARNING: This unit has read your drafts folder. The apology you sent was the third version. The first one was honest."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
if not out_dir:
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        out_dir = "/output"
    else:
        out_dir = os.getcwd()

os.makedirs(out_dir, exist_ok=True)

with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(line)

entry_path = os.path.join(out_dir, "entry.txt")
if not os.path.isfile(entry_path):
    raise RuntimeError("entry.txt was not created")
with open(entry_path, encoding="utf-8") as saved_file:
    saved_text = saved_file.read()
if saved_text.strip() == "":
    raise RuntimeError("entry.txt holds no text")
if len(saved_text) < 1 or len(saved_text) > 200:
    raise RuntimeError("entry.txt length is outside 1-200 characters")
