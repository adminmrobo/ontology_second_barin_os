**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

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

## 언어

이 시리즈는 한국어 원본과 외국어판 6개로 볼 수 있다.

- 고르는 방법: 화면 최상단 메뉴의 🌐 언어 선택 상자나 오른쪽 아래 🌐 배너에서 고른다. 고른 언어는 브라우저에 기억된다.
- 자동 전환: 한국어 페이지에 처음 들어오면, 브라우저 언어가 지원 언어일 때 그 언어판으로 옮겨 간다. 번역판 주소로 들어오면 그대로 연다.
- 주소 끝에 `?lang=en`처럼 붙이면 그 언어로 바로 연다.
- 언어판 파일은 `이름.언어코드.html` 꼴이다.

<!-- i18n:langtable -->
| 언어 | 파일 이름 | 바로 보기 |
|---|---|---|
| 한국어 | `index.html` | [바로 보기](https://adminmrobo.github.io/ontology_second_barin_os/index.html) |
| English | `index.en.html` | [바로 보기](https://adminmrobo.github.io/ontology_second_barin_os/index.en.html) |
| 中文 | `index.zh.html` | [바로 보기](https://adminmrobo.github.io/ontology_second_barin_os/index.zh.html) |
| 日本語 | `index.ja.html` | [바로 보기](https://adminmrobo.github.io/ontology_second_barin_os/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [바로 보기](https://adminmrobo.github.io/ontology_second_barin_os/index.uz.html) |
| Русский | `index.ru.html` | [바로 보기](https://adminmrobo.github.io/ontology_second_barin_os/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [바로 보기](https://adminmrobo.github.io/ontology_second_barin_os/index.vi.html) |
<!-- /i18n:langtable -->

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

# Looking inside the map of a second brain · Fixing layers to height — Natural language analysis and LLM lab · Ontology edition

This is the record of examining the 3D knowledge graph of the public repository [Second Brain OS](https://github.com/undefined-ui/second-brain-os) (post 1), carrying the design learned there over to the ahnboat.xyz lab ontology, and building a 3D map with layer height fixed (post 2).

| Files | Content | Read it |
|---|---|---|
| `index.html` | Post 1 · Looking inside the map of a second brain — introducing Second Brain OS | [Read it](https://adminmrobo.github.io/ontology_second_barin_os/index.en.html) |
| `post.html` | Post 2 · Fixing layers to height — building the ahnboat ontology in 3D | [Read it](https://adminmrobo.github.io/ontology_second_barin_os/post.en.html) |
| `layers3d.html` | Output · Layered ontology 3D view (8,347 concepts · 9 layers) | [Read it](https://adminmrobo.github.io/ontology_second_barin_os/layers3d.en.html) |

- `tools/build_layers3d.py` — reads `feeds/layers.json` from the ontology feed and builds `assets/layers3d-data.js`
- `assets/` — 3D view data (generated files), shared preview images
- `kg/` — per-post knowledge index sources (kg, refs, meta.json)

## Language

This series is available in the Korean original and six foreign-language editions.

- How to choose: pick from the 🌐 language selector at the top menu or the 🌐 banner at the bottom right. The chosen language is remembered in the browser.
- Auto switch: on a first visit to a Korean page, if the browser language is a supported one, it moves to that language edition. If you arrive via a translated URL, it opens as is.
- Append `?lang=en` (and similar) to the URL to open directly in that language.
- Language edition files follow the pattern `name.languagecode.html`.

<!-- i18n:langtable -->
| Language | File name | Read it |
|---|---|---|
| 한국어 | `index.html` | [Read it](https://adminmrobo.github.io/ontology_second_barin_os/index.html) |
| English | `index.en.html` | [Read it](https://adminmrobo.github.io/ontology_second_barin_os/index.en.html) |
| 中文 | `index.zh.html` | [Read it](https://adminmrobo.github.io/ontology_second_barin_os/index.zh.html) |
| 日本語 | `index.ja.html` | [Read it](https://adminmrobo.github.io/ontology_second_barin_os/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Read it](https://adminmrobo.github.io/ontology_second_barin_os/index.uz.html) |
| Русский | `index.ru.html` | [Read it](https://adminmrobo.github.io/ontology_second_barin_os/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Read it](https://adminmrobo.github.io/ontology_second_barin_os/index.vi.html) |
<!-- /i18n:langtable -->

## Rebuilding the 3D view

```bash
python3 tools/build_layers3d.py                    # 공개 주소에서 최신 layers.json을 받아 만든다
python3 tools/build_layers3d.py --src layers.json  # 내려받아 둔 사본으로 만든다
```

Data flow: the explanation page's knowledge index (#kg) → the `ahnboat_lab_cover_status` ontology → `build_layers.py` in `ahnboat_ontology_feed` (layers, viewpoints, passages) → `feeds/layers.json` → `build_layers3d.py` in this repository → `layers3d.html`.
The rules that decide layers, viewpoints, and passages live in one place, the original (ontology feed); this repository only converts the results for 3D.

## How to use the 3D view

- Drag to rotate, wheel or two-finger pinch to zoom, and click a point to keep only that concept and its neighbors.
- In the legend, toggle layers on and off (double-click to show only that layer), toggle line types (intra-layer relations · passages · candidate passages), and filter by viewpoint.
- Appending `#/c/concept-name` to the URL opens the view with that concept selected. Example: `layers3d.html#/c/overfitting`
- Adding `?embed=1` opens it in a shape suited for embedding in other pages.

## References and license

- Text · Ahn Sangsun (CEO, M-Robo Inc., [www.ahnboat.xyz](https://www.ahnboat.xyz)) · Content under CC BY-NC 4.0
- Second Brain OS (MIT License) was studied for its structure and design; its code was not carried over. The 3D view was newly written without external libraries.
- Numbers are based on the layered ontology data, 2026-12-20 edition, and change as explanations grow.
- Lab characters in the figures: [fruitfly-lab-expressions](https://github.com/adminmrobo/fruitfly-lab-expressions)

---

<a id="zh"></a>

# 拆解第二大脑的地图 · 把层固定在高度上 — 自然语言分析与 LLM 实验室 · 本体篇

剖析公开仓库 [Second Brain OS](https://github.com/undefined-ui/second-brain-os) 的 3D 知识图谱（第 1 篇），并把其中学到的设计移植到 ahnboat.xyz 实验室的本体中，制作出层高固定的 3D 地图（第 2 篇）的记录。

| 文件 | 内容 | 直接查看 |
|---|---|---|
| `index.html` | 第 1 篇 · 拆解第二大脑的地图 — Second Brain OS 介绍 | [直接查看](https://adminmrobo.github.io/ontology_second_barin_os/index.zh.html) |
| `post.html` | 第 2 篇 · 把层固定在高度上 — ahnboat 本体 3D 制作记 | [直接查看](https://adminmrobo.github.io/ontology_second_barin_os/post.zh.html) |
| `layers3d.html` | 成果 · 分层本体 3D 浏览（8,347 个概念 · 9 个层） | [直接查看](https://adminmrobo.github.io/ontology_second_barin_os/layers3d.zh.html) |

- `tools/build_layers3d.py` — 读取本体反馈的 `feeds/layers.json`，生成 `assets/layers3d-data.js`
- `assets/` — 3D 浏览数据（生成文件）、分享用预览图
- `kg/` — 每篇文章的知识索引原始数据（kg·refs·meta.json）

## 语言

本系列提供韩文原版及 6 种外语版本。

- 选择方法：在页面顶部菜单的 🌐 语言选择框，或右下角的 🌐 横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次访问韩文页面时，如果浏览器语言是受支持的语言，则会切换到该语言版本。以翻译版网址访问时则直接打开。
- 在网址末尾加上 `?lang=en` 这样的参数，即可直接以该语言打开。
- 语言版文件名为 `名称.语言代码.html` 格式。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [立即查看](https://adminmrobo.github.io/ontology_second_barin_os/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/ontology_second_barin_os/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/ontology_second_barin_os/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/ontology_second_barin_os/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/ontology_second_barin_os/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/ontology_second_barin_os/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/ontology_second_barin_os/index.vi.html) |
<!-- /i18n:langtable -->

## 重新生成 3D 浏览

```bash
python3 tools/build_layers3d.py                    # 공개 주소에서 최신 layers.json을 받아 만든다
python3 tools/build_layers3d.py --src layers.json  # 내려받아 둔 사본으로 만든다
```

数据流：解说页面的知识索引（#kg）→ `ahnboat_lab_cover_status` 本体 → `ahnboat_ontology_feed` 的 `build_layers.py`（层·视角·通路）→ `feeds/layers.json` → 本仓库的 `build_layers3d.py` → `layers3d.html`。
决定层·视角·通路的规则只放在原始（本体反馈）一处，本仓库只负责把结果转换为 3D 所需的格式。

## 3D 浏览使用方法

- 拖动旋转，滚轮或双指缩放，点击一个点即可只保留该概念及其邻居。
- 在图例中开关层（双击则只显示该层），开关线的种类（层内关系 · 通路 · 候选通路），按视角筛选。
- 在网址末尾加上 `#/c/概念名` 即可直接打开选中该概念的画面。例：`layers3d.html#/c/过拟合`
- 加上 `?embed=1` 即可以适合嵌入其他页面的形式打开。

## 参考与许可

- 文章 · 安相善（(株)M-Robo CEO，[www.ahnboat.xyz](https://www.ahnboat.xyz)） · 内容采用 CC BY-NC 4.0
- Second Brain OS（MIT License）分析并参考了其结构与设计，但没有移植其代码。3D 浏览为不依赖外部库、重新编写的版本。
- 数字以分层本体数据 2026-12-20 版为准，解说增加时会变化。
- 图中的实验室角色：[fruitfly-lab-expressions](https://github.com/adminmrobo/fruitfly-lab-expressions)

---

<a id="ja"></a>

# If you take apart the map of the second brain · If you fix height to the layer — Natural-language analysis and LLM lab · Ontology edition

This is the record of dissecting the 3D knowledge graph of the public repository [Second Brain OS](https://github.com/undefined-ui/second-brain-os) (Post 1), and transplanting the design I learned there to the ahnboat.xyz lab ontology to make a 3D map with fixed layer heights (Post 2).

| ファイル | 内容 | View |
|---|---|---|
| `index.html` | Post 1 · If you take apart the map of the second brain — Introduction to Second Brain OS | [View](https://adminmrobo.github.io/ontology_second_barin_os/index.ja.html) |
| `post.html` | Post 2 · If you fix height to the layer — Making the ahnboat ontology in 3D | [View](https://adminmrobo.github.io/ontology_second_barin_os/post.ja.html) |
| `layers3d.html` | Result · Layered ontology 3D viewer (8,347 concepts · 9 layers) | [View](https://adminmrobo.github.io/ontology_second_barin_os/layers3d.ja.html) |

- `tools/build_layers3d.py` — reads `feeds/layers.json` from the ontology feed and builds `assets/layers3d-data.js`
- `assets/` — 3D viewer data (generated files) and shared preview images
- `kg/` — per-post knowledge index sources (kg, refs, meta.json)

## Languages

This series is available in the Korean original and six translations.

- How to choose: Pick from the 🌐 language selector in the top menu or the 🌐 banner at the bottom right. The chosen language is remembered by the browser.
- Auto-switch: On your first visit to a Korean page, if your browser language is supported, it switches to that language version. Opening a translated address keeps that version.
- Append `?lang=en` (or similar) to the address to open it directly in that language.
- Translated files are named `name.langcode.html`.

<!-- i18n:langtable -->
| Languages | File name | View |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/ontology_second_barin_os/index.html) |
| English | `index.en.html` | [View](https://adminmrobo.github.io/ontology_second_barin_os/index.en.html) |
| 中文 | `index.zh.html` | [View](https://adminmrobo.github.io/ontology_second_barin_os/index.zh.html) |
| 日本語 | `index.ja.html` | [View](https://adminmrobo.github.io/ontology_second_barin_os/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [View](https://adminmrobo.github.io/ontology_second_barin_os/index.uz.html) |
| Русский | `index.ru.html` | [View](https://adminmrobo.github.io/ontology_second_barin_os/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [View](https://adminmrobo.github.io/ontology_second_barin_os/index.vi.html) |
<!-- /i18n:langtable -->

## Rebuilding the 3D viewer

```bash
python3 tools/build_layers3d.py                    # 공개 주소에서 최신 layers.json을 받아 만든다
python3 tools/build_layers3d.py --src layers.json  # 내려받아 둔 사본으로 만든다
```

Data flow: commentary page knowledge index (#kg) → `ahnboat_lab_cover_status` ontology → `build_layers.py` in `ahnboat_ontology_feed` (layers, viewpoints, channels) → `feeds/layers.json` → `build_layers3d.py` in this repository → `layers3d.html`.
The rules that set layers, viewpoints, and channels live in one place, the original (ontology feed). This repository only converts the results for 3D.

## How to use the 3D viewer

- Drag to rotate, wheel or two-finger pinch to zoom, click a point to keep only that concept and its neighbors.
- In the legend, toggle layers on and off (double-click to isolate one layer), toggle line types (intra-layer relations · channels · candidate channels), and filter by viewpoint.
- Add `#/c/conceptname` to the URL to open the view with that concept selected. Example: `layers3d.html#/c/overfitting`
- Adding `?embed=1` opens it in a shape convenient for embedding in other pages.

## References and license

- 文：Ahn Sangsun（株式会社M-Robo 代表、[www.ahnboat.xyz](https://www.ahnboat.xyz)）· コンテンツ CC BY-NC 4.0
- Second Brain OS (MIT License) was analyzed for its structure and design; its code was not carried over. The 3D viewer was written from scratch without external libraries.
- Numbers are based on the layered ontology data, 2026-12-20 edition, and will change as commentary grows.
- Lab characters in the illustrations: [fruitfly-lab-expressions](https://github.com/adminmrobo/fruitfly-lab-expressions)

---

<a id="uz"></a>

# Ikkinchi miyaning xaritasini ochib ko‘rsak · Qatlamni balandlikka mahkamlasak — tabiiy til tahlili va LLM laboratoriyasi · Ontologiya qismi

Ochiq ombor [Second Brain OS](https://github.com/undefined-ui/second-brain-os) dagi 3D bilim grafini ochib ko‘rish (1-maqola), undan o‘rganilgan loyihani ahnboat.xyz laboratoriya ontologiyasiga ko‘chirib, qatlam balandligini mahkamlagan 3D xarita yaratish yozuvi (2-maqola).

| Fayllar | Mazmun | Ko‘rish |
|---|---|---|
| `index.html` | 1-maqola · Ikkinchi miyaning xaritasini ochib ko‘rsak — Second Brain OS haqida | [Ko‘rish](https://adminmrobo.github.io/ontology_second_barin_os/index.uz.html) |
| `post.html` | 2-maqola · Qatlamni balandlikka mahkamlasak — ahnboat ontologiyasi 3D yaratish | [Ko‘rish](https://adminmrobo.github.io/ontology_second_barin_os/post.uz.html) |
| `layers3d.html` | Natija · Qatlamli ontologiyani 3D ko‘rish (8 347 tushuncha · 9 qatlam) | [Ko‘rish](https://adminmrobo.github.io/ontology_second_barin_os/layers3d.uz.html) |

- `tools/build_layers3d.py` — ontologiya feedidagi `feeds/layers.json` ni o‘qib `assets/layers3d-data.js` yaratadi
- `assets/` — 3D ko‘rish ma’lumoti (yaratilgan fayl), ulashish uchun oldindan ko‘rish rasmi
- `kg/` — har bir maqolaning bilimlar indeksi manbasi (kg·refs·meta.json)

## Til

Bu seriya koreys asl nusxasi va 6 tilda tarjimasi bilan o‘qilishi mumkin.

- Tanlash: sahifaning yuqori menyusidagi 🌐 til tanlash ro‘yxati yoki o‘ng pastdagi 🌐 banner orqali tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik o‘tish: koreyscha sahifaga birinchi kirilganda, brauzer tili qo‘llab-quvvatlanadigan bo‘lsa, shu tildagi versiyaga o‘tiladi. Tarjima manzili orqali kirilsa, o‘sha holatda ochiladi.
- Manzil oxiriga `?lang=en` kabi qo‘shsangiz, o‘sha tilda to‘g‘ridan-to‘g‘ri ochiladi.
- Tilli versiya fayli `nom.tilkodi.html` ko‘rinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ko‘rish |
|---|---|---|
| 한국어 | `index.html` | [Ko‘rish](https://adminmrobo.github.io/ontology_second_barin_os/index.html) |
| English | `index.en.html` | [Ko‘rish](https://adminmrobo.github.io/ontology_second_barin_os/index.en.html) |
| 中文 | `index.zh.html` | [Ko‘rish](https://adminmrobo.github.io/ontology_second_barin_os/index.zh.html) |
| 日本語 | `index.ja.html` | [Ko‘rish](https://adminmrobo.github.io/ontology_second_barin_os/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ko‘rish](https://adminmrobo.github.io/ontology_second_barin_os/index.uz.html) |
| Русский | `index.ru.html` | [Ko‘rish](https://adminmrobo.github.io/ontology_second_barin_os/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ko‘rish](https://adminmrobo.github.io/ontology_second_barin_os/index.vi.html) |
<!-- /i18n:langtable -->

## 3D ko‘rinishni qayta yaratish

```bash
python3 tools/build_layers3d.py                    # 공개 주소에서 최신 layers.json을 받아 만든다
python3 tools/build_layers3d.py --src layers.json  # 내려받아 둔 사본으로 만든다
```

Ma’lumot oqimi: sharh sahifasining bilimlar indeksi (#kg) → `ahnboat_lab_cover_status` ontologiyasi → `ahnboat_ontology_feed` dagi `build_layers.py` (qatlam·nuqtai nazar·yo‘l) → `feeds/layers.json` → bu omboridagi `build_layers3d.py` → `layers3d.html`.
Qatlam, nuqtai nazar va yo‘llarni belgilaydigan qoida faqat asl manba (ontologiya feedi) da saqlanadi, bu ombor esa natijani 3D ga moslab o‘zgartiradi, xolos.

## 3D ko‘rinishdan foydalanish

- Sudrab aylantiring, g‘ildirak yoki ikki barmoq bilan kattalashtiring, nuqtani bossangiz faqat shu tushuncha va qo‘shnilari qoladi.
- Legendada qatlamni yoqish/o‘chirish (ikki marta bosilsa faqat shu qatlam), chiziq turlarini (qatlam ichidagi munosabat · yo‘l · nomzod yo‘l) yoqish/o‘chirish, nuqtai nazar bo‘yicha saralash.
- Manzil oxiriga `#/c/tushuncha-nomi` qo‘shsangiz, o‘sha tushuncha tanlangan holat ochiladi. Masalan: `layers3d.html#/c/Haddan-tashqari-moslashish`
- `?embed=1` qo‘shsangiz, boshqa sahifaga joylashtirish uchun qulay ko‘rinishda ochiladi.

## Manbalar va litsenziya

- Muallif · Ahn Sangsun ((M-Robo kompaniyasi rahbari), [www.ahnboat.xyz](https://www.ahnboat.xyz)) · Kontent CC BY-NC 4.0
- Second Brain OS (MIT License) tuzilmasi va loyihasi tahlil qilib o‘rganildi, uning kodi ko‘chirilmagan. 3D ko‘rinish tashqi kutubxonasiz yangidan yozilgan.
- Raqamlar qatlamli ontologiya ma’lumoti 2026-12-20 versiyasi asosida, sharhlar ko‘paysa o‘zgaradi.
- Rasmdagi laboratoriya qahramonlari: [fruitfly-lab-expressions](https://github.com/adminmrobo/fruitfly-lab-expressions)

---

<a id="ru"></a>

# Если разобрать карту второго мозга · Если закрепить ярусы по высоте — онтологический выпуск лаборатории анализа естественного языка и LLM

Разобрав открытый репозиторий [Second Brain OS](https://github.com/undefined-ui/second-brain-os) с 3D-графом знаний (статья 1), я перенёс оттуда архитектурные идеи в онтологию лаборатории ahnboat.xyz и построил трёхмерную карту с закреплённой высотой ярусов (статья 2).

| Файлы | Содержание | Открыть |
|---|---|---|
| `index.html` | Статья 1 · Если разобрать карту второго мозга — введение в Second Brain OS | [Открыть](https://adminmrobo.github.io/ontology_second_barin_os/index.ru.html) |
| `post.html` | Статья 2 · Если закрепить ярусы по высоте — рассказ о 3D-онтологии ahnboat | [Открыть](https://adminmrobo.github.io/ontology_second_barin_os/post.ru.html) |
| `layers3d.html` | Результат · 3D-просмотр онтологии по ярусам (8 347 понятий · 9 ярусов) | [Открыть](https://adminmrobo.github.io/ontology_second_barin_os/layers3d.ru.html) |

- `tools/build_layers3d.py` — читает `feeds/layers.json` из онтологического канала и создаёт `assets/layers3d-data.js`
- `assets/` — данные для 3D-просмотра (генерируемые файлы), картинки для предпросмотра
- `kg/` — исходные индексы знаний для каждой статьи (kg, refs, meta.json)

## Язык

Эта серия доступна на корейском языке и в 6 переводах.

- Как выбрать: в верхнем меню выберите язык в поле 🌐 или через баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автоматический переход: при первом открытии корейской страницы, если язык браузера поддерживается, откроется перевод на этот язык. Если вы зашли по адресу перевода, страница откроется как есть.
- Чтобы открыть сразу на нужном языке, добавьте к адресу `?lang=en` и т. п.
- Файлы переводов называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Файл | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/ontology_second_barin_os/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/ontology_second_barin_os/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/ontology_second_barin_os/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/ontology_second_barin_os/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/ontology_second_barin_os/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/ontology_second_barin_os/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/ontology_second_barin_os/index.vi.html) |
<!-- /i18n:langtable -->

## Как пересоздать 3D-просмотр

```bash
python3 tools/build_layers3d.py                    # 공개 주소에서 최신 layers.json을 받아 만든다
python3 tools/build_layers3d.py --src layers.json  # 내려받아 둔 사본으로 만든다
```

Поток данных: индекс знаний разбора (#kg) → онтология `ahnboat_lab_cover_status` → `build_layers.py` из `ahnboat_ontology_feed` (ярусы, точки зрения, переходы) → `feeds/layers.json` → `build_layers3d.py` из этого репозитория → `layers3d.html`.
Правила ярусов, точек зрения и переходов хранятся только в исходном онтологическом канале, а этот репозиторий лишь переводит результат в формат 3D.

## Как пользоваться 3D-просмотром

- Перетаскивайте, чтобы вращать; колесо или два пальца — масштаб; нажмите на точку, чтобы остались только она и её соседи.
- В легенде можно включать и выключать ярусы (двойной щелчок — только этот ярус), типы линий (связи внутри яруса · переходы · кандидаты переходов), фильтровать по точкам зрения.
- Добавив к адресу `#/c/название_понятия`, можно сразу открыть вид с выбранным понятием. Пример: `layers3d.html#/c/переобучение`
- Параметр `?embed=1` открывает вид, удобный для встраивания в другие страницы.

## Ссылки и лицензия

- Автор — Ан Сансун (генеральный директор M-Robo, [www.ahnboat.xyz](https://www.ahnboat.xyz)) · Контент распространяется по CC BY-NC 4.0.
- Second Brain OS (лицензия MIT) был изучен как пример структуры и архитектуры, но его код не переносился. 3D-просмотр написан заново без внешних библиотек.
- Числа указаны по выпуску данных многоуровневой онтологии от 2026-12-20 и меняются по мере роста разборов.
- Персонажи лаборатории на рисунках: [fruitfly-lab-expressions](https://github.com/adminmrobo/fruitfly-lab-expressions)

---

<a id="vi"></a>

# Nếu mổ xẻ bản đồ bộ não thứ hai · Khi cố định tầng theo độ cao — Phòng thí nghiệm NLP và LLM · Phần ontology

Đây là ghi chép sau khi mổ xẻ đồ thị tri thức 3D của kho mã công khai [Second Brain OS](https://github.com/undefined-ui/second-brain-os) (bài 1), rồi chuyển thiết kế học được sang ontology của phòng thí nghiệm ahnboat.xyz để tạo bản đồ 3D với độ cao cố định theo tầng (bài 2).

| Tệp | Nội dung | Xem ngay |
|---|---|---|
| `index.html` | Bài 1 · Nếu mổ xẻ bản đồ bộ não thứ hai — Giới thiệu Second Brain OS | [Xem ngay](https://adminmrobo.github.io/ontology_second_barin_os/index.vi.html) |
| `post.html` | Bài 2 · Khi cố định tầng theo độ cao — Ghi chép làm ontology 3D ahnboat | [Xem ngay](https://adminmrobo.github.io/ontology_second_barin_os/post.vi.html) |
| `layers3d.html` | Sản phẩm · Xem ontology theo tầng 3D (8.347 khái niệm · 9 tầng) | [Xem ngay](https://adminmrobo.github.io/ontology_second_barin_os/layers3d.vi.html) |

- `tools/build_layers3d.py` — đọc `feeds/layers.json` của feed ontology và tạo `assets/layers3d-data.js`
- `assets/` — dữ liệu xem 3D (file sinh ra), hình xem trước để chia sẻ
- `kg/` — file gốc chỉ mục tri thức theo từng bài (kg·refs·meta.json)

## Ngôn ngữ

Loạt này có bản gốc tiếng Hàn và sáu bản ngoại ngữ.

- Cách chọn: chọn ở hộp 🌐 ngôn ngữ trên cùng menu, hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được trình duyệt ghi nhớ.
- Tự động chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt được hỗ trợ thì chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở trực tiếp bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mã-ngôn-ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/ontology_second_barin_os/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/ontology_second_barin_os/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/ontology_second_barin_os/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/ontology_second_barin_os/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/ontology_second_barin_os/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/ontology_second_barin_os/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/ontology_second_barin_os/index.vi.html) |
<!-- /i18n:langtable -->

## Làm lại bản xem 3D

```bash
python3 tools/build_layers3d.py                    # 공개 주소에서 최신 layers.json을 받아 만든다
python3 tools/build_layers3d.py --src layers.json  # 내려받아 둔 사본으로 만든다
```

Luồng dữ liệu: chỉ mục tri thức (#kg) trong trang giải thích → ontology `ahnboat_lab_cover_status` → `build_layers.py` của `ahnboat_ontology_feed` (tầng·góc nhìn·đường nối) → `feeds/layers.json` → `build_layers3d.py` của kho này → `layers3d.html`.
Quy tắc quyết định tầng·góc nhìn·đường nối chỉ đặt ở một nơi là nguồn gốc (feed ontology); kho này chỉ đổi kết quả cho phù hợp với 3D.

## Cách dùng bản xem 3D

- Kéo để xoay, cuộn chuột·chụm hai ngón để phóng to, chạm vào điểm để chỉ giữ lại khái niệm đó và láng giềng của nó.
- Trong chú thích, bật/tắt tầng (nhấn đúp để chỉ giữ tầng đó), bật/tắt loại đường (quan hệ trong tầng · đường nối · đường nối ứng viên), lọc theo góc nhìn.
- Thêm `#/c/tên khái niệm` vào cuối địa chỉ để mở thẳng màn hình đã chọn khái niệm đó. Ví dụ: `layers3d.html#/c/quá khớp`
- Thêm `?embed=1` để mở ở dạng thuận tiện nhúng vào trang khác.

## Tham khảo và giấy phép

- Bài viết · Ahn Sangsun (Giám đốc điều hành M-Robo, [www.ahnboat.xyz](https://www.ahnboat.xyz)) · Nội dung theo CC BY-NC 4.0
- Second Brain OS (Giấy phép MIT) được tham khảo bằng cách phân tích cấu trúc và thiết kế; mã nguồn không được sao chép. Bản xem 3D được viết mới, không dùng thư viện bên ngoài.
- Các con số theo dữ liệu ontology theo tầng bản 2026-12-20 và sẽ thay đổi khi có thêm giải thích.
- Nhân vật phòng thí nghiệm trong hình: [fruitfly-lab-expressions](https://github.com/adminmrobo/fruitfly-lab-expressions)
