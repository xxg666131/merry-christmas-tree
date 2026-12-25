# -*- coding: utf-8 -*-
"""Merry Christmas Tree —— 纯命令行 APK 构建（不依赖 Gradle / Android Studio）。

前置条件（自行安装其一即可）：
  * JDK 17+                 —— javac / java / keytool
  * Android SDK Build-Tools —— aapt2 / zipalign / lib/d8.jar / lib/apksigner.jar
  * Android SDK Platform    —— android.jar（默认 API 33）

工具探测顺序：环境变量 > JAVA_HOME / ANDROID_HOME / ANDROID_SDK_ROOT > PATH。
可选环境变量：
  JDK_BIN            JDK 的 bin 目录
  BUILD_TOOLS_DIR    build-tools/33.x.y 目录
  ANDROID_JAR        platforms/android-33/android.jar
  KS_PATH / KS_PASS / KS_ALIAS / KEY_PASS
                     签名密钥（未设置时读 android/keys/keystore.properties）

用法：
  python build_apk.py                    构建 dist/MerryChristmasTree-1.8.apk
  python build_apk.py --init-key         生成自己的发布密钥到 android/keys/（已被 .gitignore 忽略）
  python build_apk.py --version-code 12 --version-name 2.1 --out dist/xxx.apk
"""
import argparse
import glob
import hashlib
import os
import re
import secrets
import shutil
import struct
import subprocess
import sys
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
BUILD = os.path.join(HERE, "build")
DIST = os.path.join(ROOT, "dist")
DEFAULT_KS = os.path.join(HERE, "keys", "release.keystore")
DEFAULT_PROPS = os.path.join(HERE, "keys", "keystore.properties")


def exe(d, name):
    p = os.path.join(d, name + (".exe" if os.name == "nt" else ""))
    return p if os.path.exists(p) else os.path.join(d, name)


def _ver_key(path):
    nums = re.findall(r"\d+", os.path.basename(path))
    return tuple(int(x) for x in nums[:2]) if nums else (0,)


def find_jdk():
    env = os.environ.get("JDK_BIN")
    if env and os.path.isdir(env):
        return env
    jh = os.environ.get("JAVA_HOME")
    if jh and os.path.isdir(os.path.join(jh, "bin")):
        return os.path.join(jh, "bin")
    jc = shutil.which("javac")
    return os.path.dirname(jc) if jc else None


def find_build_tools():
    env = os.environ.get("BUILD_TOOLS_DIR")
    if env and os.path.isdir(env):
        return env
    for base in (os.environ.get("ANDROID_HOME"), os.environ.get("ANDROID_SDK_ROOT")):
        if base and os.path.isdir(os.path.join(base, "build-tools")):
            cands = [c for c in sorted(glob.glob(os.path.join(base, "build-tools", "*")), key=_ver_key)
                     if os.path.isfile(exe(c, "aapt2"))]
            if cands:
                return cands[-1]
    return None


def find_android_jar():
    env = os.environ.get("ANDROID_JAR")
    if env and os.path.isfile(env):
        return env
    for base in (os.environ.get("ANDROID_HOME"), os.environ.get("ANDROID_SDK_ROOT")):
        if base and os.path.isdir(os.path.join(base, "platforms")):
            jars = sorted(glob.glob(os.path.join(base, "platforms", "android-*", "android.jar")), key=_ver_key)
            for j in jars:
                if "android-33" in j.replace("\\", "/"):
                    return j
            if jars:
                return jars[-1]
    return None


def run(args, tag, cwd=HERE):
    print("\n>>>", tag)
    r = subprocess.run(args, cwd=cwd, capture_output=True)
    so = (r.stdout or b"").decode("utf-8", "replace").strip()
    se = (r.stderr or b"").decode("utf-8", "replace").strip()
    if so:
        print("   out:", so[:1500])
    if r.returncode != 0:
        print("   ERR:", se[:3000])
        sys.exit("FAILED at " + tag)
    if se:
        print("   err:", se[:600])


def load_key_conf():
    conf = {}
    if os.path.isfile(DEFAULT_PROPS):
        with open(DEFAULT_PROPS, encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith("#") and "=" in line:
                    k, v = line.split("=", 1)
                    conf[k.strip()] = v.strip()
    for ek, ck in (("KS_PATH", "storeFile"), ("KS_PASS", "storePassword"),
                   ("KS_ALIAS", "keyAlias"), ("KEY_PASS", "keyPassword")):
        if os.environ.get(ek):
            conf[ck] = os.environ[ek]
    conf.setdefault("storeFile", DEFAULT_KS)
    conf.setdefault("keyAlias", "merryxmas")
    if conf.get("storePassword") and not conf.get("keyPassword"):
        conf["keyPassword"] = conf["storePassword"]
    return conf


def init_key(jdk):
    if os.path.exists(DEFAULT_KS):
        sys.exit("密钥已存在，未覆盖: " + DEFAULT_KS)
    os.makedirs(os.path.dirname(DEFAULT_KS), exist_ok=True)
    pw = os.environ.get("KS_PASS") or secrets.token_urlsafe(15)
    alias = "merryxmas"
    run([exe(jdk, "keytool"), "-genkeypair", "-keystore", DEFAULT_KS,
         "-storepass", pw, "-keypass", pw, "-alias", alias,
         "-keyalg", "RSA", "-keysize", "2048", "-validity", "10000",
         "-dname", "CN=Merry Christmas Tree", "-noprompt"], "keytool")
    with open(DEFAULT_PROPS, "w", encoding="utf-8", newline="\n") as f:
        f.write("# 本机签名配置（已被 .gitignore 忽略，切勿提交/分享）\n")
        f.write("storeFile=%s\n" % DEFAULT_KS.replace("\\", "/"))
        f.write("storePassword=%s\n" % pw)
        f.write("keyAlias=%s\n" % alias)
        f.write("keyPassword=%s\n" % pw)
    print("\n已生成发布密钥:", DEFAULT_KS)
    print("密码已写入:", DEFAULT_PROPS, "—— 请自行备份这两份文件；丢失后无法给已安装用户推送升级。")


def dex_class_defs(path):
    """读取 classes.dex 的 class_defs，校验 javac 产出的类全部进入 dex。"""
    d = open(path, "rb").read()
    u = lambda o: struct.unpack_from("<I", d, o)[0]
    so, cdsize, cdoff = u(0x3C), u(0x60), u(0x64)

    def strlen(off):
        r, sh, i = 0, 0, off
        while True:
            b = d[i]
            r |= (b & 0x7F) << sh
            i += 1
            if not b & 0x80:
                break
            sh += 7
        return r, i

    def s(idx):
        n, p = strlen(u(so + 4 * idx))
        return d[p:p + n].decode("utf-8", "replace")

    return [s(u(u(0x44) + 4 * u(cdoff + 32 * i))) for i in range(cdsize)]


def main():
    ap = argparse.ArgumentParser(description="Merry Christmas Tree APK builder")
    ap.add_argument("--out", help="输出 APK 路径（默认 dist/MerryChristmasTree-<version-name>.apk）")
    ap.add_argument("--version-code", type=int, default=11)
    ap.add_argument("--version-name", default="2.0")
    ap.add_argument("--min-sdk", default="21")
    ap.add_argument("--target-sdk", default="33")
    ap.add_argument("--init-key", action="store_true", help="生成发布签名密钥后退出")
    args = ap.parse_args()

    jdk, bt, ajar = find_jdk(), find_build_tools(), find_android_jar()
    missing = [n for n, v in (("JDK (javac)", jdk), ("Android build-tools (aapt2)", bt), ("android.jar", ajar)) if not v]
    if missing:
        sys.exit("缺少构建依赖: %s\n请安装后设置 JAVA_HOME、ANDROID_HOME，或分别设置 JDK_BIN / BUILD_TOOLS_DIR / ANDROID_JAR。" % ", ".join(missing))

    if args.init_key:
        init_key(jdk)
        return

    conf = load_key_conf()
    ks = conf["storeFile"]
    if not os.path.isfile(ks) or not conf.get("storePassword"):
        sys.exit("找不到签名密钥。首次构建请先运行: python build_apk.py --init-key （或设置 KS_PATH/KS_PASS/KS_ALIAS/KEY_PASS）")

    www = os.path.join(HERE, "assets", "www")
    if not os.path.isfile(os.path.join(www, "index.html")):
        sys.exit("缺少 assets/www/index.html，请先运行: python make_apk_html.py")
    if not os.path.isfile(os.path.join(www, "mediapipe", "vision_bundle.mjs")):
        print(">> 离线手势资源缺失，自动运行 fetch_mediapipe.py 下载 ...")
        if subprocess.run([sys.executable, os.path.join(HERE, "fetch_mediapipe.py")], cwd=HERE).returncode != 0:
            sys.exit("MediaPipe 离线资源下载失败，请手动准备 assets/www/mediapipe/")

    out = os.path.abspath(args.out) if args.out else os.path.join(DIST, "MerryChristmasTree-%s.apk" % args.version_name)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    for d in ("classes", "dex", "compiled", "gen"):
        os.makedirs(os.path.join(BUILD, d), exist_ok=True)
    for f in glob.glob(os.path.join(BUILD, "classes", "**", "*.class"), recursive=True):
        os.remove(f)
    for f in glob.glob(os.path.join(BUILD, "compiled", "*.flat")):
        os.remove(f)

    # 1) javac
    run([exe(jdk, "javac"), "-source", "8", "-target", "8", "-encoding", "UTF-8",
         "-bootclasspath", ajar, "-cp", ajar, "-d", os.path.join(BUILD, "classes"),
         os.path.join(HERE, "src", "com", "xmas", "tree", "MainActivity.java")], "javac")

    # 2) d8 -> classes.dex（含匿名内部类，必须全部进 dex，否则启动闪退）
    classes = sorted(glob.glob(os.path.join(BUILD, "classes", "com", "xmas", "tree", "*.class")))
    assert classes, "no class files"
    print("   classes:", [os.path.basename(c) for c in classes])
    run([exe(jdk, "java"), "-cp", os.path.join(bt, "lib", "d8.jar"), "com.android.tools.r8.D8",
         "--lib", ajar, "--min-api", args.min_sdk, "--output", os.path.join(BUILD, "dex")] + classes, "d8")
    dex = os.path.join(BUILD, "dex", "classes.dex")
    assert os.path.exists(dex), "dex missing"
    defs = dex_class_defs(dex)
    expected = ["Lcom/xmas/tree/" + os.path.basename(c)[:-6] + ";" for c in classes]
    miss = [e for e in expected if e not in defs]
    assert not miss, "classes missing from dex -> %s" % miss
    print("   OK: all", len(expected), "classes present in dex")

    # 3) aapt2 compile / link（-A 打入 assets，-A 目录下的 licenses/ 也随包附上）
    run([exe(bt, "aapt2"), "compile", "--dir", os.path.join(HERE, "res"), "-o", os.path.join(BUILD, "compiled")], "aapt2 compile")
    flats = sorted(os.path.join(BUILD, "compiled", f) for f in os.listdir(os.path.join(BUILD, "compiled")) if f.endswith(".flat"))
    base = os.path.join(BUILD, "base.apk")
    run([exe(bt, "aapt2"), "link", "-o", base, "-I", ajar,
         "--manifest", os.path.join(HERE, "AndroidManifest.xml"), "--java", os.path.join(BUILD, "gen"),
         "--min-sdk-version", str(args.min_sdk), "--target-sdk-version", str(args.target_sdk),
         "--version-code", str(args.version_code), "--version-name", args.version_name,
         "-A", os.path.join(HERE, "assets")] + flats, "aapt2 link")

    # 4) 注入 classes.dex（STORED，zipalign 对齐 4 字节，兼容老版本 ART 直接映射）
    with zipfile.ZipFile(base, "a", zipfile.ZIP_DEFLATED) as z:
        z.write(dex, "classes.dex", compress_type=zipfile.ZIP_STORED)
    print(">>> injected classes.dex (stored)")

    # 5) zipalign（签名前）
    aligned = os.path.join(BUILD, "aligned.apk")
    run([exe(bt, "zipalign"), "-f", "-p", "4", base, aligned], "zipalign")

    # 6) apksigner（v1 + v2 + v3）
    apksigner = os.path.join(bt, "lib", "apksigner.jar")
    run([exe(jdk, "java"), "-jar", apksigner, "sign", "--ks", ks,
         "--ks-pass", "pass:" + conf["storePassword"], "--ks-key-alias", conf["keyAlias"],
         "--key-pass", "pass:" + conf["keyPassword"],
         "--v1-signing-enabled", "true", "--v2-signing-enabled", "true", "--v3-signing-enabled", "true",
         "--v4-signing-enabled", "false",
         "--out", out, aligned], "apksigner sign")

    # 7) verify
    run([exe(jdk, "java"), "-jar", apksigner, "verify", "--verbose", out], "apksigner verify")

    raw = open(out, "rb").read()
    print("\n=== APK ===", out)
    print("size", len(raw), "bytes  sha256", hashlib.sha256(raw).hexdigest())
    with zipfile.ZipFile(out) as z:
        names = z.namelist()
        need = ["classes.dex", "AndroidManifest.xml", "resources.arsc", "assets/www/index.html",
                "assets/www/mediapipe/vision_bundle.mjs", "assets/www/mediapipe/hand_landmarker.task",
                "assets/www/licenses/MediaPipe-LICENSE.txt"]
        for k in need:
            print("  %-52s %s" % (k, "OK" if k in names else "MISSING"))
        if any(k not in names for k in need):
            sys.exit("APK 内容不完整")


if __name__ == "__main__":
    main()
