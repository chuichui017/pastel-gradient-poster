"""Check measured poster boxes against the same table the agent reads."""
import argparse
import json
import math
from pathlib import Path
import sys


def read_limits():
    path = Path(__file__).resolve().parents[1] / "compositions" / "scale.md"
    keys = ("单品", "双品", "三件及以上", "题字")
    rows = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        parts = [p.strip() for p in line.strip("|").split("|")]
        if parts[0] not in keys:
            continue
        values = [tuple(map(int, cell.split("×"))) for cell in parts[1:] if cell != "—"]
        if (len(values) != (2 if parts[0] == "题字" else 3)
                or any(len(v) != 2 or min(v) <= 0 or max(v) > 100 for v in values)):
            raise ValueError("上限表格式错误")
        rows[parts[0]] = values
    return [rows[k] for k in keys]


def valid(values, length):
    return (isinstance(values, list) and len(values) == length
            and all(type(v) in (float, int) and math.isfinite(v) for v in values))


def check(data, plan=False):
    groups = ("items", "supports", "props", "title", "accents")
    if not isinstance(data, dict) or set(data).difference(groups + ("canvas", "vertical")):
        raise ValueError("请提供说明中的字段，检查是否拼错")
    if not valid(data.get("canvas"), 2) or min(data["canvas"]) <= 0:
        raise ValueError("canvas 需要正数宽高")
    w, h = data["canvas"]
    vertical = data.get("vertical", False)
    if not isinstance(vertical, bool):
        raise ValueError("vertical 应为布尔值")
    for key in groups:
        group = data.get(key, [])
        if not isinstance(group, list):
            raise ValueError(key + " 需要框列表")
        for box in group:
            if not valid(box, 4) or not (0 <= box[0] < box[2] <= w and 0 <= box[1] < box[3] <= h):
                raise ValueError(key + " 框无效或超出画布")
    items, title = data["items"], data["title"]
    supports, props, accents = (data.get(k, []) for k in ("supports", "props", "accents"))
    if (not items and (supports or props)) or (not title and accents) or not (items or title):
        raise ValueError("请提供对应的商品或主标题框")
    limits = read_limits()
    results = []

    def measure(name, boxes, bound, swap):
        left, top, right, bottom = zip(*boxes)
        actual = (100 * (max(right) - min(left)) / w, 100 * (max(bottom) - min(top)) / h)
        cap = tuple(x * (0.9 if plan else 1) for x in (bound[::-1] if swap else bound))
        exceeded = [axis for axis, v, c in zip("宽高", actual, cap) if v > c + 1e-9]
        results.append((name, actual, cap, exceeded))

    if items:
        one, arrangement, scene = limits[min(len(items), 3) - 1]
        for i, box in enumerate(items, 1):
            measure("商品" + str(i), [box], one, w > h)
        measure("商品含承托", items + supports, arrangement, w > h)
        measure("全部实物", items + supports + props, scene, w > h)
    if title:
        line, block = limits[3]
        for i, box in enumerate(title, 1):
            measure("主标题" + str(i), [box], line, vertical)
        measure("整组题字", title + accents, block, vertical)
    return results


def main():
    parser = argparse.ArgumentParser(description="从标准输入读取海报边界 JSON，校核宽高占比")
    parser.add_argument("--plan", action="store_true", help="起稿阶段预留一成余量")
    args = parser.parse_args()
    try:
        results = check(json.load(sys.stdin), args.plan)
    except (ValueError, KeyError, OSError, OverflowError) as exc:
        print("无法核验", exc, file=sys.stderr)
        return 2
    print("方案" if args.plan else "成图", "宽% × 高%")
    for name, actual, cap, exceeded in results:
        print(name, "%.2f × %.2f" % actual, "上限", "%g × %g" % cap,
              "".join(exceeded) + "超限" if exceeded else "通过")
    return int(any(row[-1] for row in results))


if __name__ == "__main__":
    sys.exit(main())
