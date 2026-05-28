"""
build_fsd_iclause.py
====================
Pipeline: MD -> render Mermaid via Kroki.io -> Pandoc -> post-process DOCX

Run:    py build_fsd_iclause.py
Req:    pip install python-docx | pandoc di PATH
"""
import sys, io, os, re, subprocess, base64, zlib, urllib.request
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')

from docx import Document
from docx.shared import Pt, Cm
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
SHOTS_DIR  = os.path.join(SCRIPT_DIR, 'screenshoot')
MD_SRC     = os.path.join(SCRIPT_DIR, 'FSD_iClause_MasterProcessParam_v1.0.md')
MD_TMP     = os.path.join(SCRIPT_DIR, '_tmp_processed.md')
DOCX_OUT   = os.path.join(SCRIPT_DIR, 'FSD_iClause_MasterProcessParam_v1.0.docx')

# Cari reference.docx untuk styling
REF_DOCX = next((p for p in [
    os.path.join(SCRIPT_DIR, 'reference.docx'),
    os.path.join(os.path.dirname(SCRIPT_DIR), 'reference.docx'),
] if os.path.exists(p)), None)

# Style constants
HEADER_BG      = 'D9EAD3'
BORDER_COLOR   = '000000'
FONT_NAME      = 'Calibri'
FONT_SIZE_BODY = 11
FONT_SIZE_TABLE= 9


# --- STEP 1: Render Mermaid ---
def render_kroki(mermaid_code, output_path, label):
    try:
        compressed = zlib.compress(mermaid_code.strip().encode('utf-8'), 9)
        b64 = base64.urlsafe_b64encode(compressed).decode('ascii')
        url = f'https://kroki.io/mermaid/png/{b64}'
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=45) as resp:
            data = resp.read()
        with open(output_path, 'wb') as f:
            f.write(data)
        print(f'   [{label}] OK ({len(data):,} bytes)')
        return True
    except Exception as e:
        print(f'   [{label}] GAGAL: {e}')
        return False


def step1_preprocess():
    print('STEP 1: Preprocessing Mermaid diagrams...')
    with open(MD_SRC, 'r', encoding='utf-8') as f:
        text = f.read()
    counter = [0]

    def replace(m):
        code = m.group(1).strip()
        counter[0] += 1
        i = counter[0]
        if 'erDiagram' in code:
            png = os.path.join(SHOTS_DIR, 'erd.png')
            cap = 'ERD Diagram'
            lbl = 'ERD'
        elif 'graph TB' in code or 'graph LR' in code:
            png = os.path.join(SHOTS_DIR, f'arch_diagram_{i}.png')
            cap = f'Architecture Diagram'
            lbl = f'Arch-{i}'
        else:
            png = os.path.join(SHOTS_DIR, f'flow_diagram_{i}.png')
            cap = f'Flow Diagram {i}'
            lbl = f'Flow-{i}'
        ok = render_kroki(code, png, lbl)
        rel = os.path.relpath(png, SCRIPT_DIR).replace('\\', '/')
        return f'\n![{cap}]({rel})\n' if ok else f'\n> *[{cap} gagal di-render]*\n'

    text = re.sub(r'```mermaid\s*\n(.*?)```', replace, text, flags=re.DOTALL)
    with open(MD_TMP, 'w', encoding='utf-8') as f:
        f.write(text)
    print(f'   Processed {counter[0]} diagram(s).')


# --- STEP 2: Pandoc ---
def step2_pandoc():
    print('STEP 2: Converting MD to DOCX via Pandoc...')
    cmd = ['pandoc', MD_TMP, '-o', DOCX_OUT,
           '--from=markdown+pipe_tables',
           f'--resource-path={SCRIPT_DIR};{SHOTS_DIR}',
           '--toc', '--toc-depth=3']
    if REF_DOCX:
        cmd += [f'--reference-doc={REF_DOCX}']
    result = subprocess.run(cmd, capture_output=True, text=True, cwd=SCRIPT_DIR)
    if result.returncode != 0:
        raise RuntimeError(f'Pandoc gagal: {result.stderr[:500]}')
    print(f'   DOCX created: {DOCX_OUT}')


# --- STEP 3: Post-process ---
def step3_postprocess():
    print('STEP 3: Post-processing DOCX...')
    doc = Document(DOCX_OUT)
    # Font global
    try:
        doc.styles['Normal'].font.name = FONT_NAME
        doc.styles['Normal'].font.size = Pt(FONT_SIZE_BODY)
    except:
        pass
    # Table styling
    border = {"sz": "8", "val": "single", "color": BORDER_COLOR}
    for table in doc.tables:
        try:
            table.style = 'Table Grid'
        except:
            pass
        for ri, row in enumerate(table.rows):
            for cell in row.cells:
                # Border
                tc = cell._tc.get_or_add_tcPr()
                borders = OxmlElement('w:tcBorders')
                for edge in ('top', 'bottom', 'start', 'end'):
                    el = OxmlElement(f'w:{edge}')
                    for k, v in border.items():
                        el.set(qn(f'w:{k}'), v)
                    borders.append(el)
                tc.append(borders)
                # Header background
                if ri == 0:
                    shd = OxmlElement('w:shd')
                    shd.set(qn('w:val'), 'clear')
                    shd.set(qn('w:fill'), HEADER_BG)
                    tc.append(shd)
    # Image scaling (max 15cm)
    MAX = Cm(15).emu
    for para in doc.paragraphs:
        for run in para.runs:
            for d in run._r.findall(
                './/{http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing}inline'
            ):
                ext = d.find(
                    '{http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing}extent'
                )
                if ext is not None and int(ext.get('cx', 0)) > MAX:
                    ratio = MAX / int(ext.get('cx'))
                    ext.set('cx', str(MAX))
                    ext.set('cy', str(int(int(ext.get('cy', 0)) * ratio)))
    doc.save(DOCX_OUT)
    print('   Post-processing complete.')


if __name__ == '__main__':
    print('=' * 60)
    print('BUILD FSD: i-Clause + Master Process Parameter')
    print('=' * 60)
    step1_preprocess()
    step2_pandoc()
    step3_postprocess()
    # Cleanup temp file
    if os.path.exists(MD_TMP):
        os.remove(MD_TMP)
    print(f'\nSELESAI: {DOCX_OUT}')
    print(f'Size: {os.path.getsize(DOCX_OUT):,} bytes')
