"""The Excuse You Blurt Out After Wiping Production entry.

Writes one spoken line to entry.txt in the output directory: the excuse
a developer blurts in the first second after deleting the production
database. The locked v1 line opens by speaking to the room ("Nobody
panic"), confesses the whole subject in its first clause ("I wiped the
production database"), and then gives the room a disaster that is
still moving: one tenant row was deleted, the foreign-key cascade ate
812,000 invoices, and payroll is next, so the speaker ends by begging
somebody to kill the cascade before salaries go with it. The turn is
the deadline: the damage already done is counted in invoices, and the
damage still coming is named in the one table everyone in the room
feels, payroll. The live field is crowded with replica-replicated-
the-drop, backup-inside-the-database, and wrong-tab staging lines,
and its strongest lines pair a concrete first-person scene with a
number, a stake that is still alive, and an action the room can still
take; this entry answers that bar in the cascade lane, which held
only three rival texts in the first 551, none of them naming payroll
or an invoice count, with the plea to kill the cascade landing on
the final words of the line.
"""

import os

# Locked v1 line (N7, 140 characters): room blurt first, whole
# production database wiped by one tenant row, 812,000 invoices
# already eaten, and payroll is the cascade's next table, so the
# speaker ends by begging the room to kill it before salaries go.
LINE = (
    "Nobody panic—I wiped the production database deleting one tenant "
    "row; the cascade ate 812,000 invoices and payroll is "
    "next—somebody kill it."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
