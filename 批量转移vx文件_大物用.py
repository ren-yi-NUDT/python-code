"""
将微信桌面端某个群里保存下来的文件批量复制到指定目录。

用法：
1. 先在微信客户端中打开目标群，把需要的文件都点击“保存”到本地，
   这样微信会把文件放到默认的文件缓存目录。
2. 填好下面的配置并运行脚本。脚本会按文件名关键词过滤并复制。

说明：
- Windows 上默认的微信文件目录类似：
  %APPDATA%/Tencent/WeChat Files/<你的wxid>/FileStorage/File/<YYYY-MM>/
- 微信不会直接暴露“群名称”目录，这里采用“文件名包含关键词”来过滤。
- 如果不想过滤，留空 KEYWORD 即可（会复制所有已保存的文件）。
"""

from __future__ import annotations

import os
import shutil
from datetime import datetime, timedelta
from pathlib import Path
from typing import Iterable, List

# ========== 配置区域 ==========
# 目标复制目录，请改成你希望汇总文件到的路径
TARGET_DIR = Path(r"C:\Users\Lenovo\Desktop\dawu")

# 文件名关键词，用于筛选出指定群保存的文件（大小写不敏感）
# 例如你保存文件时会看到文件名里有群名或特定前缀，可在此填入。
# 留空字符串则不过滤，复制所有文件。
KEYWORD = ""

# 只复制最近 N 天保存的文件，设为 0 表示不过滤时间
ONLY_LAST_N_DAYS = 30

# 你的微信 wxid，如果留空则尝试自动选取最新修改的 wxid 目录
WXID = ""
# =============================


def find_wechat_root() -> Path:
    appdata = Path(os.environ.get("APPDATA", "")).expanduser()
    root = appdata / "Tencent" / "WeChat Files"
    if not root.exists():
        raise FileNotFoundError(f"未找到微信文件目录：{root}")
    return root


def pick_wxid(root: Path) -> Path:
    global WXID
    if WXID:
        path = root / WXID
        if path.exists():
            return path
        raise FileNotFoundError(f"指定的 wxid 目录不存在：{path}")

    # 自动选择最近修改的 wxid 目录
    candidates = sorted(
        (p for p in root.iterdir() if p.is_dir() and p.name.lower().startswith("wxid")),
        key=lambda p: p.stat().st_mtime,
        reverse=True,
    )
    if not candidates:  
        raise FileNotFoundError("未找到任何 wxid 目录，请手动填写 WXID")
    WXID = candidates[0].name
    print(f"自动选择 wxid: {WXID}")
    return candidates[0]


def iter_wechat_files(wxid_path: Path) -> Iterable[Path]:
    file_root = wxid_path / "FileStorage" / "File"
    if not file_root.exists():
        raise FileNotFoundError(f"未找到文件缓存目录：{file_root}")

    # 遍历所有月份子目录
    for month_dir in sorted(file_root.iterdir(), reverse=True):
        if not month_dir.is_dir():
            continue
        for f in month_dir.iterdir():
            if f.is_file():
                yield f


def filter_files(files: Iterable[Path]) -> List[Path]:
    keyword = KEYWORD.lower().strip()
    days = ONLY_LAST_N_DAYS
    cutoff = None
    if days and days > 0:
        cutoff = datetime.now() - timedelta(days=days)

    result = []
    for f in files:
        if keyword and keyword not in f.name.lower():
            continue
        if cutoff and datetime.fromtimestamp(f.stat().st_mtime) < cutoff:
            continue
        result.append(f)
    return result


def copy_files(files: List[Path], target: Path) -> None:
    target.mkdir(parents=True, exist_ok=True)
    for src in files:
        dst = target / src.name
        # 避免重名覆盖，在存在时追加序号
        if dst.exists():
            stem = dst.stem
            suffix = dst.suffix
            i = 1
            while True:
                candidate = target / f"{stem}({i}){suffix}"
                if not candidate.exists():
                    dst = candidate
                    break
                i += 1
        shutil.copy2(src, dst)
        print(f"已复制: {src} -> {dst}")


def main():
    root = find_wechat_root()
    wxid_path = pick_wxid(root)
    files = list(iter_wechat_files(wxid_path))
    files = filter_files(files)

    if not files:
        print("未找到符合条件的文件。请确认已在微信中保存文件，或调整 KEYWORD/ONLY_LAST_N_DAYS。")
        return

    copy_files(files, TARGET_DIR)
    print(f"完成，共复制 {len(files)} 个文件到 {TARGET_DIR}")


if __name__ == "__main__":
    main()

