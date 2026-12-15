# 第三方声明

本仓库包含的第三方软件只有 **Three.js**，以 MIT 许可证分发并内联在两款游戏的单个 HTML 文件中。其余代码、文本、关卡、界面，以及全部图像（矢量图）与音频（合成曲目 / 程序化 BGM / 音效）为本人制作，详见根目录 `ASSET_MANIFEST.md`。

## Three.js

- **用途**：《裂隙回响 · 最后的守望者》与《潮线之外 · 风暴线》的内嵌 3D 渲染。
- **版本**：`0.175.0`（《裂隙回响》）、`0.187.0`（《潮线之外》）。
- **许可**：MIT。
- **许可全文**：`LICENSES/three-0.175.0-LICENSE.txt`、`LICENSES/three-0.187.0-LICENSE.txt`。
- **版权声明**：`Copyright © 2010-2025 three.js authors`（两个版本的许可文本与内联副本头部一致）。
- 内联副本位置与头部：
  - 《裂隙回响》`rift-vigil/index.html`：库代码前的 `@license` 注释（`Copyright 2010-2025 Three.js Authors` / `SPDX-License-Identifier: MIT`）。
  - 《潮线之外》`tideline/index.html`：`<script>` 首行注释（`three.js 0.187.0 | MIT License | Copyright 2010-2025 three.js authors | https://threejs.org/`）。

MIT 许可要求在所有副本中保留版权声明与许可声明。两个游戏文件内的 Three.js 副本保留了原始版权头；本目录下的两份许可全文与之配套提供。

需要说明的是：两款游戏的库文件是**内联进单文件 HTML 的压缩副本**，版本号取自打包时的依赖记录，**未逐字节比对 npm registry 的发布包**。如果对版本对应关系有严格要求，建议以 npm 官方发布的同版本包为准。

## 字体与图标

本仓库未打包任何第三方字体或图标库；界面文字使用系统字体栈，图标用字符或内联 SVG。

## 无其他第三方依赖

六款游戏均无网络请求、无统计 SDK、无广告或分析脚本。直接用浏览器打开即可运行，运行时不会向任何服务器发送数据。