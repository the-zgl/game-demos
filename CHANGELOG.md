# 版本记录

## 2026-12-17 · 新增六款游戏介绍并同步仓库口径

- 仓库 About（GitHub 仓库元数据）更新为六款原型：星芒节拍 / 长夜收容所 / 第七个证人 / 打烊之前 / 裂隙回响 / 潮线之外。
- 新增 `GAMES.md`：按题材、核心循环、操作方式、参考时长、已知边界与素材口径介绍六款原型；只保留公开可玩内容，不写入简历、联系方式、本机路径或内部日志。
- `README.md` 与 `index.html` 加入 `GAMES.md` 入口；`portfolio.html` 将文案作品集内的四款标注为「本集」，避免与仓库六款总数混淆，首页卡片数同步为六张。
- 本次未改动游戏本体、内嵌素材、存档键与测试入口。

## 2026-12-17 · 移除个人署名

按作者要求不再公开个人笔名，改为不署名 / GitHub 用户名：

- `starbeat/index.html`：标题署名行去掉个人名字，只保留「个人原型 R5」与素材权利说明（SHA-256 `ccf25e751af6d11ae21e14530a50002c851cd18a28fb2eebb3410465b67f1ed1`，11,335,018 字节）。
- `index.html`：页脚「© 2026 个人笔名 · 公开展示用途」改为「© 2026 the-zgl · 公开展示用途」。
- `docs/04`、`ASSET_MANIFEST.md`：原创素材作者列改为 `the-zgl`（GitHub 用户名）。
- `SECURITY_AND_PRIVACY.md`、`CHANGELOG.md`：同步说明；隐私扫描新增个人笔名关键词检查。
- 更早提交的 Git 历史仍保留旧笔名，按不重写历史原则未改动。
## 2026-12-17 · R5 音频与内容专项同步

在还原版（上一提交）基础上，同步 R5 专项修复：四款网页游戏按 R5 修改稿更新，未改动其素材与文案主体；新增两首程序化原创循环 BGM。

**更新**

- `starbeat/index.html`：取消固定 40 ms 延迟补偿兜底，改为优先读取 `outputLatency`，其次 `baseLatency`；存档键改为 `starbeat_meta_xtl_r5_sync`（首次启动从 `starbeat_meta_xtl_r4` 迁移成就 / 最佳成绩 / 通关 / 声音设置，不继承旧个人偏移）；新增 `window.__STARBEAT_R5__` 测试入口；标题署名行为「个人原型 R5」（R5 修改稿带入的署名已移除、改为不署名；其余文字保持 R5 稿）。
- `night-archive/index.html`：夜巡恢复使用内嵌 `patrol` 音频文件，`patrol` 独立音量 `0.86`、`lobby 0.95`、`ending 0.90`；程序化回退总线增益同步提高；新增 `window.__NIGHT_R5__` 状态镜像。
- `tideline/index.html`：新增 32 秒程序化原创循环 BGM（WAV 内联，音量 `0.30`，`window.__R5_BGM__` 只读状态）；文档口径按实机修正为「低多边形 3D 港区任务 + 生存收集」混合版。
- `rift-vigil/index.html`：新增 40 秒程序化原创循环 BGM（WAV 内联，基础音量 `0.32`，标题页自动压低，`window.__R5_BGM__` 只读状态）。
- `assets/audio/`：新增两首 BGM 母带 `rift_vigil_last_watcher_loop.wav`、`tideline_fox_lantern_loop.wav` 与合成脚本 `generate_original_bgm.py`（Python + NumPy，无外部曲目、采样或人声）。
- `starbeat/README.md`、`night-archive/README.md`、`tideline/README.md`、`rift-vigil/README.md`：同步 R5 说明；素材授权表述按作者 2026-12-17 的确认统一为「按作者说明可在本仓库公开展示，商用与再授权请联系原权利人」。
- `README.md`、`index.html`、`docs/02_游戏说明/`（S1、S2、R、T）、`docs/03`、`docs/04`、`docs/05`、`ASSET_MANIFEST.md`、`SECURITY_AND_PRIVACY.md`：同步 R5 改动、测试状态、存档键、测试入口说明、隐私扫描结果与文件哈希。

**未变**

- 四款网页游戏的制作期素材（参考曲、曲绘、立绘 / 头像、背景、徽记、内嵌 BGM）没有改动；《第七个证人》《打烊之前》文件未改动。
- `seventh-witness/index.html`（SHA-256 `3cac1143ad3ade777da7c50cc1362a3f78a59d561f3ca82d69ad01b6fbdb0147`）、`before-closing/index.html`（`1105b523c598f3da02c84f92fb6ed5579d5432a94cf127747f5badd64d4564e8`）。

**文件哈希（SHA-256）**

| 游戏 | 字节 | SHA-256 |
| --- | ---: | --- |
| starbeat | 11,335,018 | `ccf25e751af6d11ae21e14530a50002c851cd18a28fb2eebb3410465b67f1ed1` |
| night-archive | 1,476,370 | `880c91a5d2dfc07c6055c2bda4663e7866b07ffce627fa366c89cfc99c69c7d8` |
| seventh-witness | 2,190,050 | `3cac1143ad3ade777da7c50cc1362a3f78a59d561f3ca82d69ad01b6fbdb0147` |
| before-closing | 1,177,340 | `1105b523c598f3da02c84f92fb6ed5579d5432a94cf127747f5badd64d4564e8` |
| rift-vigil | 2,895,966 | `d52831e48e084be5a9ed07f992d108dd74f7b94a253ed3453a0fca6622845406` |
| tideline | 2,706,018 | `5496c0bb86001fd22e3a21772b3e3115422d724a8311270789570c759bad81f1` |

**已知未闭环（据 R5 报告）**

- 星芒节拍：首次自动进入时曾出现一次音频上下文启动异常；三首全曲、长按尾判、专家谱、多设备与重新开始未完整回归。
- 长夜收容所：未做耳测、削波检测、反复进出场景、Edge `file://` 双击与 Web Locks 降级验证。
- 潮线之外：未定位到独立的 2D 像素狐狸工程，当前构建仍是 3D 港区任务 + 生存收集混合版。
- 裂隙回响：未做战斗 / Boss / 死亡重开 / 快速切场景的音频生命周期验证。
## 2026-12-17 · 还原四款网页游戏为制作期候选版

2026-12-15 的提交里，在未得到作者确认的情况下，以「版权未确认」为由替换了四款网页游戏的素材（《星芒节拍》的参考曲 / 曲绘 / 立绘 / 内嵌 BGM，《长夜收容所》的徽记与 BGM，《第七个证人》的头像与 BGM，《打烊之前》的背景与头像）。作者确认制作期素材（含 P丸様。的三首参考曲）真实可用后，本次提交把它们全部还原回制作期候选版；文本未改动，仍为制作期交付的文案同步候选版。

**还原**

- `starbeat/index.html`：制作期文案同步候选版（SHA-256 `d38c1acc6d9c90efbae93aab0aa38c6be2a7434ea24d9f0ac7f5e7f12c50e4f5`，11,333,152 字节）。曲目回到《MOTTAI》《地球大爆炸》《少女是心理变态》（P丸様。），曲绘 3 张、立绘 3 张与菜单 / 结算 BGM 2 段恢复；存档键回到 `starbeat_meta_xtl_r4`；标题页署名行回到制作期版本。
- `night-archive/index.html`：制作期候选版（1,476,071 字节）。收容徽记（SVG）与内嵌 BGM 3 段（大厅 / 夜巡 / 结局）恢复；存档键回到 `night_save_xtl_r4`。
- `seventh-witness/index.html`：制作期候选版（2,190,050 字节）。4 张角色头像（PNG）与内嵌 BGM 4 段（雨夜 / 紧张 / 结局 / 法庭）恢复；存档键回到 `witness_meta_xtl_r4`。
- `before-closing/index.html`：制作期候选版（1,177,340 字节）。背景 1 张（JPEG）、常客头像 5 张（PNG）、小图标 3 个（SVG）恢复；存档键回到 `dayang_save_xtl_r4` / `dayang_archive_xtl_r4`。
- 四款游戏嵌入消息类型回到制作期自带的 `dsh-wall-escape`；`night-archive/README.md`、`seventh-witness/README.md`、`before-closing/README.md` 回到 2026-12-08 版。
- `shots/starbeat.png`、`shots/night-archive.png`、`shots/seventh-witness.png`、`shots/before-closing.png`：换回对应还原版的实机截图。
- `README.md`、`index.html`、`portfolio.html`、`docs/01`–`05`、`ASSET_MANIFEST.md`、`SECURITY_AND_PRIVACY.md`、`starbeat/README.md`：曲名、素材说明、存档键、测试记录同步为还原版口径。

**不再使用**

- 2026-12-15 提交中替换用的素材：三首脚本合成曲目（《星轨初灯》《悬空剧场》《灰雾散场》）与 6 张矢量替代图（星芒节拍）；收容徽记替代图（长夜收容所）；4 张矢量头像（第七个证人）；1 张背景 + 5 张头像 + 3 个小图标的矢量替代图（打烊之前）。

**未变**

- 《裂隙回响》《潮线之外》内容不变（《潮线之外》仍保留公开版对嵌入消息名与成绩存档键的中性化命名）。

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