#!/usr/bin/env python3
"""Extract the verified OSU GIS archive and optionally obtain CMH public OSM context.

Python 3.10+. For CMH download: pip install 'osmnx>=2,<3'
Example: python prepare_gis.py --osu-zip OSU_Virtual_Campus_v9_Source.zip --fetch-cmh
Outputs are WGS84, not surveyed terminal/flight data. ODbL applies.
"""
import argparse
import hashlib
import json
from pathlib import Path
from zipfile import ZipFile
from datetime import datetime, timezone

OSU_HASH = "42cc898cd60a388b03e806238c8495b69a97ec29173ee6acde57ff8aef7b4bb6"
CMH_BBOX = (-82.93, 39.98, -82.84, 40.02)
LICENSE = "https://opendatacommons.org/licenses/odbl/1-0/"
ATTRIBUTION = "© OpenStreetMap contributors"

def write_json(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--osu-zip", type=Path)
    p.add_argument("--fetch-cmh", action="store_true")
    p.add_argument("--out", type=Path, default=Path("gis"))
    a = p.parse_args()
    if not a.osu_zip and not a.fetch_cmh:
        p.error("Provide --osu-zip and/or --fetch-cmh")
    a.out.mkdir(parents=True, exist_ok=True)
    if a.osu_zip:
        actual_hash = hashlib.sha256(a.osu_zip.read_bytes()).hexdigest()
        if actual_hash != OSU_HASH:
            raise ValueError("OSU ZIP differs from the verified source; inspect before use")
        with ZipFile(a.osu_zip) as z:
            names = z.namelist()
            def extract(suffix, dest):
                matches = [n for n in names if n.endswith(suffix)]
                if len(matches) != 1:
                    raise ValueError(f"Expected one {suffix}, found {len(matches)}")
                (a.out / dest).write_bytes(z.read(matches[0]))
            extract("/public/data/campus.geojson", "osu-campus.geojson")
            extract("/public/data/osm-source.json", "osu-osm-source.json")
            extract("/public/data/README.md", "osu-data-provenance.md")
        fc = json.loads((a.out / "osu-campus.geojson").read_text(encoding="utf-8"))
        assert fc["type"] == "FeatureCollection" and len(fc["features"]) == 5637
        print("OSU: 5,637 verified features")
    if a.fetch_cmh:
        import osmnx as ox
        tags = {"building": True, "highway": True, "aeroway": True,
                "landuse": ["grass", "commercial", "industrial"],
                "natural": ["water", "wood"], "amenity": ["parking"]}
        gdf = ox.features.features_from_bbox(CMH_BBOX, tags)
        gdf = gdf.to_crs("EPSG:4326")
        gdf = gdf.reset_index()
        # Keep all public mapped geometry; new terminal design is a separate overlay.
        data = json.loads(gdf.to_json(drop_id=True))
        data["attribution"] = ATTRIBUTION
        data["license"] = LICENSE
        data["retrieved"] = datetime.now(timezone.utc).isoformat()
        data["bbox"] = list(CMH_BBOX)
        data["status"] = "public OSM baseline; new terminal placement must be verified against CMH Next"
        write_json(a.out / "cmh-context.geojson", data)
        write_json(a.out / "cmh-data-provenance.json", {
            "source": "OpenStreetMap via OSMnx/Overpass", "attribution": ATTRIBUTION,
            "license": LICENSE, "bbox": CMH_BBOX, "crs": "EPSG:4326",
            "retrieved": data["retrieved"], "feature_count": len(data["features"]),
            "query_tags": tags, "limitations": "Completeness and currency vary; not official aviation or terminal geometry."
        })
        print(f"CMH: {len(data['features'])} OSM features")
if __name__ == "__main__":
    main()
