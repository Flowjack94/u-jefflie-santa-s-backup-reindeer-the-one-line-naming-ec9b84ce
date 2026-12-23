import os

ENTRY = "Gary, Santa's backup reindeer: no glow, no songs, just a headlamp, four spare batteries, and he answers on the first ring."

def main():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as out:
        out.write(ENTRY)

if __name__ == "__main__":
    main()

# Entry line is written exactly as judged.
