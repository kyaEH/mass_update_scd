from pathlib import Path

ROOT = Path(r".")

for scd in ROOT.rglob("*.scd"):
    data = bytearray(scd.read_bytes())

    if len(data) > 0x121 and data[0x121] == 0x09:
        data[0x121] = 0x04
        scd.write_bytes(data)
        print("Patched:", scd)

print("Done")