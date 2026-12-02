# Water Cup participation: what's public (checked 2026-12-02)

## Talukas (Satara district)

| Taluka | Water Cup years | Notes |
|---|---|---|
| Koregaon | 2016 (pilot), 2017, 2018, 2019; Farmer Cup 2020–24 | Velu's taluka. 2016 pilot: 116 villages across Koregaon, Ambajogai and Warud |
| Khatav | 2017, 2018, 2019; Farmer Cup 2020–24 | Borders Velu to the east |
| Man (Maan) | 2017, 2018, (2019 per the taluka page but missing from the 2019 report); Farmer Cup 2020–24 | |
| Phaltan, Khandala, Wai, Satara, Jaoli, Mahabaleshwar, Patan, Karad | not listed in any year | Possible sources of **untreated comparison villages** (Water Cup only; see caveats) |

Sources:
- [List of Talukas, 2016–19](https://www.paanifoundation.in/watercup/list-of-talukas/)
- [List of participating talukas, 2020–24](https://paanifoundation.in/list-of-participating-talukas/)
- [2019 report](https://www.paanifoundation.in/wp-content/uploads/2021/01/Water-Cup-2019-Report.pdf)

## Village winners (no public village-level participant list found)

**2016, Koregaon:**
- State winners: **Velu** (1st overall; the rank and prize labels on the page are inconsistent) and **Jaigaon**.
- Top villages: Anpatwadi, Padali Station, Bodhewadi, Ramoshiwadi.
- Source: [2016 winners](https://paanifoundation.in/watercup-old/list-of-2016-smj-water-cup-winners/)

**2018, Satara:**
- State winners: Takewadi (Andhali), Man (2nd prize); Bhandavli, Man.
- Taluka winners:
  - Man: Bangarwadi, Bhatki, Waghmodewadi
  - Khatav: Ganeshwadi, Khabalwadi, Gopuj
  - Koregaon: Rui, Nhavi Budruk, Belewadi
- Source: [2018 winners](https://paanifoundation.in/watercup-old/list-of-2018-smj-water-cup-winners/)

**Not yet checked:**
- The 2017 and 2019 winner pages.
- A Kaggle dataset, [Paani Foundation's Satyamev Jayate Water Cup](https://www.kaggle.com/datasets/bombatkarvivek/paani-foundations-satyamev-jayate-water-cup). It needs a browser, and may contain village-level participation.

## Caveats for choosing comparison villages

- **Jalyukt Shivar Abhiyan.** The Maharashtra government's 2015–2019 watershed program covered thousands of drought-prone villages statewide. It probably treated many villages outside the Water Cup talukas too, so "not in the Water Cup" doesn't mean "untreated". Check the village lists on the Jalyukt Shivar or district pages.
- **Canal irrigation.** Phaltan has Nira canal irrigation, and Karad lies along the Krishna. Exclude villages in canal command areas.
- **Rainfall gradient.** Rainfall drops sharply from west to east (Mahabaleshwar about 5,000 mm; Man about 450 mm). Comparison villages need rainfall similar to Velu's (about 600–800 mm/yr), which rules out Wai, Jaoli, Mahabaleshwar, Patan and most of Satara taluka.
- **Within-Koregaon non-participants.** Only about 40 Koregaon villages joined in 2016, so non-participant villages exist within Koregaon itself. But many joined in 2017–19, and spillover (training, copying) is likely.
- **Best available design:**
  - comparison villages from eastern Khandala or Phaltan, outside the canal command;
  - matched on rainfall, slope, cropland share and *pre-2016 greenness trend*;
  - plus a pre-period from Landsat (2010–2015) for difference-in-differences.
