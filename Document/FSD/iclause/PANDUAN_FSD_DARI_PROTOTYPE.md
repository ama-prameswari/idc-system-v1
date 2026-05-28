# PANDUAN PEMBUATAN FSD DARI PROTOTYPE

## Tujuan Dokumen

Dokumen ini adalah **panduan standar** untuk membuat Functional Specification Document (FSD) dari prototype HTML/JS yang sudah ada. Panduan ini dirancang agar AI/LLM manapun dapat menghasilkan FSD dengan kualitas dan format yang konsisten.

---

## 1. OVERVIEW PROSES

### 1.1 Input yang Dibutuhkan

| Input | Keterangan |
|-------|------------|
| Prototype HTML | File-file HTML prototype yang sudah berjalan (Index, Create, Detail) |
| Data Repository JS | File JavaScript yang berisi data model dan CRUD operations |
| Layout JS | File layout/template yang digunakan prototype |
| Company Profile (jika ada) | Halaman publik yang mengkonsumsi data dari CMS |

### 1.2 Output yang Dihasilkan

| Output | Format | Keterangan |
|--------|--------|------------|
| FSD Markdown | `.md` | Source document dalam format Markdown |
| FSD DOCX | `.docx` | Dokumen final hasil build (via Pandoc) |
| Screenshots | `.png` | Tangkapan layar dari prototype |
| Diagram Flow | `.png` | Business flow diagram (rendered dari Mermaid) |
| ERD | `.png` | Entity Relationship Diagram (rendered dari Mermaid) |
| Build Script | `.py` | Script Python untuk generate DOCX |
| Capture Script | `.py` | Script Python untuk capture screenshot |

### 1.3 Flow Proses Pembuatan FSD

```
┌─────────────────────────────────────────────────────────────────┐
│  STEP 1: ANALISA PROTOTYPE                                      │
│  - Baca semua file HTML prototype (Index, Create, Detail)       │
│  - Baca file data repository JS (model, CRUD, seed data)       │
│  - Baca layout.js (navigasi, sidebar menu)                      │
│  - Identifikasi: fields, validasi, status, kategori, aksi      │
├─────────────────────────────────────────────────────────────────┤
│  STEP 2: CAPTURE SCREENSHOTS                                    │
│  - Buat script capture_screenshots.py (Playwright)              │
│  - Jalankan script → hasilkan PNG per halaman                   │
├─────────────────────────────────────────────────────────────────┤
│  STEP 3: TULIS FSD MARKDOWN                                     │
│  - Tulis FSD sesuai standar content (lihat Section 2)           │
│  - Sertakan referensi screenshot dan Mermaid diagram            │
├─────────────────────────────────────────────────────────────────┤
│  STEP 4: BUILD DOCX                                             │
│  - Buat script build_fsd_cms.py                                 │
│  - Render Mermaid → PNG via Kroki.io                            │
│  - Convert MD → DOCX via Pandoc                                 │
│  - Post-process: font, table border, image scaling              │
├─────────────────────────────────────────────────────────────────┤
│  STEP 5: VERIFIKASI                                             │
│  - Pastikan semua diagram ter-render                            │
│  - Pastikan screenshot ter-embed di DOCX                        │
│  - Pastikan tabel memiliki border dan header berwarna           │
└─────────────────────────────────────────────────────────────────┘
```

---

## 2. STANDAR CONTENT FSD

### 2.1 Struktur Dokumen Wajib

Setiap FSD **HARUS** memiliki section-section berikut dalam urutan ini:

```
1. Pendahuluan
   1.1 Latar Belakang
   1.2 Tujuan Dokumen
   1.3 Ruang Lingkup
   1.4 Technology Stack
   1.5 Stakeholder

2. Ringkasan Business Flow
   - 2.1 System Overview & Objective (tujuan sistem)
   - 2.2 Actor & Roles (tabel aktor + swimlane)
   - 2.3 Process Flow per Modul:
     - Flow Diagram (Mermaid Flowchart LR dengan swimlane)
     - Tahapan Proses Step-by-Step (tabel per tahap)
   - 2.4 Business Rules & Logic:
     - Rules Validasi per modul (ID, Rule, Kondisi, Aksi)
     - Rules Status Otomatis
     - Rules Publikasi
     - Rules Delete
     - Rules Edit Mode

3. Halaman-Halaman per Modul (untuk setiap modul):
   - Halaman Index
     - Dashboard Summary Cards
     - Action Bar
     - DataTable (kolom, render, sortable)
     - Business Rules Index (CRUD)
   - Halaman Create/Edit
     - **Flow Diagram Create/Edit (Mermaid Flowchart TD)**
     - Section fields (tabel: Field, ID, Tipe, Mandatory, Default, Keterangan)
     - Section Content Body (jika ada rich text)
     - Section Actions & Publication
     - Section Cover Image (jika ada)
     - Business Rules Create/Edit
   - Halaman Detail
     - Main Content Area
     - Sidebar Information
     - Quick Actions

4. Aturan Bisnis Umum
   - Validasi Form (tabel: Field, Rule, Pesan Error)
   - Delete Confirmation
   - Save Confirmation

5. Hak Akses & Peran Pengguna

6. Struktur Database & ERD
   - ERD Diagram (Mermaid erDiagram)
   - Data Model per tabel (tabel: Field, Tipe, Nullable, Keterangan)
   - Data Master (jika ada lookup/kategori)

7. Implementasi Teknis (Laravel)
   - Struktur Folder
   - Database Migration (Schema code)
   - Eloquent Models
   - Routes
   - Controller Pattern
   - Konfigurasi Database
   - Validasi Server-Side

8. Integrasi (jika ada consumer/public site)
   - Mapping data
   - Arsitektur diagram (Mermaid)
```

### 2.2 Header Dokumen (Wajib)

Setiap FSD dimulai dengan:

```markdown
# FUNCTIONAL SPECIFICATION DOCUMENT (FSD)
## Modul: [Nama Modul]
### Sistem: [Nama Sistem]
### Versi Dokumen: [X.X]

---

| Atribut                | Keterangan                              |
|------------------------|-----------------------------------------|
| **Nama Dokumen**       | FSD [Nama Modul]                        |
| **Versi**              | [X.X]                                   |
| **Tanggal**            | [Bulan Tahun]                           |
| **Divisi**             | [Divisi]                                |
| **Status**             | Draft                                   |
| **Dibuat oleh**        | [Tim]                                   |

---

## Riwayat Revisi

| Versi   | Tanggal      | Diubah Oleh | Keterangan              |
|---------|--------------|-------------|-------------------------|
| **X.X** | **[Tanggal]**| **[Nama]**  | [Deskripsi perubahan]   |
```

### 2.3 Standar Penulisan Tabel Field

Untuk setiap form/halaman, gunakan format tabel ini:

```markdown
| Field Name   | ID Elemen    | Tipe              | Mandatory | Default  | Keterangan              |
|--------------|--------------|--------------------|-----------|----------|-------------------------|
| Title        | `txtTitle`   | Text               | Ya        | (kosong) | Judul, minimal 5 char   |
| Category     | `selCategory`| Select (dropdown)  | Ya        | (kosong) | Pilihan kategori        |
```

### 2.4 Standar Penulisan DataTable

```markdown
| Kolom      | Field Key    | Render                                    | Sortable |
|------------|--------------|-------------------------------------------|----------|
| Image      | `coverImage` | Thumbnail 60x42px atau placeholder icon   | Tidak    |
| Title      | `title`      | Text semi-bold                            | Ya       |
| Status     | `status`     | Badge berwarna                            | Ya       |
| Action     | –            | Dropdown: Edit / View / Delete            | Tidak    |
```

### 2.5 Standar Penulisan Business Rules

```markdown
| Aksi       | Cara                              | Keterangan                         |
|------------|-----------------------------------|------------------------------------|
| **Create** | Klik tombol "New [Item]"          | Buka halaman Create kosong         |
| **Read**   | Klik "View" di dropdown Action    | Buka halaman Detail (read-only)    |
| **Edit**   | Klik "Edit" di dropdown Action    | Buka halaman Create + data terisi  |
| **Delete** | Klik "Delete" di dropdown Action  | Konfirmasi SweetAlert → hapus      |
```

---

## 3. STANDAR DIAGRAM

### 3.1 Business Flow Diagram (Mermaid Flowchart)

Gunakan format **flowchart LR** dengan **subgraph** per aktor/sistem:

```markdown
```mermaid
flowchart LR
    subgraph AKTOR1["emoji  Nama Aktor"]
        direction TB
        A1([Aksi Awal]) --> A2["Langkah 1"]
        A2 --> A3["Langkah 2"]
        A3 --> A4[/Aksi Final/]
    end

    subgraph SYSTEM["⚙️  Sistem"]
        direction TB
        S1{"Kondisi?"}
        S2(["Hasil A"])
        S3(["Hasil B"])
        S1 -->|"Ya"| S2
        S1 -->|"Tidak"| S3
    end

    AKTOR1 --> SYSTEM

    style AKTOR1 fill:#FFF9C4,stroke:#FBC02D,color:#333
    style SYSTEM fill:#E3F2FD,stroke:#1976D2,color:#333
```
```

**Aturan Flow Diagram:**
- Gunakan `flowchart LR` (left-to-right) untuk flow utama
- Setiap aktor/sistem dalam `subgraph` terpisah
- Gunakan emoji di label subgraph untuk visual
- Warna standar:
  - User/Editor: `fill:#FFF9C4,stroke:#FBC02D` (kuning)
  - Sistem: `fill:#E3F2FD,stroke:#1976D2` (biru)
  - Public/Output: `fill:#E8F5E9,stroke:#388E3C` (hijau)
  - Error/Danger: `fill:#FCE4EC,stroke:#C62828` (merah)

### 3.2 ERD Diagram (Mermaid erDiagram)

```markdown
```mermaid
erDiagram
    NamaTabel {
        TIPE field_name PK "Keterangan"
        TIPE field_name FK "Keterangan"
        TIPE field_name "Keterangan"
    }

    TabelA ||--o{ TabelB : "relasi"
    TabelC }o--|| TabelD : "relasi"
```
```

**Aturan ERD:**
- Gunakan nama tabel PascalCase atau snake_case konsisten
- Tandai PK dan FK
- Sertakan keterangan singkat per field dalam quotes
- Gunakan relasi standar: `||--o{` (one-to-many), `}o--||` (many-to-one)

### 3.3 Arsitektur Diagram (Mermaid Graph)

```markdown
```mermaid
graph TB
    subgraph LAYER1["emoji  Nama Layer"]
        direction TB
        A["Komponen A"]
        B["Komponen B"]
        A --> B
    end

    subgraph LAYER2["emoji  Nama Layer"]
        direction TB
        C["Komponen C"]
    end

    LAYER1 -->|"protokol/method"| LAYER2

    style LAYER1 fill:#warna,stroke:#warna,color:#333
    style LAYER2 fill:#warna,stroke:#warna,color:#333
```
```

**Gunakan untuk:**
- Arsitektur aplikasi (layer: Client → Backend → Database)
- Arsitektur integrasi (CMS → API → Public Site)

### 3.4 Create/Edit Flow Diagram (Mermaid Flowchart TD)

Setiap halaman Create/Edit **WAJIB** memiliki flow diagram yang menjelaskan alur user:

```markdown
```mermaid
flowchart TD
    START([User buka Create.html]) --> CHECK{"URL punya
    ?id= parameter?"}
    CHECK -->|"Ya (Edit Mode)"| LOAD["Load data dari storage"]
    CHECK -->|"Tidak (Create Mode)"| DEFAULT["Set default values"]

    LOAD --> POPULATE["Populate field dari data"]
    POPULATE --> FORM
    DEFAULT --> FORM

    FORM["User mengisi form:
    1. Field A
    2. Field B
    3. Field C"]

    FORM --> SAVE[/"Klik Save"/]
    SAVE --> VAL{"Validasi Form?"}
    VAL -->|"Gagal"| SWAL_ERR["SweetAlert Warning"]
    SWAL_ERR --> FORM
    VAL -->|"Lolos"| PERSIST["Simpan ke storage"]
    PERSIST --> SWAL_OK["SweetAlert Success"]
    SWAL_OK --> REDIRECT["Redirect ke Index"]

    style START fill:#E3F2FD,stroke:#1976D2
    style REDIRECT fill:#E8F5E9,stroke:#388E3C
    style SWAL_ERR fill:#FCE4EC,stroke:#C62828
    style SWAL_OK fill:#E8F5E9,stroke:#388E3C
```
```

**Aturan Create Flow:**
- Gunakan `flowchart TD` (top-down) untuk flow create/edit
- Selalu mulai dengan pengecekan mode (Create vs Edit via `?id=`)
- Tunjukkan default values untuk mode Create
- Tunjukkan proses load + populate untuk mode Edit
- Tunjukkan validasi dan SweetAlert (success/error)
- Akhiri dengan redirect ke Index
- Warna: Start=biru, Success=hijau, Error=merah

---

## 4. STANDAR SCREENSHOT

### 4.1 Naming Convention

```
[prefix]_[nomor]_[deskripsi].png
```

Contoh:
- `na_01_index_cards.png` — News & Article, screenshot 1, dashboard cards
- `prj_03_create_basic.png` — Project, screenshot 3, form create basic info
- `na_05_detail_full.png` — News & Article, screenshot 5, halaman detail

### 4.2 Screenshot yang Wajib Diambil per Modul

| No | Nama File | Halaman | Keterangan |
|----|-----------|---------|------------|
| 01 | `[prefix]_01_index_cards.png` | Index | Dashboard cards (viewport only) |
| 02 | `[prefix]_02_index_full.png` | Index | Full page termasuk tabel |
| 03 | `[prefix]_03_create_basic.png` | Create | Form basic info (viewport) |
| 04 | `[prefix]_04_create_sidebar.png` | Create | Full page termasuk sidebar |
| 05 | `[prefix]_05_detail_full.png` | Detail | Full page detail |

### 4.3 Referensi Screenshot dalam Markdown

```markdown
![Deskripsi Screenshot](screenshoot/[prefix]_01_index_cards.png)
```

- Selalu gunakan path relatif dari lokasi file MD
- Selalu sertakan deskripsi yang jelas dalam alt text

---

## 5. FLOW PEMBUATAN DENGAN PYTHON

### 5.1 Script 1: capture_screenshots.py

**Tujuan:** Mengambil screenshot dari prototype HTML menggunakan Playwright.

**Template Script:**

```python
"""
capture_screenshots.py
======================
Mengambil screenshot halaman prototype menggunakan Playwright.

Run:
    py capture_screenshots.py

Requirements:
    pip install playwright
    playwright install chromium
"""
import sys, io, os
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

from playwright.sync_api import sync_playwright

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
# Sesuaikan path ke folder prototype
PROTOTYPE_DIR = os.path.abspath(os.path.join(SCRIPT_DIR, '..', '..', '..'))
SHOTS_DIR = os.path.join(SCRIPT_DIR, 'screenshoot')
os.makedirs(SHOTS_DIR, exist_ok=True)

WAIT_MS = 3000  # tunggu JS settle

def shot(page, filename, full=True):
    path = os.path.join(SHOTS_DIR, filename)
    page.screenshot(path=path, full_page=full)
    print(f'   [OK] {filename}  ({os.path.getsize(path):,} bytes)')

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        ctx = browser.new_context(viewport={'width': 1440, 'height': 900})

        # === MODUL: [Nama Modul] ===
        prefix = '[prefix]'
        base_url = 'file:///' + PROTOTYPE_DIR.replace('\\\\', '/') + '/path/to/module'

        # Index
        pg = ctx.new_page()
        pg.goto(f'{base_url}/Index.html', wait_until='networkidle', timeout=20000)
        pg.wait_for_timeout(WAIT_MS)
        shot(pg, f'{prefix}_01_index_cards.png', full=False)
        shot(pg, f'{prefix}_02_index_full.png', full=True)
        pg.close()

        # Create
        pg = ctx.new_page()
        pg.goto(f'{base_url}/Create.html', wait_until='networkidle', timeout=20000)
        pg.wait_for_timeout(WAIT_MS)
        shot(pg, f'{prefix}_03_create_basic.png', full=False)
        shot(pg, f'{prefix}_04_create_sidebar.png', full=True)
        pg.close()

        # Detail (gunakan ID dari seed data)
        pg = ctx.new_page()
        pg.goto(f'{base_url}/Detail.html?id=[SEED_ID]', wait_until='networkidle', timeout=20000)
        pg.wait_for_timeout(WAIT_MS)
        shot(pg, f'{prefix}_05_detail_full.png', full=True)
        pg.close()

        browser.close()

if __name__ == '__main__':
    run()
```

**Catatan Penting:**
- Gunakan `headless=True` agar bisa jalan di server/CI
- Viewport `1440x900` untuk hasil screenshot yang konsisten
- `wait_for_timeout(3000)` agar JavaScript (layout, DataTable) selesai render
- Gunakan `wait_until='networkidle'` untuk memastikan semua resource loaded
- Untuk halaman Detail, gunakan ID dari seed data agar ada konten

---

### 5.2 Script 2: build_fsd_cms.py

**Tujuan:** Convert Markdown FSD → DOCX dengan diagram dan styling.

**Pipeline:**

```
MD Source → [Step 1: Render Mermaid via Kroki.io] → Processed MD
         → [Step 2: Pandoc MD→DOCX] → Raw DOCX
         → [Step 3: Post-process python-docx] → Final DOCX
```

**Template Script:**

```python
"""
build_fsd_cms.py
================
Pipeline: MD → render Mermaid → Pandoc → post-process DOCX

Run:    py build_fsd_cms.py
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
MD_SRC     = os.path.join(SCRIPT_DIR, '[NAMA_FSD].md')
MD_TMP     = os.path.join(SCRIPT_DIR, '_tmp_processed.md')
DOCX_OUT   = os.path.join(SCRIPT_DIR, '[NAMA_FSD].docx')

# Cari reference.docx untuk styling
REF_DOCX = next((p for p in [
    os.path.join(SCRIPT_DIR, 'reference.docx'),
    os.path.join(os.path.dirname(SCRIPT_DIR), 'reference.docx'),
] if os.path.exists(p)), None)

# Style constants
HEADER_BG      = 'D9EAD3'   # hijau muda untuk header tabel
BORDER_COLOR   = '000000'
FONT_NAME      = 'Calibri'
FONT_SIZE_BODY = 11
FONT_SIZE_TABLE= 9


# ─── STEP 1: Render Mermaid ───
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
    with open(MD_SRC, 'r', encoding='utf-8') as f:
        text = f.read()
    counter = [0]
    def replace(m):
        code = m.group(1).strip()
        counter[0] += 1
        i = counter[0]
        # Tentukan nama file berdasarkan konten
        if 'erDiagram' in code:
            png = os.path.join(SHOTS_DIR, 'erd.png')
            cap = 'ERD Diagram'
            lbl = 'ERD'
        else:
            png = os.path.join(SHOTS_DIR, f'diagram_{i}.png')
            cap = f'Diagram {i}'
            lbl = f'Diagram-{i}'
        ok = render_kroki(code, png, lbl)
        rel = os.path.relpath(png, SCRIPT_DIR).replace('\\\\', '/')
        return f'\\n![{cap}]({rel})\\n' if ok else f'\\n> *[{cap} gagal]*\\n'
    text = re.sub(r'```mermaid\\s*\\n(.*?)```', replace, text, flags=re.DOTALL)
    with open(MD_TMP, 'w', encoding='utf-8') as f:
        f.write(text)


# ─── STEP 2: Pandoc ───
def step2_pandoc():
    cmd = ['pandoc', MD_TMP, '-o', DOCX_OUT,
           '--from=markdown+pipe_tables',
           f'--resource-path={SCRIPT_DIR};{SHOTS_DIR}',
           '--toc', '--toc-depth=3']
    if REF_DOCX:
        cmd += [f'--reference-doc={REF_DOCX}']
    result = subprocess.run(cmd, capture_output=True, text=True, cwd=SCRIPT_DIR)
    if result.returncode != 0:
        raise RuntimeError(f'Pandoc gagal: {result.stderr[:500]}')


# ─── STEP 3: Post-process ───
def step3_postprocess():
    doc = Document(DOCX_OUT)
    # Font global
    try:
        doc.styles['Normal'].font.name = FONT_NAME
        doc.styles['Normal'].font.size = Pt(FONT_SIZE_BODY)
    except: pass
    # Table styling
    border = {"sz":"8","val":"single","color":BORDER_COLOR}
    for table in doc.tables:
        try: table.style = 'Table Grid'
        except: pass
        for ri, row in enumerate(table.rows):
            for cell in row.cells:
                # Border
                tc = cell._tc.get_or_add_tcPr()
                borders = OxmlElement('w:tcBorders')
                for edge in ('top','bottom','start','end'):
                    el = OxmlElement(f'w:{edge}')
                    for k,v in border.items(): el.set(qn(f'w:{k}'),v)
                    borders.append(el)
                tc.append(borders)
                # Header background
                if ri == 0:
                    shd = OxmlElement('w:shd')
                    shd.set(qn('w:val'),'clear')
                    shd.set(qn('w:fill'),HEADER_BG)
                    tc.append(shd)
    # Image scaling (max 15cm)
    MAX = Cm(15).emu
    for p in doc.paragraphs:
        for r in p.runs:
            for d in r._r.findall('.//{http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing}inline'):
                ext = d.find('{http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing}extent')
                if ext is not None and int(ext.get('cx',0)) > MAX:
                    ratio = MAX / int(ext.get('cx'))
                    ext.set('cx', str(MAX))
                    ext.set('cy', str(int(int(ext.get('cy',0))*ratio)))
    doc.save(DOCX_OUT)


if __name__ == '__main__':
    step1_preprocess()
    step2_pandoc()
    step3_postprocess()
    os.remove(MD_TMP)
    print(f'SELESAI: {DOCX_OUT}')
```

**Catatan Penting:**
- `reference.docx` menentukan style dasar (heading, font, margin). Jika tidak ada, Pandoc pakai default.
- Kroki.io adalah service gratis untuk render Mermaid → PNG. Tidak perlu install Mermaid CLI.
- Post-processing wajib untuk: border tabel, header background hijau, font Calibri, image scaling.

---

## 6. CARA MENGANALISA PROTOTYPE

### 6.1 Dari File HTML Prototype, Ekstrak:

**Halaman Index:**
- Dashboard cards: jumlah, label, warna, filter code, icon
- Action bar: tombol apa saja, posisi kiri/kanan
- DataTable: kolom, field key, cara render (badge/text/image), sortable
- Filter row: kolom mana yang bisa difilter
- Delete handler: pakai SweetAlert atau confirm biasa

**Halaman Create/Edit:**
- Semua field input: id, tipe (text/select/date/file/checkbox/textarea), mandatory, default value
- Dropdown options: dari mana datanya (hardcoded/dynamic)
- Rich text editor: toolbar apa saja
- Validasi: rule per field, pesan error
- Image upload: format, max size, cara simpan (base64/file)
- Mode edit: bagaimana data di-load (query string `?id=`)

**Halaman Detail:**
- Komponen yang ditampilkan: cover image, title, meta info, content, tags
- Sidebar cards: info apa saja (publication, audit trail)
- Quick actions: tombol apa saja

### 6.2 Dari File Data Repository JS, Ekstrak:

- **Data model**: semua field beserta tipe
- **Seed data**: contoh data untuk screenshot dan referensi
- **Kategori/lookup**: master data yang digunakan
- **Status logic**: bagaimana status ditentukan (otomatis/manual)
- **CRUD methods**: getAll, getById, save, deleteById
- **Storage key**: localStorage key yang digunakan

### 6.3 Dari Layout JS, Ekstrak:

- **Menu sidebar**: item menu dan URL-nya
- **Library yang digunakan**: jQuery, Bootstrap, DataTables, SweetAlert, dll
- **Event system**: event apa yang di-dispatch (e.g. `layoutReady`)

---

## 7. STANDAR TECHNOLOGY STACK

### 7.1 Tabel Technology Stack

Selalu sertakan tabel ini di section 1.4:

```markdown
| Komponen           | Teknologi              | Versi  | Keterangan                    |
|--------------------|------------------------|--------|-------------------------------|
| **Backend**        | Laravel                | 11.x   | PHP Framework (MVC)           |
| **PHP**            | PHP                    | 8.2+   | Minimum untuk Laravel 11      |
| **Database**       | SQLite                 | 3.x    | File-based database           |
| **Frontend**       | Blade + Vuexy Theme    | –      | Server-side rendering         |
| **CSS Framework**  | Bootstrap              | 5.x    | Via Vuexy admin template      |
| **Rich Text**      | Summernote             | Lite   | WYSIWYG editor                |
| **DataTable**      | DataTables (jQuery)    | –      | Sorting, filtering, paging    |
| **Alert/Dialog**   | SweetAlert2            | –      | Popup dan notifikasi          |
| **File Storage**   | Laravel Storage        | –      | Local disk                    |
| **Auth**           | Laravel Breeze/Sanctum | –      | Session management            |
```

### 7.2 Standar Laravel Migration

Untuk setiap tabel di ERD, sertakan kode migration:

```php
Schema::create('nama_tabel', function (Blueprint $table) {
    $table->uuid('id')->primary();
    $table->string('field_name', length);
    $table->text('field_name')->nullable();
    $table->boolean('field_name')->default(true);
    $table->integer('field_name')->default(0);
    $table->date('field_name');
    $table->json('field_name')->nullable();
    $table->timestamps();
    // Foreign keys
    $table->foreign('field')->references('code')->on('other_table');
});
```

### 7.3 Standar Eloquent Model

```php
class NamaModel extends Model
{
    use HasUuids;

    protected $fillable = [...];

    protected $casts = [
        'json_field' => 'array',
        'date_field' => 'date',
        'bool_field' => 'boolean',
    ];

    // Accessor untuk computed field (e.g. status)
    public function getStatusGroupAttribute(): string { ... }

    // Relationships
    public function relation() { return $this->belongsTo(...); }
}
```

### 7.4 Standar Routes

```php
Route::prefix('cms/[module]')->name('[module].')->group(function () {
    Route::get('/', [Controller::class, 'index'])->name('index');
    Route::get('/create', [Controller::class, 'create'])->name('create');
    Route::post('/', [Controller::class, 'store'])->name('store');
    Route::get('/{id}', [Controller::class, 'show'])->name('show');
    Route::get('/{id}/edit', [Controller::class, 'edit'])->name('edit');
    Route::put('/{id}', [Controller::class, 'update'])->name('update');
    Route::delete('/{id}', [Controller::class, 'destroy'])->name('destroy');
});

// Public API
Route::prefix('api/public')->group(function () {
    Route::get('/[module]', [Controller::class, 'publicList']);
});
```

---

## 8. CHECKLIST SEBELUM FINALISASI

### 8.1 Content Checklist

- [ ] Header dokumen lengkap (nama, versi, tanggal, divisi, status)
- [ ] Riwayat revisi terisi
- [ ] Daftar isi sesuai dengan section yang ada
- [ ] Latar belakang menjelaskan konteks modul
- [ ] Technology stack terdokumentasi
- [ ] Stakeholder teridentifikasi
- [ ] Business flow diagram ada untuk setiap modul
- [ ] Tabel status/state terdokumentasi
- [ ] Setiap halaman (Index/Create/Detail) terdokumentasi lengkap
- [ ] Screenshot tersedia untuk setiap halaman
- [ ] Tabel field lengkap (ID, tipe, mandatory, default, keterangan)
- [ ] Business rules CRUD terdokumentasi
- [ ] Validasi form terdokumentasi (field, rule, pesan error)
- [ ] Hak akses per role terdokumentasi
- [ ] ERD diagram ada dan lengkap
- [ ] Data model per tabel terdokumentasi
- [ ] Data master/lookup terdokumentasi
- [ ] Laravel migration code tersedia
- [ ] Eloquent model tersedia
- [ ] Routes tersedia
- [ ] Controller pattern tersedia
- [ ] Integrasi dengan consumer terdokumentasi (jika ada)

### 8.2 Technical Checklist

- [ ] Semua Mermaid diagram bisa di-render (tidak ada syntax error)
- [ ] Screenshot file ada di folder `screenshoot/`
- [ ] Path screenshot di markdown benar (relatif)
- [ ] `build_fsd_cms.py` berjalan tanpa error
- [ ] DOCX output memiliki:
  - [ ] Table of Contents
  - [ ] Tabel dengan border dan header hijau
  - [ ] Font Calibri 11pt (body) / 9pt (tabel)
  - [ ] Gambar ter-scale max 15cm width
  - [ ] Diagram Mermaid ter-render sebagai gambar

---

## 9. REFERENSI FILE

### 9.1 Contoh FSD yang Sudah Jadi

| File | Keterangan |
|------|------------|
| `FSD_CMS_SRMS_v1.0.md` | FSD gabungan News & Article + Project (source) |
| `FSD_CMS_SRMS_v1.0.docx` | FSD gabungan (output DOCX) |

### 9.2 Script yang Digunakan

| File | Keterangan |
|------|------------|
| `capture_screenshots.py` | Capture screenshot dari prototype (Playwright) |
| `build_fsd_cms.py` | Build DOCX dari Markdown |

### 9.3 Dependencies

```
pip install python-docx playwright
playwright install chromium
```

Pandoc harus terinstall dan tersedia di PATH:
- Download: https://pandoc.org/installing.html

### 9.4 Folder Structure

```
Document/FSD/SRMS/
├── screenshoot/              # Semua screenshot dan diagram PNG
│   ├── [prefix]_01_*.png    # Screenshot prototype
│   ├── flow_*.png           # Business flow diagram
│   ├── cms_erd.png          # ERD diagram
│   └── diagram_*.png        # Arsitektur diagram
├── FSD_CMS_SRMS_v1.0.md     # Source markdown
├── FSD_CMS_SRMS_v1.0.docx   # Output DOCX
├── build_fsd_cms.py          # Build script
├── capture_screenshots.py    # Screenshot script
└── PANDUAN_FSD_DARI_PROTOTYPE.md  # File ini
```

---

## 10. QUICK START UNTUK AI/LLM

Jika kamu adalah AI/LLM yang diminta membuat FSD dari prototype baru, ikuti langkah ini:

### Step 1: Analisa
1. Baca semua file HTML prototype (Index.html, Create.html, Detail.html)
2. Baca file data repository JS (identifikasi model, seed data, kategori, status)
3. Baca layout.js (identifikasi menu, library)
4. Catat: semua field, validasi, status, kategori, aksi CRUD

### Step 2: Buat Screenshot Script
1. Copy template `capture_screenshots.py` dari Section 5.1
2. Sesuaikan path ke prototype
3. Sesuaikan prefix dan seed ID
4. Jalankan: `py capture_screenshots.py`

### Step 3: Tulis FSD Markdown
1. Ikuti struktur di Section 2.1 (semua section wajib ada)
2. Gunakan standar tabel di Section 2.3-2.5
3. Buat Mermaid diagram sesuai Section 3
4. Referensikan screenshot sesuai Section 4.3
5. Sertakan Laravel implementation sesuai Section 7

### Step 4: Build DOCX
1. Copy template `build_fsd_cms.py` dari Section 5.2
2. Sesuaikan path MD_SRC dan DOCX_OUT
3. Jalankan: `py build_fsd_cms.py`

### Step 5: Verifikasi
1. Buka DOCX, pastikan semua gambar muncul
2. Pastikan tabel memiliki border dan header hijau
3. Pastikan TOC ada dan benar
4. Cek checklist di Section 8

---

*Dokumen ini dibuat sebagai standar internal Tim ICT – CMS SRMS.*
*Terakhir diperbarui: Mei 2026*
