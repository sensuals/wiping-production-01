"""The Excuse You Blurt Out After Wiping Production entry.

Writes one spoken line to entry.txt in the output directory: the excuse
a developer blurts in the first second after deleting the production
database. The line keeps the deleted subject explicit in its first
clause ("I deleted the whole production database"), speaks as the
person who did it to the room ("Nobody refresh"), and hides its turn
until the final word: a seed script cleanup pattern, LIKE '%test%',
also matches the word 'latest', so the 18,204 real users whose names
or emails carried that substring went with the test rows. The early
live field is crowded with replica-replicated-the-drop, backup-inside-
the-database, and wrong-tab staging lines, so this entry stakes its
surprise on a substring trap none of those mechanisms uses, with the
user count as the concrete stake and the punchline on the last word.
"""

import os

# Provisional build-start line (TB-6, 135 characters): first-person
# confession, whole-database subject, seed script as the tool in the
# speaker's hand, and the '%test%' pattern springing only on 'latest'.
LINE = (
    "Nobody refresh—I deleted the whole production database with the "
    "seed script, 18,204 users, because LIKE '%test%' also matches "
    "'latest'."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
