# 版本记录

## 2026-12-15 · 六款游戏公开发布版

把仓库从四款网页游戏扩展为六款，并对全部公开文件做了素材与隐私的公开前处理。

**新增**

- `rift-vigil/`：《裂隙回响 · 最后的守望者》发行候选版（单文件，Three.js 0.175.0 内联），附 `README.md`。
- `tideline/`：《潮线之外 · 风暴线》五段任务链版本（单文件，Three.js 0.187.0 内联），附 `README.md`。
- `docs/`：`01_项目总览.md`、`02_游戏说明/`（六篇）、`03_测试与已知问题.md`、`04_素材授权与公开范围.md`、`05_如何本地运行.md`。
- `LICENSES/`：`three-0.175.0-LICENSE.txt`、`three-0.187.0-LICENSE.txt`、`NOTICE.md`。
- `ASSET_MANIFEST.md`、`SECURITY_AND_PRIVACY.md`、`CHANGELOG.md`。
- `shots/rift-vigil.png`、`shots/tideline.png`。

**更新**

- `README.md`：重写为六款游戏总览，逐款列出类型、核心玩法、操作、推荐体验方式、入口、测试状态、已知限制与截图，并单列「运行条件一览」与素材说明。
- `index.html`：首页改为六张卡片，全部可点进对应游戏；更新素材说明文字。
- `portfolio.html`：结尾说明更新为公开版素材口径；新增「返回总览」悬浮链接；四张插图引用新的 `shots/*.png`。
- `starbeat/`：曲目换为三首原创合成器曲目（《星轨初灯》《悬空剧场》《灰雾散场》），立绘与曲绘换为程序生成矢量图；移除内嵌 BGM 文件（改用程序化音乐）；曲名、选曲 / 结算 / 曲绘说明文案改为公开版口径；存档键改为 `starbeat_meta_v1`；`README.md` 更新。
- `night-archive/`：徽记换为原创 SVG；移除内嵌 BGM；存档键改为 `night_archive_save_v1`；一条存储互斥提示语改写；`README.md` 更新。
- `seventh-witness/`：四位角色头像换为原创 SVG 头像；移除内嵌 BGM；存档键改为 `seventh_witness_meta_v1`；文本为第三轮校对后的定稿；`README.md` 更新。
- `before-closing/`：背景与五位常客头像换为原创 SVG；三个未被引用的元数据小图标换为原创 SVG；存档键改为 `before_closing_save_v1` / `before_closing_archive_v1`；`README.md` 更新。
- `shots/`：四张旧截图（含制作期原画）全部替换为公开版运行截图，并新增两张。
- 四款网页游戏的 iframe 逃逸消息类型由内部名称改为 `game-escape`（仅嵌入其他页面时生效）。

**移除**

- 制作期使用的参考曲 3 首、内嵌 BGM 9 段、制作期立绘 / 曲绘 / 背景 / 徽记 20 张，均不随公开版分发（见 `docs/04_素材授权与公开范围.md`）。

## 2026-12-08 · 初始版本

- 四款网页小游戏（星芒节拍、长夜收容所、第七个证人、打烊之前）的源码、截图与说明，附 `index.html` 总览与 `portfolio.html` 文案作品集。