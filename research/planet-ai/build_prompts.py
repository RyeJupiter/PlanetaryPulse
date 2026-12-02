"""Generate per-project Planet AI prompt sheets from projects.geojson + templates.yaml.

Usage:  python research/planet-ai/build_prompts.py
Output: research/planet-ai/projects/<id>.md (overwritten each run; don't hand-edit)
"""
from pathlib import Path
import json
import re

import yaml

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
GEOJSON = ROOT / "assets" / "data" / "projects.geojson"
ARCHIVE_START = 2017  # Planet AI app imagery starts Jan 2017 (pai-001 run, 2026-12-02)

TAGS = {
    "tag_water": {"water-harvesting", "check-dams", "half-moons", "leaky-weirs", "beaver-dam-analog",
                  "watershed", "stream-rehabilitation", "floodplain-reconnection", "river-restoration",
                  "groundwater", "desert-regreening"},
    "tag_grazing": {"regenerative-grazing", "holistic-management", "holistic-grazing", "rangeland",
                    "savanna", "grass-fed", "grassfed", "mixed-livestock", "sheep-integration"},
    "tag_crop": {"row-crop", "orchard", "vineyard", "no-till", "cover-crops", "dryland-wheat",
                 "vegetables", "citrus", "regenerative-farm", "dairy"},
    "tag_rewild": {"rewilding", "beaver-reintroduction"},
}
STRUCTURES = {
    "half-moons": "half-moon earthworks", "check-dams": "check dams or johads",
    "leaky-weirs": "leaky weirs", "beaver-dam-analog": "beaver dams or dam analogs",
    "water-harvesting": "terraces, swales, ponds or check dams",
}


def centroid(geom):
    c = geom["coordinates"]
    if geom["type"] == "Point":
        return c[1], c[0]
    ring = c[0] if geom["type"] == "Polygon" else c[0][0]
    xs, ys = [p[0] for p in ring], [p[1] for p in ring]
    return (min(ys) + max(ys)) / 2, (min(xs) + max(xs)) / 2


def is_big(size):
    s = (size or "").lower()
    if "km" in s or "villages" in s or "hundreds" in s or "farms" in s:
        return True
    m = re.search(r"([\d,]+)\s*(ha|acres)", s)
    if m:
        n = float(m.group(1).replace(",", ""))
        ha = n if m.group(2) == "ha" else n * 0.405
        return ha > 5000
    return False


def main():
    tpl = yaml.safe_load((HERE / "templates.yaml").read_text(encoding="utf-8"))
    fmt = tpl["format"].strip()
    feats = json.loads(GEOJSON.read_text(encoding="utf-8"))["features"]
    out = HERE / "projects"
    out.mkdir(exist_ok=True)

    for f in feats:
        p = f["properties"]
        tags = set((p.get("tags") or "").split(","))
        lat, lon = centroid(f["geometry"])
        start = p.get("intervention_start")
        start_year = int(start[:4]) if start else None
        from_year = max(start_year or ARCHIVE_START, ARCHIVE_START)
        if start_year and start_year > ARCHIVE_START:
            from_year = max(ARCHIVE_START, start_year - 2)  # keep ~2 yrs of before

        flags = {"always"} | {k for k, v in TAGS.items() if tags & v}
        if not start:
            flags.add("no_start_date")
        structures = ", ".join(v for k, v in STRUCTURES.items() if k in tags) or "terraces, swales, ponds or check dams"

        vals = dict(name=p["name"], lat=f"{lat:.4f}", lon=f"{lon:.4f}", size=p.get("size", "size unknown"),
                    from_year=from_year, structures=structures, start=start, format=fmt)

        notes = []
        if start_year and start_year < ARCHIVE_START:
            notes.append(tpl["notes"]["pre_archive"].format(**vals))
        if is_big(p.get("size")):
            notes.append(tpl["notes"]["big_area"].format(**vals))
        if "approximate" in (p.get("history_note") or "").lower():
            notes.append(tpl["notes"]["approx_pin"])

        lines = [
            "---",
            f"project_id: {p['id']}",
            f"name: \"{p['name']}\"",
            f"center: [{vals['lat']}, {vals['lon']}]",
            f"intervention_start: {start or 'unknown'}",
            f"compare_from: {from_year}",
            f"modules: [{', '.join(k for k, m in tpl['modules'].items() if m['when'] in flags)}]",
            "generated_by: build_prompts.py (do not hand-edit)",
            "---",
            f"# Planet AI prompts: {p['name']}",
            "",
            f"Tags: {p.get('tags', '')}",
            "",
        ]
        for n in notes:
            lines += [f"> **Note:** {n}", ""]
        lines += ["Save each answer to `runs/" + p["id"] + "/<YYYY-MM-DD>_<module>.md` using `runs/_TEMPLATE.md`.", ""]
        for key, m in tpl["modules"].items():
            if m["when"] not in flags:
                continue
            lines += [f"## {key} (v{m['version']})", "", "```", m["prompt"].format(**vals).strip(), "```", ""]
        (out / f"{p['id']}.md").write_text("\n".join(lines), encoding="utf-8")
        print(f"{p['id']:10s} {sorted(flags - {'always'})}")


if __name__ == "__main__":
    main()
