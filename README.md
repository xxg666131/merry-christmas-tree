# Merry Christmas Tree · 发光圣诞树（手势 / 鼠标 / 触屏互动）

一棵会发光、会散开、还能装下你照片的圣诞树。

开场时五角星坠地，在雪地上激起一圈粒子涟漪；随后树身炸开成环绕的星礼铃与漂浮的照片，所有元素绕着同一个中心公转、转到正面时正对观者；你可以用**摄像头手势**、**鼠标**或**手指左右划动**带动它们旋转、找图、聚焦放大。

项目提供两种即拿即用的形态：

- **网页版** `index.html`：单文件 HTML，双击即可运行（手势识别首次使用时需联网拉取运行时与模型）。
- **安卓版** `dist/MerryChristmasTree-2.1.apk`：Android 5.0+，手势运行时与模型随包内置，**离线可用**。

> 项目图标为作者手绘的炭笔圣诞树（白底、彩灯灯串与星光），原创作品，随项目以 MIT 许可发布。
> 作者以化名 **Merry Christmas Tree** 署名；发布包由专属密钥签名（证书仅含此项目名），出处与验证方法见 [PROVENANCE.md](PROVENANCE.md)。

## 版本更新

- **v2.1**（2026-12-25）：新增**简体中文 / English 双语切换**（底部 `🌐 中文 / 🌐 EN` 按钮，快捷键 `L`）；切换后按钮、操作提示、动作反馈、状态栏、错误说明与镜头窗提示全部同步变换，语言偏好保存在本机。网页版与安卓版同步更新，安装包仍由同一把发布密钥签名（可直接覆盖 2.0）。
- **v2.0**（2026-12-25）：手机端镜头窗改为**纯黑底 + 白色手部骨架**，不再显示实拍画面；骨架随手部方向与屏幕横竖屏自动对齐，旋转时自动收回迷你窗；识别在 GPU 无结果时自动切换 CPU 推理。网页版与安卓版同步更新，安装包仍由同一把发布密钥签名（可直接覆盖 1.8）。
- **v1.8**（2026-12-25）：首个公开版本。

## 主要特性

- **开场演出**：粒子汇聚的发光圣诞树，五角星落地触发 GPU 粒子水波涟漪。
- **树 → 张开**：星、礼、铃与照片共享同一中心与角速度公转；每件元素独立均匀分布，正面朝向使用者。
- **背面遮挡**：照片转到背面时缩小、下沉、淡出，由前方元素遮挡，不会「穿帮」到正面。
- **手势控制**（MediaPipe Hand Landmarker）：张掌 = 张开看照片；保持张掌 = 自动聚焦；握拳 = 旋涡合拢、圣诞树再现；捏合 = 选中 / 还原；两指分开 = 放大。识别状态实时显示在界面上。横屏时若摄像头仍输出竖屏画面会自动转正后再识别；在部分安卓 WebView 上 GPU 推理无结果时，约 2 秒内自动改用 CPU 推理；CPU 模式下自动降低识别频率以保帧率。
- **鼠标 / 触屏**：按住（左键/手指）让粒子散开，左右划动带动公转与快速找图，松手回到圣诞树；点击照片聚焦 / 放大，滚轮或再点一次还原；支持从本地添加自己的照片（仅在本机处理）。
- **双语界面**：默认简体中文，一键切换 English（或按 `L`）；所有按钮、提示、动作反馈、摄像头/模型状态与镜头窗标签都随语言即时切换，选择会记住。
- **镜头小窗**：手机端（竖屏、横屏一致）的摄像头预览缩成右上角 104×84 迷你窗——**纯黑底上只画白色手部骨架**（关节点与连线），不显示实拍画面；骨架随屏幕方向自动转正，点一下才展开识别信息，横竖屏切换时自动收回迷你窗。桌面端保留完整预览面板（同样是深底 + 白色骨架）。
- **性能**：帧率无关的物理与动画进度、零每帧临时对象分配、按累计慢帧自动调节渲染像素比与装饰物实例密度（恢复后回弹），面向 iPhone 8 及以上机型与 2K 分辨率调优。桌面、横竖屏、2K 均已回归验证。

## 目录结构

```
.
├─ index.html                 网页版（单文件，内嵌 three.js r158 与 Great Vibes 字体子集）
├─ dist/
│  ├─ MerryChristmasTree-2.1.apk   安卓安装包（发布时作为 Release 附件）
│  └─ SHA256SUMS.txt               安装包 SHA-256 校验值
├─ android/
│  ├─ AndroidManifest.xml
│  ├─ src/com/xmas/tree/MainActivity.java   全屏 WebView 壳（本地 https 拦截 assets）
│  ├─ res/                    手绘图标（各密度 + 自适应图标）与应用名
│  ├─ assets/www/             APK 内页面（离线版 index.html）与 licenses/
│  ├─ make_apk_html.py        由 index.html 生成离线版页面（只替换两处资源地址）
│  ├─ fetch_mediapipe.py      下载 MediaPipe 离线运行时与手势模型（约 27MB）
│  └─ build_apk.py            纯命令行构建 APK（javac + d8 + aapt2 + zipalign + apksigner）
├─ release-cert.pem           发布签名公钥证书（主体仅 CN=Merry Christmas Tree）
├─ PROVENANCE.md              作者署名、文件指纹与验签方法
├─ licenses/                  第三方许可原文（three.js / MediaPipe / OFL）
├─ THIRD_PARTY_NOTICES.md     第三方组件与许可声明
├─ LICENSE                    MIT
└─ .gitignore
```

## 网页版

直接双击 `index.html` 即可看完整效果；要使用摄像头手势，建议在本目录起一个本地静态服务（浏览器只在 `https` 或 `localhost` 下开放摄像头）：

```bash
python -m http.server 8080
# 浏览器打开 http://localhost:8080/
```

- 打开后点击「✋ 手势控制」并允许摄像头；首次会自动加载 MediaPipe 运行时（jsDelivr → unpkg → npmmirror 依次回退）和手部模型（约 8MB，来自 Google 存储），此后由浏览器缓存。
- 不想开摄像头：点「🖱 鼠标互动」，按住左键散开、左右划动旋转、点击照片聚焦、滚轮放大 / 还原。
- 手机浏览器可直接触摸操作：左右划动旋转找图，按住屏幕散开，点照片聚焦；右上角迷你窗以黑底白色骨架显示手势识别结果。

## 安卓版

现成安装包在 `dist/MerryChristmasTree-2.1.apk`（版本 2.1，versionCode 12；Android 5.0 / API 21 及以上，targetSdk 33，签名 v1+v2+v3；证书主体仅 `CN=Merry Christmas Tree`，指纹见 [PROVENANCE.md](PROVENANCE.md)）。
安装后桌面名称为 **Merry Christmas**；除触摸、鼠标模式外，点「✋ 手势控制」即可离线加载手势模型。

### 自行构建

依赖（装好任意一套即可，脚本会自动探测 `JAVA_HOME` / `ANDROID_HOME` / `ANDROID_SDK_ROOT`）：

- JDK 17+（`javac` / `java` / `keytool`）
- Android SDK Build-Tools（`aapt2`、`zipalign`、`lib/d8.jar`、`lib/apksigner.jar`）
- Android SDK Platform 33（`android.jar`）

也可用环境变量显式指定：`JDK_BIN`、`BUILD_TOOLS_DIR`、`ANDROID_JAR`。

```bash
python android/fetch_mediapipe.py       # 一次性：下载离线手势运行时 + 模型到 android/assets/www/mediapipe/
python android/make_apk_html.py         # 把根目录 index.html 转成 APK 内离线页面（改动网页后重跑）
python android/build_apk.py --init-key  # 仅首次：生成本机发布密钥 android/keys/（已 gitignore，务必备份）
python android/build_apk.py             # 产出 dist/MerryChristmasTree-2.1.apk

# 发新版本时递增版本码；旧用户只有用同一把密钥签名才能覆盖安装
python android/build_apk.py --version-code 13 --version-name 2.2
```

- 签名信息读取顺序：环境变量 `KS_PATH` / `KS_PASS` / `KS_ALIAS` / `KEY_PASS` > `android/keys/keystore.properties`。
- 离线/内网环境可在 `fetch_mediapipe.py` 中用 `MEDIAPIPE_TGZ`、`MEDIAPIPE_MODEL` 指定本地副本。
- 构建中间文件都在 `android/build/`，可随时删除。

## 发布到 GitHub

提交前先配好**化名与 noreply 邮箱**（Git 会把作者名、邮箱、提交时间写进公开历史；不要用真实姓名 / 私人邮箱）：

```bash
# 只在本仓库生效；邮箱填 GitHub「Settings → Emails」里显示的 noreply 地址
# （需先勾选 Keep my email addresses private，形如 12345678+<用户名>@users.noreply.github.com）
git config user.name "Merry Christmas Tree"
git config user.email "<你的 GitHub noreply 地址>"
# 若全局启用了个人 GPG 签名，本仓库先关闭，避免公开个人密钥标识（可选）
git config commit.gpgsign false
```

```bash
# 在本文件夹内
git init
git add .
git commit -m "Release Merry Christmas Tree v2.1"
git branch -M main
git remote add origin https://github.com/<你的 GitHub 用户名>/<仓库名>.git
git push -u origin main
```

- **隐私提醒**：提交记录会公开作者名（已设为化名）与提交时间 / 时区；仓库地址会公开 GitHub 用户名。想完全匿名，请使用单独的匿名账号，且不要上传真实头像、姓名、个人主页链接或带本机路径 / 用户名的截图。

- `.gitignore` 已排除：`dist/`、`android/keys/`、`android/build/`、`android/assets/www/mediapipe/`（下载的运行时）、`*.apk`。推到仓库的只有源码、说明文档与许可文件。
- 然后在仓库页面 **Releases → Draft a new release**，Tag 填 `v2.1`，把 `dist/MerryChristmasTree-2.1.apk` 和 `dist/SHA256SUMS.txt` 作为附件上传，正文贴入校验值即可。
- **不要**把 `android/keys/` 或任何 `*.keystore` 提交到仓库；一旦泄露，别人就能用同一签名伪造升级包。私钥丢了则无法给已安装用户推送升级，请自行做好离线备份。

## 隐私说明

- 摄像头画面只在浏览器/WebView 的内存中用于手部关键点推理，**不上传、不录制、不保存**；项目没有任何后端服务、统计或追踪脚本。
- 你添加的照片通过浏览器的文件选择读入，经本地压缩后直接用于 WebGL 纹理显示，不会离开设备，刷新页面即清空。请只添加你有权使用的照片。
- 网页版的外部请求仅有：MediaPipe 运行时 CDN（jsDelivr / unpkg / npmmirror）、手势模型文件（storage.googleapis.com）。安卓版页面加载全部走 WebView 的本地资产拦截，**飞行模式下可完整使用手势**（`AndroidManifest.xml` 中保留了 `INTERNET` 权限供 WebView 壳沿用通用配置，页面本身不发起外部请求）。

## 兼容性与已知限制

- 网页版已在桌面 Chromium 内核（含无头/移动视口模拟）上回归验证；安卓版在 Android WebView 环境验证，`minSdk 21`，建议系统 WebView 为较新版本（WebGL2 / WebAssembly）。
- 本项目未在 iPhone 真机上实测，iOS Safari 的摄像头权限、触摸手势与性能表现可能与安卓不同，欢迎反馈。
- 网页版的手势功能依赖上述 CDN 可达；不可达时其余效果不受影响，可改用鼠标/触屏互动或使用安卓离线版。
- 自动画质降级以保帧率为先：持续掉帧时会降低渲染像素比与装饰物密度，负载恢复后自动回升。

## 作者与出处

- **作者署名**：Merry Christmas Tree（化名；本项目不包含、也不要求任何真实身份信息）。
- **发布签名**：`release-cert.pem`，证书主体仅 `CN=Merry Christmas Tree`；`dist/MerryChristmasTree-2.1.apk` 由此密钥签名。用 `keytool -printcert -jarfile dist/MerryChristmasTree-2.1.apk` 可核对证书 SHA-256 指纹。
- **如何据此证明作者**：只有持有对应私钥的人能签出同证书的后续版本；后续 Release 若证书指纹一致，即证明来自同一作者。更完整的说明（含"匿名发布的边界"与时间证据）见 [PROVENANCE.md](PROVENANCE.md)。

## 许可与致谢

- 本项目自有代码、页面与手绘图标以 [MIT 许可](LICENSE) 发布。
- 第三方组件及其许可见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)（three.js · MIT；MediaPipe Tasks Vision 与 Hand Landmarker 模型 · Apache-2.0；Great Vibes 字体 · SIL OFL 1.1）。感谢这些开源项目。
