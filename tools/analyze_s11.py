#!/usr/bin/env python3
"""Analyze real exported S11 data. Standard library only; no EM simulation.
Usage: python tools/analyze_s11.py data.csv --out results/processed
Input must have frequency_ghz,s11_db columns, negative S11 magnitude in dB.
"""
import argparse
import csv
import hashlib
import html
import json
import math
from pathlib import Path


def load_csv(path):
    with Path(path).open(encoding='utf-8-sig', newline='') as f:
        reader = csv.DictReader(f)
        if not {'frequency_ghz', 's11_db'}.issubset(reader.fieldnames or []):
            raise ValueError('Required CSV columns: frequency_ghz,s11_db')
        try:
            rows = [(float(r['frequency_ghz']), float(r['s11_db'])) for r in reader]
        except (ValueError, TypeError) as exc:
            raise ValueError('CSV rows must contain numeric frequency_ghz and s11_db values') from exc
    if len(rows) < 2:
        raise ValueError('At least two data samples are required.')
    if not all(math.isfinite(x) and math.isfinite(y) and x > 0 for x, y in rows):
        raise ValueError('Data must be finite; frequency must be positive GHz.')
    if any(y > 0 for _, y in rows):
        raise ValueError('Positive S11 dB detected. Check passive-network data and sign convention.')
    if any(rows[i][0] >= rows[i+1][0] for i in range(len(rows)-1)):
        raise ValueError('Frequency must be strictly increasing, with no duplicates.')
    return rows


def metrics(rows, threshold=-10.0):
    if not math.isfinite(threshold) or threshold >= 0:
        raise ValueError('Threshold must be a finite negative dB value')
    if len(rows) < 2:
        raise ValueError('At least two samples are required')
    if not all(math.isfinite(x) and math.isfinite(y) and x > 0 and y <= 0 for x,y in rows):
        raise ValueError('Samples must be finite passive S11 dB values at positive GHz frequencies')
    if any(a[0] >= b[0] for a,b in zip(rows, rows[1:])):
        raise ValueError('Frequency samples must be strictly increasing')
    fmin, smin = min(rows, key=lambda r: r[1])
    bands = []
    start = rows[0][0] if rows[0][1] <= threshold else None
    left_clipped = start is not None
    has_below = rows[0][1] < threshold
    def append_band(end, right_clipped):
        if start is not None and end > start and has_below:
            bands.append({'low_ghz': start, 'high_ghz': end,
                          'bandwidth_mhz': (end-start)*1000,
                          'range_limited': left_clipped or right_clipped})
    for (x0, y0), (x1, y1) in zip(rows, rows[1:]):
        inside0, inside1 = y0 <= threshold, y1 <= threshold
        if not inside0 and inside1:
            start = x0 + (threshold-y0)*(x1-x0)/(y1-y0)
            left_clipped, has_below = False, y1 < threshold
        elif inside0 and not inside1:
            cross = x0 + (threshold-y0)*(x1-x0)/(y1-y0)
            append_band(cross, False)
            start, has_below = None, False
        elif inside1:
            has_below = has_below or y1 < threshold
    if start is not None:
        append_band(rows[-1][0], True)
    gamma = 10**(smin/20)
    return {'sample_count': len(rows), 'frequency_range_ghz': [rows[0][0], rows[-1][0]],
            'sample_min_frequency_ghz': fmin, 'sample_min_s11_db': smin,
            'sample_min_at_sweep_edge': fmin in [rows[0][0], rows[-1][0]],
            'vswr_at_sample_min': (1+gamma)/(1-gamma) if gamma < 1 else None,
            'reflected_power_fraction_at_sample_min': gamma**2,
            'threshold_db': threshold, 'bands': bands,
            'method': 'Sample minimum; linear threshold interpolation. A band must contain a value strictly below threshold; threshold-only contacts are excluded. Sweep-boundary intervals are range-limited.',
            'validation_note': 'Processing does not establish solver completion, convergence or physical validity.'}


def svg_plot(rows, title):
    left, top, width, height = 90, 90, 820, 390
    xmin, xmax = rows[0][0], rows[-1][0]
    ymin = min(-15.0, math.floor(min(y for _, y in rows)/5)*5-5)
    ymax = 0.0
    X = lambda x: left+(x-xmin)/(xmax-xmin)*width
    Y = lambda y: top+(ymax-y)/(ymax-ymin)*height
    out = ['<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="580" viewBox="0 0 1000 580">',
           '<rect width="1000" height="580" fill="white"/>',
           '<g font-family="Arial,sans-serif" fill="#20354b">',
           f'<text x="90" y="38" font-size="22">{html.escape(title)}</text>',
           '<text x="90" y="63" font-size="13">S-parameter magnitude · Frequency in GHz</text>']
    for i in range(6):
        f = xmin+(xmax-xmin)*i/5
        x = X(f)
        out += [f'<path d="M{x:.2f},{top} V{top+height}" stroke="#dce3eb"/>',
                f'<text x="{x:.2f}" y="505" text-anchor="middle" font-size="13">{f:.4g}</text>']
        yv = ymin+(ymax-ymin)*i/5
        yy = Y(yv)
        out += [f'<path d="M{left},{yy:.2f} H{left+width}" stroke="#dce3eb"/>',
                f'<text x="78" y="{yy+4:.2f}" text-anchor="end" font-size="13">{yv:.3g}</text>']
    out += [f'<rect x="{left}" y="{top}" width="{width}" height="{height}" fill="none" stroke="#20354b"/>',
            f'<path d="M{left},{Y(-10):.2f} H{left+width}" stroke="#ae4c38" stroke-dasharray="6 5"/>',
            f'<text x="{left+width-5}" y="{Y(-10)-7:.2f}" text-anchor="end" font-size="12" fill="#ae4c38">−10 dB</text>',
            '<polyline fill="none" stroke="#126e9b" stroke-width="2" points="'+' '.join(f'{X(x):.3f},{Y(y):.3f}' for x,y in rows)+'"/>',
            '<text x="500" y="540" text-anchor="middle" font-size="16">Frequency (GHz)</text>',
            '<text transform="translate(25,285) rotate(-90)" text-anchor="middle" font-size="16">S11 (dB)</text>',
            '</g></svg>']
    return '\n'.join(out)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('csv_file', type=Path)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--title', default='S11 — exported simulation data')
    args = parser.parse_args()
    rows = load_csv(args.csv_file)
    result = metrics(rows)
    result['source_file'] = args.csv_file.name
    result['source_sha256'] = hashlib.sha256(args.csv_file.read_bytes()).hexdigest()
    args.out.mkdir(parents=True, exist_ok=True)
    (args.out/'s11_metrics.json').write_text(json.dumps(result, indent=2, allow_nan=False)+'\n', encoding='utf-8')
    (args.out/'s11.svg').write_text(svg_plot(rows, args.title), encoding='utf-8')
    print(json.dumps(result, indent=2, allow_nan=False))


if __name__ == '__main__':
    main()
