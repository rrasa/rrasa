<img src="https://raw.githubusercontent.com/rrasa/rrasa/4494de743adcd604d45a9dfb35002cb53c1b7454/assets/intro.svg" width="100%" alt="Hi, I’m Rasya. I study Data Science at ITS Surabaya and build interactive tools for exploring data." />

<p align="center">
  <a href="https://rasya-portfolio-taupe.vercel.app/"><strong>Portfolio</strong></a> &nbsp; · &nbsp;
  <a href="https://www.linkedin.com/in/muhammad-rasya-samrid-pratama-3554aa382/"><strong>LinkedIn</strong></a> &nbsp; · &nbsp;
  <a href="https://www.kaggle.com/rasyasamrid"><strong>Kaggle</strong></a>
</p>

I’m **Muhammad Rasya Samrid Pratama**, a Data Science undergraduate at Institut Teknologi Sepuluh Nopember in Surabaya, Indonesia. I build interactive maps and dashboards that let people check a claim against the data.

I start with a simple prediction and ask what the extra complexity buys us. A random forest cut housing price error by **51.4%** against a median baseline. For rice yields and retail sales, the simpler forecasts won.

[Selected projects](#six-projects-to-explore) · [Model to API](#from-listings-to-an-api) · [Research](#research-experience) · [Reproduce results](#machine-learning--analytics)

## Six projects to explore

| Project & code | What I found | Explore |
|---|---|---|
| [FUNNEL](https://github.com/rrasa/funnel) | Audit purchase tracking before testing checkout changes. Of 4,848 buying sessions, 2,834 followed every measured step. | [Case study](https://rasya-portfolio-taupe.vercel.app/projects/funnel/?lang=en) · [Notebook](https://www.kaggle.com/code/rasyasamrid/funnel-where-do-shoppers-leave) |
| [PANGAN.AI](https://github.com/rrasa/pangan-ai) | The model beat the last price in just 5 of 27 tests across nine foods. | [Case study](https://rasya-portfolio-taupe.vercel.app/projects/pangan-ai/?lang=en) · [Notebook](https://www.kaggle.com/code/rasyasamrid/pangan-ai-can-ml-beat-the-last-food-price) |
| [NOCTURNA](https://github.com/rrasa/nocturna) | Measured night light rose in 16 cities within a 20 km radius. Medan saw the largest gain. | [Case study](https://rasya-portfolio-taupe.vercel.app/projects/nocturna/?lang=en) · [Notebook](https://www.kaggle.com/code/rasyasamrid/nocturna-which-indonesian-cities-got-brighter) |
| [HUNIAN](https://github.com/rrasa/hunian) | Median absolute error was Rp373 million on 1,623 listings. Large misses pushed the mean above Rp1 billion. | [Case study](https://rasya-portfolio-taupe.vercel.app/projects/hunian/?lang=en) · [Notebook](https://www.kaggle.com/code/rasyasamrid/surabaya-housing-when-the-mean-error-misleads) |
| [Nusantara Intelligence](https://github.com/rrasa/nusantara-intelligence) | Schooling and adjusted spending correlated at 0.672 across 38 Indonesian provinces in 2026. | [Case study](https://rasya-portfolio-taupe.vercel.app/projects/nusantara-intelligence/?lang=en) · [Notebook](https://www.kaggle.com/code/rasyasamrid/schooling-and-spending-across-indonesia) |
| [CARTWISE](https://github.com/rrasa/cartwise) | Repeating last week beat Prophet on a 30-day holdout (18.75% vs 24.93% WAPE). | [Case study](https://rasya-portfolio-taupe.vercel.app/projects/cartwise/?lang=en) · [Notebook](https://www.kaggle.com/code/rasyasamrid/olist-can-a-weekly-baseline-beat-prophet) |

**Business intelligence** · [StoreOps in Power BI and Excel](https://github.com/rrasa/funnel/tree/main/store-ops) — monthly conversion and revenue from 360,129 store sessions. [Download both files](https://rasya-portfolio-taupe.vercel.app/StoreOps.zip).

<details><summary>More project demos, including flights, Formula 1 and agriculture</summary>


<a href="https://nusantara-intelligence.vercel.app/"><img src="./assets/nusantara.svg" width="100%" alt="Nusantara Intelligence. Open the interactive atlas of Indonesia’s 38 provinces, shown here by 2026 Human Development Index rank." /></a>

**Do provinces with more years of schooling also tend to spend more per person?** Across Indonesia’s 38 provinces in 2026, mean years of schooling and adjusted expenditure per capita had a Pearson correlation of **r = 0.672**. Try another year or explore how K-means groups provinces by health, education, and spending.

[**Explore the atlas**](https://nusantara-intelligence.vercel.app/) · [Try the analysis](https://nusantara-intelligence.vercel.app/#analisis) · [Source & methodology](https://github.com/rrasa/nusantara-intelligence)

[![Lihat Notebook Kaggle](https://img.shields.io/badge/Lihat%20Notebook%20Kaggle-152844?style=for-the-badge&logo=kaggle&logoColor=40C4FF)](https://www.kaggle.com/code/rasyasamrid/schooling-and-spending-across-indonesia)

<sub>Map adapted from [Deny Herianto](https://github.com/denyherianto/indonesia-geojson-topojson-maps-with-38-provinces) under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Boundaries simplified and colored by BPS data.</sub>

<table>
<tr>
<td width="50%" valign="top">
<a href="https://flightscope-five.vercel.app/"><img src="./assets/flights.svg" width="100%" alt="FlightScope. Of 275,813 NYC flights, 208,543 were used for training and 67,270 for testing." /></a>
<p><strong>Which flights are likely to arrive late?</strong></p>
<p>XGBoost reached <strong>0.696 ROC AUC</strong> on 67,270 held-out departures from New York in 2013. The globe shows a separate network of historical routes.</p>
<p><a href="https://flightscope-five.vercel.app/"><strong>Open globe</strong></a> · <a href="https://github.com/rrasa/flightscope">Model &amp; code</a></p>
<a href="https://www.kaggle.com/code/rasyasamrid/nyc-flight-delays-an-xgboost-sensitivity-check"><img src="https://img.shields.io/badge/Lihat%20Notebook%20Kaggle-152844?style=for-the-badge&amp;logo=kaggle&amp;logoColor=40C4FF" alt="Lihat Notebook Kaggle" /></a>
</td>
<td width="50%" valign="top">
<a href="https://f1-race-intelligence-gamma.vercel.app/"><img src="./assets/monza.svg" width="100%" alt="F1 Race Intelligence. Verstappen gained 0.312, 0.750 and 0.419 seconds across three sectors at Monza." /></a>
<p><strong>How did Leclerc win with a slower best lap?</strong></p>
<p>Verstappen’s best lap was 1.481 seconds faster. Sector two accounted for 50.6% of that gap. Compare both laps and test alternative pit stops.</p>
<p><a href="https://f1-race-intelligence-gamma.vercel.app/"><strong>Explore telemetry</strong></a> · <a href="https://github.com/rrasa/f1-race-intelligence">Data &amp; code</a></p>
<a href="https://www.kaggle.com/code/rasyasamrid/monza-2024-where-did-verstappen-gain-time"><img src="https://img.shields.io/badge/Lihat%20Notebook%20Kaggle-152844?style=for-the-badge&amp;logo=kaggle&amp;logoColor=40C4FF" alt="Lihat Notebook Kaggle" /></a>
</td>
</tr>
</table>

| Project | What I learned | Explore |
| :--- | :--- | :--- |
| [AGRINUSA](https://github.com/rrasa/agrinusa) | Across 32 provinces, repeating last year’s rice yield beat XGBoost on 2024 MAE (0.116 vs 0.120 t/ha). | [Satellite map](https://agrinusa-seven.vercel.app/)<br>[![Lihat Notebook Kaggle](https://img.shields.io/badge/Lihat%20Notebook%20Kaggle-152844?style=for-the-badge&logo=kaggle&logoColor=40C4FF)](https://www.kaggle.com/code/rasyasamrid/east-java-ndvi-and-rice-yield-baselines) |
| [HUNIAN](https://github.com/rrasa/hunian) | On 1,623 held-out Surabaya listings, CatBoost’s median absolute error was Rp373 million. Large errors pulled the mean up to Rp1.004 billion. | [Housing map](https://hunian-black.vercel.app/)<br>[![Lihat Notebook Kaggle](https://img.shields.io/badge/Lihat%20Notebook%20Kaggle-152844?style=for-the-badge&logo=kaggle&logoColor=40C4FF)](https://www.kaggle.com/code/rasyasamrid/surabaya-housing-when-the-mean-error-misleads) |
| [CARTWISE](https://github.com/rrasa/cartwise) | Repeating the prior week beat Prophet over one 30-day test period (18.75% vs 24.93% WAPE). | [Sales dashboard](https://cartwise-vert.vercel.app/)<br>[![Lihat Notebook Kaggle](https://img.shields.io/badge/Lihat%20Notebook%20Kaggle-152844?style=for-the-badge&logo=kaggle&logoColor=40C4FF)](https://www.kaggle.com/code/rasyasamrid/olist-can-a-weekly-baseline-beat-prophet) |

</details>

## From listings to an API

[![HUNIAN · Random forest test MAE fell from 2,062 to 1,001 million IDR against a median baseline](./assets/housing-benchmark.svg)](https://github.com/rrasa/hunian/tree/main/benchmark)

I grouped similar listings before splitting the data, tuned leaf size on four training folds, and logged the experiment in MLflow. This five-feature benchmark is separate from the CatBoost demo. Even with lower average error, the worst 10% of predictions missed by roughly **Rp2.23 billion or more**.

[Training & evaluation](https://github.com/rrasa/hunian/blob/main/benchmark/train.py) · [FastAPI](https://github.com/rrasa/hunian/blob/main/benchmark/api.py) · [Docker CI](https://github.com/rrasa/hunian/actions/workflows/housing-api.yml) · [Reproduce locally](https://github.com/rrasa/hunian/tree/main/benchmark)

## Research experience

- **Engineering Headway · Co-author, 2025** — Compared MobileNet and Xception for Android skin image classification. The reported accuracies apply to the study test set.
- **Sensor prototypes** — Studied laser reflections from LDPE and PET and built a solar tracker with four light sensors and two servos.
- **SIGERIS · PKM-GFT proposal** — Proposed combining geospatial data and field sensors to assess infrastructure risk in Southeast Sulawesi.

[Explore my research](https://rasya-portfolio-taupe.vercel.app/#research)

## Machine learning & analytics

The Kaggle buttons above open interactive analyses. The six GitHub notebooks below check the published results against the project files. Each runs with Python 3.10+ from the repository root. Where raw labels are unavailable, the notebook identifies scores read from saved models.

- [Provincial correlations](https://github.com/rrasa/nusantara-intelligence/blob/main/analysis-check.ipynb)
- [Flight delay test split](https://github.com/rrasa/flightscope/blob/main/analysis-check.ipynb)
- [Monza sector gaps](https://github.com/rrasa/f1-race-intelligence/blob/main/analysis-check.ipynb)
- [Rice yield inference](https://github.com/rrasa/agrinusa/blob/main/analysis-check.ipynb)
- [Housing error distribution](https://github.com/rrasa/hunian/blob/main/analysis-check.ipynb)
- [Sales and forecast comparisons](https://github.com/rrasa/cartwise/blob/main/analysis-check.ipynb)

<details>
<summary><strong>More projects · SQL, data cleaning and algorithms</strong></summary>


| Project | Try it |
| :--- | :--- |
| [**Campus Event Check-in**](https://github.com/rrasa/campus-event-checkin) | Import a guest list, check in attendees, and export attendance records. |
| [**FitClub Pulse**](https://github.com/rrasa/fitclub-pulse) | Trace a revenue total from a Streamlit dashboard back to gym transactions in PostgreSQL. |
| [**Spotify Songs**](https://github.com/rrasa/Final-Project-Teknik-Sampling-dan-Data-Wragling) | See why our team’s mean popularity score for Latin tracks fell from **46.36 to 44.27** after deduplication. |
| [**Cuaca Brutal**](https://cuaca-brutal.vercel.app/) | Compare five-day forecasts for two cities on an interactive map. |
| [**Labirin Kampus**](https://labirin-kampus.vercel.app/) | Draw a maze and watch BFS and DFS take different paths through it. |

</details>

## Interactive experiments

<table>
<tr>
<td width="50%" valign="top">
<a href="https://afterglow-psi-six.vercel.app/"><img src="./assets/afterglow.gif" width="100%" alt="Rain falls outside a sunset study room as Mochi sleeps beside a laptop." /></a>
<h3>Afterglow</h3>
<p>Set the desk lamp, mix rain with lo-fi music, and start a 25-minute focus session. The browser synthesizes the music and ambient sounds.</p>
<p><sub>Three.js · Web Audio API</sub></p>
<p><a href="https://afterglow-psi-six.vercel.app/"><strong>Enter the room</strong></a> · <a href="https://github.com/rrasa/afterglow">Code</a></p>
</td>
<td width="50%" valign="top">
<a href="https://traffic-intelligence-ruby.vercel.app/"><img src="./assets/traffic.gif" width="100%" alt="Cars queue and cross a four-way intersection as the traffic lights change." /></a>
<h3>Traffic Intelligence</h3>
<p>Send more cars from the east and west. Compare fixed and adaptive signals on the same traffic stream to see which one cuts waiting time.</p>
<p><sub>React · TypeScript · Canvas</sub></p>
<p><a href="https://traffic-intelligence-ruby.vercel.app/"><strong>Run simulation</strong></a> · <a href="https://github.com/rrasa/traffic-intelligence">Code</a></p>
</td>
</tr>
</table>

## Tech stack

<img src="./assets/stack.svg" width="100%" alt="Data and modeling: Python, pandas, scikit-learn, XGBoost. Storage and APIs: PostgreSQL, PostGIS, SQLite, FastAPI. Web and visualization: JavaScript, React, Three.js, Streamlit." />

## GitHub activity

<img src="./assets/analytics.svg" width="100%" alt="Public repositories, stars, pull requests, peak contribution date, daily activity over the last 30 days and top languages by primary repository language." />

[GitHub Actions](https://github.com/rrasa/rrasa/actions/workflows/race.yml) checks for changes every 15 minutes. Repository and star counts cover my public repos. Each repo counts once toward its primary language.

## Contribution race

<img src="./assets/race.svg" width="100%" alt="A red racing car follows the busiest day of each week across my 365-day GitHub contribution calendar. Brighter squares represent more contributions." />

The car follows the busiest day of each week. Brighter squares mean more contributions, and gold marks the first day I reached my highest daily count. [See how the track is drawn](./race.py)
