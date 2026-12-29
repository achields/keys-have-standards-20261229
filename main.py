"""The keys, locked inside, explain their standards.

Entry for the one-sentence excuse contest: the keys locked
themselves inside on purpose, and they are not sorry.
"""

import os

EXCUSE = (
    "We locked ourselves in, fine, because your coat pocket had a "
    "cough drop stuck to us last time, and we have standards."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w") as f:
        f.write(EXCUSE)
    print("keys, locked in, standards intact: %d chars" % len(EXCUSE))


if __name__ == "__main__":
    main()
