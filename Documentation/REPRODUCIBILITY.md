# Reproduction scope

## Use the atlas

The QGZ, reconstructed GPKG, QML/SVG files, user documentation, source register and checksums reproduce the delivered analytical dataset and map configuration. Intermediate processing layers are not required for opening it. The local ZIP builder produces an ordinary archive containing the restored database.

## Source evidence

The source_metadata directory contains the extracts and companion metadata supplied by the author. DGM1/nDOM1 raster tiles themselves are not included. The LGL inventories identify the supplied companion filenames; exact consumed input files, hashes and final processing-run linkage are not established solely by those lists.

The supplied OSM roads ZIP contains a DBF attribute table only, without matching shapefile geometry components. These supplied materials therefore do not constitute a complete upstream rebuild kit.

## Methods

Nine redacted historical reference snapshots describe the principal processing methods. They are readable .py.txt files, not a supported executable pipeline. Earlier counts, layer names and parameter variants must be distinguished from the final edition. Exact environment versions, ordered final script revisions and all input snapshots remain necessary for a full independent recomputation.

## Rights and dates

Use SOURCES_AND_RIGHTS.md for attribution and licences. Public download availability is not a substitute for source-specific conditions. Dataset processing status remains 15 September 2026. The 27 October 2026 packaging review and replacement symbols do not recalculate elevations, shade, UTCI, wind or noise.

The data quality revision of 29 December 2026 recalculated building footprints, endpoint elevations and the values derived from them (slope, shade, UTCI, wind index). Its additional input files are listed with SHA-256 in source_metadata/revision_2026-12-29.csv.

The data quality revision of 30 December 2026 updated the OpenStreetMap attributes of the network segments (surface, smoothness, width, lighting, wheelchair, access and related fields), shade and UTCI values. Its input files are listed with SHA-256 in source_metadata/revision_2026-12-30.csv; methods/METHOD_REVIEW.md, item 9, describes the calculation.

The data quality revision of 31 December 2026 updated the district analysis in results/; the atlas data are unchanged. methods/METHOD_REVIEW.md, item 10, gives the selection rule.
