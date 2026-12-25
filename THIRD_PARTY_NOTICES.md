# 第三方组件与许可声明 / Third-Party Notices

本项目（Merry Christmas Tree）在页面与安卓安装包中使用或随附以下第三方组件。
它们仍归各自作者所有，并继续适用原有的许可条款；本项目的 MIT 许可不覆盖它们。

| 组件 | 版本 | 许可 | 使用方式 | 许可原文 |
|---|---|---|---|---|
| three.js | r158 | MIT | `index.html` 内嵌（未修改的官方 UMD 构建，文件头保留 `@license` 声明） | `licenses/three.js-LICENSE.txt` |
| MediaPipe Tasks Vision for Web (`@mediapipe/tasks-vision`) | 0.10.3 | Apache-2.0 | 网页版从公共 CDN 加载；安卓版内嵌于 `assets/www/mediapipe/`（离线） | `licenses/MediaPipe-LICENSE.txt` |
| Hand Landmarker 模型 (`hand_landmarker.task`) | float16 / v1 | Apache-2.0（依 Google MediaPipe 官方模型卡） | 网页版从 Google 存储加载；安卓版内嵌于 `assets/www/mediapipe/` | `licenses/MediaPipe-LICENSE.txt` |
| Great Vibes 字体 | — | SIL Open Font License 1.1 | 以 base64 woff2 子集内嵌于 `index.html`，用于手写体标题装饰字 | `licenses/GreatVibes-OFL.txt` |

## 逐项说明

### 1. three.js（MIT）

- Copyright © 2010-2023 three.js authors
- 位置：`index.html` 顶部的 `<script>` 块中（内嵌整份压缩构建）。
- 文件的 `@license` / `Copyright` 注释保持原样，未作修改。
- 许可全文：`licenses/three.js-LICENSE.txt`。

### 2. MediaPipe Tasks Vision（Apache-2.0）

- Copyright Google LLC，项目主页 <https://mediapipe.dev>。
- 网页版：运行时按 jsDelivr → unpkg → npmmirror 顺序从公共 CDN 动态加载。
- 安卓版：`android/build_apk.py` 打包时随 APK 附上运行时文件（未作任何修改）：
  `assets/www/mediapipe/vision_bundle.mjs`、`assets/www/mediapipe/wasm/*`。
- 许可全文（含 Apache-2.0 正文及 `tasks/cc/text/language_detector/custom_ops/utils/utf/` 的 Lucent 声明）：
  `licenses/MediaPipe-LICENSE.txt`。

### 3. Hand Landmarker 模型（Apache-2.0）

- 来源：`https://storage.googleapis.com/mediapipe-models/hand_landmarker/hand_landmarker/float16/1/hand_landmarker.task`
- 由 Google MediaPipe 发布；显卡/CPU 推理均在本机完成，图像不会离开设备。
- 安卓版内嵌于 `assets/www/mediapipe/hand_landmarker.task`；网页版首次使用时由浏览器下载并缓存。
- 如对模型许可有疑问，请以 Google 官方模型卡为准。

### 4. Great Vibes 字体（SIL OFL 1.1）

- Copyright 2015 The Great Vibes Pro Project Authors (https://github.com/googlefonts/great-vibes)
- 仅以字体子集（woff2，base64 data URI）内嵌于 `index.html` 的 `@font-face` 中，文件名与字体名未改动，未单独出售。
- 许可全文：`licenses/GreatVibes-OFL.txt`。

### 5. 项目图标

- `android/res/` 下的「星环」图标（深绿底 + 金色线条圣诞树 + 圆环与星芒）为本项目以程序原创绘制，不包含任何第三方图片、字体或商标，按本项目 MIT 许可发布。

## 再分发须知

- 本项目页面的再分发：请保留 `index.html` 中 three.js 的版权注释、`THIRD_PARTY_NOTICES.md` 与 `licenses/` 目录。
- 安卓 APK 的再分发：构建脚本会把 `licenses/*.txt` 一并打入 `assets/www/licenses/`，请勿删除；Apache-2.0 第 4 条要求向接收者随附许可副本与声明。
- 若修改了上述第三方文件本身，请按对应许可要求标注修改（本项目未修改它们）。
