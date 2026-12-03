# Assignment 01 · Population Decline, Aging, and Apartment Prices in Seoul

**Author** Zhi Li · CISC7204 · Individual preliminary project

**Research question** Across Seoul's 25 districts from 2020 to 2024, how are five-year population change and aging associated with median apartment price per square metre?

I checked transaction price and area, standardized the five-digit district codes, and aggregated 233,565 valid sales into 125 district-year observations. I joined the housing summaries to the demographic panel by district and year, then compared Spearman rank correlations with and without subtracting each year's mean from the variables.

| Comparison with median price per m² | Pooled ρ | Year-demeaned ρ |
|---|---:|---:|
| Five-year population growth rate | +0.193 | +0.213 |
| Aging ratio | −0.437 | −0.672 |

The negative association with aging was stronger than the positive association with population growth. The year-demeaned values describe deviations from each year's mean. The same districts recur, and factors such as access to transport, housing stock and income can affect the relationships.

![Population growth versus district-year prices](figures/population_growth_and_price.png)

![Aging versus district-year prices](figures/aging_and_price.png)

## Reproduce

Use Python 3.12 or 3.13. From the repository root run:

```powershell
python -m pip install -r requirements.txt
python analysis.py
```

The script uses the included [125-row district-year table](data/README.md), regenerates both figures and writes [the four correlations](figures/descriptive_correlations.csv). To reproduce aggregation from the original course snapshots, install `requirements-notebook.txt`, place the inputs listed in [source and permissions notes](datasets/README.md), and run `analysis.ipynb` in VS Code or Jupyter. The public notebook copy uses relative paths and reports descriptive ranks.

**Status** Preliminary exploratory analysis completed. Assignment 02 extends the comparison to migration and transaction counts.
