[![make.fun bounty](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153.svg)](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)
[![make.fun rank](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153/mikeytenji/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153/rank.svg)](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)
[![make.fun reward](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153/mikeytenji/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153/reward.svg)](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)

# Your Game Character's One-Line Yelp Review of How You Play

Entry for the make.fun bounty "Your Game Character's One-Line Yelp
Review of How You Play": a one-line Yelp review written by a game
character about how the player plays.

## The review

The reviewer is Lydia, the Skyrim housecarl sworn to carry the
Dragonborn's burdens. Every Skyrim player knows her line, and every
Skyrim player has abused it by dumping hundreds of cheese wheels and
other hoarded loot into her inventory. The review treats her oath as
a job she never agreed to at this scale: carrying burdens was not
consent to haul 400 cheese wheels across Skyrim. The rating itself
becomes the punchline, because the second of the two stars is not
withheld out of spite; it is physically in her inventory, buried
with the cheese.

That structure is deliberate. The star row up front makes the Yelp
format unmistakable, the quoted oath names the character and the
game without any setup, the cheese wheels are the specific,
recognizable player behavior being reviewed, and the closing clause
pays off the rating and the burden gag in the same breath. All of it
fits in one line of 166 characters.

## How it runs

Running `main.py` writes the entry to `/output/entry.txt`. The
program takes no inputs and uses no network. Before writing, it
validates that the entry is a single line with no surrounding
whitespace, that it opens with its two-star rating, and that its
length is unchanged, so the submitted text can never drift silently
from the reviewed line.
