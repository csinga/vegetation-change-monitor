"""Seasonal greenness or sustained clearing?."""

from datetime import date
from collections import defaultdict


def ndvi(nir, red):
    if not (0 <= nir <= 1 and 0 <= red <= 1):
        raise ValueError("Reflectance must be scaled to [0,1]")
    return (nir-red)/(nir+red) if nir+red else None


def analyze(data):
    if not 0 < data['drop'] <= 2:
        raise ValueError('Invalid decline threshold')
    by_parcel = defaultdict(dict)
    for row in data["observations"]:
        d = date.fromisoformat(row["date"])
        key = d.year * 12 + d.month - 1
        series = by_parcel[row["parcel"]]
        if key in series:
            raise ValueError("Supply one composite per parcel and month")
        series[key] = None if row["cloud"] else ndvi(row["nir"], row["red"])
    result = {}
    for name, series in by_parcel.items():
        pairs, flags = [], []
        for t, current in sorted(series.items()):
            previous = series.get(t-12)
            if current is None or previous is None:
                continue
            delta = current-previous
            if delta <= -data["drop"]:
                flags.append(t)
            pairs.append(dict(month=f"{t//12}-{t%12+1:02d}", ndvi=round(current,4),
                              change=round(delta,4)))
        consecutive = any(b-a==1 for a,b in zip(flags,flags[1:]))
        status = ("review sustained decline" if consecutive else
                  "insufficient pairs" if len(pairs)<2 else
                  "isolated decline" if flags else "no threshold crossing")
        result[name] = dict(status=status, comparisons=pairs)
    return result

def main():
    import argparse
    import json
    from pathlib import Path

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, nargs="?", default=Path(__file__).with_name("example.json"))
    parser.add_argument("-o", "--output", type=Path)
    args = parser.parse_args()
    try:
        payload = json.loads(args.input.read_text(encoding="utf-8"))
        report = analyze(payload)
        output = json.dumps(report, ensure_ascii=False, indent=2, allow_nan=False)
        if args.output:
            args.output.write_text(output + "\n", encoding="utf-8")
        else:
            print(output)
    except (ValueError, KeyError, TypeError, OSError, IndexError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
