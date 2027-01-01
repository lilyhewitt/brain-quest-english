# 头脑测试英文篇

共 16 组、682 张横屏翻卡,按年级分五类:P3–P4 介词、P3–P4 语法和句子、P4–P5 进阶、P4–P6 PSLE 题型、P5–P6 预习。每组题序已打乱,相同答案不会连续出现。和“头脑测试科学篇”共用同一个家庭存档码。

## How to edit (since 2027-01)
`index.html` and `sw.js` are built files. Edit `src/` instead:
- `src/data.json` — units and cards
- `src/app.json` — title, colour, storage keys, version
- `src/template.html`, `src/base.css`, `src/build.py` — shared with the other card app; keep both copies identical

Then run `python3 src/build.py --bump` (checks the cards, raises the version, writes `index.html` and `sw.js`) and push.
