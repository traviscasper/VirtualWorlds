# Smart Columbus 2050 — OSU and CMH scene expansion

## Scope
Two independent scenes added to the existing downtown Smart Columbus project. No continuous city-scale world or downtown-to-airport route is required for this sprint. Preserve the existing downtown scene. Reuse the original player characters, movement/animation controller, eVTOL, materials, UI and 360 capture pipeline wherever available. Do not confuse John Glenn Columbus International Airport (CMH) with Ohio State University Airport (OSU).

## Verified original inputs (private handoff)
The following ZIP archives were retrieved from the project owner's Library on 2026-11-26, opened, and ZIP integrity checked. They are not uploaded here because the connector cannot transfer local binary archives directly and the public repository must not redistribute third-party reference imagery without clearance.
- `OSU_Virtual_Campus_v9_Source.zip` — Library /OSU campus/; 4,408,587 bytes; SHA256 42cc898cd60a388b03e806238c8495b69a97ec29173ee6acde57ff8aef7b4bb6.
  - `OSU_Virtual_Campus_v9/public/data/campus.geojson` (5,637 features, 620 building records per archive documentation); `osm-source.json`; `app/campus/campus-data.json` bundler copy; `app/campus/coordinates.ts`; landmark, stadium and Union modules. Existing model source is preferred.
  - OSM attribution and ODbL 1.0 required. Data documentation identifies 2026-09-13 map extracts and supplemental 2026-05-31 OSM snapshot. Heights and unspecified widths are estimated.
- `Columbus-Airport-Walkthrough.zip` — Library /Airport/; 3,324,582 bytes; SHA256 8ce276a068201d20a460756f8cba144574859b5268d74b93935824df6618b576.
  - `Columbus-Airport-Walkthrough/downloads/Columbus-Airport-Textured.glb` (embedded textures); `model.js`, `app.js`, local Three.js dependencies and `references/{aerial,exterior,lobby,marketplace}.jpg`.
  - The model is in meters but is an approximate architectural study, not a surveyed or official model. Georeference using the published new terminal site plan before integrating. Reference images are for private modeling use pending rights clearance.
  - Run the original walkthrough via `python -m http.server 8000` in the extracted folder.

The existing Columbus2050_360_SmartMobility_Tour.mp4 is a video output, not the game source. Recover the editable downtown gameplay source and original player/vehicle assets from the owner's earlier Claude project before claiming integration. The OSU archive's app/airport is a DIFFERENT airport (OSU airport / VISTA); use the CMH walkthrough for this scene.

## Official reference registry
- OSU Framework 3.0 (approved 2023-08-17): https://pare.osu.edu/framework — overall aerial illustration, district plans, planning principles. Individual projects may require separate approval.
- OSU mapping: https://fits.osu.edu/gis-maps-drones/applications-data ; https://maps.osu.edu/ ; https://fits.osu.edu/kb/how-guide-gis-maps
- City GIS: https://www.columbus.gov/Community/Interactive-Maps
- CMH official renderings/gallery and project details: https://cmhnext.com/ ; https://cmhnext.com/resources/ ; https://cmhnext.com/resources/faqs/ ; https://cmhnext.com/a-look-at-the-progress-new-cmh-terminal/
- Architecture: https://www.gensler.com/projects/john-glenn-columbus-international-airport-terminal
- OSM license: https://www.openstreetmap.org/copyright and https://opendatacommons.org/licenses/odbl/1-0/

Official imagery is not automatically open-licensed. Link rather than republish until cleared. New terminal is planned for early 2029, not a completed baseline. Hyperloop, eVTOL vertiport and speculative automation are FLE 2050 concepts, not announced commitments.

## Scene 02 — Ohio State Smart Campus
- Reuse campus geographic data and existing landmark geometry, concentrating on the Oval, Thompson Library, Ohio Union and pedestrian routes. Preserve geographic placement; use Framework 3.0 for future-context overlays only.
- Playable third-person character walking around the Oval and Ohio Union, with autonomous shuttle, smart crossings, bike/scooter mobility, smart lighting, green stormwater infrastructure, and accessible wayfinding. Optional interactions: call shuttle, inspect energy/water dashboard, select a destination. Label speculative technologies.
- Use a local scene origin from the source: latitude 39.9977 longitude -83.0086; x east, y up, z south, meters. Campus central bounds [west,south,east,north] = [-83.024,39.992,-83.007,40.0062]. Existing OSM full campus bounds [-83.026,39.992,-83.007,40.022].
- 30–60 second 360 gameplay capture: street-level follow cam, shuttle interaction, landmark reveal.

## Scene 03 — John Glenn Columbus International Airport (CMH)
- Reuse the textured new-terminal GLB and editable architecture. Compare aerial, curbside, lobby and marketplace references with the official CMH Next plan. Create a landside arrival plaza, terminal walkthrough and exterior aerial mode. The existing OSM airport data is background context; do not use the old terminal as the new model's footprint.
- Two playable modes: third-person walking in public terminal spaces, and eVTOL third-person chase camera outside the terminal. Illustrative remote landside vertiport separated from conventional aircraft operating areas; no real-world flight guidance.
- Smart baggage demonstration, multimodal wayfinding, electric ground vehicles, accessible check-in kiosks, energy displays, optional conceptual Hyperloop arrival node as a scene transition only.
- CMH study extent [-82.93,39.98,-82.84,40.02] is an illustrative download bbox, not an official airport boundary. Local scene origin approximately latitude 39.998 longitude -82.891; verify terminal placement against official plans before use.
- 30–60 second 360 capture: landside eVTOL arrival, character entry, lobby and marketplace. Render eVTOL as the same vehicle used downtown; no redesign unless asked.

## Integration and acceptance
1. Create independently loadable scenes `osu-campus` and `cmh-terminal` in the same game project. Scene menu/fast travel; do not build the whole region.
2. Import existing character/vehicle models and original controller. Use walkable navmesh and collisions; static architecture, moving vehicles and separate concept overlays.
3. Import GIS via the companion script or the existing verified campus dataset. Use EPSG:4326 as exchange CRS; local metric east/up/south for three.js. Preserve source IDs and data license; use independent origins. Check terminal scale, heading and location against plan; mark estimates.
4. Build mobile controls and desktop keyboard/mouse; maintain smooth performance with instancing, LOD and optimized GLB.
5. Capture true spherical video using six cube faces or a spherical render pass: 3840x1920 minimum, 30fps, equirectangular, stable horizon and continuous left/right seam. Inject YouTube spherical metadata after export, verify it, and inspect multiple orientations.
6. Test each scene individually; keep source code, licensed GIS and asset manifest in Git; use Git LFS or Releases for large cleared binaries. Keep private/uncleared reference images out of the public repository. No source assets have been deleted.

## Claude handoff
Read this file and obtain the two original source archives from the owner. Inspect existing downtown code before selecting framework or refactoring. Build the two playable scenes with shared character/eVTOL systems, use actual GIS and reference-based architecture, and return a working preview, source commit, asset manifest, and two 360 render tests. Report missing assets explicitly; do not substitute generic cities or imply speculative infrastructure is approved. The repository contains the handoff and acquisition script, not yet the full binary scene sources or a finished game.
