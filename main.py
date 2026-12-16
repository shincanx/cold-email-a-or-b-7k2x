import os

ENTRY = """SUBJECTS (pick one): [Pain] at [Company]: A or B? / [Trigger], then [pain]? / Quick diagnosis, [Name] / Who owns [workflow]?
Hi [Name] — noticed [Company] [trigger: hiring, launching, opening X]. Right after that, [workflow] usually breaks one of two ways: A) [cause: handoffs pile up and deals stall] or B) [cause: approvals wait on one person]. Which sounds closer?
[Product] fixes the one you pick by [plain mechanism], so [team] gets [measurable result] — [similar customer] [proof number] in [timeframe].
Reply "A" or "B" and I will send the matching 3-line fix for [Company]. No call, no deck.
— [Your name]
FOLLOW-UP (3 days): [Name], my money's on B — it usually is after [trigger]. Reply "A" if I've got it backwards, "B" for the fix, or "neither" and I'll close the loop."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
