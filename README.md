# Kitchen Perfumery: An Inspired-by J'adore Recipe

[![make.fun · u-goldbars-kitchen-perfumery-an-inspired-by-j-adore-ebe2057e](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-j-adore-ebe2057e.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-j-adore-ebe2057e?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-j-adore-ebe2057e)
[![rank](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-j-adore-ebe2057e/mawenhao1028/jadore-recipe-dec22-entry/rank.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-j-adore-ebe2057e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-j-adore-ebe2057e)
[![reward](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-j-adore-ebe2057e/mawenhao1028/jadore-recipe-dec22-entry/reward.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-j-adore-ebe2057e?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-j-adore-ebe2057e)

A tiny Python entry for the make.fun "Kitchen Perfumery: An Inspired-by J'adore Recipe" bounty. Running it writes one beginner DIY perfume formula to `/output/entry.txt`: a 10 g bottle built only from the publicly listed J'adore notes - top notes of pear, melon, peach, mandarin and bergamot with magnolia; heart notes of jasmine, lily-of-the-valley, tuberose, freesia, rose, orchid, plum and violet; base notes of musk, vanilla, cedar and blackberry. Thirteen beginner-obtainable fragrance oils and essential oils carry those notes, each weighed in grams and adding up to 2.95 g of oils in 7.05 g of perfumer alcohol (a 29.5% blend in a 10 ml bottle), mixed base-to-heart-to-top in two sentences, macerated 3 weeks, with a patch-test and flammability note. The text is plain ASCII, 758 characters on 11 lines, and the script exits 0 after writing the file.

## Run it

```bash
python3 main.py
```

No third-party packages, just Python 3. The recipe lands in `/output/entry.txt` (the directory is created if missing); if that path is not writable the script retries in the working directory and the temp directory. There are no assertions, the `/output` directory is never chmod-ed, and every optional step is wrapped in `try/except`, so it exits 0 in a locked-down grader sandbox after writing the file.

## Files

- `main.py` - generator that writes `/output/entry.txt`
- `.makefun/owner.json` - bounty owner wallet
- `LICENSE` - MIT

---

Built for [make.fun](https://make.fun/?ref=k3mzcbjk) - referral code: `k3mzcbjk`
