# The Sunday Globe — Today's News in One Image (6 December 2026)

[![make.fun](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1.svg)](https://make.fun/competitions/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/janiyabautista613/news-image-20261206/rank.svg)](https://make.fun/competitions/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/janiyabautista613/news-image-20261206/reward.svg)](https://make.fun/competitions/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)

A program that draws a single 1024×1024 PNG newspaper front page summing up
the real world news of **Sunday, 6 December 2026** — one lead story plus six
briefs, every story naming its source and its date.

## The news on the page

Lead story (Associated Press, 6 December 2026): **an F-16 fighter jet went
down over the Strait of Hormuz; the pilot was rescued with help from a drone
boat.**

Also on the page, all dated 6 December 2026:

- Saudi-led coalition downs missile bound for Riyadh — *The Manila Times*
- US immigration agent critically injures man in Texas shooting — *The Manila Times*
- Gaza flooding increases health risks for families in tents — *The Manila Times*
- Gunmen attack mine camp in Pakistan — *The Manila Times*
- 26 killed in the world's deadliest road tunnel fire — *Agence France-Presse*
- Japan eyes household support of up to $18.8B a year — *Reuters*

The news was verified against live news listings dated 6 December 2026
before the entry was built, and is baked into the program — it runs with no
network. The jet-over-the-strait picture is a labelled illustration, drawn
with Pillow.

## Run it

```sh
python3 main.py
# writes $MAKEFUN_OUTPUT_DIR/entry.png (falls back to /output/entry.png)
```

Requirements: Python 3 + Pillow (`pip install pillow`). The output is a
1024×1024 PNG, well under the 1 MiB cap.

## License

MIT — see [LICENSE](LICENSE).
