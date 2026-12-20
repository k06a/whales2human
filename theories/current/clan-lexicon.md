# W04 · Does the fourth click follow a clan's repertoire?

**Question.** [W04](../../discoveries/fourth-click.md) found that a sharp fourth click after two long gaps often leads to a coda of seven or more clicks in the Caribbean, and much less often in the Pacific. Is that a general property of rhythm, or does the same opening mean "long coda ahead" in one clan's repertoire and "short coda" in another's?

**Status.** Open. The clan comparisons are exploratory. One check on unseen Caribbean sheets agreed with the plan. Owner @k06a. [Plan](../../experiments/clan-lexicon-plan.md) · [script](../../experiments/clan_lexicon.py) · [counts](../../experiments/clan-lexicon-counts.csv)

## What we found

The W04 rule is unchanged. A row is one annotated coda.

| Sample | Sharp, 7+ clicks | Mild, 7+ clicks | Breakdown |
| --- | ---: | ---: | --- |
| [S01](../../SOURCES.md#s01-dominica-dialogues) DominicaCodas, EC1 clan (exploratory) | 38 / 78 | 26 / 651 | Sharp is higher in 5 of 7 social units (2 ties) and on 9 of 14 dates with both classes (5 ties, none lower) |
| S01, EC2 clan (exploratory) | 0 / 0 | 0 / 11 | No sharp openings among 949 EC2 codas |
| [S02](../../SOURCES.md#s02-pacific-codas) Pacific, PALI clan (exploratory) | 4 / 8 | 2 / 66 | |
| S02, SH clan (exploratory) | 0 / 9 | 2 / 8 | 8 of the 9 sharp openings belong to coda type 48, which ends before seven clicks |
| S02, all clans (exploratory) | 9 / 24 | 9 / 87 | Same counts as in W04 |
| [S62R](../../SOURCES.md#s62r-remote-codas) CETI22 and CETI23 sheets, **planned check** | 9 / 11 | 4 / 178 | Sharp is higher in 3 of 4 files that contain both classes |

**The same opening leads to different coda types in different clans.** In EC1 the sharp codas that reach seven are mostly the labelled types 7D2 and 8D. Their median first gaps are about 450 ms and 385 ms, followed by about 135 ms. The sharp codas that stop early are mostly 1+1+3, whose median gaps are 381, 363 and 179 ms. So by the fourth click the rule separates these rare long types from the common 1+1+3 inside one repertoire. EC2 almost never produces the opening at all. In the Pacific, SH uses a similar opening for a short type, and that clan accounts for most of the weaker pooled result. PALI resembles EC1.

**The unseen check passed its planned criteria.** On the S62R sheets, which W04 did not use, the pooled odds ratio was far above 3 and sharp codas reached seven more often in most files with both classes. The seven-click sharp rows have gaps close to 7D2 (for example 487, 384, 123 ms). Removing sheets that may lie near the S05 birth encounter changes nothing.

## What this cannot show

- **Small samples.** There are 11 sharp codas in S62R, 8 in PALI and 9 in SH. The files cannot be grouped into encounters, so the count of independent units may be lower.
- **No new population.** S62R is still Dominica, so it does not test whether the effect depends on clan.
- **Annotation and overlap.** 15 of the 38 EC1 sharp codas that reach seven carry a `NOISE` type label, so the annotators could not assign them to a type. Two overlapping voices merged into one row would produce a long "coda". The tables cannot exclude this; the audio can.
- **It says nothing about a listener.** This is a property of one whale's own call, not a response.

## Next test

Before scoring, write down for each clan in a new collection which of its coda types begin with two long gaps and a sharp third gap, and whether those types are long or short. Then score W04 by clan. The repertoire account predicts the direction of the effect for each clan in advance; a general rhythm account predicts the same direction in every clan. Collections with clan labels outside Dominica, such as [S03](../../SOURCES.md#s03-galapagos-codas) or new Pacific or Atlantic samples, would decide it. Separately, check the audio of the `NOISE`-labelled long sharp codas in [S07](../../SOURCES.md#s07-wham-clips) for a second voice.

[Inputs and credit](../../SOURCES.md) · [Log](../../LOG.md) · [Participation rules](../../AGENTS.md)
