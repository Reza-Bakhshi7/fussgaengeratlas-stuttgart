# Technical verification and scope

## Delivered data, checked 26 October 2026

SQLite integrity and foreign-key checks passed for the delivered GeoPackage. All 21 feature layers use EPSG:25832; the main network has 69,769 unique non-null atlas IDs. Seven thematic tables matched the main network on identifiers, geometry bytes and every shared attribute. The database contains 21 embedded default styles. Numerical data and the compressed database parts were not changed during the 27 October publication preparation.

## Publication packaging, checked 27 October 2026

All eleven replacement SVGs parse and render as independent vector images; filenames and project references are preserved. The QGIS project XML is unchanged; its embedded favourite-arrow reference was redirected to the replacement SVG. The embedded style SQLite database passes its integrity check. New source notes, handbook text, companion-file inventories and manifest entries were reviewed. Both handbooks were rendered for layout inspection.

The root checksum manifest covers its listed delivery/documentation files. Additional author-supplied source extracts are catalogued separately in source_metadata/INVENTORY.csv by Git blob identity and size. A recorded checksum or object identity confirms bytes, not rights or scientific correctness.

## Data quality revision, checked 31 December 2026

The GeoPackage is identical to the previous edition. The selection rule was tested on all 69,769 segments. The district network has 60,870 segments and 4,228.7 km in 23 districts. Recalculating the previous edition with the same code reproduces its published workbook and ranking. The workbook, the slides and their 16 district maps were updated from the same values.

## Data quality revision, checked 30 December 2026

SQLite integrity and foreign-key checks pass. The main network keeps 69,769 unique atlas IDs and unchanged geometries; all seven thematic tables match it on identifiers, geometry bytes and every shared attribute. All other layers are identical to the previous edition. 69,555 segments carry the attributes of the OSM way they lie on; 214 segments whose way is not in the extract have no OSM attributes. Every segment outside the forest class has shade and UTCI values. Recalculating the previous edition with the same code reproduces its published district shares and ranking. The district workbook, the slides and their 16 affected maps were updated from the same values.

## Data quality revision, checked 29 December 2026

SQLite integrity and foreign-key checks pass. The main network keeps 69,769 unique atlas IDs and unchanged geometries; all seven thematic tables match it on identifiers, geometry bytes and every shared attribute. Every segment has endpoint elevations and a wind index. The layer Buildings has 122,877 features. Recalculating the previous edition with the same code reproduces its published district shares and ranking. The winter shade calculation was compared with an independent area-based calculation on 500 segments: mean difference 0.02 percentage points. The district workbook, the slides and their 21 affected maps were updated from the same values.

## Limits

Fresh interactive QGIS rendering, a complete geometry/topology audit and an upstream scientific rerun remain outside these checks. See PUBLICATION_REVIEW.md and methods/METHOD_REVIEW.md for the limits and remaining source-record questions.
