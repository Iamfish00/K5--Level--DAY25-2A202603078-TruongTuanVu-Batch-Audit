"""Run box rules and lot rules over a group's six lots, then write batch_report.json.

    python src/batch_checks.py data --out ket-qua/batch_report.json --flags ket-qua/flags.csv
    python src/batch_checks.py data --fixed ket-qua --out ket-qua/batch_report_sau_sua.json

`data` holds lo1 … lo6 from the coach's zip, each with prelabel.json and lidar/<frame>.bin.
With --fixed DIR, a lot whose DIR/lo<n>_fixed.json exists is read from that file instead.

Two kinds of rules, found by name:
  rule_*(box, ctx)        -> list of E codes for one box
  batch_rule_*(lot, ctx)  -> {"flag": bool, "type": "L-…", "evidence": {...}} for a whole lot
`lot` is the list of every box in the lot (all frames). `ctx` gives ctx.points_in(box),
ctx.ground_z(box) and ctx.neighbors(box, r), each read from the frame the box belongs to.
Group 36: three box rules plus four class-level lot rules with leave-one-lot-out
comparisons. Diagnostics retain insufficient-sample and unflagged results.
"""

import argparse
import csv
import json
import math
from pathlib import Path
import re
import statistics
import sys

import numpy as np

# Table 4.3: (min, max) of length, width, height in metres
SIZES = {
    "Car": ((3.8, 5.3), (1.7, 2.1), (1.4, 2.1)),
    "Truck": ((2.0, 16.0), (1.5, 2.6), (0.8, 4.1)),
    "Bus": ((10.0, 18.5), (2.5, 3.1), (3.0, 3.5)),
    "Cyclist": ((1.6, 3.5), (0.5, 1.5), (1.4, 2.0)),
    "Pedestrian": ((0.3, 0.9), (0.3, 0.9), (0.9, 1.95)),
}
# Median box base (z - h/2) per class over the VF reference labels, in metres
REF_BASE = {"Car": -1.74, "Truck": -1.65, "Bus": -1.73, "Cyclist": -1.56, "Pedestrian": -1.46}
LOT_TYPES = ("L-YAW", "L-SIZE", "L-Z", "L-XY", "L-OTHER", "L-NONE")
MAX_RANGE = 50.0


class LotContext:
    """Point clouds and boxes of one lot. Every method takes a box and uses that box's frame."""

    def __init__(self, lot_dir, boxes):
        self.lot_dir = Path(lot_dir)
        self.by_frame = {}
        for box in boxes:
            self.by_frame.setdefault(box["frame"], []).append(box)
        self._points = {}

    def points(self, frame):
        if frame not in self._points:
            path = self.lot_dir / "lidar" / f"{frame}.bin"
            if not path.is_file() or not path.stat().st_size or path.stat().st_size % 16:
                raise ValueError(f"{path}: thiếu hoặc sai kích thước BIN (float32 x 4)")
            self._points[frame] = np.fromfile(path, dtype="<f4").reshape(-1, 4)
        return self._points[frame]

    def footprint(self, box):
        pts = self.points(box["frame"])
        dx, dy = pts[:, 0] - box["x"], pts[:, 1] - box["y"]
        c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
        return pts, abs(c * dx + s * dy), abs(-s * dx + c * dy)

    def points_in(self, box):
        pts, u, v = self.footprint(box)
        return pts[(u <= box["l"] / 2) & (v <= box["w"] / 2) & (abs(pts[:, 2] - box["z"]) <= box["h"] / 2)]

    def ground_z(self, box):
        """5th percentile of the ring 0–4 m around the footprint, or None when the ring is too sparse."""
        pts, u, v = self.footprint(box)
        l, w = box["l"] / 2, box["w"] / 2
        z = pts[(u <= l + 4) & (v <= w + 4) & ((u > l) | (v > w)), 2]
        if len(z) < 12:
            return None
        ground = float(np.percentile(z, 5))
        if np.count_nonzero((z >= ground - 0.1) & (z <= ground + 0.15)) < 12:
            return None
        return ground

    def neighbors(self, box, radius):
        return [o for o in self.by_frame.get(box["frame"], ()) if o is not box
                and math.hypot(o["x"] - box["x"], o["y"] - box["y"]) <= radius]


def base(box):
    return box["z"] - box["h"] / 2


# ---- Box rules (Day 24). Each returns a list of E codes. ----

def rule_base(box, ctx):
    ground = ctx.ground_z(box)
    return ["E2"] if ground is not None and abs(base(box) - ground) > 0.3 else []


def rule_size(box, ctx):
    bounds = [(low * 0.85, high * 1.15) for low, high in SIZES[box["label"]]]
    return ["E3"] if any(not low <= box[k] <= high for k, (low, high) in zip("lwh", bounds)) else []


def rule_points(box, ctx):
    # Few points are a reason to look for E6, but a real object far away or occluded also has few.
    return ["E6"] if len(ctx.points_in(box)) < 5 else []


# ---- Lot rules. Each returns {"flag", "type", "evidence"}. ----

MIN_CLASS = 20


def metrics(boxes, ctx):
    """Collect measurements once; no media or annotations are modified."""
    result = {}
    for cls in SIZES:
        group = [b for b in boxes if b["label"] == cls]
        if not group:
            continue
        ground_errors, offsets, reversals = [], [], []
        for box in group:
            ground = ctx.ground_z(box)
            if ground is not None:
                ground_errors.append(base(box) - ground)
            pts = ctx.points_in(box)
            if len(pts) >= 10:
                # Midpoint of robust extents in box axes, less sensitive than mean
                # to the densely sampled face nearest the sensor. Still biased by occlusion.
                delta = pts[:, :2] - [box["x"], box["y"]]
                c, sn = math.cos(box["yaw"]), math.sin(box["yaw"])
                local = delta @ np.array([[c, -sn], [sn, c]])
                mid = (np.percentile(local, 2, axis=0) + np.percentile(local, 98, axis=0)) / 2
                offsets.append(float(np.linalg.norm(mid)))
            if cls == "Cyclist":
                cars = [o for o in ctx.neighbors(box, 8) if o["label"] == "Car"]
                if cars:
                    car = min(cars, key=lambda o: (math.hypot(o["x"]-box["x"], o["y"]-box["y"]), o["box_id"]))
                    angle = abs((box["yaw"] - car["yaw"] + math.pi) % math.tau - math.pi)
                    reversals.append(angle > math.radians(135))
        result[cls] = {
            "n": len(group), "median_base": statistics.median(base(b) for b in group),
            "dimensions": {k: statistics.median(b[k] for b in group) for k in "lwh"},
            "inside_ratio": sum(all(lo <= b[k] <= hi for k,(lo,hi) in zip("lwh", SIZES[cls])) for b in group)/len(group),
            "ground_n": len(ground_errors), "ground_error": statistics.median(ground_errors) if ground_errors else None,
            "center_n": len(offsets), "center_offset": statistics.median(offsets) if offsets else None,
            "yaw_n": len(reversals), "reverse_ratio": sum(reversals)/len(reversals) if reversals else None,
        }
    return result


def evaluate(lot, ctx, kind):
    evidence, flagged = {}, False
    for cls, current in ctx.measurements.items():
        peers = [m[cls] for name,m in ctx.all_measurements.items()
                 if name != ctx.name and cls in m and m[cls]["n"] >= MIN_CLASS]
        row = dict(current, reference_base=REF_BASE[cls], peer_lots=len(peers), flag=False)
        ready = current["n"] >= MIN_CLASS and len(peers) >= 2
        if kind == "L-SIZE" and ready:
            ratios = {k: current["dimensions"][k]/statistics.median(p["dimensions"][k] for p in peers) for k in "lwh"}
            row["dimension_ratios"] = ratios
            # A low table pass rate shared by the model is not a lot-specific fault.
            row["peer_inside_ratio"] = statistics.median(p["inside_ratio"] for p in peers)
            row["flag"] = (any(abs(v-1)>0.15 for v in ratios.values())
                           or (current["inside_ratio"] < .8 and row["peer_inside_ratio"]-current["inside_ratio"] > .25))
        elif kind in {"L-Z", "L-XY"}:
            field, count, threshold, contrast = (("ground_error", "ground_n", .30, .20) if kind == "L-Z"
                                                else ("center_offset", "center_n", .30, .15))
            valid = [p[field] for p in peers if p[count] >= MIN_CLASS and p[field] is not None]
            ready = ready and current[count] >= MIN_CLASS and len(valid) >= 2
            if ready:
                reference = statistics.median(valid)
                row["peer_median"] = reference
                row["difference"] = current[field]-reference
                row["flag"] = (abs(current[field])>threshold and abs(current[field]-reference)>contrast
                               if kind == "L-Z" else current[field]>threshold and current[field]-reference>contrast)
        elif kind == "L-YAW":
            valid = [p["reverse_ratio"] for p in peers if p["yaw_n"]>=10 and p["reverse_ratio"] is not None]
            ready = ready and cls == "Cyclist" and current["yaw_n"]>=10 and len(valid)>=2
            if ready:
                reference=statistics.median(valid)
                row["peer_reverse_ratio"]=reference
                row["flag"]=current["reverse_ratio"]>.5 and current["reverse_ratio"]-reference>=.25
        row["status"] = "candidate_requires_visual_check" if row["flag"] else ("no_lot_specific_signal" if ready else "insufficient_evidence")
        evidence[cls] = row
        flagged |= row["flag"]
    return {"flag": flagged, "type": kind if flagged else "L-NONE", "evidence": evidence}


def batch_rule_base(lot, ctx):
    return evaluate(lot, ctx, "L-Z")


def batch_rule_size(lot, ctx):
    return evaluate(lot, ctx, "L-SIZE")


def batch_rule_yaw(lot, ctx):
    return evaluate(lot, ctx, "L-YAW")


def batch_rule_center(lot, ctx):
    return evaluate(lot, ctx, "L-XY")


def read_lot(path):
    """Boxes of one lot file. box_id is p<n>, the box's position in its frame, as prelabel.py push and to-csv use."""
    doc = json.loads(Path(path).read_text(encoding="utf-8"))
    boxes = []
    for frame, items in sorted(doc["frames"].items()):
        if re.fullmatch(r"s\d{2}f\d{2}", frame) is None:
            raise ValueError(f"{path}: tên frame không đúng dạng sSSfII: {frame}")
        for n, raw in enumerate(items, 1):
            box = {k: float(raw[src]) for k, src in
                   (("x", "x"), ("y", "y"), ("z", "z"), ("l", "length"), ("w", "width"), ("h", "height"))}
            box["yaw"] = float(raw["yaw"]) % math.tau
            if not all(map(math.isfinite, box.values())) or min(box["l"], box["w"], box["h"]) <= 0:
                raise ValueError(f"{path} frame {frame} hộp {n}: số không hữu hạn hoặc kích thước <= 0")
            if raw["label"] not in SIZES:
                raise ValueError(f"{path} frame {frame} hộp {n}: lớp lạ {raw['label']!r}")
            if math.hypot(box["x"], box["y"]) > MAX_RANGE:
                continue
            boxes.append(dict(box, frame=frame, label=raw["label"], score=raw.get("score"),
                              box_id=f"p{n}"))
    return boxes


def find_lots(data_dir, fixed_dir=None):
    lots = {}
    for lot_dir in sorted(Path(data_dir).glob("lo*"), key=lambda p: (len(p.name), p.name)):
        if re.fullmatch(r"lo\d+", lot_dir.name) and (lot_dir / "prelabel.json").is_file():
            fixed = Path(fixed_dir) / f"{lot_dir.name}_fixed.json" if fixed_dir else None
            lots[lot_dir.name] = (lot_dir, fixed if fixed and fixed.is_file() else lot_dir / "prelabel.json")
    if not lots:
        raise ValueError(f"{data_dir}: không thấy lo<n>/prelabel.json")
    return lots


def class_table(name, boxes):
    rows = []
    for cls in SIZES:
        group = [b for b in boxes if b["label"] == cls]
        if not group:
            continue
        med = {k: statistics.median(b[k] for b in group) for k in "lwh"}
        inside = sum(all(low <= b[k] <= high for k, (low, high) in zip("lwh", SIZES[cls])) for b in group)
        rows.append((name, cls, len(group), *(round(med[k], 2) for k in "lwh"),
                     round(inside / len(group), 2), round(statistics.median(base(b) for b in group), 2)))
    return rows


def run(lots):
    box_rules = [(n, f) for n, f in globals().items() if n.startswith("rule_") and callable(f)]
    lot_rules = [(n, f) for n, f in globals().items() if n.startswith("batch_rule_") and callable(f)]
    report, flags, table = [], [], []
    loaded = {name: read_lot(path) for name, (_, path) in lots.items()}
    contexts = {name: LotContext(lots[name][0], boxes) for name, boxes in loaded.items()}
    measured = {name: metrics(loaded[name], ctx) for name, ctx in contexts.items()}
    for name, (lot_dir, path) in lots.items():
        boxes, ctx = loaded[name], contexts[name]
        ctx.name, ctx.measurements, ctx.all_measurements = name, measured[name], measured
        for box in boxes:
            for rule_name, rule in box_rules:
                flags.extend((name, box["frame"], box["box_id"], box["label"], code, rule_name)
                             for code in rule(box, ctx))
        entries = []
        diagnostics = {}
        flag_rates = {}
        for cls in SIZES:
            n = sum(b["label"] == cls for b in boxes)
            if n:
                counts = {}
                for lot_name, frame, box_id, label, code, rule_name in flags:
                    if lot_name == name and label == cls:
                        counts.setdefault(code, set()).add((frame, box_id))
                flag_rates[cls] = {"n": n, "codes": {code: {"count": len(ids), "ratio": len(ids)/n}
                                                        for code, ids in counts.items()}}
        diagnostics["box_flag_rates"] = flag_rates
        for rule_name, rule in lot_rules:
            result = rule(boxes, ctx)
            if result.get("type") not in LOT_TYPES or not isinstance(result.get("evidence", {}), dict):
                raise ValueError(f"{rule_name} trả type ngoài {LOT_TYPES} hoặc evidence không phải dict")
            diagnostics[rule_name] = result.get("evidence", {})
            if result.get("flag"):
                entries.append({"lot": name, "flag": True, "type": result["type"],
                                "evidence": result.get("evidence", {}), "rule": rule_name})
        report.extend(entries or [{"lot": name, "flag": False, "type": "L-NONE", "evidence": diagnostics}])
        for entry in entries:
            entry["diagnostics"] = diagnostics
        table.extend(class_table(name, boxes))
    return report, flags, table


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("data", type=Path, help="thư mục chứa lo1 … lo6")
    parser.add_argument("--fixed", type=Path, help="thư mục có lo<n>_fixed.json để dùng thay prelabel.json")
    parser.add_argument("--out", type=Path, default=Path("batch_report.json"))
    parser.add_argument("--flags", type=Path, help="ghi cờ từng box ra CSV")
    args = parser.parse_args()
    try:
        report, flags, table = run(find_lots(args.data, args.fixed))
    except (OSError, ValueError, KeyError) as exc:
        parser.exit(2, f"{exc}\n")
    args.out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if args.flags:
        with args.flags.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.writer(handle)
            writer.writerow(("lot", "frame", "box_id", "class", "code", "rule"))
            writer.writerows(flags)
    print("lot | class | n | l | w | h | trong_bang_4_3 | base")
    for row in table:
        print(" | ".join(map(str, row)))
    flagged = [f"{e['lot']}:{e['type']}" for e in report if e["flag"]]
    print(f"{len(flags)} cờ box, lô có cờ: {', '.join(flagged) or 'không'} -> {args.out}", file=sys.stderr)


if __name__ == "__main__":
    main()
