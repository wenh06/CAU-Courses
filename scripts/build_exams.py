"""
Build exam PDFs from LaTeX sources as Sphinx build artifacts.

试卷 PDF 不再入 git，而是在站点构建时从 LaTeX 源码仓库 (MathExams-Release)
按需编译：cau-exam.sty 的 ``answer`` 开关驱动两个变体 -- paper (answer=false,
纯试卷) 与 solution (answer=true, 带解答)。以源文件内容的 sha256 为缓存键，
未变化的试卷跳过编译，直接复用缓存中的 PDF。

Notes:
    - 编译以 MathExams-Release 为工作目录 (cau-exam.sty 用 ``Path=fonts/``
      相对路径加载字体)，产物经 ``-output-directory`` 指到缓存目录。
    - wrapper 由本脚本生成，与 MathExams-Release/main.tex 保持一致，仅改写
      ``answer`` 开关；若 main.tex 的选项调整，需同步修改 ``WRAPPER_TEMPLATE``。
    - 单遍 xelatex，与 MathExams-Release/compile.py 的行为一致。

Usage:

    ```python
    # 在 Sphinx 构建中调用 (见 RealAnalysis/source/conf.py)
    build_exams(source_dir=..., out_dir=..., cache_dir=..., exams={...})
    ```

    exams 形如 ``{tex相对路径: {"paper": 输出文件名, "solution": 输出文件名}}``，
    只编译映射中列出的变体，输出名保持原样 (即 site 中 rst 引用的文件名)。

    ```bash
    # 独立调试：自动发现某课程的全部试卷，两个变体都编译
    python scripts/build_exams.py --source-dir ~/overleaf/MathExams-Release \\
        --out-dir RealAnalysis/source/_static/final_exams \\
        --cache-dir RealAnalysis/data/exams_build --course 实变函数 [--force]
    ```

"""

import argparse
import hashlib
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Dict

# 变体 -> cau-exam 的 answer 开关取值
VARIANTS: Dict[str, bool] = {
    "paper": False,  # 纯试卷
    "solution": True,  # 带解答
}

# 编译入口 wrapper (占位符 @ANSWER@ / @TEX@ 由 build_exams 填写)
WRAPPER_TEMPLATE = r"""\let\stop\empty
\documentclass[12pt,UTF8]{exam-zh}
\usepackage[answer=@ANSWER@,score=false,imagetitle=false]{cau-exam}
\input{@TEX@}
"""

# 参与缓存键的共享资源 (相对 MathExams-Release 根目录)
SHARED_RESOURCE_DIRS = ("fonts", "figures", "tables")

LOG_TAIL_LINES = 30


class ExamBuildError(RuntimeError):
    """Raised when xelatex fails to compile an exam."""


def _sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _jobname(tex_rel_path: str, variant: str) -> str:
    """ASCII-safe latex jobname, stable per (exam, variant)."""
    tag = _sha256(tex_rel_path.encode("utf-8"))[:8]
    return f"{variant}-{tag}"


def _source_digest(source_dir: Path, tex_rel_path: str) -> str:
    """
    Content digest of everything the compiled PDF depends on:
    the exam tex, the shared resources (sty/fonts/figures/tables) and
    the wrapper template itself.
    """
    h = hashlib.sha256()

    def _feed(path: Path, rel_name: str) -> None:
        h.update(rel_name.encode("utf-8"))
        h.update(path.read_bytes())

    _feed(source_dir / tex_rel_path, tex_rel_path)
    for sty in sorted(source_dir.glob("*.sty")):
        _feed(sty, sty.name)
    for d in SHARED_RESOURCE_DIRS:
        res_dir = source_dir / d
        if not res_dir.is_dir():
            continue
        for f in sorted(p for p in res_dir.rglob("*") if p.is_file()):
            _feed(f, f"{d}/{f.relative_to(res_dir)}")
    h.update(WRAPPER_TEMPLATE.encode("utf-8"))
    return h.hexdigest()


def _compile_variant(source_dir: Path, work_dir: Path, tex_rel_path: str, variant: str, force: bool) -> Path:
    """
    Compile one (exam, variant); return the cached PDF path.
    Skip compilation (reuse cached PDF) when the source digest is unchanged.
    """
    answer = VARIANTS[variant]
    jobname = _jobname(tex_rel_path, variant)
    work_dir.mkdir(parents=True, exist_ok=True)
    cached_pdf = work_dir / f"{jobname}.pdf"
    hash_file = work_dir / "build.hash"
    digest = _source_digest(source_dir, tex_rel_path)

    if not force and cached_pdf.exists() and hash_file.exists() and hash_file.read_text(encoding="utf-8").strip() == digest:
        return cached_pdf

    wrapper = work_dir / f"{jobname}.tex"
    wrapper.write_text(
        WRAPPER_TEMPLATE.replace("@ANSWER@", str(answer).lower()).replace("@TEX@", tex_rel_path),
        encoding="utf-8",
    )

    env = os.environ.copy()
    env["TEXINPUTS"] = f"{source_dir}:"  # for \input{content/...}; cwd is already source_dir
    cmd = [
        "xelatex",
        "-interaction=nonstopmode",
        "-halt-on-error",
        f"-output-directory={work_dir}",
        str(wrapper),
    ]
    print(f"[exam] compiling {tex_rel_path} [{variant}] (answer={answer}) ...")
    completed = subprocess.run(cmd, cwd=str(source_dir), env=env, capture_output=True, text=True)
    if completed.returncode != 0 or not cached_pdf.exists():
        log_file = work_dir / f"{jobname}.log"
        tail = ""
        if log_file.exists():
            lines = log_file.read_text(encoding="utf-8", errors="replace").splitlines()
            tail = "\n".join(lines[-LOG_TAIL_LINES:])
        raise ExamBuildError(
            f"xelatex failed for {tex_rel_path} [{variant}] (exit code {completed.returncode}).\n"
            f"--- Last {LOG_TAIL_LINES} lines of {log_file.name} ---\n{tail}"
        )

    hash_file.write_text(digest, encoding="utf-8")
    return cached_pdf


def build_exams(
    source_dir: str,
    out_dir: str,
    cache_dir: str,
    exams: Dict[str, Dict[str, str]],
    force: bool = False,
) -> None:
    """
    Compile the listed exams into ``out_dir`` with content-hash caching.

    Parameters
    ----------
    source_dir : str
        MathExams-Release 仓库根目录。
    out_dir : str
        PDF 输出目录 (站点内 rst 引用的 _static 子目录)。
    cache_dir : str
        编译缓存目录 (gitignore 内)，如 ``RealAnalysis/data/exams_build``。
    exams : dict
        ``{tex相对路径: {变体: 输出文件名}}``，变体为 "paper" / "solution"。
    force : bool
        忽略缓存，强制重新编译。

    Raises
    ------
    ExamBuildError
        编译失败时抛出，附 log 尾部。
    """
    if shutil.which("xelatex") is None:
        raise ExamBuildError("xelatex is not installed or not in PATH.")

    source_dir = Path(source_dir).expanduser().resolve()
    if not source_dir.is_dir():
        raise ExamBuildError(f"LaTeX source repo not found: {source_dir}")

    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    cache_dir = Path(cache_dir)

    for tex_rel_path, outputs in exams.items():
        if not (source_dir / tex_rel_path).is_file():
            raise ExamBuildError(f"Exam tex not found: {source_dir / tex_rel_path}")
        exam_key = Path(tex_rel_path).stem
        for variant, out_name in outputs.items():
            if variant not in VARIANTS:
                raise ExamBuildError(f"Unknown variant {variant!r} for {tex_rel_path}; " f"expected one of {sorted(VARIANTS)}.")
            cached_pdf = _compile_variant(source_dir, cache_dir / exam_key / variant, tex_rel_path, variant, force)
            target = out_dir / out_name
            shutil.copy2(cached_pdf, target)
            print(f"[exam] -> {target} ({target.stat().st_size / 1024:.0f} KB)")

    print("[exam] all exams built.")


# -------------------------------------------------


def _parse_meta(tex_text: str, key: str) -> str:
    match = re.search(rf"\\set{key}\{{([^}}]*)\}}", tex_text)
    return match.group(1) if match else ""


def _discover_exams(source_dir: Path, course: str) -> Dict[str, Dict[str, str]]:
    """
    Auto-discover exams under ``content/<course>/`` and derive output names
    from the \\setcourse / \\setyear / \\setterm metadata of each tex.
    """
    content_dir = source_dir / "content" / course
    exams: Dict[str, Dict[str, str]] = {}
    for tex in sorted(content_dir.glob("*.tex")):
        text = tex.read_text(encoding="utf-8")
        course_name = _parse_meta(text, "course")
        year = re.sub(r"\s*(?:\\textasciitilde|~)\s*", "-", _parse_meta(text, "year"))
        term = _parse_meta(text, "term")
        base = f"{course_name}{year}学年{term}学期"
        exams[str(tex.relative_to(source_dir))] = {
            "paper": f"{base}试卷.pdf",
            "solution": f"{base}试卷解答.pdf",
        }
    return exams


def main(args: argparse.Namespace) -> int:
    source_dir = Path(args.source_dir).expanduser().resolve()
    if not source_dir.is_dir():
        print(f"[ERROR] LaTeX source repo not found: {source_dir}")
        return 1

    if args.course:
        exams = _discover_exams(source_dir, args.course)
        if not exams:
            print(f"[ERROR] No exam tex found under content/{args.course}/")
            return 1
        for tex_rel_path, outputs in exams.items():
            print(f"[exam] discovered {tex_rel_path}: {list(outputs.values())}")
    else:
        print("[ERROR] --course is required in standalone mode.")
        return 1

    build_exams(
        source_dir=str(source_dir),
        out_dir=args.out_dir,
        cache_dir=args.cache_dir,
        exams=exams,
        force=args.force,
    )
    return 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Build exam PDFs from MathExams-Release sources.")
    parser.add_argument("--source-dir", required=True, help="MathExams-Release repo root.")
    parser.add_argument("--out-dir", required=True, help="Directory to put the final PDFs in.")
    parser.add_argument("--cache-dir", required=True, help="Compile cache directory (gitignored).")
    parser.add_argument(
        "--course",
        help="Course name; auto-discover content/<course>/*.tex and build paper + solution variants.",
    )
    parser.add_argument("--force", action="store_true", help="Recompile even if cached PDF is up to date.")
    sys.exit(main(parser.parse_args()))
