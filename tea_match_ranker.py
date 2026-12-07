"""AI-assisted FP3.1 main ranking-chart module.

Designed to integrate with Koyou's flavor_atlas.py helpers. Pass the
selected_flavor_notes and normalized flavor table returned by the flavor
atlas workflow into rank_teas().
"""

import json
import pandas as pd


# Palette aligned with the shared tea website design.
PAPER = "#EAE5D6"
INK = "#302B23"
MUTED = "#6B6252"
LINE = "#C9C1AE"
BAR = "#789077"
SELECTED = "#514A37"

# Transparent matching weights; active preference dimensions are rescaled to 100%.
FLAVOR_WEIGHT = 0.60
BODY_WEIGHT = 0.25
CAFFEINE_WEIGHT = 0.15


def _tokens(value):
    """Split raw comma-separated flavor text into normalized exact-match terms."""
    if value is None or pd.isna(value):
        return set()
    return {note.strip().casefold() for note in str(value).split(",") if note.strip()}


def rank_teas(
    df,
    selected_flavor_notes=(),
    preferred_body="Any",
    preferred_caffeine="Any",
    normalized=None,
):
    """Score and rank teas for the chosen flavor, body, and caffeine preferences.

    `selected_flavor_notes` should be the expanded note list returned by
    Koyou's `render_flavor_atlas()` component. If supplied, `normalized` should
    be the normalized id/note table returned by Koyou's `load_data()` function.

    Flavor credit is the fraction of selected notes listed for each tea. Body
    and qualitative caffeine receive full credit on exact matches. When a
    preference is left at Any, the active weights are renormalized to 100%.
    The score is a preference match, not a rating of tea quality.
    """
    required = {"id", "name_en", "category", "region", "flavor_primary", "body", "caffeine_level"}
    missing = required.difference(df.columns)
    if missing:
        raise ValueError(f"Tea dataframe is missing required columns: {sorted(missing)}")

    work = df.copy().drop_duplicates(subset="id")
    notes = sorted({str(note).strip().casefold() for note in (selected_flavor_notes if selected_flavor_notes is not None else ()) if pd.notna(note) and str(note).strip()})
    body_choice = "" if preferred_body is None else str(preferred_body).strip().casefold()
    caffeine_choice = "" if preferred_caffeine is None else str(preferred_caffeine).strip().casefold()
    use_body = bool(body_choice and body_choice != "any")
    use_caffeine = bool(caffeine_choice and caffeine_choice != "any")

    active_weight = (FLAVOR_WEIGHT if notes else 0.0) + (BODY_WEIGHT if use_body else 0.0) + (CAFFEINE_WEIGHT if use_caffeine else 0.0)
    if active_weight == 0:
        return pd.DataFrame(columns=["rank", "id", "name_en", "category", "region", "match_score", "matched_flavors", "body", "caffeine_level", "flavor_notes"])

    work["_flavor_tokens"] = work["flavor_primary"].map(_tokens)
    numerator = pd.Series(0.0, index=work.index)

    if notes:
        if normalized is not None:
            if not {"id", "note"}.issubset(normalized.columns):
                raise ValueError("normalized must have 'id' and 'note' columns")
            normalized_notes = normalized[["id", "note"]].dropna().copy()
            normalized_notes["_note_key"] = normalized_notes["note"].astype(str).str.strip().str.casefold()
            matched = normalized_notes[normalized_notes["_note_key"].isin(notes)].drop_duplicates(["id", "_note_key"])
            note_counts = matched.groupby("id")["_note_key"].nunique()
            matched_notes = matched.groupby("id")["_note_key"].agg(lambda values: ", ".join(sorted(set(values))))
            work["_matched_count"] = work["id"].map(note_counts).fillna(0)
            work["matched_flavors"] = work["id"].map(matched_notes).fillna("")
            flavor_match = work["_matched_count"] / len(notes)
        else:
            work["matched_flavors"] = work["_flavor_tokens"].map(
                lambda values: ", ".join(sorted(values.intersection(notes)))
            )
            flavor_match = work["_flavor_tokens"].map(
                lambda values: len(values.intersection(notes)) / len(notes)
            )
        numerator += FLAVOR_WEIGHT * flavor_match
    else:
        work["matched_flavors"] = ""

    if use_body:
        numerator += BODY_WEIGHT * work["body"].fillna("").astype(str).str.strip().str.casefold().eq(body_choice)
    if use_caffeine:
        numerator += CAFFEINE_WEIGHT * work["caffeine_level"].fillna("").astype(str).str.strip().str.casefold().eq(caffeine_choice)

    work["match_score"] = (100 * numerator / active_weight).round(1)
    work["flavor_notes"] = work["_flavor_tokens"].map(lambda values: ", ".join(sorted(values)))
    ranked = work.sort_values(["match_score", "name_en", "id"], ascending=[False, True, True]).reset_index(drop=True)
    ranked.insert(0, "rank", range(1, len(ranked) + 1))

    return ranked[["rank", "id", "name_en", "category", "region", "match_score", "matched_flavors", "body", "caffeine_level", "flavor_notes"]]


def records(frame):
    """Convert a dataframe to JSON-compatible Vega-Lite records."""
    return json.loads(frame.to_json(orient="records"))


def ranking_spec(ranked, top_n=15):
    """Build the linked ranking-bar chart; select tea IDs for the comparison heatmap."""
    visible = ranked.head(max(1, int(top_n))).copy()
    data = records(visible[["id", "rank", "name_en", "match_score", "matched_flavors", "flavor_notes", "body", "caffeine_level", "region"]])

    return {
        "$schema": "https://vega.github.io/schema/vega-lite/v5.json",
        "description": "Tea records ranked by how closely their recorded flavor notes, body, and estimated caffeine match the selected preferences.",
        "title": "Top tea matches (up to 15)" if top_n == 15 else f"Top tea matches (up to {max(1, int(top_n))})",
        # Responsive width for the combined Streamlit page.
        "width": "container",
        "height": {"step": 30},
        "background": "transparent",
        "data": {"values": data},
        "params": [{
            "name": "tea_pick",
            "select": {"type": "point", "fields": ["id"], "on": "click", "toggle": "event.shiftKey", "clear": "dblclick"}
        }],
        "mark": {"type": "bar", "cornerRadiusEnd": 2, "cursor": "pointer"},
        "encoding": {
            # Follow the calculated rank, including deterministic ordering for ties.
            "y": {"field": "name_en", "type": "nominal", "sort": {"field": "rank", "order": "ascending"}, "title": None, "axis": {"labelLimit": 240}},
            "x": {"field": "match_score", "type": "quantitative", "title": "Preference match (%)", "scale": {"domain": [0, 100]}, "axis": {"gridColor": LINE}},
            "color": {"condition": {"param": "tea_pick", "empty": False, "value": SELECTED}, "value": BAR},
            "tooltip": [
                {"field": "rank", "type": "quantitative", "title": "Rank"},
                {"field": "name_en", "type": "nominal", "title": "Tea"},
                {"field": "match_score", "type": "quantitative", "title": "Match score (%)", "format": ".1f"},
                {"field": "matched_flavors", "type": "nominal", "title": "Matching flavor notes"},
                {"field": "flavor_notes", "type": "nominal", "title": "Catalog flavors"},
                {"field": "body", "type": "nominal", "title": "Body"},
                {"field": "caffeine_level", "type": "nominal", "title": "Estimated caffeine"},
                {"field": "region", "type": "nominal", "title": "Listed region"}
            ]
        },
        "config": {
            "font": "Arial",
            "view": {"stroke": None},
            "axis": {"labelColor": INK, "titleColor": INK, "gridColor": LINE},
            "title": {"color": INK}
        }
    }


def selected_values(event, param, field):
    """Read selected field values from Streamlit's Vega-Lite selection event."""
    return [
        row[field]
        for row in (getattr(event, "selection", {}) or {}).get(param, [])
        if isinstance(row, dict) and field in row
    ]
