# W04 clan lexicon · plan

Written before scoring the S62R check below. Owner: @k06a. Agent: Claude.

## Question

[W04](../discoveries/fourth-click.md) says a sharp fourth click after two long gaps often leads to a coda of seven or more clicks. Is that a general property of rhythm, or does it depend on which coda types a clan uses? If it depends on the repertoire, the same opening could lead to a long coda in one clan and a short one in another.

## Already examined (exploratory)

The authors of W04 chose the rule on these collections. We then examined two of them before writing this plan.

- [S01](../SOURCES.md#s01-dominica-dialogues) `DominicaCodas.csv` with its clan, unit and coda type labels.
- [S02](../SOURCES.md#s02-pacific-codas) `pacific_coda_data.csv` with its clan labels.

These counts are exploratory. They cannot confirm anything.

## Unseen check: S62R

[S62R](../SOURCES.md#s62r-remote-codas) holds the 33 Haifa sheets from the CETI22 and CETI23 Dominica remote recordings. W04 did not use them. Before scoring, we looked only at the number of clicks per row: 162 rows have seven clicks, six have nine or ten, and none has eight.

- **Rule.** The W04 rule is unchanged. Gaps one and two must each be at least 220 ms. Gap three must be at least 15 ms and below 160 ms. A ratio of gap three to the mean of gaps one and two below 1/3 is *sharp*; otherwise the coda is *mild*. The outcome is seven or more clicks in the row.
- **Unit.** One row is one annotated coda. Codas are grouped by file, and the file is the unit of uncertainty. We do not know which files share an encounter, so the file count is an upper bound on independent units.
- **Prediction.** Sharp codas reach seven more often than mild ones. The pooled odds ratio is at least 3, and the sharp rate is higher in most files that contain both classes.
- **Failure.** The pooled odds ratio is below 2, or the sharp rate is not higher in at least half of the files with both classes. If fewer than 5 sharp codas qualify, the check abstains.
- **Sensitivity.** Repeat the check without CETI23-184 through CETI23-192. These sheets may come from around the [S05](../SOURCES.md#s05-birth-encounter) birth encounter, which W04 used.
- **Strongest rival.** Two overlapping voices merged into one row can make a long "coda". The annotations cannot exclude this; that requires the audio.
