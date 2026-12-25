# -*- coding: utf-8 -*-
"""把仓库根目录的 index.html 转成 APK 内置离线版。

只替换两处资源常量（MediaPipe 运行时来源、手部模型地址），其余一字不改；
输出到 android/assets/www/index.html，供 build_apk.py 打包。
"""
import io
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SRC = os.path.join(ROOT, "index.html")
OUT = os.path.join(HERE, "assets", "www", "index.html")

OLD_CDN = '''  const CDN_SOURCES = [
    { name: "jsdelivr",  base: "https://cdn.jsdelivr.net/npm/@mediapipe/tasks-vision@" + MP_VER },
    { name: "unpkg",     base: "https://unpkg.com/@mediapipe/tasks-vision@" + MP_VER },
    { name: "npmmirror", base: "https://registry.npmmirror.com/@mediapipe/tasks-vision/" + MP_VER + "/files" },
  ];'''
NEW_CDN = '''  // [APK 离线版] 资源随包内置, 由本地 https 拦截提供, 全程无网络请求
  const CDN_SOURCES = [ { name: "local", base: "./mediapipe" } ];'''

OLD_MODEL = '  const MODEL = "https://storage.googleapis.com/mediapipe-models/hand_landmarker/hand_landmarker/float16/1/hand_landmarker.task";'
NEW_MODEL = '  const MODEL = "./mediapipe/hand_landmarker.task";'

REMOTE = ("cdn.jsdelivr.net/npm/@mediapipe", "unpkg.com/@mediapipe",
          "registry.npmmirror.com/@mediapipe", "storage.googleapis.com/mediapipe-models")


def main():
    with io.open(SRC, encoding="utf-8", newline="") as f:
        t = f.read()
    assert t.count(OLD_CDN) == 1, "找不到 CDN_SOURCES 锚点, index.html 可能已被改动"
    assert t.count(OLD_MODEL) == 1, "找不到 MODEL 锚点, index.html 可能已被改动"
    t = t.replace(OLD_CDN, NEW_CDN, 1).replace(OLD_MODEL, NEW_MODEL, 1)
    left = sum(t.count(x) for x in REMOTE)
    with io.open(OUT, "w", encoding="utf-8", newline="") as f:
        f.write(t)
    print("offline html:", len(t), "chars, remote refs left:", left, "->", OUT)


if __name__ == "__main__":
    main()
