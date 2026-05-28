"""
build_fsd_cms.py
================
Pipeline untuk membangun FSD CMS SRMS (News & Article + Project)
dalam 1 file DOCX gabungan.

Menggunakan kroki.io untuk merender diagram Mermaid menjadi PNG,
lalu Pandoc untuk konversi MD -> DOCX, dan python-docx untuk post-processing.

Run:
    py build_fsd_cms.py

Requirements:
    pip install python-docx
    pandoc (https://pandoc.org/installing.html) harus tersedia di PATH
"""
import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')

import base64
import os
import re
import subprocess
import urllib.request
import urllib.error
import zlib

from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

# ──────────────────────────────────────────────────
# PATHS
# ──────────────────────────────────────────────────
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
SHOTS_DIR = os.path.join(SCRIPT_DIR, 'screenshoot')
os.makedirs(SHOTS_DIR, exist_ok=True)

# Source markdown (combined)
MD_SRC = os.path.join(SCRIPT_DIR, 'FSD_CMS_SRMS_v1.0.md')
MD_TMP = os.path.join(SCRIPT_DIR, '_tmp_fsd_cms_processed.md')
DOCX_OUT = os.path.join(SCRIPT_DIR, 'FSD_CMS_SRMS_v1.0.docx')

# Reference DOCX untuk styling
REF_DOCX_CANDIDATES = [
    os.path.join(SCRIPT_DIR, 'reference.docx'),
    os.path.join(os.path.dirname(SCRIPT_DIR), 'ItemSpec', 'reference.docx'),
    os.path.join(os.path.dirname(SCRIPT_DIR), 'reference.docx'),
]
REF_DOCX = next((p for p in REF_DOCX_CANDIDATES if os.path.exists(p)), None)

# ──────────────────────────────────────────────────
# STYLE CONSTANTS
# ──────────────────────────────────────────────────
HEADER_BG = 'D9EAD3'
BORDER_COLOR = '000000'
FONT_NAME = 'Calibri'
FONT_SIZE_BODY = 11
FONT_SIZE_TABLE = 9


# ──────────────────────────────────────────────────
# MERMAID RENDERING via Kroki.io
# ──────────────────────────────────────────────────

def render_kroki(mermaid_code: str, output_path: str, label: str) -> bool:
    """Render Mermaid code to PNG via Kroki.io API."""
    try:
        compressed = zlib.compress(mermaid_code.strip().encode('utf-8'), 9)
        b64 = base64.urlsafe_b64encode(compressed).decode('ascii')
        url = f'https://kroki.io/mermaid/png/{b64}'
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=45) as resp:
            data = resp.read()
        with open(output_path, 'wb') as f:
            f.write(data)
        print(f'   [{label}] [OK] {len(data):,} bytes -> {os.path.basename(output_path)}')
        return True
    except Exception as e:
        print(f'   [{label}] [X] Kroki gagal: {e}')
        return False


def render_kroki_plantuml(plantuml_code: str, output_path: str, label: str) -> bool:
    """Render PlantUML code to PNG via Kroki.io API."""
    try:
        compressed = zlib.compress(plantuml_code.strip().encode('utf-8'), 9)
        b64 = base64.urlsafe_b64encode(compressed).decode('ascii')
        url = f'https://kroki.io/plantuml/png/{b64}'
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=45) as resp:
            data = resp.read()
        with open(output_path, 'wb') as f:
            f.write(data)
        print(f'   [{label}] [OK] {len(data):,} bytes -> {os.path.basename(output_path)}')
        return True
    except Exception as e:
        print(f'   [{label}] [X] Kroki PlantUML gagal: {e}')
        return False


# ──────────────────────────────────────────────────
# PREPROCESS MARKDOWN
# ──────────────────────────────────────────────────

def _rel(path: str) -> str:
    return os.path.relpath(path, SCRIPT_DIR).replace('\\', '/')


def step1_preprocess_markdown():
    """Preprocess markdown: render mermaid blocks to PNG."""
    print('\n[STEP 1] Pre-processing Markdown & Render Mermaid...')
    with open(MD_SRC, 'r', encoding='utf-8') as f:
        text = f.read()

    counter = [0]

    def replace_mermaid(m):
        code = m.group(1).strip()
        counter[0] += 1
        i = counter[0]

        # Determine label and filename
        if 'erDiagram' in code:
            png_path = os.path.join(SHOTS_DIR, 'cms_erd.png')
            caption = 'ERD – Entity Relationship Diagram CMS SRMS'
            label = 'ERD'
        elif 'EDITOR' in code or 'Content Editor' in code:
            png_path = os.path.join(SHOTS_DIR, 'flow_news_article.png')
            caption = 'Business Flow Diagram – News & Article'
            label = 'Flow-NewsArticle'
        elif 'ADMIN' in code or 'Project Manager' in code:
            png_path = os.path.join(SHOTS_DIR, 'flow_project.png')
            caption = 'Business Flow Diagram – Project'
            label = 'Flow-Project'
        elif 'Summernote' in code and 'Content Type' in code:
            png_path = os.path.join(SHOTS_DIR, 'flow_create_news_article.png')
            caption = 'Flow Diagram – Create/Edit News & Article'
            label = 'Flow-Create-NA'
        elif 'Summernote' in code and 'Client' in code:
            png_path = os.path.join(SHOTS_DIR, 'flow_create_project.png')
            caption = 'Flow Diagram – Create/Edit Project'
            label = 'Flow-Create-Project'
        else:
            png_path = os.path.join(SHOTS_DIR, f'diagram_{i}.png')
            caption = f'Diagram {i}'
            label = f'Diagram-{i}'

        success = render_kroki(code, png_path, label)

        if success and os.path.exists(png_path):
            return f'\n![{caption}]({_rel(png_path)})\n'
        else:
            return f'\n> *[{caption} – diagram tidak dapat di-render]*\n'

    text = re.sub(r'```mermaid\s*\n(.*?)```', replace_mermaid, text, flags=re.DOTALL)

    # Also handle PlantUML blocks
    puml_counter = [0]

    def replace_plantuml(m):
        code = m.group(1).strip()
        puml_counter[0] += 1
        i = puml_counter[0]

        if 'left to right direction' in code or 'Laravel 11' in code:
            png_path = os.path.join(SHOTS_DIR, 'architecture_app.png')
            caption = 'Arsitektur Aplikasi – CMS SRMS'
            label = 'Architecture-App'
        elif 'News' in code or 'Article' in code:
            png_path = os.path.join(SHOTS_DIR, 'swimlane_news_article.png')
            caption = 'Swimlane Flow – News & Article Process'
            label = 'Swimlane-NA'
        elif 'Project Manager' in code or ('Project' in code and 'Planned' in code):
            png_path = os.path.join(SHOTS_DIR, 'swimlane_project.png')
            caption = 'Swimlane Flow – Project Process'
            label = 'Swimlane-Project'
        else:
            png_path = os.path.join(SHOTS_DIR, f'plantuml_{i}.png')
            caption = f'PlantUML Diagram {i}'
            label = f'PlantUML-{i}'

        success = render_kroki_plantuml(code, png_path, label)

        if success and os.path.exists(png_path):
            return f'\n![{caption}]({_rel(png_path)})\n'
        else:
            return f'\n> *[{caption} – diagram tidak dapat di-render]*\n'

    text = re.sub(r'```plantuml\s*\n(.*?)```', replace_plantuml, text, flags=re.DOTALL)

    with open(MD_TMP, 'w', encoding='utf-8') as f:
        f.write(text)
    print(f'   [OK] Preprocessed -> {os.path.basename(MD_TMP)}')


# ──────────────────────────────────────────────────
# RUN PANDOC (MD -> DOCX)
# ──────────────────────────────────────────────────

def step2_run_pandoc():
    """Convert preprocessed markdown to DOCX using Pandoc."""
    print('\n[STEP 2] Menjalankan Pandoc (MD -> DOCX)...')

    cmd = [
        'pandoc', MD_TMP,
        '-o', DOCX_OUT,
        '--from=markdown+pipe_tables',
        f'--resource-path={SCRIPT_DIR};{SHOTS_DIR}',
        '--toc',
        '--toc-depth=3',
    ]

    if REF_DOCX:
        cmd += [f'--reference-doc={REF_DOCX}']
        print(f'   Menggunakan reference.docx: {REF_DOCX}')
    else:
        print('   [WARN] reference.docx tidak ditemukan.')

    result = subprocess.run(cmd, capture_output=True, text=True, cwd=SCRIPT_DIR)
    if result.returncode != 0:
        print('   Pandoc GAGAL!\n', result.stderr[:800])
        raise RuntimeError('pandoc execution error')
    print(f'   [OK] DOCX berhasil: {os.path.basename(DOCX_OUT)}')


# ──────────────────────────────────────────────────
# POST-PROCESS DOCX
# ──────────────────────────────────────────────────

def set_cell_border(cell, **kwargs):
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    tcBorders = tcPr.find(qn('w:tcBorders'))
    if tcBorders is None:
        tcBorders = OxmlElement('w:tcBorders')
        tcPr.append(tcBorders)
    for edge in ('start', 'top', 'end', 'bottom', 'insideH', 'insideV'):
        if edge in kwargs:
            tag = f'w:{edge}'
            element = tcBorders.find(qn(tag))
            if element is None:
                element = OxmlElement(tag)
                tcBorders.append(element)
            for k, v in kwargs[edge].items():
                element.set(qn(f'w:{k}'), str(v))


def set_cell_bg(cell, color: str):
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), color)
    tcPr = cell._tc.get_or_add_tcPr()
    existing = tcPr.find(qn('w:shd'))
    if existing is not None:
        tcPr.remove(existing)
    tcPr.append(shd)


def apply_font(run, size_pt: int, bold=None):
    run.font.name = FONT_NAME
    run.font.size = Pt(size_pt)
    rPr = run._r.get_or_add_rPr()
    el = rPr.find(qn('w:rFonts'))
    if el is None:
        el = OxmlElement('w:rFonts')
        rPr.insert(0, el)
    el.set(qn('w:ascii'), FONT_NAME)
    el.set(qn('w:hAnsi'), FONT_NAME)
    el.set(qn('w:cs'), FONT_NAME)
    if bold is not None:
        run.bold = bold


def step3_postprocess_docx():
    """Post-process DOCX: apply fonts, table borders, image scaling."""
    print('\n[STEP 3] Post-processing DOCX...')
    doc = Document(DOCX_OUT)

    # Global font style
    try:
        doc.styles['Normal'].font.name = FONT_NAME
        doc.styles['Normal'].font.size = Pt(FONT_SIZE_BODY)
    except Exception:
        pass

    # Apply font to all paragraphs
    for para in doc.paragraphs:
        for run in para.runs:
            apply_font(run, FONT_SIZE_BODY)

    border_spec = {"sz": "8", "val": "single", "color": BORDER_COLOR}
    bdr_all = dict(
        top=border_spec, bottom=border_spec,
        start=border_spec, end=border_spec,
        insideH=border_spec, insideV=border_spec
    )

    # Style all tables
    for table in doc.tables:
        try:
            table.style = 'Table Grid'
        except Exception:
            pass

        for row_idx, row in enumerate(table.rows):
            is_header = (row_idx == 0)
            for cell in row.cells:
                set_cell_border(cell, **bdr_all)
                if is_header:
                    set_cell_bg(cell, HEADER_BG)
                for para in cell.paragraphs:
                    for run in para.runs:
                        apply_font(run, FONT_SIZE_TABLE, bold=True if is_header else None)

    # Scale images to max 15 cm width
    MAX_WIDTH = Cm(15)
    for para in doc.paragraphs:
        for run in para.runs:
            drawings = run._r.findall(
                './/{http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing}inline'
            )
            for drawing in drawings:
                extent = drawing.find(
                    '{http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing}extent'
                )
                if extent is not None:
                    cx = int(extent.get('cx', 0))
                    if cx > MAX_WIDTH.emu:
                        ratio = MAX_WIDTH.emu / cx
                        cy = int(int(extent.get('cy', 0)) * ratio)
                        extent.set('cx', str(MAX_WIDTH.emu))
                        extent.set('cy', str(cy))

    doc.save(DOCX_OUT)
    print(f'   [OK] DOCX final tersimpan: {os.path.basename(DOCX_OUT)}')


# ──────────────────────────────────────────────────
# MAIN
# ──────────────────────────────────────────────────

if __name__ == '__main__':
    print('=' * 65)
    print('  BUILD FSD: CMS SRMS – News & Article + Project (Combined)')
    print('  Sistem: CMS SRMS (Company Profile Content Management)')
    print('=' * 65)

    if not os.path.exists(MD_SRC):
        print(f'\n  ERROR: Source MD tidak ditemukan: {MD_SRC}')
        exit(1)

    step1_preprocess_markdown()
    step2_run_pandoc()
    step3_postprocess_docx()

    # Cleanup temp file
    if os.path.exists(MD_TMP):
        os.remove(MD_TMP)
        print(f'\n   [OK] Temp file dihapus: {os.path.basename(MD_TMP)}')

    print('\n' + '=' * 65)
    print(f'  SELESAI: {DOCX_OUT}')
    print('=' * 65)
