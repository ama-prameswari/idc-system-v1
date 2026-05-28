# FUNCTIONAL SPECIFICATION DOCUMENT (FSD)
## Modul: i-Clause (Post-Launch Evaluation) + Master Process Parameter
### Sistem: IDC System – Formulation & Master Setting
### Versi Dokumen: 1.0

---

| Atribut                | Keterangan                                                         |
|------------------------|--------------------------------------------------------------------|
| **Nama Dokumen**       | FSD i-Clause + Master Process Parameter                            |
| **Versi**              | 1.0                                                                |
| **Tanggal**            | Mei 2026                                                           |
| **Divisi**             | ICT / Formulation / PSD                                            |
| **Status**             | Draft                                                              |
| **Dibuat oleh**        | Tim ICT – IDC System                                               |

---

## Riwayat Revisi

| Versi   | Tanggal      | Diubah Oleh | Keterangan                                                        |
|---------|--------------|-------------|-------------------------------------------------------------------|
| **1.0** | **Mei 2026** | **Tim ICT** | Initial draft – Modul i-Clause + Master Process Parameter         |

---

## Daftar Isi

1. [Pendahuluan](#1-pendahuluan)
2. [Ringkasan Business Flow](#2-ringkasan-business-flow)
3. [MODUL A: Master Process Parameter](#3-modul-a-master-process-parameter)
4. [MODUL B: i-Clause (Post-Launch Evaluation)](#4-modul-b-i-clause-post-launch-evaluation)
5. [Aturan Bisnis Umum](#5-aturan-bisnis-umum)
6. [Hak Akses & Peran Pengguna](#6-hak-akses--peran-pengguna)
7. [Struktur Database & ERD](#7-struktur-database--erd)
8. [Integrasi Antar Modul](#8-integrasi-antar-modul)

---

## 1. Pendahuluan

### 1.1 Latar Belakang

Sistem **IDC (Innovation Development Center)** adalah platform digital yang mendukung proses formulasi dan evaluasi produk pasca-peluncuran di lingkungan manufaktur FMCG. Sistem ini memfasilitasi tim Formulation, PSD (Product & Specification Development), dan Production dalam mengelola parameter proses produksi serta melakukan evaluasi kualitas produk setelah First Production Approval (FPA).

Dokumen ini mencakup **dua modul utama** yang saling terintegrasi:

1. **Master Process Parameter** – Pengelolaan konfigurasi parameter proses produksi per manufacturer dan line produksi.
2. **i-Clause (Post-Launch Evaluation)** – Evaluasi performa produk pasca-peluncuran meliputi Process Performance, Specification Inline, Specification Finished Goods, dan Specification Validation.

### 1.2 Tujuan Dokumen

1. Mendeskripsikan fungsionalitas lengkap kedua modul IDC System.
2. Menjadi acuan pengembangan bagi tim ICT.
3. Mendokumentasikan alur proses bisnis, desain layar, CRUD, dan aturan bisnis.
4. Mendokumentasikan struktur database (ERD) dan integrasi antar modul.

### 1.3 Ruang Lingkup

| Modul                    | Halaman                          | Tujuan                                                    |
|--------------------------|----------------------------------|-----------------------------------------------------------|
| Master Process Parameter | `master_process_parameter.html`  | Konfigurasi parameter proses per manufacturer & line      |
| i-Clause                 | `i-clause.html` (Dashboard)      | Tasklist evaluasi post-launch per project                  |
| i-Clause                 | `i-clause.html` (Form Wizard)    | Form evaluasi multi-tab dengan wizard 2 step              |

### 1.4 Technology Stack

| Komponen             | Teknologi                        | Versi    | Keterangan                                              |
|----------------------|----------------------------------|----------|---------------------------------------------------------|
| **Backend**          | ASP.NET Core                     | 8.x      | .NET Framework (MVC / Web API architecture)             |
| **Runtime**          | .NET                             | 8.0+     | Minimum requirement untuk ASP.NET Core 8                |
| **Database**         | Oracle + SQL Server              | –        | Oracle untuk master data (Item, Spec, Batch/Lot), SQL Server untuk data aplikasi |
| **ORM**              | Entity Framework Core            | 8.x      | Code-first migrations, LINQ queries                     |
| **Frontend**         | Razor Pages + Vuexy Theme        | –        | Server-side rendering dengan admin template             |
| **CSS Framework**    | Bootstrap                        | 5.x      | Via Vuexy admin template                                |
| **Charting**         | Chart.js                         | –        | Line chart untuk visualisasi performa parameter         |
| **DataTable**        | Custom Table (sortable)          | –        | Tabel interaktif dengan sorting manual                  |
| **Alert/Dialog**     | SweetAlert2                      | –        | Popup konfirmasi dan notifikasi                         |
| **Searchable Select**| Tom Select                       | 2.2.2    | Dropdown searchable untuk Item Code & Spec              |
| **Excel Processing** | SheetJS (XLSX)                   | Latest   | Upload/download template Excel untuk data actual        |
| **File Sync**        | File System Access API           | –        | Auto-sync data ke file JSON (Chrome/Edge)               |
| **Authentication**   | ASP.NET Core Identity            | –        | Autentikasi user, session management, role-based auth   |
| **API**              | ASP.NET Core Web API             | –        | REST API untuk integrasi Oracle & I2MS                  |

### 1.5 Stakeholder

| Peran                    | Tim / Divisi              | Keterlibatan                                                    |
|--------------------------|---------------------------|-----------------------------------------------------------------|
| Business Owner           | PSD (Product & Spec Dev)  | Pemilik proses bisnis evaluasi post-launch                      |
| ICT Developer            | IDC System Team           | Pengembangan dan implementasi modul                             |
| Formulation Engineer     | Formulation Dept          | Input data evaluasi, setup parameter                            |
| PSD Admin                | PSD Dept                  | Review & conclusion evaluasi, approve handover                  |
| Production Manager       | Production Dept           | Menyediakan data aktual produksi                                |
| Quality Assurance        | QA Dept                   | Validasi spesifikasi dan parameter                              |

---

## 2. Ringkasan Business Flow

### 2.1 System Overview & Objective

**Tujuan Sistem:**

IDC System bertujuan untuk menyediakan platform terpusat bagi tim Formulation dan PSD dalam mengelola evaluasi produk pasca-peluncuran (post-launch). Sistem ini mengotomasi proses pengumpulan data aktual produksi, membandingkannya dengan spesifikasi standar, dan memfasilitasi tracking issue hingga handover ke produksi.

**Objective Utama:**

| No | Objective | Keterangan |
|----|-----------|------------|
| 1 | Centralized Parameter Management | Semua parameter proses produksi dikelola terpusat per manufacturer & line |
| 2 | Automated Data Generation | Data actual input di-generate otomatis dari Batch/Lot × Parameter matrix |
| 3 | Multi-Stage Evaluation | Evaluasi dilakukan dalam 4 tahap: Process Performance, Spec Inline, Spec FG, Spec Validation |
| 4 | Issue Tracking | Setiap issue yang ditemukan di-track dengan action plan dan status |
| 5 | Oracle Integration | Data Item Code, Spec, dan Batch/Lot diambil dari database Oracle |
| 6 | Statistical Analysis | Visualisasi chart dengan statistik (AVG, StdDev, Min, Max) per parameter |

---

### 2.2 Actor & Roles

| Actor | Role | Tanggung Jawab | Swimlane |
|-------|------|----------------|----------|
| Formulation Engineer | Setup & Evaluator | Setup parameter, input data evaluasi, track issue | ✍️ Formulation |
| PSD Admin | Reviewer & Approver | Review evaluasi, beri conclusion, approve handover | 👤 PSD Admin |
| Production Manager | Data Provider | Menyediakan data aktual produksi | 👤 Production |
| Sistem IDC | Automated logic | Generate data matrix, hitung statistik, sinkronisasi | ⚙️ Sistem IDC |
| Oracle Database | Data Source | Menyediakan master data Item, Spec, Batch/Lot | 🗄️ Oracle DB |

---

### 2.3 Functional Requirements / Process Flow – Master Process Parameter

#### Flow Diagram (Swimlane)

```mermaid
flowchart LR
    subgraph ADMIN["⚙️ Admin / Formulation"]
        direction TB
        A1([Buka Master Process Parameter]) --> A2["Lihat Configuration List"]
        A2 --> A3{"Aksi?"}
        A3 -->|"New Config"| A4["Pilih Manufacturer"]
        A3 -->|"Edit"| A5["Load existing config"]
        A3 -->|"Delete"| A6["Konfirmasi hapus"]
        A4 --> A7["Pilih Line (dependent)"]
        A5 --> A7
        A7 --> A8["Set Active toggle"]
        A8 --> A9["Add Parameter rows"]
        A9 --> A10["Set: Parameter, Machine, Source Data Type, Test Type"]
        A10 --> A11[/"Klik Save Configuration"/]
    end

    subgraph SYSTEM["⚙️ Sistem IDC"]
        direction TB
        S1{"Validasi?"}
        S2["Simpan ke JSON/DB"]
        S3["SweetAlert Success"]
        S4["Redirect ke List"]
        S1 -->|"Lolos"| S2
        S2 --> S3
        S3 --> S4
        S1 -->|"Gagal"| S5["SweetAlert Warning"]
    end

    subgraph SYNC["🔄 Auto-Sync"]
        direction TB
        Y1["File System Access API"]
        Y2["Sync ke JSON file"]
        Y1 --> Y2
    end

    ADMIN --> SYSTEM
    SYSTEM --> SYNC

    style ADMIN fill:#FFF9C4,stroke:#FBC02D,color:#333
    style SYSTEM fill:#E3F2FD,stroke:#1976D2,color:#333
    style SYNC fill:#E8F5E9,stroke:#388E3C,color:#333
```

#### Tahapan Proses (Step-by-Step)

**Tahap 1: Melihat Daftar Konfigurasi (Actor: Admin / Formulation)**

| Step | Aksi | Aktor | Sistem Respons |
|------|------|-------|----------------|
| 1.1 | Buka halaman Master Process Parameter | Admin | Sistem load data dari JSON/localStorage, render Configuration List |
| 1.2 | Lihat tabel: No, Manufacturer, Line, Status, Action | Admin | Tabel menampilkan semua konfigurasi yang tersimpan |

**Tahap 2: Membuat/Edit Konfigurasi (Actor: Admin / Formulation)**

| Step | Aksi | Aktor | Sistem Respons |
|------|------|-------|----------------|
| 2.1 | Klik "New Config" atau "Edit" | Admin | Sistem toggle ke view form, reset/populate field |
| 2.2 | Pilih Manufacturer dari dropdown | Admin | Sistem load Line options sesuai manufacturer (dependent dropdown) |
| 2.3 | Pilih Line | Admin | – |
| 2.4 | Set toggle Active | Admin | – |
| 2.5 | Klik "Add Parameter" | Admin | Sistem tambah row baru di Parameter List table |
| 2.6 | Pilih Parameter (LOV) | Admin | Sistem auto-fill UOM berdasarkan parameter yang dipilih |
| 2.7 | Pilih Machine, Source Data Type, Test Type | Admin | – |
| 2.8 | Klik "Save Configuration" | Admin | Trigger validasi |

**Tahap 3: Validasi & Penyimpanan (Actor: Sistem IDC)**

| Step | Kondisi | Hasil (Yes) | Hasil (No) |
|------|---------|-------------|------------|
| 3.1 | Manufacturer dipilih? | Lanjut | SweetAlert: "Pilih Manufacturer dan Line terlebih dahulu." |
| 3.2 | Line dipilih? | Lanjut | SweetAlert: "Pilih Manufacturer dan Line terlebih dahulu." |
| 3.3 | Minimal 1 parameter? | Lanjut | SweetAlert: "Tambahkan minimal satu parameter sebelum menyimpan." |
| 3.4 | Semua validasi lolos | Simpan → SweetAlert Success → Redirect List | – |

**Tahap 4: Sinkronisasi (Actor: Sistem IDC)**

| Step | Kondisi | Aksi |
|------|---------|------|
| 4.1 | Auto-Sync aktif (fileHandleGlobal) | Tulis langsung ke file JSON via File System Access API |
| 4.2 | Auto-Sync tidak aktif | POST ke local server, fallback download JSON |

---

### 2.4 Functional Requirements / Process Flow – i-Clause

#### Flow Diagram (Swimlane)

```mermaid
flowchart LR
    subgraph FORM["✍️ Formulation Engineer"]
        direction TB
        F1([Buka i-Clause Dashboard]) --> F2["Lihat Tasklist"]
        F2 --> F3["Filter by Status Card"]
        F3 --> F4["Klik Edit/Review pada task"]
        F4 --> F5["Wizard Step 1: Project & Item Detail"]
        F5 --> F6["Pilih Item Code"]
        F6 --> F7["Set Category, PIC, Reviewers"]
        F7 --> F8["Go to Step 2: Evaluation Process Data"]
        F8 --> F9["Tab: Process Performance"]
        F9 --> F10["Setup Spec (Min/Max/Target)"]
        F10 --> F11["Input/Upload Data Actual"]
        F11 --> F12["Track Issue & Action Plan"]
        F12 --> F13["Tab: Spec Inline Process"]
        F13 --> F14["Tab: Spec Finished Goods"]
        F14 --> F15["Tab: Spec Validation"]
        F15 --> F16[/"Submit Evaluation"/]
    end

    subgraph SYSTEM["⚙️ Sistem IDC"]
        direction TB
        S1["Auto-generate BO dari Batch/Lot x Parameter"]
        S2["Render Chart.js (multi-parameter)"]
        S3["Hitung Statistik (AVG, StdDev, Min, Max)"]
        S4["Load Spec dari Oracle"]
        S1 --> S2
        S2 --> S3
    end

    subgraph PSD["👤 PSD Admin"]
        direction TB
        P1["Review Evaluation"]
        P2["Beri Conclusion (OK / NOT OK)"]
        P3["Input Remarks"]
        P4["Approve Handover"]
        P1 --> P2
        P2 --> P3
        P3 --> P4
    end

    FORM --> SYSTEM
    SYSTEM --> PSD

    style FORM fill:#FFF9C4,stroke:#FBC02D,color:#333
    style SYSTEM fill:#E3F2FD,stroke:#1976D2,color:#333
    style PSD fill:#E8F5E9,stroke:#388E3C,color:#333
```

#### Tahapan Proses (Step-by-Step)

**Tahap 1: Dashboard & Tasklist (Actor: Formulation Engineer)**

| Step | Aksi | Aktor | Sistem Respons |
|------|------|-------|----------------|
| 1.1 | Buka halaman i-Clause | Formulation | Sistem load tasklist dari I2MS, render dashboard cards + tabel |
| 1.2 | Lihat summary cards (Total, Pending Setup, Evaluation In Progress, Completed) | Formulation | Counter di-update dinamis |
| 1.3 | Klik status card untuk filter | Formulation | Tabel di-filter sesuai status yang dipilih |
| 1.4 | Klik tombol Edit/Review pada task | Formulation | Sistem buka form wizard, populate data project dari I2MS |

**Tahap 2: Wizard Step 1 – Project & Item Detail (Actor: Formulation Engineer)**

| Step | Aksi | Aktor | Sistem Respons |
|------|------|-------|----------------|
| 2.1 | Lihat Project Description (readonly dari I2MS) | Formulation | Auto-populated: Project No, Type, Description, Manufacturer, FPA |
| 2.2 | Pilih Item Code (searchable dropdown dari Oracle) | Formulation | Auto-fill Item Code Production (description) |
| 2.3 | Pilih Category | Formulation | – |
| 2.4 | Pilih PIC Project | Formulation | Auto-fill Department |
| 2.5 | Setup PIC Review per Evaluation Stage | Formulation | – |
| 2.6 | Klik "Go to Evaluation Data" | Formulation | Switch ke Wizard Step 2 |

**Tahap 3: Wizard Step 2 – Process Performance Review (Actor: Formulation Engineer)**

| Step | Aksi | Aktor | Sistem Respons |
|------|------|-------|----------------|
| 3.1 | Lihat Standard Specification Setup | Formulation | Sistem auto-generate dari Master Process Parameter berdasarkan Manufacturer & Line |
| 3.2 | Set Min, Max, Target per parameter | Formulation | Chart.js update reference lines |
| 3.3 | Lihat Data Performance Evaluation | Formulation | Sistem auto-generate BO × Parameter matrix dari Batch/Lot data |
| 3.4 | Filter by Line, Machine, Parameter | Formulation | Chart & tabel di-update sesuai filter |
| 3.5 | Input/Upload data actual | Formulation | Chart.js render line chart, statistik dihitung otomatis |
| 3.6 | Track Issue & Action Plan (jika ada) | Formulation | Grid issue dengan kategori, possibility cause, follow up, status |

**Tahap 4: Spec Inline & Finished Goods (Actor: Formulation Engineer)**

| Step | Aksi | Aktor | Sistem Respons |
|------|------|-------|----------------|
| 4.1 | Pilih Spec Inline dari dropdown (Oracle) | Formulation | Sistem load spec details, auto-fill version |
| 4.2 | Lihat Specification Details (paginated) | Formulation | Tabel parameter, test class, method, UOM, Min/Max/Target |
| 4.3 | Input Data Actual (per parameter × lot) | Formulation | Chart.js render, statistik dihitung |
| 4.4 | Track Issue (sama seperti Process Performance) | Formulation | – |
| 4.5 | Ulangi untuk tab Spec Finished Goods | Formulation | Struktur identik dengan Spec Inline |

**Tahap 5: Submit & Review (Actor: PSD Admin)**

| Step | Aksi | Aktor | Sistem Respons |
|------|------|-------|----------------|
| 5.1 | Formulation klik "Submit Evaluation" | Formulation | Status berubah ke "EVALUATION IN PROGRESS" |
| 5.2 | PSD Admin review data evaluasi | PSD Admin | – |
| 5.3 | PSD Admin beri Conclusion (OK/NOT OK) per issue | PSD Admin | – |
| 5.4 | PSD Admin input Remarks | PSD Admin | – |
| 5.5 | PSD Admin approve → status "HANDOVER TO PRODUCTION" | PSD Admin | Tasklist status berubah |

---

### 2.5 Business Rules & Logic

#### A. Rules Validasi – Master Process Parameter

| ID | Rule | Kondisi | Aksi Jika Gagal |
|----|------|---------|-----------------|
| MPP-V01 | Manufacturer wajib | `manufacturer == empty` | Block save, SweetAlert warning |
| MPP-V02 | Line wajib | `line == empty` | Block save, SweetAlert warning |
| MPP-V03 | Minimal 1 parameter | `parameters.length == 0` | Block save, SweetAlert warning |
| MPP-V04 | Parameter name wajib per row | `row.name == empty` | Row diabaikan saat save |

#### B. Rules Validasi – i-Clause

| ID | Rule | Kondisi | Aksi Jika Gagal |
|----|------|---------|-----------------|
| IC-V01 | Item Code wajib | `itemCode == empty` | Block submit |
| IC-V02 | Category wajib | `category == empty` | Block submit |
| IC-V03 | PIC wajib | `pic == empty` | Block submit |
| IC-V04 | Minimal 1 spec setup row | `specRows.length == 0` | Warning |
| IC-V05 | Actual value numeric (Process) | `isNaN(actual)` | Highlight cell |

#### C. Rules Status – i-Clause Tasklist

| ID | Kondisi | Status Hasil | Keterangan |
|----|---------|--------------|------------|
| IC-S01 | Task baru dibuat dari I2MS | PENDING SETUP | Belum ada data evaluasi |
| IC-S02 | Formulation mulai input data | EVALUATION IN PROGRESS | Sedang dalam proses evaluasi |
| IC-S03 | PSD Admin approve semua stage | HANDOVER TO PRODUCTION | Evaluasi selesai, siap produksi massal |

#### D. Rules Auto-Generate Data (i-Clause)

| ID | Rule | Keterangan |
|----|------|------------|
| IC-AG01 | Filter Batch/Lot by PRODUCT_CODE + ORG | Hanya lot yang sesuai item code dan manufacturer |
| IC-AG02 | Filter PRODUCTION_DATE in [FPA, FPA+3 months] | Hanya lot dalam window 3 bulan setelah FPA |
| IC-AG03 | Generate matrix: Parameter × Lot = Total Rows | Setiap parameter dikombinasikan dengan setiap lot |
| IC-AG04 | Parameter dari Master Process Parameter | Berdasarkan manufacturer + line yang cocok |
| IC-AG05 | UOM auto-fill dari parameter master | Tidak perlu input manual |

#### E. Rules Delete (Master Process Parameter)

| ID | Rule | Aksi |
|----|------|------|
| DEL-01 | User klik Delete | Tampilkan SweetAlert konfirmasi (icon: warning) |
| DEL-02 | User konfirmasi "Ya, Hapus!" | Hapus dari array, update localStorage, sync file |
| DEL-03 | User klik "Cancel" | Batalkan operasi |

#### F. Rules Auto-Sync (Master Process Parameter)

| ID | Kondisi | Aksi |
|----|---------|------|
| SYNC-01 | User klik "Enable Auto-Sync" | Buka file picker, load data dari JSON, aktifkan sync |
| SYNC-02 | Auto-Sync aktif + save/delete | Tulis otomatis ke file JSON via File System Access API |
| SYNC-03 | Auto-Sync tidak aktif + save | POST ke local server, fallback download JSON |

---

## 3. MODUL A: Master Process Parameter

### 3.1 Halaman List – Configuration List

**Path File**: `master_process_parameter.html` (view-list)

**Tujuan**: Menampilkan seluruh konfigurasi parameter proses dalam bentuk tabel dengan kemampuan CRUD.

#### 3.1.1 Action Bar

| Tombol              | Posisi | Fungsi                                                    |
|---------------------|--------|-----------------------------------------------------------|
| Enable Auto-Sync    | Kiri   | Aktifkan sinkronisasi real-time ke file JSON              |
| New Config          | Kanan  | Toggle ke view form (mode Create)                         |

**Tampilan Action Bar:**

![Action Bar – Master Process Parameter](screenshoot/mpp_01_list_action.png)

#### 3.1.2 Configuration List Table

**ID Tabel**: `configListBody`

| Kolom          | Field Key            | Render                                          | Sortable |
|----------------|----------------------|-------------------------------------------------|----------|
| NO             | (index)              | Nomor urut                                      | Tidak    |
| MANUFACTURER   | `manufacturerLabel`  | Text (e.g. "SHP - Sanghiang Perkasa")           | Tidak    |
| LINE           | `line`               | Text (e.g. "SHP-Line E")                        | Tidak    |
| STATUS         | `active`             | Badge: Active (hijau) / Inactive (abu-abu)      | Tidak    |
| ACTION         | –                    | Button: Edit (pencil) / Delete (trash)          | Tidak    |

**Tampilan Configuration List:**

![Configuration List – Master Process Parameter](screenshoot/mpp_02_list_full.png)

#### 3.1.3 Business Rules List

| Aksi           | Cara                              | Keterangan                                    |
|----------------|-----------------------------------|--------------------------------------------- |
| **Create**     | Klik tombol "New Config"          | Toggle ke form kosong                         |
| **Edit**       | Klik icon pencil di kolom Action  | Toggle ke form dengan data terisi             |
| **Delete**     | Klik icon trash di kolom Action   | Konfirmasi SweetAlert → hapus dari storage    |

---

### 3.2 Halaman Form – Parameter Configuration

**Path File**: `master_process_parameter.html` (view-form)

**Tujuan**: Form untuk membuat atau mengedit konfigurasi parameter proses. Terdiri dari header fields dan dynamic parameter table.

#### 3.2.1 Flow Diagram Create/Edit

```mermaid
flowchart TD
    START([User buka Form]) --> CHECK{"Mode?"}
    CHECK -->|"New Config"| DEFAULT["Reset form: Manufacturer = empty, Line = empty, Active = checked, Parameter table = empty"]
    CHECK -->|"Edit (editingId)"| LOAD["Load config by ID: Populate Manufacturer, Line, Active, Populate parameter rows"]

    DEFAULT --> FORM
    LOAD --> FORM

    FORM["User mengisi form: 1. Pilih Manufacturer, 2. Pilih Line (dependent), 3. Set Active, 4. Add Parameter rows"]

    FORM --> SAVE[/"Klik Save Configuration"/]
    SAVE --> VAL{"Validasi?"}
    VAL -->|"Manufacturer/Line kosong"| ERR1["SweetAlert: Pilih Manufacturer dan Line"]
    VAL -->|"No parameters"| ERR2["SweetAlert: Tambahkan minimal satu parameter"]
    ERR1 --> FORM
    ERR2 --> FORM
    VAL -->|"Lolos"| PERSIST["Simpan ke localStorage + sync"]
    PERSIST --> SWAL_OK["SweetAlert Success"]
    SWAL_OK --> REDIRECT["Toggle ke List view"]

    style START fill:#E3F2FD,stroke:#1976D2
    style REDIRECT fill:#E8F5E9,stroke:#388E3C
    style ERR1 fill:#FCE4EC,stroke:#C62828
    style ERR2 fill:#FCE4EC,stroke:#C62828
    style SWAL_OK fill:#E8F5E9,stroke:#388E3C
```

#### 3.2.2 Section Header Fields

![Form Header – Master Process Parameter](screenshoot/mpp_03_form_header.png)

| Field Name    | ID Elemen      | Tipe              | Mandatory | Default   | Keterangan                                          |
|---------------|----------------|-------------------|-----------|-----------|-----------------------------------------------------|
| Manufacturer  | `manufacturer` | Select (dropdown) | Ya        | (kosong)  | LOV: SHP, KMI, KAM, UJA                            |
| Line          | `line`         | Select (dropdown) | Ya        | (kosong)  | Dependent pada Manufacturer (LOV dynamic)           |
| Active        | `chkActive`    | Checkbox (switch) | Tidak     | Checked   | Toggle aktif/non-aktif konfigurasi                  |

**Manufacturer Options:**

| Kode | Label                           |
|------|---------------------------------|
| SHP  | SHP - Sanghiang Perkasa         |
| KMI  | KMI - Kalbe Morinaga Indonesia  |
| KAM  | KAM - Kalbe Milko Indonesia     |
| UJA  | UJA - Ultra Jaya                |

**Line Mapping (Dependent Dropdown):**

| Manufacturer | Lines Available                          |
|--------------|------------------------------------------|
| SHP          | SHP-Line A, SHP-Line E, SHP-Line D      |
| KMI          | KMI-Line A, KMI-Line B, KMI-Line C      |
| KAM          | KAM-Line A, KAM-Line F, KAM-Line G      |
| UJA          | UJA-Line Retort, UJA-Line UHT, UJA-Line Canning |

#### 3.2.3 Section Parameter List (Dynamic Table)

**ID Tabel**: `paramTable`

| Kolom           | Tipe              | LOV Source                    | Auto-fill | Keterangan                    |
|-----------------|-------------------|-------------------------------|-----------|-------------------------------|
| Parameter       | Select (dropdown) | LOV.parameters                | UOM       | Nama parameter proses         |
| UOM             | Text (readonly)   | –                             | –         | Auto-fill dari parameter      |
| Machine         | Select (dropdown) | LOV.machines                  | –         | Mesin yang digunakan          |
| Type Source Data| Select (dropdown) | LOV.sourceDataTypes           | –         | Logged / Free                 |
| Test Type       | Select (dropdown) | LOV.testTypes                 | –         | Numeric / Value / Text        |
| Action          | Buttons           | –                             | –         | Edit Row / Delete Row         |

**Tampilan Parameter Table:**

![Parameter Table – Master Process Parameter](screenshoot/mpp_04_form_params.png)

**LOV Parameter:**

| Parameter Name          | UOM (Auto-fill) |
|-------------------------|-----------------|
| Mixing Time             | Min             |
| Temperature Front Jaw   | C               |
| Yield                   | %               |
| Cleaning Change Over    | -               |
| Speed                   | RPM             |
| Pressure                | Bar             |
| Humidity                | %RH             |
| Weight Check            | g               |

**LOV Machine:**

| Machine Name |
|-------------|
| Filling A, Filling E, Filling F |
| Packing A1, Packing A2 |
| Mixing A, Mixing B, Mixing F |
| UHT A, UHT B, UHT C |
| Retort A, Retort B, Retort C |

**LOV Source Data Type:**

| Value  | Keterangan |
|--------|------------|
| Logged | Data tercatat otomatis dari mesin |
| Free   | Data diinput manual oleh operator |

**LOV Test Type:**

| Value   | Keterangan |
|---------|------------|
| Numeric | Nilai angka (measurable) |
| Value   | Nilai diskrit (pass/fail) |
| Text    | Nilai teks bebas |

#### 3.2.4 Section Action Buttons

| Tombol              | Posisi      | Fungsi                                    |
|---------------------|-------------|-------------------------------------------|
| Back to List        | Header kanan| Kembali ke list tanpa menyimpan           |
| Reset               | Footer kiri | Reset semua field ke default              |
| Save Configuration  | Footer kanan| Validasi dan simpan konfigurasi           |

---

## 4. MODUL B: i-Clause (Post-Launch Evaluation)

### 4.1 Halaman Dashboard – Tasklist i-Clause

**Path File**: `i-clause.html` (view-dashboard-wrap)

**Tujuan**: Menampilkan seluruh tasklist evaluasi post-launch dalam bentuk dashboard summary cards + tabel dengan filter per status.

#### 4.1.1 Dashboard Summary Cards

Terdapat **4 Card interaktif** di bagian atas:

| Card                    | Filter Code                | Warna Border | ID Counter     | Keterangan                    |
|-------------------------|----------------------------|--------------|----------------|-------------------------------|
| Total Tasklist          | `ALL`                      | Primary      | `cnt-all`      | Jumlah total semua task       |
| Pending Setup           | `PENDING SETUP`            | Warning      | `cnt-pending`  | Task belum di-setup           |
| Evaluation In Progress  | `EVALUATION IN PROGRESS`   | Info         | `cnt-progress` | Sedang dalam evaluasi         |
| Completed (Handover)    | `HANDOVER TO PRODUCTION`   | Success      | `cnt-completed`| Evaluasi selesai              |

**Tampilan Dashboard Cards:**

![Dashboard Cards – i-Clause](screenshoot/ic_01_dashboard_cards.png)

**Behaviour Card:**
- Klik Card → Card aktif memiliki class `active-card` (scale 1.05 + shadow).
- Tabel otomatis memfilter berdasarkan status.
- Card aktif pertama kali adalah **Total Tasklist**.
- Counter di-update secara dinamis saat data di-load.

#### 4.1.2 Tasklist Table

| Kolom          | Field Key    | Render                                              | Sortable |
|----------------|--------------|-----------------------------------------------------|----------|
| NO             | (index)      | Nomor urut                                          | Tidak    |
| PROJECT NO     | `prj`        | Text primary bold (e.g. "PRJ-26-001")               | Tidak    |
| PRODUCT NAME   | `name`       | Nama produk + item code dalam bracket               | Tidak    |
| CATEGORY       | `cat`        | Text (Powder/Liquid/Bar/etc)                        | Tidak    |
| DATE OF FPA    | `fpa`        | Format tanggal (YYYY-MM-DD)                         | Tidak    |
| STATUS         | `status`     | Badge berwarna sesuai status                        | Tidak    |
| ACTION         | –            | Button: Edit/Review (pencil icon)                   | Tidak    |

**Tampilan Tasklist:**

![Tasklist Table – i-Clause](screenshoot/ic_02_dashboard_table.png)

**Badge Status Colors:**

| Status                    | Badge Class          | Warna     |
|---------------------------|----------------------|-----------|
| PENDING SETUP             | `bg-warning text-dark` | Kuning  |
| EVALUATION IN PROGRESS    | `bg-info`            | Biru      |
| HANDOVER TO PRODUCTION    | `bg-success`         | Hijau     |

---

### 4.2 Halaman Form – i-Clause Form Evaluation (Wizard)

**Path File**: `i-clause.html` (view-form)

**Tujuan**: Form evaluasi multi-step dengan wizard 2 langkah. Step 1 untuk setup project & item, Step 2 untuk input data evaluasi dalam 4 tab.

#### 4.2.1 Wizard Navigation

| Step | Label                      | Icon              | Keterangan                              |
|------|----------------------------|-------------------|-----------------------------------------|
| 1    | Project & Item Detail      | fa-info-circle    | Setup identitas project dan item        |
| 2    | Evaluation Process Data    | fa-chart-line     | Input data evaluasi (4 tab)             |

**Progress Bar:** Horizontal progress bar yang berubah dari 0% (Step 1) ke 100% (Step 2).

**Tampilan Wizard:**

![Wizard Navigation – i-Clause](screenshoot/ic_03_form_wizard.png)

#### 4.2.2 Wizard Step 1 – Project & Item Detail

##### Accordion 1: Project Description (I2MS Data)

| Field Name          | ID Elemen        | Tipe     | Mandatory | Editable | Keterangan                          |
|---------------------|------------------|----------|-----------|----------|-------------------------------------|
| Project No.         | `inpProjectNo`   | Text     | –         | Readonly | Auto-populated dari I2MS            |
| Project Type        | `inpProjectType` | Text     | –         | Readonly | Auto-populated dari I2MS            |
| Project Description | `inpProjectDesc` | Text     | –         | Readonly | Auto-populated dari I2MS            |
| Manufacturer        | `inpManufacturer`| Text     | –         | Readonly | Auto-populated dari I2MS            |
| Date of FPA         | `inpFpa`         | Text     | –         | Readonly | Auto-populated dari I2MS            |

**Tampilan Project Description:**

![Project Description – i-Clause](screenshoot/ic_04_form_project.png)

##### Accordion 2: Item Configuration

| Field Name            | ID Elemen      | Tipe                    | Mandatory | Default   | Keterangan                              |
|-----------------------|----------------|-------------------------|-----------|-----------|----------------------------------------|
| Item Code             | `inpItemCode`  | Select (Tom Select)     | Ya        | (kosong)  | Searchable dropdown dari Oracle DB      |
| Item Code Production  | `inpProductName`| Text                   | –         | (auto)    | Auto-generate dari Item Code selected   |
| Category              | `inpCategory`  | Select (dropdown)       | Ya        | (kosong)  | Powder/Liquid/Bar/Biscuit/Puff/Wafer    |

**Category Options:**

| Value   |
|---------|
| Powder  |
| Liquid  |
| Bar     |
| Biscuit |
| Puff    |
| Wafer   |

##### Accordion 3: Project PIC & Reviewers

| Field Name  | ID Elemen | Tipe              | Mandatory | Keterangan                          |
|-------------|-----------|-------------------|-----------|-------------------------------------|
| PIC Project | `inpPIC`  | Select (dropdown) | Ya        | Auto-fill Department on change      |
| Department  | `inpDept` | Text (readonly)   | –         | Auto-populated dari PIC selection   |

**Setup PIC Review Evaluation Table:**

| Evaluation Stage                    | Assigned PIC (dropdown)     |
|-------------------------------------|-----------------------------|
| Process Performance Review          | LOV PIC users               |
| Specification Inline Process Review | LOV PIC users               |
| Specification Finished Goods Review | LOV PIC users               |
| Specification Validation Review     | LOV PIC users               |

**Tampilan PIC & Reviewers:**

![PIC & Reviewers – i-Clause](screenshoot/ic_05_form_pic.png)

---

#### 4.2.3 Wizard Step 2 – Evaluation Process Data

Step 2 memiliki **4 tab evaluasi**:

| Tab | ID Tab        | Label                        | Icon              | Keterangan                              |
|-----|---------------|------------------------------|-------------------|-----------------------------------------|
| 1   | `tab-process` | Process Performance Review   | fa-cogs           | Evaluasi parameter proses produksi      |
| 2   | `tab-inline`  | Spec Inline Process          | fa-tasks          | Evaluasi spesifikasi inline process     |
| 3   | `tab-fg`      | Spec Finished Goods          | fa-box-open       | Evaluasi spesifikasi finished goods     |
| 4   | `tab-valid`   | Spec Validation              | fa-check-double   | Validasi spesifikasi final              |

**Tampilan Tab Navigation:**

![Evaluation Tabs – i-Clause](screenshoot/ic_06_form_tabs.png)

---

##### Tab 1: Process Performance Review

**Sub-section A: Standard Specification Setup**

Accordion collapsible yang berisi tabel setup spesifikasi standar.

| Kolom     | ID Class      | Tipe              | Keterangan                                    |
|-----------|---------------|-------------------|-----------------------------------------------|
| PARAMETER | `spec-param`  | Select (dropdown) | LOV dari Master Process Parameter             |
| UOM       | `spec-uom`    | Badge (readonly)  | Auto-fill dari parameter selected             |
| MACHINE   | `spec-machine`| Badge (readonly)  | Auto-fill dari parameter selected             |
| LINE      | `spec-line`   | Select (dropdown) | ALL / Line 1 / Line 2 / etc (dynamic)        |
| MIN       | `spec-min`    | Number input      | Batas minimum spesifikasi                     |
| MAX       | `spec-max`    | Number input      | Batas maksimum spesifikasi                    |
| TARGET    | `spec-target` | Number input      | Nilai target spesifikasi                      |
| ACT       | –             | Button (delete)   | Hapus row                                     |

**Tampilan Spec Setup:**

![Spec Setup – Process Performance](screenshoot/ic_07_form_spec_setup.png)

**Sub-section B: Data Performance Evaluation**

Terdiri dari:
1. **Filter Panel (kiri)**: Line Filter, Machine Filter, Parameter Selector (multi-select)
2. **Chart Area (kanan)**: Chart.js line chart multi-parameter dengan reference lines
3. **Statistics Cards**: AVG, StdDev, Min, Max per parameter yang dipilih
4. **Proof Card**: Menampilkan total parameter, total BO/Lot, total row generated

**Tampilan Data Performance:**

![Data Performance – Process Performance](screenshoot/ic_08_form_performance.png)

**Sub-section C: Actual Data Input Table**

| Kolom          | ID Class       | Tipe              | Keterangan                              |
|----------------|----------------|-------------------|-----------------------------------------|
| No             | –              | Number            | Nomor urut                              |
| Parameter      | `perf-param`   | Select (dropdown) | Parameter yang dievaluasi               |
| UOM            | –              | Badge             | Auto dari parameter                     |
| Machine        | `perf-machine` | Badge             | Auto dari parameter                     |
| No. BO         | `input-bo`     | Text input        | Batch Order number (auto-derive)        |
| Lot Number     | `input-lot`    | Text input        | Lot number (auto-derive)                |
| Tgl Produksi   | `lot-tgl`      | Date (readonly)   | Auto-fill dari BO/Lot mapping           |
| Line           | `lot-line`     | Select            | Production line                         |
| Actual         | `perf-actual`  | Number input      | Nilai aktual yang diukur               |
| Act            | –              | Button (delete)   | Hapus row                               |

**Fitur Upload Data:**
- Download Template (Excel)
- Upload Data (Excel/CSV) → Preview Modal → Confirm & Inject

**Sub-section D: Issue & Action Plan Tracker**

| Kolom              | Tipe              | Keterangan                                    |
|--------------------|-------------------|-----------------------------------------------|
| No                 | Number            | Nomor urut                                    |
| Issue Detail       | Textarea          | Deskripsi issue (max 500 char)                |
| Issue Category     | Select            | BDKT Unstandard / Yield Unstandard / Nutfact Unstandard |
| Possibility Cause: RM | Textarea       | Kemungkinan penyebab dari Raw Material        |
| Possibility Cause: PM | Textarea       | Kemungkinan penyebab dari Packaging Material  |
| Possibility Cause: Process | Textarea  | Kemungkinan penyebab dari Proses              |
| Possibility Cause: FG | Textarea       | Kemungkinan penyebab dari Finished Goods      |
| Follow Up          | Textarea          | Detail follow up                              |
| Action Plan        | Textarea          | Rencana tindakan                              |
| Status             | Select            | InProcess / Need Follow Up / Closed           |
| Evidence           | File input        | Upload bukti (image/PDF)                      |
| Conclusion (Admin) | Select (disabled) | OK / NOT OK (hanya PSD Admin)                 |
| Remarks (Admin)    | Textarea (disabled)| Catatan dari PSD Admin                        |
| Act                | Button (delete)   | Hapus row                                     |

**Toggle Issue:** Radio button "Apakah ada Issue?" (Ya/Tidak) → enable/disable grid.

**Tampilan Issue Tracker:**

![Issue Tracker – Process Performance](screenshoot/ic_09_form_issue.png)

---

##### Tab 2: Spec Inline Process

Struktur identik dengan Tab 1 (Process Performance) namun data diambil dari **Oracle Spec Master** (bukan Master Process Parameter).

**Perbedaan utama:**
- Parameter dropdown di-populate dari Spec Oracle yang dipilih (bukan dari Master Process Parameter)
- Terdapat dropdown "Input Spec Inline" (Tom Select, searchable) untuk memilih spesifikasi
- Terdapat field "Spec Version" (readonly, auto-fill)
- Terdapat accordion "Specification Details" yang menampilkan detail spec dari Oracle (paginated)

**Specification Details Table:**

| Kolom      | Keterangan                              |
|------------|-----------------------------------------|
| PARAMETER  | Nama parameter dari spec Oracle         |
| TEST CLASS | Badge: Physical/Chemical/Micro/Instr    |
| METHOD     | Metode pengujian                        |
| UOM        | Unit of Measure                         |
| MIN        | Batas minimum                           |
| MAX        | Batas maksimum                          |
| TARGET     | Nilai target                            |
| DETAIL     | Keterangan tambahan                     |

**Tampilan Spec Inline:**

![Spec Inline Process – i-Clause](screenshoot/ic_10_form_inline.png)

---

##### Tab 3: Spec Finished Goods

Struktur **identik** dengan Tab 2 (Spec Inline Process) namun untuk spesifikasi Finished Goods.

**Perbedaan:**
- Dropdown spec: `inpSpecFG` (terpisah dari inline)
- Data actual dan chart terpisah dari inline
- Issue tracker terpisah

**Tampilan Spec Finished Goods:**

![Spec Finished Goods – i-Clause](screenshoot/ic_11_form_fg.png)

---

##### Tab 4: Spec Validation

Placeholder untuk pengisian data Validation. Saat ini menampilkan pesan:
> "Specification Validation Review Data – Area ini digunakan untuk pengisian data Validation."

**Tampilan Spec Validation:**

![Spec Validation – i-Clause](screenshoot/ic_12_form_validation.png)

---

#### 4.2.4 Form Action Buttons

| Tombol              | Posisi         | Fungsi                                    |
|---------------------|----------------|-------------------------------------------|
| Back                | Header kiri    | Kembali ke dashboard tanpa menyimpan      |
| Save Draft          | Header kanan   | Simpan draft evaluasi                     |
| Previous Step       | Footer kiri    | Kembali ke Wizard Step 1                  |
| Submit Evaluation   | Footer kanan   | Submit evaluasi ke PSD Admin              |

---

## 5. Aturan Bisnis Umum

### 5.1 Validasi Form – Master Process Parameter

| Field        | Rule                          | Pesan Error                                              |
|--------------|-------------------------------|----------------------------------------------------------|
| Manufacturer | Wajib dipilih                 | "Pilih Manufacturer dan Line terlebih dahulu."           |
| Line         | Wajib dipilih                 | "Pilih Manufacturer dan Line terlebih dahulu."           |
| Parameters   | Minimal 1 row dengan nama     | "Tambahkan minimal satu parameter sebelum menyimpan."    |

### 5.2 Validasi Form – i-Clause

| Field        | Rule                          | Pesan Error                                              |
|--------------|-------------------------------|----------------------------------------------------------|
| Item Code    | Wajib dipilih                 | "Item Code wajib dipilih."                               |
| Category     | Wajib dipilih                 | "Category wajib dipilih."                                |
| PIC Project  | Wajib dipilih                 | "PIC Project wajib dipilih."                             |

### 5.3 Delete Confirmation (Semua Modul)

| Komponen     | Keterangan                                                |
|--------------|-----------------------------------------------------------|
| Icon         | Warning (segitiga kuning)                                 |
| Title        | "Hapus Konfigurasi?" / "Hapus Data?"                     |
| Text         | "Data ini tidak bisa dikembalikan."                       |
| Confirm Btn  | "Ya, Hapus!" (merah)                                     |
| Cancel Btn   | "Cancel" (abu-abu)                                       |
| On Confirm   | Hapus data → SweetAlert success "Dihapus!"               |

### 5.4 Save Confirmation

| Komponen     | Keterangan                                                |
|--------------|-----------------------------------------------------------|
| Icon         | Success (centang hijau)                                   |
| Title        | "Berhasil Disimpan!"                                      |
| Text         | "Konfigurasi tersimpan." / "Data telah tersinkronisasi."  |
| Timer        | Auto-close 1500-2000ms                                    |

### 5.5 Auto-Derive Logic (BO ↔ Lot Number)

| Input        | Auto-fill                                                 |
|--------------|-----------------------------------------------------------|
| Lot Number   | → No. BO, Tgl Produksi, Line (dari mapping database)     |
| No. BO       | → Lot Number, Tgl Produksi, Line (reverse lookup)        |

---

## 6. Hak Akses & Peran Pengguna

| Fitur                              | Formulation Engineer | PSD Admin | Production Manager |
|------------------------------------|:-------------------:|:---------:|:-----------------:|
| View Master Process Parameter      | ✅                  | ✅        | ❌                |
| Create/Edit/Delete Config          | ✅                  | ✅        | ❌                |
| Enable Auto-Sync                   | ✅                  | ✅        | ❌                |
| View i-Clause Dashboard            | ✅                  | ✅        | ✅                |
| Open/Edit Evaluation Form          | ✅                  | ✅        | ❌                |
| Setup Spec (Min/Max/Target)        | ✅                  | ✅        | ❌                |
| Input Data Actual                  | ✅                  | ❌        | ✅                |
| Upload Data Excel                  | ✅                  | ❌        | ✅                |
| Add/Edit Issue                     | ✅                  | ❌        | ❌                |
| Input Conclusion (OK/NOT OK)       | ❌                  | ✅        | ❌                |
| Input Remarks                      | ❌                  | ✅        | ❌                |
| Submit Evaluation                  | ✅                  | ❌        | ❌                |
| Approve Handover                   | ❌                  | ✅        | ❌                |

---

## 7. Struktur Database & ERD

### 7.1 ERD Diagram

```mermaid
erDiagram
    master_process_configs {
        UUID id PK "Primary key"
        VARCHAR manufacturer "Kode manufacturer (SHP/KMI/KAM/UJA)"
        VARCHAR manufacturer_label "Label lengkap manufacturer"
        VARCHAR line "Nama line produksi"
        BOOLEAN active "Status aktif/non-aktif"
        TIMESTAMP created_at "Tanggal dibuat"
        TIMESTAMP updated_at "Tanggal diupdate"
    }

    master_process_parameters {
        UUID id PK "Primary key"
        UUID config_id FK "FK ke master_process_configs"
        VARCHAR name "Nama parameter"
        VARCHAR uom "Unit of Measure"
        VARCHAR machine "Nama mesin"
        VARCHAR source_data_type "Logged / Free"
        VARCHAR test_type "Numeric / Value / Text"
    }

    iclause_tasks {
        UUID id PK "Primary key"
        VARCHAR project_no "Nomor project dari I2MS"
        VARCHAR item_code "Item code dari Oracle"
        VARCHAR product_name "Nama produk"
        VARCHAR category "Powder/Liquid/Bar/etc"
        DATE fpa_date "Date of First Production Approval"
        VARCHAR status "PENDING SETUP / EVALUATION IN PROGRESS / HANDOVER TO PRODUCTION"
        VARCHAR pic_id FK "FK ke users"
        VARCHAR manufacturer "Kode manufacturer"
        TIMESTAMP created_at "Tanggal dibuat"
        TIMESTAMP updated_at "Tanggal diupdate"
    }

    iclause_pic_reviewers {
        UUID id PK "Primary key"
        UUID task_id FK "FK ke iclause_tasks"
        VARCHAR evaluation_stage "Nama stage evaluasi"
        VARCHAR pic_id FK "FK ke users"
    }

    iclause_spec_setup {
        UUID id PK "Primary key"
        UUID task_id FK "FK ke iclause_tasks"
        VARCHAR tab_type "process / inline / fg"
        VARCHAR parameter "Nama parameter"
        VARCHAR uom "Unit of Measure"
        VARCHAR machine "Nama mesin"
        VARCHAR line "Production line"
        DECIMAL min_value "Batas minimum"
        DECIMAL max_value "Batas maksimum"
        DECIMAL target_value "Nilai target"
    }

    iclause_actual_data {
        UUID id PK "Primary key"
        UUID task_id FK "FK ke iclause_tasks"
        VARCHAR tab_type "process / inline / fg"
        VARCHAR parameter "Nama parameter"
        VARCHAR machine "Nama mesin"
        VARCHAR batch_no "Batch Order number"
        VARCHAR lot_number "Lot number"
        DATE production_date "Tanggal produksi"
        VARCHAR line "Production line"
        DECIMAL actual_value "Nilai aktual"
    }

    iclause_issues {
        UUID id PK "Primary key"
        UUID task_id FK "FK ke iclause_tasks"
        VARCHAR tab_type "process / inline / fg"
        TEXT issue_detail "Deskripsi issue"
        VARCHAR issue_category "Kategori issue"
        TEXT cause_rm "Possibility cause: RM"
        TEXT cause_pm "Possibility cause: PM"
        TEXT cause_process "Possibility cause: Process"
        TEXT cause_fg "Possibility cause: FG"
        TEXT follow_up "Detail follow up"
        TEXT action_plan "Rencana tindakan"
        VARCHAR status "InProcess / Need Follow Up / Closed"
        VARCHAR evidence_path "Path file evidence"
        VARCHAR conclusion "OK / NOT OK (PSD Admin)"
        TEXT remarks "Remarks dari PSD Admin"
    }

    master_process_configs ||--o{ master_process_parameters : "has many"
    iclause_tasks ||--o{ iclause_pic_reviewers : "has many"
    iclause_tasks ||--o{ iclause_spec_setup : "has many"
    iclause_tasks ||--o{ iclause_actual_data : "has many"
    iclause_tasks ||--o{ iclause_issues : "has many"
```

---

### 7.2 Data Model – master_process_configs

| Field              | Tipe         | Nullable | Keterangan                              |
|--------------------|--------------|----------|-----------------------------------------|
| id                 | UUID         | Tidak    | Primary key                             |
| manufacturer       | VARCHAR(10)  | Tidak    | Kode manufacturer (SHP/KMI/KAM/UJA)    |
| manufacturer_label | VARCHAR(100) | Ya       | Label lengkap (e.g. "SHP - Sanghiang Perkasa") |
| line               | VARCHAR(50)  | Tidak    | Nama line produksi                      |
| active             | BOOLEAN      | Tidak    | Default: true                           |
| created_at         | TIMESTAMP    | Ya       | Auto-generated                          |
| updated_at         | TIMESTAMP    | Ya       | Auto-generated                          |

### 7.3 Data Model – master_process_parameters

| Field            | Tipe         | Nullable | Keterangan                              |
|------------------|--------------|----------|-----------------------------------------|
| id               | UUID         | Tidak    | Primary key                             |
| config_id        | UUID         | Tidak    | FK ke master_process_configs            |
| name             | VARCHAR(100) | Tidak    | Nama parameter (e.g. "Temperature Front Jaw") |
| uom              | VARCHAR(20)  | Ya       | Unit of Measure (e.g. "C", "RPM")       |
| machine          | VARCHAR(50)  | Ya       | Nama mesin (e.g. "Filling E")           |
| source_data_type | VARCHAR(20)  | Ya       | "Logged" atau "Free"                    |
| test_type        | VARCHAR(20)  | Ya       | "Numeric", "Value", atau "Text"         |

### 7.4 Data Model – iclause_tasks

| Field         | Tipe         | Nullable | Keterangan                              |
|---------------|--------------|----------|-----------------------------------------|
| id            | UUID         | Tidak    | Primary key                             |
| project_no    | VARCHAR(20)  | Tidak    | Nomor project dari I2MS                 |
| item_code     | VARCHAR(20)  | Ya       | Item code dari Oracle                   |
| product_name  | VARCHAR(200) | Ya       | Nama produk                             |
| category      | VARCHAR(20)  | Ya       | Powder/Liquid/Bar/Biscuit/Puff/Wafer    |
| fpa_date      | DATE         | Tidak    | Date of First Production Approval       |
| status        | VARCHAR(30)  | Tidak    | Status evaluasi                         |
| pic_id        | VARCHAR(10)  | Ya       | FK ke users                             |
| manufacturer  | VARCHAR(10)  | Ya       | Kode manufacturer                       |
| created_at    | TIMESTAMP    | Ya       | Auto-generated                          |
| updated_at    | TIMESTAMP    | Ya       | Auto-generated                          |

### 7.5 Data Master – LOV

**Manufacturers:**

| Kode | Label                           |
|------|---------------------------------|
| SHP  | SHP - Sanghiang Perkasa         |
| KMI  | KMI - Kalbe Morinaga Indonesia  |
| KAM  | KAM - Kalbe Milko Indonesia     |
| UJA  | UJA - Ultra Jaya                |

**Parameters:**

| Name                    | UOM  |
|-------------------------|------|
| Mixing Time             | Min  |
| Temperature Front Jaw   | C    |
| Yield                   | %    |
| Cleaning Change Over    | -    |
| Speed                   | RPM  |
| Pressure                | Bar  |
| Humidity                | %RH  |
| Weight Check            | g    |

**Issue Categories:**

| Value               |
|---------------------|
| BDKT Unstandard     |
| Yield Unstandard    |
| Nutfact Unstandard  |

**Issue Status:**

| Value           |
|-----------------|
| InProcess       |
| Need Follow Up  |
| Closed          |

---

## 8. Integrasi Antar Modul

### 8.1 Arsitektur Integrasi

```mermaid
graph TB
    subgraph CLIENT["🖥️ Browser Client"]
        direction TB
        A["Blade Views + Vuexy Theme"]
        B["Chart.js + Tom Select + SheetJS"]
        C["SweetAlert2"]
    end

    subgraph LARAVEL["⚙️ Laravel 11 Application"]
        direction TB
        D["Controllers"]
        E["Eloquent Models"]
        F["Services"]
    end

    subgraph ORACLE["🗄️ Oracle Database"]
        direction TB
        G["Item Master"]
        H["Spec Master"]
        I["Batch/Lot Data"]
    end

    subgraph SQLITE["🗄️ SQLite (Local)"]
        direction TB
        J["master_process_configs"]
        K["iclause_tasks"]
        L["iclause_actual_data"]
        M["iclause_issues"]
    end

    subgraph I2MS["📋 I2MS System"]
        direction TB
        N["Project Data"]
    end

    CLIENT -->|"HTTP Request"| LARAVEL
    LARAVEL -->|"Eloquent Query"| SQLITE
    LARAVEL -->|"Oracle Driver"| ORACLE
    LARAVEL -->|"API Call"| I2MS
    LARAVEL -->|"Blade Response"| CLIENT

    style CLIENT fill:#FFF9C4,stroke:#FBC02D,color:#333
    style LARAVEL fill:#E3F2FD,stroke:#1976D2,color:#333
    style ORACLE fill:#FCE4EC,stroke:#C62828,color:#333
    style SQLITE fill:#E8F5E9,stroke:#388E3C,color:#333
    style I2MS fill:#F3E5F5,stroke:#7B1FA2,color:#333
```

### 8.2 Mapping Integrasi

| Source System | Data | Digunakan Di | Keterangan |
|---------------|------|--------------|------------|
| I2MS | Project No, Type, Description, Manufacturer, FPA | i-Clause Dashboard & Form | Readonly, auto-populated |
| Oracle | Item Code, Description | i-Clause Form (Item Configuration) | Searchable dropdown |
| Oracle | Spec Name, Version, Details (parameter, min, max, target) | i-Clause Form (Spec Inline & FG) | Paginated detail view |
| Oracle | Batch/Lot, Production Date, Production Line, ORG | i-Clause Form (Auto-generate BO) | Filtered by item code + FPA window |
| Master Process Parameter | Parameter, UOM, Machine, Line | i-Clause Form (Spec Setup & Actual Data) | Auto-generate matrix |

### 8.3 Flow Integrasi Master Process Parameter → i-Clause

```
1. Admin setup konfigurasi di Master Process Parameter
   → Simpan: Manufacturer + Line + [Parameter, UOM, Machine, SourceType, TestType]

2. Formulation buka i-Clause Form
   → Sistem baca Manufacturer dari I2MS project data
   → Sistem query Master Process Parameter WHERE manufacturer = X AND line = Y

3. Sistem auto-generate:
   a. Spec Setup table (Parameter + UOM + Machine dari master)
   b. Actual Data Input table (Parameter × Batch/Lot matrix)

4. Formulation input actual values
   → Chart.js render performa vs spec (min/max/target)
   → Statistik dihitung otomatis (AVG, StdDev, Min, Max)
```

---

## Lampiran

### A. Seed Data – Master Process Parameter

```json
[
  {
    "id": "CFG-002",
    "manufacturer": "SHP",
    "manufacturerLabel": "SHP - Sanghiang Perkasa",
    "line": "SHP-Line E",
    "active": true,
    "parameters": [
      { "name": "Temperature Front Jaw", "uom": "C", "machine": "Filling E", "sourceDataType": "Logged", "testType": "Numeric" },
      { "name": "Speed", "uom": "RPM", "machine": "Filling E", "sourceDataType": "Logged", "testType": "Numeric" },
      { "name": "Pressure", "uom": "Bar", "machine": "Filling E", "sourceDataType": "Logged", "testType": "Numeric" },
      { "name": "Yield", "uom": "%", "machine": "Packing A2", "sourceDataType": "Free", "testType": "Numeric" }
    ]
  }
]
```

### B. Seed Data – i-Clause Tasklist

```json
[
  { "id": 1, "prj": "PRJ-26-001", "item": "MSGMB004", "name": "CHIL SCHOOL GOLD HONEY 2X390 G", "cat": "Powder", "fpa": "2026-02-15", "status": "EVALUATION IN PROGRESS", "pic": "USR01" },
  { "id": 2, "prj": "PRJ-26-002", "item": "", "name": "Not yet mapped", "cat": "", "fpa": "2026-03-01", "status": "PENDING SETUP", "pic": "USR02" },
  { "id": 3, "prj": "PRJ-26-003", "item": "MSGMC004", "name": "CHIL SCHOOL GOLD HONEY 4X390 G", "cat": "Powder", "fpa": "2026-03-20", "status": "EVALUATION IN PROGRESS", "pic": "USR01" },
  { "id": 4, "prj": "PRJ-26-004", "item": "FG003", "name": "Entrasol Active VAN 400Gr", "cat": "Powder", "fpa": "2026-04-10", "status": "HANDOVER TO PRODUCTION", "pic": "USR03" }
]
```

---

*— End of Document —*
