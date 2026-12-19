**[한국어](#ko) · [English](#en)**

---

<a id="ko"></a>

# 두 번째 뇌의 지도를 뜯어보면 · 층을 높이에 고정하면 — 자연어 분석과 LLM 연구실 · 온톨로지 편

공개 저장소 [Second Brain OS](https://github.com/undefined-ui/second-brain-os)의 3D 지식 그래프를 뜯어보고(글 1), 거기서 배운 설계를 ahnboat.xyz 연구실 온톨로지에 옮겨 층의 높이를 고정한 3D 지도를 만든 기록(글 2)입니다.

| 파일 | 내용 | 바로 보기 |
|---|---|---|
| `index.html` | 글 1 · 두 번째 뇌의 지도를 뜯어보면 — Second Brain OS 소개 | [바로 보기](https://adminmrobo.github.io/ontology_second_barin_os/) |
| `post.html` | 글 2 · 층을 높이에 고정하면 — ahnboat 온톨로지 3D 제작기 | [바로 보기](https://adminmrobo.github.io/ontology_second_barin_os/post.html) |
| `layers3d.html` | 결과물 · 층별 온톨로지 3D 보기 (개념 8,347개 · 9개 층) | [바로 보기](https://adminmrobo.github.io/ontology_second_barin_os/layers3d.html) |

- `tools/build_layers3d.py` — 온톨로지 피드의 `feeds/layers.json`을 읽어 `assets/layers3d-data.js`를 만든다
- `assets/` — 3D 보기 데이터(생성 파일), 공유 미리보기 그림
- `kg/` — 글마다 지식 색인 원본(kg·refs·meta.json)

## 3D 보기 다시 만들기

```bash
python3 tools/build_layers3d.py                    # 공개 주소에서 최신 layers.json을 받아 만든다
python3 tools/build_layers3d.py --src layers.json  # 내려받아 둔 사본으로 만든다
```

데이터 흐름: 해설 페이지의 지식 색인(#kg) → `ahnboat_lab_cover_status` 온톨로지 → `ahnboat_ontology_feed`의 `build_layers.py`(층·관점·통로) → `feeds/layers.json` → 이 저장소의 `build_layers3d.py` → `layers3d.html`.
층·관점·통로를 정하는 규칙은 원본(온톨로지 피드) 한 곳에만 두고, 이 저장소는 결과를 3D에 맞게 바꾸기만 합니다.

## 3D 보기 쓰는 법

- 끌어서 돌리기, 휠·두 손가락으로 확대, 점을 누르면 그 개념과 이웃만 남습니다.
- 범례에서 층을 끄고 켜기(두 번 누르면 그 층만), 선 종류(층 안 관계 · 통로 · 후보 통로) 켜고 끄기, 관점으로 거르기.
- 주소 끝 `#/c/개념이름`으로 그 개념을 고른 화면을 바로 엽니다. 예: `layers3d.html#/c/과적합`
- `?embed=1`을 붙이면 다른 페이지에 끼워 넣기 좋은 모양으로 엽니다.

## 참고와 라이선스

- 글 · 안상선 ((주)M-Robo 대표, [www.ahnboat.xyz](https://www.ahnboat.xyz)) · 콘텐츠 CC BY-NC 4.0
- Second Brain OS(MIT License)는 구조와 설계를 분석해 참고했고, 그 코드는 옮겨 오지 않았습니다. 3D 보기는 외부 라이브러리 없이 새로 작성했습니다.
- 숫자는 층별 온톨로지 데이터 2026-12-20판 기준이며, 해설이 늘면 바뀝니다.
- 그림의 연구실 캐릭터: [fruitfly-lab-expressions](https://github.com/adminmrobo/fruitfly-lab-expressions)

---

<a id="en"></a>

# Taking apart a second brain's map · Fixing floors to height — NLP & LLM Lab · Ontology edition

Post 1 dissects the 3D knowledge graph of the open repository [Second Brain OS](https://github.com/undefined-ui/second-brain-os). Post 2 records how its design was carried over to the ahnboat.xyz lab ontology: 8,347 concepts on nine floors (Korean NRF research classification, middle level), with each floor fixed to its own height.

| File | Content | Open |
|---|---|---|
| `index.html` | Post 1 · Second Brain OS, taken apart | [Open](https://adminmrobo.github.io/ontology_second_barin_os/) |
| `post.html` | Post 2 · Building the layered 3D ontology | [Open](https://adminmrobo.github.io/ontology_second_barin_os/post.html) |
| `layers3d.html` | Result · Layered ontology 3D viewer | [Open](https://adminmrobo.github.io/ontology_second_barin_os/layers3d.html) |

Rebuild the viewer data with `python3 tools/build_layers3d.py` (fetches the latest `layers.json` from ahnboat_ontology_feed). Open a concept directly with `layers3d.html#/c/<label>`.

By Ahn Sangsun (CEO, M-Robo Inc.) · content CC BY-NC 4.0. Second Brain OS (MIT) was studied for its design; no code was copied.
