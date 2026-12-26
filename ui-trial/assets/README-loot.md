# 诸天拾遗的图（DEC-C53）

NovelAI V5 Full，scale 5.5，28 步，k_euler_ancestral / karras，画质标签关。原图没存进仓库，照下面能重出；`python3 loot.py 原图目录` 抠图裁图到 `loot/`。文件名是 `名字-种子.png`。

每条前面加 `art nouveau, alphonse mucha style, 1890s lithograph, bold dark brown contour lines, flat color, no humans, `，后面加 `, symmetrical, centered, simple plain cream background, very aesthetic`。

- box-943（1024×1024）：an ornate antique reliquary casket standing open, lid raised like a fan shaped halo of mosaic stars, small folded paper stars and star shaped flowers rising out of the box, white lilies and whiplash stems curling around both sides of the casket, deep teal and tarnished gold and cream palette with small burgundy accents
- 徽记（640×640，种子 951）都以 `single round enamel medallion seal, thick circular rim with thin concentric gold lines and small dots, one large simple flower filling the inside, bold simple shapes, ` 开头，再接：
  - q0 普通：small five petal flax flower, linen beige and warm grey brown palette
  - q1 优良：sprig of sage leaves arranged as a rosette, sage green and cream palette
  - q2 稀有：blue cornflower, ultramarine blue and cream palette
  - q3 史诗：purple iris flower, deep iris purple and cream palette
  - q4 传说：golden sunflower with radiating petals, bronze and red gold palette
  - q5 唯一：crimson rose in front of an eight pointed golden star, double gold rim, rose red and gold palette
- 负面：people, person, 1girl, face, body, text, letters, logo, watermark, signature, photorealistic, 3d, glossy, glow, sparkle, gradient, bokeh, blurry, dark background, worst quality, bad quality, jpeg artifacts

## 星月配鲜花（紫阳花 2026-12-25 选定的副主题）

花代表她们，星月代表诸天和旅途。目前只用在水晶宫右页（有 `options.loot` 时）。`loot/frame.webp` 右页边框、`loot/star.webp` 上下两颗星（单放，免得被拉宽）。`loot.py` 要装 numpy、Pillow、scipy。

每条前面加 `no humans, art nouveau, alphonse mucha style, lithograph, flat color, clean thick dark brown outlines, muted pastel colors, `，后面加 `, symmetrical, centered, plain cream background, very aesthetic`；负面同上，`sparkle` 后面多加 `tiny scattered stars`。

- fa-962（832×1216）：ornamental page border frame, large blank empty cream parchment center, thin elegant double line frame, ornaments only in the four corners, in each corner a golden crescent moon wrapped around a pale yellow lily with sage green leaves, one large four pointed star, flowing whiplash stems, negative space, sage green and ochre palette

标题两头试过月牙抱百合，紫阳花觉得用力过猛，撤了；标题照旧用藤蔓。
