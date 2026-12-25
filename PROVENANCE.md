# 作者署名与出处验证 / Provenance & Authorship

## 1. 作者声明

- **作品**：Merry Christmas Tree · 发光圣诞树（网页版 `index.html`、安卓版 `dist/MerryChristmasTree-2.1.apk`、手绘炭笔图标及全部构建脚本）。
- **署名**：**Merry Christmas Tree**（化名）。本项目由作者自愿匿名发布，仓库与安装包中不包含、也不要求任何真实身份信息（姓名、邮箱、住址、电话、社交账号等）。
- **原创范围**：作者声明项目自有部分——单文件页面代码（粒子开场、树与照片展示、手势 / 鼠标 / 触屏交互、自适应画质）、Android WebView 壳、打包脚本，以及手绘图标——均由署名作者独立完成。第三方组件（three.js、MediaPipe Tasks Vision 与手部模型、Great Vibes 字体等）不在此声明范围内，其许可见 `THIRD_PARTY_NOTICES.md` 与 `licenses/`。
- **时间线**：`v1.8` 是首次公开发布的版本（2026-12-25）；`v2.0` 是同一天发布的更新版（手机端镜头窗改为纯黑底 + 白色手势骨架，并对齐横竖屏方向）；`v2.1` 增加了简体中文 / English 双语切换系统，仍由同一把发布密钥签名，可直接覆盖安装 `v2.0`。`v1.8` 之前的早期版本仅本地迭代，从未公开发布，也不随仓库提供。

## 2. 发布签名身份（可公开验证）

| 项目 | 值 |
|---|---|
| 签名证书主体 | `CN=Merry Christmas Tree`（仅此一项，无姓名 / 邮箱 / 组织 / 地区字段） |
| 证书 SHA-256 指纹 | `A0:17:17:D0:C7:04:FD:81:06:A4:4D:2D:28:9B:04:32:2A:24:E2:84:8E:AD:E7:41:24:1B:D0:17:62:F5:A1:E6` |
| 证书 SHA-1 指纹 | `1D:C2:E1:0B:07:55:5B:E5:ED:6E:8F:D9:CD:14:FE:FD:D7:EB:FA:23` |
| 公钥证书文件 | `release-cert.pem`（SHA-256 `1c61f251d00e1a7c1700f7abbe681374663d2a62d62c7015bb37873589bffd97`） |
| 签名算法 | RSA 2048 / SHA256withRSA，APK 签名方案 v1 + v2 + v3 |
| 有效期 | 2026-12-25 至 2056-12-17 |

### 安装包校验

`dist/MerryChristmasTree-2.1.apk`（11,999,736 字节，versionCode 12 / versionName 2.1）

- SHA-256：`1f07f3d2d9b561212ed39c6e2deefc6ede962afa2812fad1a6c38d798b7e1b7a`
- 校验值文件：`dist/SHA256SUMS.txt`
- 校验命令：

```bash
# 校验完整性（在 dist/ 目录下）
sha256sum -c SHA256SUMS.txt

# 校验签名证书（输出应与上表指纹一致，且仅 CN=Merry Christmas Tree）
apksigner verify --print-certs dist/MerryChristmasTree-2.1.apk
keytool -printcert -jarfile dist/MerryChristmasTree-2.1.apk

# 或只核对公钥证书
openssl x509 -in release-cert.pem -noout -subject -fingerprint -sha256
```

### 主要文件指纹（SHA-256）

| 文件 | SHA-256 |
|---|---|
| `index.html` | `7a60f64e6af709196b6268e1b90bb7be72c872a657cd80cc06849cb540353e2a` |
| `android/assets/www/index.html`（APK 内离线页，嵌入运行时资源前） | `7b3ce3ecd460514e06bc18f5d8fbf91114789611bae6bb7c9ea5f63f3582cfd2` |
| `dist/MerryChristmasTree-2.1.apk` | `1f07f3d2d9b561212ed39c6e2deefc6ede962afa2812fad1a6c38d798b7e1b7a` |
| `release-cert.pem` | `1c61f251d00e1a7c1700f7abbe681374663d2a62d62c7015bb37873589bffd97` |
| `android/res/drawable/ic_launcher_foreground.png`（手绘图标前景） | `2be13db940a4aa4d8e1afe992e2dc404c29737733ff3e18e4a5a64df1f9b2107` |

## 3. 怎样证明"是我做的"

完全匿名发布时，外界能核验的是**"同一作者持续控制这个发布渠道"**，而不是现实中的姓名。本项目的证明链由三部分组成：

1. **私钥控制（核心）**
   v1.8、v2.0、v2.1 及以后所有版本都用同一把发布密钥签名（证书指纹见上表）。只有持有对应私钥 `release.keystore` 的人，才能生成通过指纹校验的安装包；别人即便复制全部源码，也无法伪造出同一签发者的升级包。
2. **持续签名（延续性）**
   作者后续每次发版继续使用同一把密钥，并在 README 的版本表中更新；所有 Release 的安装包证书 SHA-256 始终等于上表指纹。用同一证书签出的新包，就是同一作者的证明。
3. **公开时间线 + 私人底稿（在先创作）**
   仓库的首次提交时间、`v1.8` / `v2.0` / `v2.1` Release 发布时间是公开可查的时间证据。作者本机另保留更早的草稿、手绘原稿与早期版本文件（本仓库刻意不上传原始素材与草稿，避免附带设备或个人信息）；如需向平台或司法途径证明，可在当时出示这些底稿、私钥及更早的本地文件时间线。

**如实说明**：匿名作品无法单凭仓库内容证明现实中的"某个人"就是作者。本仓库做的是——把个人信息降到最低，同时给出可验签、可延续的作者身份（签名密钥 + 首次发布时间）。如果将来需要实名主张，可由作者自行用个人 GPG 密钥签署声明、进行版权登记或向相关方出示私钥与原始底稿；这些材料不在本仓库内。

## 4. 隐私最小化清单

- **文本与脚本**：README、许可、构建脚本均不含本机用户名、绝对路径、邮箱、IP 或构建记录；构建仅用相对路径与环境变量。
- **安装包**：只含页面、第三方离线运行时、许可证与图标资源；签名证书主体仅有 `CN=Merry Christmas Tree`，无姓名 / 邮箱 / 组织 / 地区。
- **图片**：所有图标 PNG 均由脚本重新导出，无 EXIF / 文本元数据块。
- **未公开**：签名私钥与口令（仅在作者本地）、`*.idsig`、早期版本、原始手绘素材、带本机路径的测试文件与截图。
- **GitHub 侧**：提交前请按 README「发布到 GitHub」配置化名与 GitHub noreply 邮箱；需要完全匿名时使用单独的匿名账号（提交记录会公开作者名与时间 / 时区，仓库地址会公开 GitHub 用户名）。
