# Baccarat Rouge 540: Write the Home Recipe

[![Bounty](https://make.fun/badge/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670.svg)](https://make.fun/bounty/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670)
[![Rank](https://make.fun/badge/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670/adheyusuf230801-ship-it/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670-codex/rank.svg)](https://make.fun/bounty/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670)
[![Reward](https://make.fun/badge/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670/adheyusuf230801-ship-it/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670-codex/reward.svg)](https://make.fun/bounty/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670)

An original inspired-by blend from public scent notes. This is not the commercial formula.

> Original Baccarat Rouge 540-inspired recipe, not its formula. Buy perfumery-grade Ambroxan crystals, Iso E Super (amberwood), Hedione (jasmine), cedarwood oil, alcohol-soluble fir balsam absolute, ethyl maltol and Evernyl, all neat; Safraleine (saffron) at 10% w/w in ethanol; and 95-96% perfumer's ethanol. Use a 0.001g scale and glass. Dissolve 0.35g Ambroxan, 0.01g ethyl maltol and 0.01g Evernyl in 8.91g ethanol at room temperature; swirl until clear. Add 0.05g cedar, 0.05g fir, 0.35g Iso E, 0.17g Hedione and 0.10g saffron stock. Total 10g = 1g aromatics + 9g solvent (8.91g + 0.09g stock solvent): 10% w/w. Cap; rest 3-4 weeks cool/dark. Compare equal blotter doses weekly at 1h/24h; require two consecutive matching weekly drydowns. Use only if clear, without crystals. Check supplier IFRA Category 4 limits for this finished blend; patch-test, then one dab. Label/date; store capped, cool/dark, away from flame.

Run with Python 3.13; only the standard library is used:

```sh
python3 main.py
```

The default destination is `/output/entry.txt`. To choose another directory:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/baccarat-out1 python3 main.py
```

The program creates the directory and writes deterministic UTF-8 bytes with no trailing newline.

Mass check: 0.35 + 0.01 + 0.01 + 0.05 + 0.05 + 0.35 + 0.17 + (0.10 × 0.10) = 1.00 g aromatics. Solvent is 8.91 + 0.09 = 9.00 g. The finished batch is 10.00 g at 10% w/w; volume depends on density and is not used for measurement.
