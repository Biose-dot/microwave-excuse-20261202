import os

# Pemenang turnamen internal (95 karakter, gate 1-280):
# detail "90-second spin class" mengubah microwave jadi kelas kebugaran,
# ditutup twist "cardio doesn't cook" — mie-nya ikut kelas tapi tetap dingin.
ENTRY = "I gave your noodles a 90-second spin class and they left cold \u2014 apparently cardio doesn't cook."

def main():
    # Penulisan entry.txt: direktori diambil dari MAKEFUN_OUTPUT_DIR
    # (default "/output"); gate karakter bounty 1-280 — ENTRY 95 karakter,
    # jadi lolos tanpa pemotongan.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
