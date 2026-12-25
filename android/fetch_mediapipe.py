# -*- coding: utf-8 -*-
"""按需下载 MediaPipe Tasks Vision 0.10.3 的离线运行时与 Hand Landmarker 模型。

APK 离线版需要这些文件（Apache-2.0，见 licenses/MediaPipe-LICENSE.txt）：
  android/assets/www/mediapipe/vision_bundle.mjs
  android/assets/www/mediapipe/wasm/vision_wasm_internal.js + .wasm
  android/assets/www/mediapipe/wasm/vision_wasm_nosimd_internal.js + .wasm
  android/assets/www/mediapipe/hand_landmarker.task

可选环境变量（离线/内网环境用本地副本，不联网）：
  MEDIAPIPE_TGZ    @mediapipe/tasks-vision 的 .tgz 包路径
  MEDIAPIPE_MODEL  hand_landmarker.task 路径
"""
import io
import os
import sys
import tarfile
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
DEST = os.path.join(HERE, "assets", "www", "mediapipe")
NPM_TGZ = "https://registry.npmjs.org/@mediapipe/tasks-vision/-/tasks-vision-0.10.3.tgz"
MODEL = "https://storage.googleapis.com/mediapipe-models/hand_landmarker/hand_landmarker/float16/1/hand_landmarker.task"

MEMBERS = {
    "package/vision_bundle.mjs": "vision_bundle.mjs",
    "package/wasm/vision_wasm_internal.js": "wasm/vision_wasm_internal.js",
    "package/wasm/vision_wasm_internal.wasm": "wasm/vision_wasm_internal.wasm",
    "package/wasm/vision_wasm_nosimd_internal.js": "wasm/vision_wasm_nosimd_internal.js",
    "package/wasm/vision_wasm_nosimd_internal.wasm": "wasm/vision_wasm_nosimd_internal.wasm",
}


def fetch(url, local_env):
    local = os.environ.get(local_env)
    if local and os.path.isfile(local):
        print("local", local)
        with open(local, "rb") as f:
            return f.read()
    print("GET", url)
    req = urllib.request.Request(url, headers={"User-Agent": "merry-christmas-tree-build"})
    with urllib.request.urlopen(req, timeout=180) as r:
        return r.read()


def main():
    os.makedirs(os.path.join(DEST, "wasm"), exist_ok=True)
    data = fetch(NPM_TGZ, "MEDIAPIPE_TGZ")
    with tarfile.open(fileobj=io.BytesIO(data), mode="r:gz") as tf:
        for src, dst in MEMBERS.items():
            out = os.path.join(DEST, dst)
            os.makedirs(os.path.dirname(out), exist_ok=True)
            with open(out, "wb") as f:
                f.write(tf.extractfile(tf.getmember(src)).read())
            print("%9d  %s" % (os.path.getsize(out), dst))
    model = fetch(MODEL, "MEDIAPIPE_MODEL")
    out = os.path.join(DEST, "hand_landmarker.task")
    with open(out, "wb") as f:
        f.write(model)
    print("%9d  %s" % (len(model), "hand_landmarker.task"))
    print("done ->", DEST)


if __name__ == "__main__":
    try:
        main()
    except Exception as e:  # noqa: BLE001
        sys.exit("下载失败: %s\n可手动准备 assets/www/mediapipe/ 下的同名文件, 或用 MEDIAPIPE_TGZ / MEDIAPIPE_MODEL 指定本地副本。" % e)
