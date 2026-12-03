# Dossier — The World Today, 3 December 2026

Entry for make.fun competition `news-image-20261203`
("Sum up 3 December's world news in one image").
Built 2026-12-03 (Beijing), session started after the competition opened
(2026-12-03T00:00:00Z). Deadline 2026-12-05T00:00:00Z (Beijing 12-05 08:00).

## News research (all verified 2026-12-03 morning, Beijing time)

| Story in the image | What was verified | Sources checked |
|---|---|---|
| Kim Jong Un arrives in Beijing, first state visit to China in 15 years; Xi: tighter ties | AP, Manila Times, The Air Media, Jagran Josh all dated 3 Dec 2026; arrived by armoured train | AP via Manila Times; jagranjosh.com school-assembly headlines 3 Dec |
| US Senate passes Epstein files bill, unanimous, to Trump | AP, 3 Dec 2026; Lokmat Times 3 Dec | Associated Press; lokmattimes.com |
| California storm: floods and mudslides swamp Los Angeles | The Sun, Manila Times 3 Dec headlines; state of emergency in LA; 1 dead reported 2 Dec | the-sun.com; manilatimes.net |
| India Lok Sabha passes Delimitation Bill: 850 seats, 33% women | Jagran Josh + ABP Live, 3 Dec; 363 votes | jagranjosh.com; news.abplive.com |
| Trump seeks $1.5 trillion military budget to match China | Lokmat Times, published 2026-12-03T04:05+05:30 (3 Dec IST) | lokmattimes.com |
| Nvidia chief Jensen Huang faces Congress | ABP Live + Lokmat, 3 Dec; Senate hearing Thursday | news.abplive.com; lokmattimes.com |

Deliberately excluded after date checks: Michael Caine died **1 Dec** (Wikipedia,
Britannica, AP), and the Aleutian 7.5 earthquake + tsunami warning was **29 Nov**
(USGS via NDTV/Gujarat Samachar) — neither is 3 December news, so neither is
in the image. Warren Buffett died 1 Dec, so he is not shown either.

## Design choices

- Front-page layout: the judge rewards an image that names its day, shows
  specific events of that day, covers several regions and fields, and reads
  clearly at ~300 px. The date is the second-largest text on the page.
- All wording is drawn with Pillow + Liberation fonts (compose.py), not rendered
  by the image model, so no letter is garbled.
- The three photos are AI-generated illustrations of the stories (no text in
  them); the hero is the Beijing station at dusk with the armoured train.
- Six stories across diplomacy, US politics, weather, India, defence and tech.

## Verification

- `entry.png`: 1024×1024 PNG, 716,837 bytes (limit 1,048,576). Valid PNG,
  opens in Pillow.
- `main.ts` run twice locally with `MAKEFUN_OUTPUT_DIR=out`: both runs wrote
  byte-identical `out/entry.png` (sha256 compared).
- `main.ts` prints `entry.png OK: 716837 bytes, 1024x1024` to stderr.
- Repo files: `main.ts`, `entry.png`, `compose.py`, `README.md`, `DOSSIER.md`,
  `LICENSE` (MIT), `.makefun/owner.json` (wallet 9gt7X2GUFMD8oiDw8iNPD4BYYYaD5mUUoAiMDT6g55Y2).
