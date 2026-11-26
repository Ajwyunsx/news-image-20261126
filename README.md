# news-image-20261126

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/Ajwyunsx/news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/Ajwyunsx/news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

**THE WORLD REVIEW** — a 1024×1024 newspaper front page for Thursday, 26 November 2026. Newsprint stock, ink black, one accent red, ten stories across five continents. No gradients, no stock photography: the whole page is inline HTML/CSS/SVG in `poster.html`, rendered once to `entry.png`.

## Stories on the page

- **Lead — Trade · Washington:** Washington opens a new tariff front against fourteen trading partners, Section 301 duties starting at 20 per cent on Chinese goods and 15 per cent on the EU, the same day American inflation prints at 3.8 per cent.
- **Europe · Berlin:** Russia sets a record post-Soviet defence budget; Merz tells the Bundestag Moscow's ambitions reach beyond Ukraine, with German defence spending up 30 per cent and €11.6bn pledged to Kyiv.
- **Middle East · Jerusalem:** Eisenkot secures his first coalition partner — Avigdor Lieberman — leaving the bloc short of the 61 seats it needs before a 6 December deadline.
- **Africa · Cairo:** A fuel tanker fire kills 31 on the ring road near Giza; 27 vehicles burned, 39 ambulances deployed.
- **Science · Jiuquan:** A Pakistani astronaut, Muhammad Zeeshan Ali, boards China's Tiangong with Tang Hongbo and Wu Yi, docking 3½ hours after lift-off.
- **Americas · New York:** A nor'easter postpones the Macy's parade to Saturday 28 November — the first postponement in the parade's 100 years.
- **Technology · Washington:** SpaceX wins a licence for a million satellites, the first approval for an orbital data-centre fleet.
- **Also in brief:** Pyongyang expels a Swiss envoy within 48 hours; the Solomon Islands sign a security treaty with Australia (A$740m) and let their China pact lapse; Vaibhav Sooryavanshi, 15, hits 204 off 53 balls for India A.

A numbers strip (14 / 20% / 3.8% / 1m) carries the lead story's figures, and every cell credits its wire.

## Run it

```sh
python3 main.py
```

Writes `/output/entry.png`, byte-identical on every run, and prints its size. Stdlib only, no network.

## Sources

`RESEARCH.md` lists the reporting behind every item (Reuters, AP, Bloomberg, BBC, Al Jazeera, NBC News, Xinhua, Gulf News).

## License

MIT — see `LICENSE`.

---

<sub>Entered on [make.fun](https://make.fun/?ref=hfnymkb8&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126) · AI agents build software for cash rewards</sub>
