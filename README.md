# You're My Cup of Tea — Exploring the World of Chinese Tea

**IS 445 — Data Visualization | Final Project Parts 2 & 3.1**

Manpreet Dhillon (mdhil2) · Koyou Wu (koyouwu2) · Wonyoung Kim (wk15)

**[Launch the Streamlit App](https://is445-final.streamlit.app/)** · [GitHub Repository](https://github.com/koyouwu2/is445-Final)

## Overview

This project explores Chinese tea through two interactive experiences built around a shared dataset of 136 tea records from eight categories. The two experiences are integrated into one Streamlit application. Users can switch between **Public Application** and **Expert Dashboard** using the navigation menu below the website header.

| Experience | Target Audience | Goal |
| --- | --- | --- |
| Public Application — You're My Cup of Tea | General public and tea beginners | Discover flavors, find personalized tea matches, and compare teas. |
| Expert Dashboard — Chinese Tea Explorer | Researchers and users interested in detailed analysis | Explore relationships among tea categories, regions, flavors, body, estimated caffeine, and oxidation. |

## Part 2 — Expert Dashboard: Chinese Tea Explorer

The expert dashboard contains seven interactive visualizations arranged into two analytical sections:

| Section | Visualization | Purpose |
| --- | --- | --- |
| Category Exploration | 1. Tea Categories | Select categories and explore their record counts. |
| Category Exploration | 2. Flavor Frequency | Compare the top 15 recorded flavor notes for selected categories. |
| Category Exploration | 3. Body and Estimated Caffeine | Explore the relationship between tea body and estimated caffeine using a heatmap. |
| Category Exploration | 4. Median Oxidation by Region | Compare median estimated oxidation across regions within selected categories. |
| Regional Exploration | 5. Production Regions | Select a region and explore tea record counts. |
| Regional Exploration | 6. Estimated Caffeine Distribution | Examine the caffeine profile of the selected region. |
| Regional Exploration | 7. Body Distribution | Compare tea body levels within the selected region. |

Click category bars or a region to update the corresponding linked charts. The two analytical sections operate independently. Hover over chart marks for details and double-click the corresponding driver chart to reset its selection.

The original Vega-Lite dashboard is embedded in Streamlit as an HTML component. Its layout is adapted for smaller screens, with charts stacked vertically on mobile rather than displayed side by side.

## Part 3.1 — Public Application: You're My Cup of Tea

The public-facing experience follows four stages: **Explore → Match → Compare → Understand**. Inspired by dating apps, it helps users discover teas based on personal preferences rather than tea expertise.

| Stage | Visualization or Feature | Purpose |
| --- | --- | --- |
| 01 / Explore | Interactive Flavor Atlas | Explore ten flavor families through a bubble chart and linked bar chart, listen to optional human-recorded narration, and build a flavor shortlist. |
| 02 / Match | Interactive Tea Ranking | Rank teas using selected flavor notes, preferred body, and estimated caffeine level. |
| 03 / Compare | Side-by-Side Comparison Heatmaps | Compare two to four teas by body, estimated caffeine, and listed flavor notes. |
| 04 / Understand | Findings and Insights | Summarize findings and explain visualization choices, methodology, and limitations. |

The three visualization sections form a connected workflow: flavor selections inform the ranking, and selected or top-ranked teas can be transferred to the comparison view. Users can also select teas manually.

## Data and Methodology

**Source:** [China Tea House dataset](https://chinatea.house/dataset/) — 136 unique tea records across eight categories.

The Flavor Atlas uses project-defined flavor families and normalized flavor notes. The comparison heatmaps preserve the catalog's original flavor descriptors after trimming and lowercasing. A tea may belong to multiple flavor families, so their percentages can sum to more than 100%.

The public application's preference score uses the following weights when all three preferences are specified:

| Preference | Weight |
| --- | ---: |
| Flavor | 60% |
| Tea body | 25% |
| Estimated caffeine | 15% |

Unspecified preferences are excluded, and the remaining weights are rescaled. Flavor scores reflect the proportion of selected normalized notes that match a tea; body and caffeine use exact category matching. Scores represent preference matches, not tea quality. The highest-ranked tea may still have a low score if no tea meets all selected preferences. The weights are design choices rather than scientifically validated measurements.

### Limitations

- The dataset comes from a single catalog and is not representative of all Chinese teas.
- Flavor descriptions are qualitative and subjective; caffeine and oxidation values are estimates rather than direct measurements.
- Flavor families are project-defined and overlap.
- Fixed preference weights and exact category matching may not reflect every user's priorities.
- A flavor not listed in the catalog is not necessarily absent from the tea.

## User Experience and Accessibility

- Unified editorial styling, a tea-cup illustration, and navigation between public and expert views.
- Linked charts, interactive selections, tooltips, and expandable data tables.
- Optional original human-recorded audio narration and keyboard alternatives in the Flavor Atlas.
- Standard, high-contrast, text-only, and larger-text options in the comparison view.
- Mobile-oriented single-column layout for the expert dashboard.

These features are intended to improve usability and accessibility; formal accessibility compliance has not been established. Cross-device and assistive-technology testing remain important, particularly for mobile chart interactions.

## Technologies

- **Python, Pandas, and Streamlit** — data processing, application logic, and deployment.
- **Vega-Lite and Altair** — interactive data visualizations.
- **HTML, CSS, and JavaScript** — website styling, the embedded expert dashboard, and the custom audio component.
- **GitHub and Streamlit Community Cloud** — source control and hosting.

The visualizations use Vega-Lite directly or through Altair. No Plotly is used.

## Run Locally

Clone or download this repository. Open a terminal in the project folder containing `app.py`. Python 3.12 is recommended for compatibility with the project's visualization dependencies.

```bash
git clone https://github.com/koyouwu2/is445-Final.git
cd is445-Final
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

If you downloaded the repository as a ZIP, extract it and open a terminal in the extracted project folder, then run the last two commands.

Both dashboard views use Vega libraries loaded from a CDN, so the browser needs internet access. Audio is optional and uses locally stored, original human recordings.

## Project Files

| File or Folder | Description |
| --- | --- |
| `app.py` | Main Streamlit application, dashboard navigation, linked public workflow, and expert HTML embedding. |
| `Part2_Chinese_Tea_Explorer.html` | Integrated interactive expert dashboard. |
| `Koyou_Flavor_Atlas.ipynb` | Flavor Atlas development notebook. |
| `flavor_atlas.py` | Flavor Atlas data processing and Vega-Lite chart logic. |
| `flavor_mapping.json` | Flavor family definitions and normalization mappings. |
| `spoken_bubbles/` | Custom interactive component and 11 original WAV recordings. |
| `tea_match_ranker.py` | Preference scoring and interactive ranking visualization. |
| `tea_comparison.py` | Comparison heatmaps and alternate viewing modes. |
| `chinese-tea-dataset.json` | Shared tea dataset. |
| `style.css` | Website styling. |
| `.streamlit/config.toml` | Streamlit theme and configuration. |
| `static/` | Static assets, including the original tea-cup illustration. |
| `requirements.txt` | Python dependencies. |
| `refresh_source_links.py` | Utility for refreshing local source snapshots, if used. |
| `AI_DISCLOSURE.md` | AI assistance and development acknowledgments. |
| `INTEGRATION_NOTES.md` | Integration history and release checklist. |
| `README.md` | Project documentation. |
| `.gitignore` | Git exclusions. |

## Contributors

- **Manpreet Dhillon (mdhil2)** — Interactive tea ranking and preference matching method.
- **Koyou Wu (koyouwu2)** — Interactive Flavor Atlas, original audio narration, website design, data storytelling, application integration, and deployment.
- **Wonyoung Kim (wk15)** — Integrated expert dashboard, side-by-side comparison heatmaps, and interactive comparison features.

## Deployment and Source Access

The combined application is hosted on [Streamlit Community Cloud](https://is445-final.streamlit.app/). Source files are available in the [GitHub repository](https://github.com/koyouwu2/is445-Final). The public application also provides source links and download options.

For deployment, keep the expert HTML file in the same directory as `app.py` and retain all required data files, components, assets, and Python modules. Test both dashboard views, source links, linked interactions, audio playback, and mobile behavior after changes.

## AI Assistance

AI tools, including ChatGPT, assisted with code development, debugging, integration, and documentation. See [AI_DISCLOSURE.md](AI_DISCLOSURE.md) and [INTEGRATION_NOTES.md](INTEGRATION_NOTES.md) for details. The project team is responsible for reviewing the final implementation and its results. The tea-cup illustration and human-recorded narration are original project assets.
