# 头脑测试英文篇

共 11 组、539 张横屏翻卡:1–5 介词(143 张,P3/P4 真卷高频);6 语法线索(105)、7 易混词(44)、8 句子合并(42)、9 代词·理解题(25)、10 进阶语法(75,P4 到 P5 预习)、11 进阶词汇句型(105,P5/P6)。每组题序已打乱,相同答案不会连续出现。和“头脑测试科学篇”共用同一个家庭存档码。

## How to edit (since 2027-01)
`index.html` and `sw.js` are built files. Edit `src/` instead:
- `src/data.json` — units and cards
- `src/app.json` — title, colour, storage keys, version
- `src/template.html`, `src/base.css`, `src/build.py` — shared with the other card app; keep both copies identical

Then run `python3 src/build.py --bump` (checks the cards, raises the version, writes `index.html` and `sw.js`) and push.
