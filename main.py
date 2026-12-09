"""First $1,000 Playbook v2: missed-call text-back for home services."""

import os

ENTRY = (
    "List 150 plumbers/HVAC firms, 4+ stars, 200+ reviews, no online booking. "
    "Your agent checks reviews for 'never called back' complaints, drafts a note naming one. "
    "Demo: call your free-trial number, ring out, get an instant text + booking link. "
    "Offer: '$250 setup plus month one, live same afternoon on a no-code text-back tool, "
    "no wiring: missed calls get that text in 10 seconds; the agent chats to qualify the job "
    "(what broke, where, urgency), books it, chases quotes, asks for a review after. "
    "One saved $300+ job pays for it.' "
    "Send 50/day Days 1-3, follow up once; expect ~20 replies, 10 calls, 5 yeses, rest silence. "
    "5 x $250 = $1,250, minus ~$37 card fees, ~$60 numbers/texts bought only after payment "
    "= ~$1,153 by Day 7, paid by card link before setup. "
    "Days 4-7 the agent loads services/area/hours; you test each number. Start $0. "
    "If only 3 close, ~$690: outreach never stops, need 5 of 150."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 900, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
