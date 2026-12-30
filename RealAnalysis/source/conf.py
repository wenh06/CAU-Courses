# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

import os
import re
import shutil
import sys
from pathlib import Path
from typing import Any, Dict

import pydata_sphinx_theme  # noqa: F401
import requests
import sphinx_book_theme
import sphinx_rtd_theme
import sphinx_theme
from docutils import nodes
from sphinx.application import Sphinx

# -- Project information -----------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information

project = "CAU-RealAnalysis"
copyright = "2023, WEN Hao"
author = "WEN Hao"

# -- General configuration ---------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration

# Add any Sphinx extension module names here, as strings. They can be
# extensions coming with Sphinx (named 'sphinx.ext.*') or your custom
# ones.

extensions = [
    "sphinx.ext.autodoc",
    "sphinx.ext.napoleon",
    "sphinx.ext.autosummary",
    "sphinx.ext.viewcode",
    "sphinx.ext.intersphinx",
    "sphinx.ext.mathjax",
    "sphinx_copybutton",
    "sphinx_design",
    "nbsphinx",
    # 'sphinx.ext.autosectionlabel',
    "sphinx_multiversion",
    "sphinx_favicon",
    "sphinx_emoji_favicon",
    # "sphinx_toolbox.collapse",  # replaced by dropdown of sphinx_design
    # "numpydoc",
    "sphinxcontrib.tikz",
    # "sphinxcontrib.pseudocode",
    # "sphinxcontrib.bibtex",
    "sphinxcontrib.proof",
]

# bibtex_bibfiles = ["references.bib"]
# bibtex_bibliography_header = ".. rubric:: 参考文献"
# bibtex_footbibliography_header = bibtex_bibliography_header

# intersphinx_mapping = {
#     "python": ("https://docs.python.org/3", None),
#     "numpy": ("https://numpy.org/doc/stable/", None),
# }

proof_theorem_types = {
    "theorem": "定理",
    "conjecture": "猜想",
    "corollary": "推论",
    "definition": "定义",
    "example": "例",
    "lemma": "引理",
    "observation": "观察",
    "proof": "证明",
    "property": "性质",
    "remark": "注记",
    "solution": "解",
}

templates_path = ["_templates"]
exclude_patterns = []

language = "zh"

# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

_theme_name = "sphinx_book_theme"  # "pydata_sphinx_theme", "stanford_theme", etc.

if _theme_name == "stanford_theme":
    html_theme = "stanford_theme"
    html_theme_path = [sphinx_theme.get_html_theme_path("stanford-theme")]
    html_theme_options = {
        "collapse_navigation": False,
        "display_version": True,
    }
elif _theme_name == "sphinx_rtd_theme":
    html_theme = "sphinx_rtd_theme"
    html_theme_path = [sphinx_rtd_theme.get_html_theme_path()]
    html_theme_options = {
        "collapse_navigation": False,
        "display_version": True,
    }
elif _theme_name == "sphinx_book_theme":
    html_theme = "sphinx_book_theme"
    html_theme_path = [sphinx_book_theme.get_html_theme_path()]
    html_theme_options = {
        # "repository_url": "https://github.com/wenh06/CAU-Courses",
        # "use_repository_button": True,
        # "use_issues_button": True,
        # "use_edit_page_button": True,
        "use_download_button": True,
        "use_fullscreen_button": True,
        "path_to_docs": "RealAnalysis/source",
        "repository_branch": "master",
    }
elif _theme_name == "pydata_sphinx_theme":
    html_theme = "pydata_sphinx_theme"
    # html_theme_path = [pydata_sphinx_theme.get_html_theme_path()]
    html_theme_options = {
        "collapse_navigation": False,
        "navigation_with_keys": True,  # https://github.com/pydata/pydata-sphinx-theme/issues/1492
        # "display_version": True,
    }
else:  # builtin themes: alabaster, etc.
    html_theme = _theme_name

html_context = {
    "use_edit_page_button": True,
    "display_github": True,  # Integrate GitHub
    "github_user": "wenh06",  # Username
    "github_repo": "CAU-Courses",  # Repo name
    "github_version": "master",  # Version
    "conf_py_path": "RealAnalysis/source/",  # Path in the checkout to the docs root
    "doc_path": "RealAnalysis/source/",
}

html_static_path = ["_static"]
html_title = "CAU Real Analysis"

# favicons = [
#     {"href": "favicon.png"},  # => use `_static/favicon.png`
# ]
emoji_favicon = ":livres:"

master_doc = "index"


_mathjax_file = "tex-chtml-full.js"


def _get_mathjax_latest_version() -> str:
    """Get the latest mathjax version.

    Returns
    -------
    str
        The latest mathjax version.

    """
    defalut_mathjax_latest_version = "3.2.2"
    url = f"https://unpkg.com/mathjax@latest/es5/{_mathjax_file}"
    try:
        r = requests.get(url, timeout=3)
        if r.status_code == 200:
            # search for the version number in r.url
            # which will be redirected to the latest version with version number
            # e.g. https://unpkg.com/mathjax@3.2.2/es5/tex-chtml-full.js
            return re.search("mathjax@([\\w\\.\\-]+)", r.url).group(1)  # type: ignore
        else:
            return defalut_mathjax_latest_version
    except Exception:
        return defalut_mathjax_latest_version


mathjax_path = f"https://cdnjs.cloudflare.com/ajax/libs/mathjax/{_get_mathjax_latest_version()}/es5/{_mathjax_file}"
# mathjax_path = f"https://cdn.bootcdn.net/ajax/libs/mathjax/{_get_mathjax_latest_version()}/es5/{_mathjax_file}"


numfig = False

linkcheck_ignore = [
    r"https://doi.org/*",  # 418 Client Error
]


# -- Options for TikZ -------------------------------------------------
tikz_extra_packages = "[slantfont,boldfont]xeCJK, amsfonts, amssymb, amssymb, mathrsfs, pifont, relsize"
tikz_tikzlibraries = "calc, cd, positioning, shapes, arrows.meta"


# -------------------------------------------------


def pdfembed_html(pdfembed_specs):
    src = pdfembed_specs.get("src", "")
    width = pdfembed_specs.get("width", "100%")
    height = pdfembed_specs.get("height", "800px")
    align = pdfembed_specs.get("align", "center")

    if height.isdigit():
        height += "px"

    pdf_path = src
    if "_static/" in src:
        path_after_static = src.split("_static/")[1]
        pdf_path = f"../../{path_after_static}"
    viewer_url = "../_static/pdfjs/web/viewer.html"
    iframe_src = f"{viewer_url}?file={pdf_path}"

    html_code = f"""
    <iframe
        src="{iframe_src}"
        style="width: {width}; height: {height}; border: 1px solid #ccc; margin: 0 auto; display: block;"
        frameborder="0"
        allowfullscreen>
    </iframe>
    """

    if align:
        html_code = f'<div style="text-align: {align};">{html_code}</div>'

    return html_code


def pdfembed_role(typ, rawtext, text, lineno, inliner, options={}, content=[]):
    text = text.replace(" ", "")
    pdfembed_specs = {}
    for component in text.split(","):
        parts = component.split(":", 1)
        if len(parts) == 2:
            pdfembed_specs[parts[0]] = parts[1]

    node = nodes.raw("", pdfembed_html(pdfembed_specs), format="html")
    return [node], []


# -------------------------------------------------


def html_page_context(
    app: Sphinx,
    pagename: str,
    templatename: str,
    context: Dict[str, Any],
    doctree: nodes.document,
) -> None:
    """Update the html page context by adding tikzjax related parameters.

    Parameters
    ----------
    app : Sphinx
        The Sphinx application.
    pagename : str
        The name of the page.
    templatename : str
        The name of the template.
    context : Dict[str, Any]
        The context of the html page.
    doctree : nodes.document
        The document tree.

    Returns
    -------
    None
        The context is updated in-place.

    """
    if "metatags" not in context:
        context["metatags"] = ""
    context["metatags"] += """<link rel="stylesheet" type="text/css" href="https://tikzjax.com/v1/fonts.css">"""
    context["metatags"] += """<script src="https://tikzjax.com/v1/tikzjax.js"></script>"""


html_js_files = ["js/proof.js"]


# -- Options for final exam PDFs ---------------------------------------------
# 期末试卷 PDF 为构建产物: 从 LaTeX 源码仓库 (MathExams-Release) 编译, 不入 git.
# cau-exam 的 answer 开关生成 纯试卷(paper) / 带解答(solution) 两个变体, 编译结果
# 带内容哈希缓存 (cache_dir 在 RealAnalysis/data/ 下, 已被 gitignore). 参见
# scripts/build_exams.py. 新增考试: MathExams-Release 加 tex 后, 在 exams 里加一项.

math_exams_source_dir = os.environ.get("MATH_EXAMS_DIR", "/home/wenh06/Jupyter/wenhao/overleaf/MathExams-Release")

exam_builds = {
    "source_dir": math_exams_source_dir,
    "out_dir": "_static/final_exams",  # 相对 source/ 目录
    "cache_dir": "../data/exams_build",  # 相对 source/ 目录
    # tex 相对路径 -> {变体: 输出文件名}; 输出名与 rst 中 pdfembed 引用保持一致
    "exams": {
        "content/实变函数/2023-秋-期末.tex": {
            "paper": "实变函数2023-2024学年秋季学期（文豪-CAU-数学21).pdf",
        },
        "content/实变函数/2024-秋-期末.tex": {
            "paper": "实变函数2024-2025学年秋季学期（文豪-CAU-数学22）试卷.pdf",
            "solution": "实变函数2024-2025学年秋季学期（文豪-CAU-数学22）试卷解答.pdf",
        },
        "content/实变函数/2025-秋-期末.tex": {
            "paper": "实变函数2025-2026学年秋季学期试卷.pdf",
            "solution": "实变函数2025-2026学年秋季学期试卷解答.pdf",
        },
        "content/实变函数/2026-秋-期末.tex": {
            "paper": "实变函数2026-2027学年秋季学期试卷.pdf",
            "solution": "实变函数2026-2027学年秋季学期试卷解答.pdf",
        },
    },
}


def build_final_exams(app):
    """Compile exam PDFs from MathExams-Release sources (runs on builder-inited)."""
    source_dir = Path(exam_builds["source_dir"])
    if not source_dir.is_dir() or shutil.which("xelatex") is None:
        print(f"[exam] skipped: MathExams-Release or xelatex not available ({source_dir})")
        return

    sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent / "scripts"))
    from build_exams import build_exams

    source_root = Path(__file__).resolve().parent
    build_exams(
        source_dir=exam_builds["source_dir"],
        out_dir=str(source_root / exam_builds["out_dir"]),
        cache_dir=str(source_root / exam_builds["cache_dir"]),
        exams=exam_builds["exams"],
    )


def setup(app):
    app.add_css_file("css/custom.css")
    app.add_css_file("css/proof.css")
    app.add_role("pdfembed", pdfembed_role)
    app.add_js_file("js/render_pdf.js", **{"type": "module"})
    app.connect("html-page-context", html_page_context)
    app.connect("builder-inited", build_final_exams)
