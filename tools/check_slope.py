"""List segments with implausible slope and write Documentation/SLOPE_ANOMALIES.csv. Atlas data are only read."""
from collections import Counter
from pathlib import Path
import csv, re, sqlite3, struct

ROOT = Path(__file__).resolve().parents[1]
FIELDS = ['atlas_id', 'osm_id', 'fclass', 'bridge', 'tunnel', 'length_m', 'elev_start', 'elev_end', 'slope_pct']
ENVELOPE = [0, 32, 48, 48, 64]


def endpoints(blob):
    """First and last point of a GeoPackage LINESTRING."""
    start = 8 + ENVELOPE[blob[3] >> 1 & 7]
    order = '<' if blob[start] else '>'
    kind, count = struct.unpack_from(order + 'II', blob, start + 1)
    if kind != 2:
        raise ValueError('Expected a 2D LINESTRING')
    return [struct.unpack_from(order + 'dd', blob, start + 9 + 16 * i) for i in (0, count - 1)]


def tile(point):
    return f'{int(point[0] // 1000)}_{int(point[1] // 1000)}'


def main():
    inventory = (ROOT / 'source_metadata/lgl/DGM1_file_inventory.csv').read_text()
    supplied = set(re.findall(r'dgm1_32_(\d+_\d+)_', inventory))
    con = sqlite3.connect((ROOT / 'Fussgaengeratlas_Stuttgart.gpkg').as_uri() + '?mode=ro', uri=True)
    rows, zero, total = [], Counter(), Counter()
    for *values, blob in con.execute(f'select {",".join(FIELDS)}, geom from Pedestrian_Network'):
        row = dict(zip(FIELDS, values))
        missing = set()
        for point, height in zip(endpoints(blob), (row['elev_start'], row['elev_end'])):
            total[tile(point)] += 1
            if height == 0:
                zero[tile(point)] += 1
                missing.add(tile(point))
        if missing:
            row['finding'] = 'terrain_missing_one_end' if row['slope_pct'] else 'terrain_missing_both_ends'
        elif (row['slope_pct'] or 0) > 60:
            row['finding'] = 'over_60_percent'
        else:
            continue
        rows.append(row | {'missing_tiles': ' '.join(sorted(missing))})
    con.close()

    for name in sorted(zero):
        state = 'supplied' if name in supplied else 'not among the supplied DGM1 tiles'
        print(f'Tile {name}: {zero[name]} of {total[name]} endpoints have height 0, {state}')
    for finding, count in Counter(r['finding'] for r in rows).items():
        length = sum(r['length_m'] for r in rows if r['finding'] == finding) / 1000
        print(f'{finding}: {count} segments, {length:.2f} km')
    with (ROOT / 'Documentation/SLOPE_ANOMALIES.csv').open('w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, ['finding', *FIELDS, 'missing_tiles'], lineterminator='\n')
        writer.writeheader()
        writer.writerows(sorted(rows, key=lambda r: (r['finding'], -r['slope_pct'], r['atlas_id'])))


if __name__ == '__main__':
    main()
