#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import argparse
import sys
from pathlib import Path
from typing import List, Tuple

DEFAULT_PATTERNS = [
    "U.S", "USD", "America", "China",
    "USTR", "WTO",
    "Section 232", "Sec. 232", "Section 301", "301", "Phase One",
    "Trump", "Biden", "White House", "Beijing", "Washington",
]

DEFAULT_EXTENSIONS = [".log"]  # 大小写不敏感匹配

def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="递归检查目录中的 .log 文件是否包含敏感关键词（不区分大小写）。"
    )
    parser.add_argument(
        "--directory",
        type=str,
        default="evaluation2/TradeWar/2025_10_03/o3-mini",
        help="待检查的目录路径"
    )
    parser.add_argument(
        "--patterns",
        type=str,
        nargs="*",
        default=DEFAULT_PATTERNS,
        help=f"自定义关键词（默认：{DEFAULT_PATTERNS}）。不区分大小写。"
    )
    parser.add_argument(
        "--extensions",
        type=str,
        nargs="*",
        default=DEFAULT_EXTENSIONS,
        help=f"要检查的文件扩展名（默认：{DEFAULT_EXTENSIONS}），大小写不敏感。"
    )
    parser.add_argument(
        "--encoding",
        type=str,
        default=None,
        help="文件解码编码（默认自动尝试 utf-8、utf-8-sig、gb18030、latin-1）。"
    )
    parser.add_argument(
        "--show-lines",
        action="store_true",
        help="显示命中关键词的行号与行内容片段。"
    )
    return parser.parse_args()

def iter_log_files(root: Path, extensions: List[str]) -> List[Path]:
    ext_set = {e.lower() if e.startswith(".") else f".{e.lower()}" for e in extensions}
    files = []
    for p in root.rglob("*"):
        if p.is_file():
            if p.suffix.lower() in ext_set:
                files.append(p)
    return files

def read_text_with_fallback(p: Path, explicit_encoding: str = None) -> Tuple[str, str]:
    """
    返回 (text, used_encoding)
    """
    tried = []
    if explicit_encoding:
        try:
            return p.read_text(encoding=explicit_encoding, errors="strict"), explicit_encoding
        except Exception as e:
            tried.append((explicit_encoding, str(e)))
    for enc in ["utf-8", "utf-8-sig", "gb18030", "latin-1"]:
        try:
            return p.read_text(encoding=enc, errors="strict"), enc
        except Exception as e:
            tried.append((enc, str(e)))
    # 最后退回到二进制再解 latin-1 确保不中断
    try:
        data = p.read_bytes()
        return data.decode("latin-1", errors="replace"), "latin-1-replace"
    except Exception as e:
        raise RuntimeError(f"无法读取文件 {p}，尝试编码：{tried}，最终错误：{e}")

def find_hits(text: str, patterns: List[str]) -> List[Tuple[str, int, str]]:
    """
    返回命中列表: (pattern, line_number, line_text)
    不区分大小写匹配，简单子串包含即可。
    注意：$ 符号不影响判断，仅按关键词匹配。
    """
    hits = []
    lowered_patterns = []
    has_ustr = False
    has_wto = False

    for p in patterns:
        if p == "USTR":
            has_ustr = True
        elif p == "WTO":
            has_wto = True
        else:
            lowered_patterns.append(p.lower())

    lines = text.splitlines()
    lower_lines = [ln.lower() for ln in lines]

    for idx, (line, lline) in enumerate(zip(lines, lower_lines), start=1):
        # 先检查大小写不敏感的模式
        for pat in lowered_patterns:
            if pat in lline:
                hits.append((pat, idx, line.strip()))
        # 再检查 USTR 严格大小写
        if has_ustr and "USTR" in line:
            # 注意：这里不记录为 'ustr'，而是原样 'USTR'
            hits.append(("USTR", idx, line.strip()))
        if has_wto and "WTO" in line:
            hits.append(("WTO", idx, line.strip()))
    return hits

def main():
    args = parse_args()
    root = Path(args.directory).expanduser().resolve()
    if not root.exists() or not root.is_dir():
        print(f"[错误] 目录不存在或不是目录：{root}", file=sys.stderr)
        sys.exit(2)

    log_files = iter_log_files(root, args.extensions)
    if not log_files:
        print(f"[信息] 未在目录中找到目标扩展名文件：{root}")
        sys.exit(0)

    patterns = args.patterns
    print(f"[开始] 扫描目录：{root}")
    print(f"[信息] 关键词（部分区分大小写）：{patterns}")
    print(f"[信息] 目标扩展名：{args.extensions}")
    print("")

    total = 0
    invalid = 0
    invalid_details = []

    for fp in sorted(log_files):
        total += 1
        try:
            text, used_enc = read_text_with_fallback(fp, args.encoding)
        except Exception as e:
            print(f"[警告] 无法读取文件：{fp}，错误：{e}", file=sys.stderr)
            continue

        hits = find_hits(text, patterns)
        if hits:
            invalid += 1
            invalid_details.append((fp, used_enc, hits))

    # 输出结果
    print("======== 扫描结果 ========")
    print(f"检查文件数：{total}")
    print(f"失效文件数：{invalid}")
    print(f"有效文件数：{total - invalid}")
    print("==========================")

    if invalid_details:
        print("\n失效文件明细：")
        for fp, enc, hits in invalid_details:
            print(f"- 文件：{fp}")
            print(f"  编码：{enc}")
            unique_pats = sorted({h[0] for h in hits})
            print(f"  命中关键词：{unique_pats}")
            if args.show_lines:
                for pat, line_no, line_text in hits:
                    # 仅显示一小段，避免巨长输出
                    snippet = line_text
                    if len(snippet) > 200:
                        snippet = snippet[:200] + " …"
                    print(f"    [行 {line_no}] 命中 '{pat}' -> {snippet}")
            print("")

    # 若存在失效文件，以 1 退出，便于集成到 CI
    sys.exit(1 if invalid > 0 else 0)

if __name__ == "__main__":
    main()