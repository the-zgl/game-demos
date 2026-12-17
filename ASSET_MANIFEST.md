# 素材清单（ASSET_MANIFEST）

本清单登记**当前版本（HEAD）文件树里分发的全部图像与音频素材**。四款网页游戏内嵌素材为制作期原样，按作者说明可在本仓库公开展示（2026-12-17 确认）；《裂隙回响》《潮线之外》由代码生成。2026-12-17 的 R5 专项同步后，四款网页游戏的**素材本身未变**，仅《星芒节拍》标题署名行与延迟 / 存档逻辑有改动（见 `CHANGELOG.md`）。

- 编制日期：2026-12-17（四款网页游戏还原为制作期候选版；同日 R5 专项同步并补录两首原创 BGM）

## 一、四款网页游戏内嵌素材（制作期素材，已还原）

| 游戏 | 入口文件 | 字节 | SHA-256 |
| --- | --- | ---: | --- |
| 星芒节拍 | `starbeat/index.html` | 11,335,018 | `ccf25e751af6d11ae21e14530a50002c851cd18a28fb2eebb3410465b67f1ed1` |
| 长夜收容所 | `night-archive/index.html` | 1,476,370 | `880c91a5d2dfc07c6055c2bda4663e7866b07ffce627fa366c89cfc99c69c7d8` |
| 第七个证人 | `seventh-witness/index.html` | 2,190,050 | `3cac1143ad3ade777da7c50cc1362a3f78a59d561f3ca82d69ad01b6fbdb0147` |
| 打烊之前 | `before-closing/index.html` | 1,177,340 | `1105b523c598f3da02c84f92fb6ed5579d5432a94cf127747f5badd64d4564e8` |

### 1.1 《星芒节拍》`starbeat/index.html`

| 键 | 用途 | 类型 | 解码字节 | SHA-256（前 16 位） | 来源 / 作者 | 授权状态 | 可公开分发 | 需替换 |
| --- | --- | --- | ---: | --- | --- | --- | --- | --- |
| `xingge` | 角色立绘 · 绯野星歌 | PNG | 89,189 | f4f41fd115fe72f0 | 制作期素材 | 作者确认可用 | 是 | 否 |
| `xiyin` | 角色立绘 · 白泽汐音 | PNG | 80,106 | da592190d3406e5e | 制作期素材 | 作者确认可用 | 是 | 否 |
| `mili` | 角色立绘 · 枣宫蜜梨 | PNG | 80,433 | 529914097ca18124 | 制作期素材 | 作者确认可用 | 是 | 否 |
| `cover1` | 曲绘 ·《MOTTAI》 | JPEG | 45,802 | 919da7c54fc7f448 | 制作期素材 | 作者确认可用 | 是 | 否 |
| `cover2` | 曲绘 ·《地球大爆炸》 | JPEG | 54,366 | c959a604573216a9 | 制作期素材 | 作者确认可用 | 是 | 否 |
| `cover3` | 曲绘 ·《少女是心理变态》 | JPEG | 69,726 | 01780b534e8e9b72 | 制作期素材 | 作者确认可用 | 是 | 否 |
| `song1` | 曲目 ·《MOTTAI》144 BPM，163.4 s，277 音符 | MP3（`data:audio/mpeg`） | 1,961,896 | 103fc344bfbff2e9 | 制作期参考曲 · P丸様。 | 作者确认可用 | 是 | 否 |
| `song2` | 曲目 ·《地球大爆炸》160 BPM，194.8 s，399 音符 | MP3 | 2,338,373 | 0b84883f266eb3a0 | 制作期参考曲 · P丸様。 | 作者确认可用 | 是 | 否 |
| `song3` | 曲目 ·《少女是心理变态》168 BPM，247.0 s，571 音符 | MP3 | 2,965,311 | b8d8efc563ef5a6f | 制作期参考曲 · P丸様。 | 作者确认可用 | 是 | 否 |
| `BGM_AUDIO.menu` | 菜单 BGM | MP3 | 343,919 | e99a44d160a78ae7 | 制作期素材 | 作者确认可用 | 是 | 否 |
| `BGM_AUDIO.result` | 结算 BGM | MP3 | 343,919 | 8ee320f4f46abfc2 | 制作期素材 | 作者确认可用 | 是 | 否 |
| （引擎内置） | 判定音效 / 连击提示 / 排练报站音 | Web Audio 程序化合成 | 0（无文件） | — | 游戏代码实时合成 | 原创 | 是 | 否 |

### 1.2 《长夜收容所》`night-archive/index.html`

| 键 | 用途 | 类型 | 解码字节 | SHA-256（前 16 位） | 来源 / 作者 | 授权状态 | 可公开分发 | 需替换 |
| --- | --- | --- | ---: | --- | --- | --- | --- | --- |
| `sigil` | 收容徽记 | SVG | 1,493 | acf7b6ba438f2414 | 制作期素材 | 作者确认可用 | 是 | 否 |
| `BGM_AUDIO.lobby` | 大厅 BGM | MP3 | 343,919 | 709905d75879dfd6 | 制作期素材 | 作者确认可用 | 是 | 否 |
| `BGM_AUDIO.patrol` | 夜巡 BGM | MP3 | 343,919 | 7c48261125cdebe0 | 制作期素材 | 作者确认可用 | 是 | 否 |
| `BGM_AUDIO.ending` | 结局 BGM | MP3 | 343,919 | e50f326599d64c23 | 制作期素材 | 作者确认可用 | 是 | 否 |
| （界面） | 图标与按钮 | CSS / 字符 | 0（无文件） | — | 界面代码 | 原创 | 是 | 否 |

### 1.3 《第七个证人》`seventh-witness/index.html`

| 键 | 用途 | 类型 | 解码字节 | SHA-256（前 16 位） | 来源 / 作者 | 授权状态 | 可公开分发 | 需替换 |
| --- | --- | --- | ---: | --- | --- | --- | --- | --- |
| `shenyan` | 角色头像 · 沈砚 | PNG | 59,382 | 378fa1badb950b6b | 制作期素材 | 作者确认可用 | 是 | 否 |
| `chenmo` | 角色头像 · 陈默 | PNG | 58,924 | 692fe6fc34583142 | 制作期素材 | 作者确认可用 | 是 | 否 |
| `hanzhou` | 角色头像 · 韩舟 | PNG | 49,349 | 4ae210e3fcf51cf1 | 制作期素材 | 作者确认可用 | 是 | 否 |
| `zhao` | 角色头像 · 赵启明 | PNG | 77,088 | bfb5a72ebe39f85c | 制作期素材 | 作者确认可用 | 是 | 否 |
| `BGM_AUDIO.rain` | 雨夜 BGM | MP3 | 343,919 | df727939734fed1e | 制作期素材 | 作者确认可用 | 是 | 否 |
| `BGM_AUDIO.tension` | 紧张 BGM | MP3 | 343,919 | e2aa38d0c75e5a38 | 制作期素材 | 作者确认可用 | 是 | 否 |
| `BGM_AUDIO.ending` | 结局 BGM | MP3 | 343,919 | 35b0b9f9ab0151f8 | 制作期素材 | 作者确认可用 | 是 | 否 |
| `BGM_AUDIO.court` | 法庭 BGM | MP3 | 288,576 | b1ccc1d36b40d02f | 制作期素材 | 作者确认可用 | 是 | 否 |
| （Canvas） | 雨幕 / 灯光 / 积水反光 | Canvas 2D 绘制 | 0（无文件） | — | 游戏代码 | 原创 | 是 | 否 |
| （引擎内置） | 环境音效 / 点击音 / 提示音 | Web Audio 程序化合成 | 0（无文件） | — | 游戏代码实时合成 | 原创 | 是 | 否 |

### 1.4 《打烊之前》`before-closing/index.html`

| 键 | 用途 | 类型 | 解码字节 | SHA-256（前 16 位） | 来源 / 作者 | 授权状态 | 可公开分发 | 需替换 |
| --- | --- | --- | ---: | --- | --- | --- | --- | --- |
| `background` | 夜色便利店背景 | JPEG | 107,564 | fc92aef9ba13efe9 | 制作期素材 | 作者确认可用 | 是 | 否 |
| `laozhou` | 常客头像 · 陆驰 | PNG | 52,428 | 526247ca64991b6f | 制作期素材 | 作者确认可用 | 是 | 否 |
| `linxiaoman` | 常客头像 · 沈知微 | PNG | 60,159 | 8dcb7765d86ad22e | 制作期素材 | 作者确认可用 | 是 | 否 |
| `azhe` | 常客头像 · 周敬山 | PNG | 62,133 | 4c362d24d65c9da9 | 制作期素材 | 作者确认可用 | 是 | 否 |
| `shaoqin` | 常客头像 · 苏砚 | PNG | 56,186 | b189938e49fc0363 | 制作期素材 | 作者确认可用 | 是 | 否 |
| `mili` | 常客头像 · 宫下奈奈 | PNG | 62,963 | f7770fb892dfde97 | 制作期素材 | 作者确认可用 | 是 | 否 |
| `hero` | 小图标（代码未引用，仅元数据保留） | SVG | 2,660 | 87d09de0112c9ec3 | 制作期素材 | 作者确认可用 | 是 | 否 |
| `enemy` | 小图标（代码未引用，仅元数据保留） | SVG | 2,094 | 13ea7eab8e55d672 | 制作期素材 | 作者确认可用 | 是 | 否 |
| `pickup` | 小图标（代码未引用，仅元数据保留） | SVG | 1,640 | 2b0fb8f03e700b07 | 制作期素材 | 作者确认可用 | 是 | 否 |
| （引擎内置） | BGM 与音效（本作无内嵌 BGM 文件） | Web Audio 程序化合成 | 0（无文件） | — | 游戏代码实时合成 | 原创 | 是 | 否 |

## 二、其余两款随包素材（含 R5 新增原创 BGM）

> 两首 BGM 均为 R5 专项（2026-12-17）以 Python + NumPy 程序化合成，无外部曲目、OST、采样或人声；WAV 以 base64 内联进各自 HTML，母带与合成脚本放在 `assets/audio/`。

| 文件 | 用途 | 类型 | 原始字节 | SHA-256 | 内联于 | 来源 / 作者 | 授权 | 可公开分发 |
| --- | --- | --- | ---: | --- | --- | --- | --- | --- |
| `assets/audio/rift_vigil_last_watcher_loop.wav` | 裂隙回响 40 秒循环 BGM | WAV（22.05 kHz / 16-bit，音量 0.32，标题页压低） | 1,764,044 | `cda7d5d06dbb7a9d6a88dc6659828f86cb3e8531fcff35654d51f4b0c6da1ace` | `rift-vigil/index.html`（`data:audio/wav`） | 程序化原创（`assets/audio/generate_original_bgm.py`） | 原创 | 是 |
| `assets/audio/tideline_fox_lantern_loop.wav` | 潮线之外 32 秒循环 BGM | WAV（22.05 kHz / 16-bit，音量 0.30） | 1,411,244 | `4e90f671c9b007a303808a1a4e31cf506c9670f289dbc925086f1520d5c9d361` | `tideline/index.html`（`data:audio/wav`） | 程序化原创（`assets/audio/generate_original_bgm.py`） | 原创 | 是 |
| `assets/audio/generate_original_bgm.py` | 上述两首 BGM 的合成脚本（仅用 NumPy 与标准库 `wave`，随机种子固定） | Python | 5,406 | `7de76ea54b215a37e5f82dc90afdebc8f29b4993dda85d3f4f9c5f24aef4e690` | — | the-zgl | 原创 | 是 |

### 裂隙回响 `rift-vigil/index.html`

| 素材 | 类型 | 来源 / 作者 | 授权 | 可公开分发 | 需替换 |
| --- | --- | --- | --- | --- | --- |
| 场景、敌人、Boss、特效、UI | 代码生成的三维几何体 / Canvas / DOM | 游戏代码 | 原创 | 是 | 否 |
| 音效 | Web Audio 程序化合成 | 游戏代码 | 原创 | 是 | 否 |
| 循环 BGM（40 s WAV，内联） | `data:audio/wav`（R5 新增，`window.__R5_BGM__` 只读状态） | 程序化原创合成（母带 `assets/audio/rift_vigil_last_watcher_loop.wav`） | 原创 | 是 | 否 |
| **Three.js 0.175.0** | 压缩 JS（内联） | three.js authors | **MIT**（见 `LICENSES/three-0.175.0-LICENSE.txt`） | 是（保留版权声明） | 否 |

### 潮线之外 `tideline/index.html`

| 素材 | 类型 | 来源 / 作者 | 授权 | 可公开分发 | 需替换 |
| --- | --- | --- | --- | --- | --- |
| 体素地形、树木、灯、角色、灯光 | 代码生成的三维几何体 / Canvas | 游戏代码 | 原创 | 是 | 否 |
| 音效 | Web Audio 程序化合成 | 游戏代码 | 原创 | 是 | 否 |
| 循环 BGM（32 s WAV，内联） | `data:audio/wav`（R5 新增，`window.__R5_BGM__` 只读状态） | 程序化原创合成（母带 `assets/audio/tideline_fox_lantern_loop.wav`） | 原创 | 是 | 否 |
| **Three.js 0.187.0** | 压缩 JS（内联） | three.js authors | **MIT**（见 `LICENSES/three-0.187.0-LICENSE.txt`） | 是（保留版权声明） | 否 |

### 其他文件

| 文件 | 说明 |
| --- | --- |
| `shots/starbeat.png`、`shots/night-archive.png`、`shots/seventh-witness.png`、`shots/before-closing.png`、`shots/rift-vigil.png`、`shots/tideline.png` | 本版本运行时的实机截图（Chromium，1280×800），画面只含游戏本身 |
| `portfolio.html` 的四张插图 | 引用 `shots/seventh-witness.png`、`shots/before-closing.png`、`shots/starbeat.png`、`shots/night-archive.png`（同上） |
| 文档中的文字与表格 | 本人撰写 |

## 三、已撤下的自制替代素材（2026-12-15 版，不再分发）

| 项 | 原计划替换对象 | 当前状态 |
| --- | --- | --- |
| 3 首脚本合成曲目（《星轨初灯》《悬空剧场》《灰雾散场》）与 6 张矢量替代图（3 立绘 + 3 曲绘） | 星芒节拍参考曲与曲绘 / 立绘 | 已撤下，只留在 Git 历史（提交 `19de7d3`） |
| 收容徽记替代图、3 段程序化填充 | 长夜收容所徽记与 BGM | 已撤下 |
| 4 张矢量头像 | 第七个证人角色头像 | 已撤下 |
| 1 张背景 + 5 张头像 + 3 个小图标的矢量替代图 | 打烊之前背景 / 头像 / 小图标 | 已撤下 |

> 当前 HEAD 不包含上述替代素材；四款网页游戏的素材为制作期候选版原样，R5 同步仅改动逻辑与《星芒节拍》一处署名行（见 `CHANGELOG.md`）。

## 四、核对方法

- 游戏内素材均为 `data:` URI 内联，可用任意文本编辑器在对应 `index.html` 里搜索 `data:image/png`、`data:image/jpeg`、`data:image/svg+xml`、`data:audio/mpeg` 复核数量。
- 清单里的字节数为解码后的原始素材大小，SHA-256 取前 16 位；`assets/audio/` 下文件为完整 SHA-256。内嵌 WAV 可用搜索 `data:audio/wav` 复核。
- 六款游戏文件哈希见本文件第一节与根目录 `SECURITY_AND_PRIVACY.md` 的哈希表。