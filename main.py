"""Food Combo — make.fun entry.

Setup: avocado mashed with soy sauce and wasabi, the poor man's
toro — creamy green flesh standing in for fatty tuna. Punchline:
the wasabi sneaks up like a plot twist, turning a dollar snack
into a sushi-bar dare.

    "Avocado mashed with soy sauce and wasabi is poor man's toro: the creamy flesh turns silky, the salt sharpens it, and the wasabi sneaks up like a plot twist."

Three beats: the toro comparison names the trick, the salt/silky
detail argues the flavor logic, and the wasabi plot-twist lands
the wit in the last five words.
"""

TEXT = "Avocado mashed with soy sauce and wasabi is poor man's toro: the creamy flesh turns silky, the salt sharpens it, and the wasabi sneaks up like a plot twist."

# Batas panjang bounty: 1-199 karakter. TEXT dipilih 156 karakter,
# dalam target 120-180, karena tie-break juri memakai bytes:
# lebih pendek lebih baik. Teks ASCII murni, jadi karakter == bytes.
MAX_LEN = 199


def check_len(text, lo=1, hi=MAX_LEN):
    """Pastikan panjang teks dalam batas bounty (1-199 karakter)."""
    assert lo <= len(text) <= hi, f"panjang {len(text)} di luar {lo}-{hi}"
    return len(text)


def save_line(text, path="/output/entry.txt"):
    """Tulis teks ke file tanpa newline tambahan."""
    from pathlib import Path

    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8")
    return p


def main():
    n = check_len(TEXT)
    save_line(TEXT)
    back = open("/output/entry.txt", encoding="utf-8").read()
    assert back == TEXT, "isi file tidak sama persis dengan TEXT"
    print(f"OK: {n} karakter -> /output/entry.txt")


if __name__ == "__main__":
    main()
