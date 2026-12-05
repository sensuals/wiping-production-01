"""The Excuse You Blurt Out After Wiping Production entry.

Writes one spoken line to entry.txt in the output directory: the excuse
a developer blurts in the first second after deleting the production
database. The locked v1 line opens by speaking to the room ("Nobody
panic"), confesses the whole subject in its first clause ("I wiped the
production database"), and then lets the damage keep moving while the
speaker talks: one tenant row was deleted, the foreign-key cascade ate
812,000 invoices, and it is chewing the audit log right now, so the
evidence of the wipe is disappearing in front of everyone. That live
second consequence is the turn: the room is not hearing about a
finished accident, it is watching the cascade eat the receipts. The
early live field is crowded with replica-replicated-the-drop, backup-
inside-the-database, and wrong-tab staging lines, and its strongest
lines pair a concrete first-person scene with a number and a stake
that is still alive; the cascade lane was empty in the first 58 rival
texts, so this entry stakes its surprise on a tenant cascade with a
specific invoice count and a final image, the audit log being chewed,
that lands on the last words of the line.
"""

import os

# Locked v1 line (G F2plus, 132 characters): room blurt first, whole
# production database wiped by one tenant row, then the cascade keeps
# moving in front of the room: 812,000 invoices already eaten and the
# audit log being chewed now, so the evidence is disappearing too.
LINE = (
    "Nobody panic—I wiped the production database deleting one tenant "
    "row; the cascade ate 812,000 invoices and is chewing the audit "
    "log."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
