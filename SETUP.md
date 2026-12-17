# 在仓库根目录运行

已测 Linux x86_64、Python 3.12、FFmpeg 7.1.5（含 libx264）、Blender 4.3.2。需要 Noto Serif / Sans CJK、DejaVu Sans Mono，字体文件位置见 work/film/draw.py 的 F。审看稿用 /usr/bin/chromium。无需密钥或私有环境变量。

```bash
cd /workspace/codex
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-tools.txt
python -m pip check
sha256sum -c MANIFEST.sha256
python tools/rebuild.py preview 1.87 36.58 45.1 72.17 96.98
```

只做视频和预览可改用 requirements.txt。每次命令会打印独立 build 子目录。预览 JPG 和字幕在其 work/film/out 下。

```bash
python tools/rebuild.py film
python tools/rebuild.py boards
python tools/rebuild.py models
```

film 使用当前 plates 和 raw/scan.jpg 重算声音与 3150 帧，MP4 位于本次 output。boards 重做 PDF。models 输出两个整理版 blend。assets 可重算三维缓存，耗时较长，结果在本次 work/film/plates，核验后才选择性更新源图层。不要直接执行历史绝对路径脚本或一次性 refine.py。

可选下载服务在端口 3000 空闲时执行 python work/delivery/server.py。该脚本绑定所有接口，仅在受控环境中运行。访问 /AI-Design-105s.mp4 可取样片。已运行时不要重复启动。
