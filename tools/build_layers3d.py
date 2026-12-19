"""층을 높이에 고정한 3D 온톨로지 데이터 만들기

ahnboat_ontology_feed가 매일 내보내는 feeds/layers.json(층·관점·통로 구조)을 읽어
3D 보기(layers3d.html)가 쓰는 assets/layers3d-data.js 한 파일로 바꾼다.

  ① 층 = 높이   학술표준분류 중분류(층)마다 높이를 하나씩 정한다. 층 안 자리(x, y)는
                  layers.json이 이미 해설 시리즈 덩어리로 배치해 둔 값을 그대로 쓴다.
                  그래서 힘 계산(시뮬레이션)이 필요 없고, 열 때마다 같은 자리에 놓인다.
  ② 선 종류     관계를 세 가지로 나눠 따로 켜고 끈다.
                  rel  층 안 관계 — 해설의 지식 색인(#kg)에 적힌 관계
                  pass 통로      — 같은 개념이 여러 층에 들어 있을 때 위아래 층의 그 개념을 잇는 선
                  cand 후보 통로 — 층이 다른 같은 이름 노드, 정의가 비슷한 노드 쌍(확정 아님)
  ③ 관점        개념마다 붙은 관점(수식·계산, 절차·방법 …)을 비트 묶음으로 넘겨 거르기에 쓴다.

사용
  python3 tools/build_layers3d.py                       # 공개 주소에서 받아 만든다
  python3 tools/build_layers3d.py --src layers.json     # 로컬 사본으로 만든다
"""
import argparse
import json
import os
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
URL = "https://adminmrobo.github.io/ahnboat_ontology_feed/feeds/layers.json"
OUT = os.path.join(ROOT, "assets", "layers3d-data.js")

# 층 색: 같은 대분류(인문·사회·자연·공학·예술·복합)는 비슷한 색 계열, 층끼리는 구별되게
FLOOR_COLORS = {
    "A030000": "#8a6d1f",  # 철학
    "B030000": "#d9822b",  # 경제학
    "B050000": "#b8571a",  # 경영학
    "B060000": "#e0a542",  # 회계학
    "C020000": "#1f8a70",  # 수학
    "C030000": "#3aa68c",  # 통계학
    "D130000": "#2f5bd3",  # 컴퓨터학
    "G030000": "#b8457a",  # 미술
    "H070000": "#7a3fb8",  # 뇌과학
}
SIMILAR_TOP = 400  # 정의 유사 후보는 점수 높은 것만 싣는다


def load(src):
    if src:
        with open(src, encoding="utf-8") as f:
            return json.load(f)
    with urllib.request.urlopen(URL, timeout=60) as r:
        return json.loads(r.read().decode("utf-8"))


def main(src):
    d = load(src)
    fields, nodes, floors = d["fields"], d["nodes"], d["floors"]

    # 개념마다 층별 자리 [층, x, y]
    pos = [[] for _ in nodes]
    for fi, fl in enumerate(floors):
        for i, x, y, _g in fl["pts"]:
            pos[i].append([fi, round(x, 3), round(y, 3)])
    for p in pos:
        p.sort()

    out_nodes = []
    for i, n in enumerate(nodes):
        label, kind, definition, _fs, mask, _tp, base, tail = n[:8]
        out_nodes.append([label, definition, mask, base, tail, kind, pos[i]])

    # ② 선 종류
    rel = []
    for a, b, r in d["edges"]:
        shared = sorted(set(f for f, _, _ in pos[a]) & set(f for f, _, _ in pos[b]))
        if shared:  # 두 끝이 함께 든 층마다 그 층 안에 그린다
            rel.append([a, b, r, shared])
    passages = sum(max(0, len(p) - 1) for p in pos)
    same = [[a, b, 0] for a, b, t, s in d["cand"] if t == 0]
    sim = sorted(([a, b, s] for a, b, t, s in d["cand"] if t == 1), key=lambda x: -x[2])[:SIMILAR_TOP]
    cand = same + [[a, b, 1] for a, b, _ in sim]

    size = [sum(1 for p in pos if any(f == fi for f, _, _ in p)) for fi in range(len(fields))]
    shared_pairs = [[a, b, n, round(n / (size[a] + size[b] - n), 4)] for a, b, n in d["shared"]]

    data = {
        "updated": d["updated"], "source": URL, "schema": "layers3d-1.0",
        "floors": [{"name": f["name"], "en": f["en"], "code": f["code"], "major": f["major"],
                    "color": FLOOR_COLORS.get(f["code"], f["color"]), "n": size[fi],
                    "clusters": [[c[0], c[1], c[2], c[3], c[4]] for c in floors[fi]["clusters"]]}
                   for fi, f in enumerate(fields)],
        "persp": [{"id": p["id"], "ko": p["ko"], "color": p["color"], "n": p["n"]} for p in d["persp"]],
        "kinds": d["kinds"], "rels": [r[1] for r in d["rels"]], "bases": d["bases"],
        "nodes": out_nodes, "rel": rel, "cand": cand, "shared": shared_pairs,
        "stats": {"concepts": len(nodes), "relations": len(d["edges"]), "relDrawn": sum(len(e[3]) for e in rel),
                  "junction": sum(1 for p in pos if len(p) > 1), "passages": passages,
                  "sameLabel": len(same), "similarDef": d["stats"]["similarDef"], "similarShown": len(sim),
                  "pairsLinked": d["stats"]["pairsLinked"], "pairsTotal": d["stats"]["pairsTotal"]},
    }
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write("/* tools/build_layers3d.py가 만든 파일 — 직접 고치지 마세요 */\nwindow.L3D=")
        json.dump(data, f, ensure_ascii=False, separators=(",", ":"))
        f.write(";\n")
    s = data["stats"]
    print("층 %d · 개념 %d · 층 안 관계 %d(그린 선 %d) · 공유 개념 %d · 통로 %d · 후보 %d → %s (%.0f KB)"
          % (len(fields), s["concepts"], s["relations"], s["relDrawn"], s["junction"], s["passages"],
             len(cand), os.path.relpath(OUT, ROOT), os.path.getsize(OUT) / 1024))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", help="layers.json 로컬 사본 경로")
    main(ap.parse_args().src)
