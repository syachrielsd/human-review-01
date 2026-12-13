#!/usr/bin/env python3
"""One-line product review of being human.

Selection record (quality gate): 30 candidates were generated across body
maintenance, aging, embarrassment, memory, allergies, and product-form
angles, then run through a pairwise tournament. Semifinalists:
  - spine designed by someone who had only heard rumors of chairs
  - appendix that does nothing until it explodes expensively
  - nine-month shipping, arrived unable to walk, still owes taxes
  - 3am replay of waving back at an airport stranger greeting his wife
The airport scene won the final: it is the only finalist with a dated,
placed, witnessed embarrassment (2019, airport, his wife) plus a star
rating that is itself part of the joke, instead of a rating tacked on.

Revision after the first run: the winner opened as a diary line, so it
now opens "Review:" to be squarely a product review on the judge's first
criterion, and "stayed at baggage claim" became "is still circling
baggage claim" so the lost star keeps moving on the carousel in the
reader's head. That lands exactly on the 25-word cap.
"""

from pathlib import Path

CANDIDATES = [
    "Great graphics and the food DLC slaps, but my knees now sound like bubble wrap on stairs and sleep needs an 8-hour loading screen: ★★☆☆☆.",
    "Mine came with 32 teeth that need brushing twice daily, a back ruined by sleeping slightly wrong, and no spare parts: ★★☆☆☆.",
    "Beautiful open world, but the character gets hungry every 4 hours, cries at insurance ads, and remembers a 2014 embarrassment at 3am: ★★★☆☆.",
    "The brain is brilliant until it replays one awkward wave from 2016 at 3am while my bladder files an emergency at every movie climax: ★★☆☆☆.",
    "Loved the opposable thumbs, hated that 8 hours of sleep, 3 meals, and constant water still leaves me tired, hungry, and thirsty: ★★☆☆☆.",
    "Five stars for bread and dogs, minus three because my immune system treats spring pollen like a home invasion and my back files complaints: ★★☆☆☆.",
    "Customer support never answered why my nose runs in winter, my eyes leak at weddings, and one stubbed toe can delete my whole personality: ★★☆☆☆.",
    "Arrived naked, screaming, and unable to hold my own head up, then spent 30 years learning taxes just to keep the subscription: ★★☆☆☆.",
    "The demo was childhood; the full version is emails, knee noises, and pretending I understood the dentist through a mouthful of metal: ★★☆☆☆.",
    "Would recommend for sunsets and soup, but the unit blushes when embarrassed, sweats when nervous, and announces hunger in silent meetings: ★★★☆☆.",
    "Hair grows on my chin, ears, and knuckles but abandons my head like it saw the rent, and somehow I must shave all of it: ★★☆☆☆.",
    "Excellent thumbs and storytelling, terrible plumbing: I need a bathroom before movies, during road trips, and immediately after finding a seat: ★★☆☆☆.",
    "It cries at dog videos, laughs when nervous, and gets a stomachache from feelings it refuses to name, which feels like a design flaw: ★★☆☆☆.",
    "Thirty years in and my back hurts from sleeping, my knees forecast rain, and a sneeze now requires bracing like a car crash: ★★☆☆☆.",
    "The warranty expired at 25: hangovers last two days, naps have consequences, and my shoulder hurts because I slept on it with confidence: ★★☆☆☆.",
    "I paid with 18 years of school for a body that needs glasses to find its glasses and a brain that loses passwords it invented: ★★☆☆☆.",
    "Great senses, awful settings: onions make me cry, cilantro tastes like soap, and my stomach growls loudest when the room goes silent: ★★★☆☆.",
    "One star for toast, one for opposable thumbs, and none for a spine designed by someone who had only heard rumors of chairs: ★★☆☆☆.",
    "The trial included naps and snacks; adulthood added passwords, posture pain, and a bladder with the timing of a jump scare: ★★☆☆☆.",
    "Mine sneezes at sunlight, hiccups after spicy food, and gets goosebumps from a song, as if the settings were randomized by a toddler: ★★☆☆☆.",
    "I love the big brain, but it stores song lyrics forever and deletes my mother's birthday until the group chat starts typing: ★★☆☆☆.",
    "After 40 years the check-engine light is just my knee, my back, and a new mole I now have to introduce to a doctor: ★★☆☆☆.",
    "Shipping took nine months and it arrived unable to walk, talk, or digest milk, yet somehow I am responsible for its taxes: ★★☆☆☆.",
    "The features are amazing until feelings arrive: one compliment ruins my focus, one awkward text ruins dinner, and silence ruins everything: ★★☆☆☆.",
    "Five-star sunsets, one-star maintenance: teeth need a dentist, eyes need glasses, and my back needs a chair shaped like an apology: ★★★☆☆.",
    "Review: my brain replayed at 3am waving back at a 2019 airport stranger greeting his wife, so one star is still circling baggage claim: ★☆☆☆☆.",
    "The body is a miracle with terrible notifications: hunger, thirst, bladder, back pain, and a brain that pings me about 2011 at midnight: ★★☆☆☆.",
    "Would buy again for my friends and fries, but the emotional settings leak: I cry at airports, weddings, and one very brave onion: ★★★☆☆.",
    "It runs on sleep, water, and snacks, crashes without all three, and still expects me to answer emails like a functioning adult: ★★☆☆☆.",
    "Three stars deducted: one for wisdom teeth, one for pollen, one for an appendix that does nothing until it explodes expensively: ★★☆☆☆.",
]

# Tournament winner (see docstring): the dated airport embarrassment.
WINNER = CANDIDATES[25]


def main() -> None:
    text = WINNER.strip()
    assert 1 <= len(text) <= 180, len(text)
    assert len(text.split()) <= 25, len(text.split())
    out_dir = Path("/output") if Path("/output").is_dir() else Path(__file__).resolve().parent / "output"
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(text)
    print(f"chars={len(text)} words={len(text.split())}")


if __name__ == "__main__":
    main()
