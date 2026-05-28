"""
capture_screenshots.py
======================
Mengambil screenshot halaman prototype CMS SRMS (News & Article + Project)
menggunakan Playwright.

Run:
    py capture_screenshots.py

Requirements:
    pip install playwright
    playwright install chromium
"""
import sys, io, os, time
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

from playwright.sync_api import sync_playwright

# ──────────────────────────────────────────────────
# PATHS
# ──────────────────────────────────────────────────
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
CMS_DIR = os.path.abspath(os.path.join(SCRIPT_DIR, '..', '..', '..'))
SHOTS_DIR = os.path.join(SCRIPT_DIR, 'screenshoot')
os.makedirs(SHOTS_DIR, exist_ok=True)

# URLs (file protocol)
NA_INDEX_URL = 'file:///' + CMS_DIR.replace('\\', '/') + '/CMS/NewsArticle/Index.html'
NA_CREATE_URL = 'file:///' + CMS_DIR.replace('\\', '/') + '/CMS/NewsArticle/Create.html'
NA_DETAIL_URL = 'file:///' + CMS_DIR.replace('\\', '/') + '/CMS/NewsArticle/Detail.html'

PRJ_INDEX_URL = 'file:///' + CMS_DIR.replace('\\', '/') + '/CMS/Project/Index.html'
PRJ_CREATE_URL = 'file:///' + CMS_DIR.replace('\\', '/') + '/CMS/Project/Create.html'
PRJ_DETAIL_URL = 'file:///' + CMS_DIR.replace('\\', '/') + '/CMS/Project/Detail.html'

WAIT_MS = 3000  # wait after page load for JS to settle


def shot(page, filename: str, full: bool = True):
    path = os.path.join(SHOTS_DIR, filename)
    page.screenshot(path=path, full_page=full)
    size = os.path.getsize(path)
    print(f'   [OK] {filename}  ({size:,} bytes)')


def capture_news_article(ctx):
    """Capture screenshots for News & Article module."""
    print('\n' + '=' * 50)
    print('  NEWS & ARTICLE MODULE')
    print('=' * 50)

    # ─────────────────────────────────────────
    # 1. INDEX PAGE - Cards
    # ─────────────────────────────────────────
    print('\n[1] Index – Dashboard Cards')
    pg = ctx.new_page()
    pg.goto(NA_INDEX_URL, wait_until='networkidle', timeout=20000)
    pg.wait_for_timeout(WAIT_MS)
    shot(pg, 'na_01_index_cards.png', full=False)

    # ─────────────────────────────────────────
    # 2. INDEX PAGE - Full
    # ─────────────────────────────────────────
    print('\n[2] Index – Full Page')
    shot(pg, 'na_02_index_full.png', full=True)
    pg.close()

    # ─────────────────────────────────────────
    # 3. CREATE PAGE - Basic Info
    # ─────────────────────────────────────────
    print('\n[3] Create – Basic Information')
    pg = ctx.new_page()
    pg.goto(NA_CREATE_URL, wait_until='networkidle', timeout=20000)
    pg.wait_for_timeout(WAIT_MS)
    shot(pg, 'na_03_create_basic.png', full=False)

    # ─────────────────────────────────────────
    # 4. CREATE PAGE - Sidebar
    # ─────────────────────────────────────────
    print('\n[4] Create – Sidebar (Actions & Schedule)')
    shot(pg, 'na_04_create_sidebar.png', full=True)
    pg.close()

    # ─────────────────────────────────────────
    # 5. DETAIL PAGE
    # ─────────────────────────────────────────
    print('\n[5] Detail – Full Page')
    pg = ctx.new_page()
    # Use first item ID from seed data
    detail_url = NA_DETAIL_URL + '?id=a1b2c3d4-e5f6-7890-abcd-ef1234567801'
    pg.goto(detail_url, wait_until='networkidle', timeout=20000)
    pg.wait_for_timeout(WAIT_MS)
    shot(pg, 'na_05_detail_full.png', full=True)
    pg.close()


def capture_project(ctx):
    """Capture screenshots for Project module."""
    print('\n' + '=' * 50)
    print('  PROJECT MODULE')
    print('=' * 50)

    # ─────────────────────────────────────────
    # 1. INDEX PAGE - Cards
    # ─────────────────────────────────────────
    print('\n[1] Index – Dashboard Cards')
    pg = ctx.new_page()
    pg.goto(PRJ_INDEX_URL, wait_until='networkidle', timeout=20000)
    pg.wait_for_timeout(WAIT_MS)
    shot(pg, 'prj_01_index_cards.png', full=False)

    # ─────────────────────────────────────────
    # 2. INDEX PAGE - Full
    # ─────────────────────────────────────────
    print('\n[2] Index – Full Page')
    shot(pg, 'prj_02_index_full.png', full=True)
    pg.close()

    # ─────────────────────────────────────────
    # 3. CREATE PAGE - Basic Info
    # ─────────────────────────────────────────
    print('\n[3] Create – Basic Information')
    pg = ctx.new_page()
    pg.goto(PRJ_CREATE_URL, wait_until='networkidle', timeout=20000)
    pg.wait_for_timeout(WAIT_MS)
    shot(pg, 'prj_03_create_basic.png', full=False)

    # ─────────────────────────────────────────
    # 4. CREATE PAGE - Sidebar
    # ─────────────────────────────────────────
    print('\n[4] Create – Sidebar (Actions & Image)')
    shot(pg, 'prj_04_create_sidebar.png', full=True)
    pg.close()

    # ─────────────────────────────────────────
    # 5. DETAIL PAGE
    # ─────────────────────────────────────────
    print('\n[5] Detail – Full Page')
    pg = ctx.new_page()
    # Use first item ID from seed data
    detail_url = PRJ_DETAIL_URL + '?id=prj-0001-a1b2-c3d4-e5f6-789012340001'
    pg.goto(detail_url, wait_until='networkidle', timeout=20000)
    pg.wait_for_timeout(WAIT_MS)
    shot(pg, 'prj_05_detail_full.png', full=True)
    pg.close()


def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        ctx = browser.new_context(viewport={'width': 1440, 'height': 900})

        capture_news_article(ctx)
        capture_project(ctx)

        browser.close()

    print('\n' + '=' * 50)
    print(f'  [DONE] Semua screenshot tersimpan di:')
    print(f'  {SHOTS_DIR}')
    screenshots = [f for f in os.listdir(SHOTS_DIR) if f.endswith('.png')]
    screenshots.sort()
    print(f'  Total: {len(screenshots)} file')
    for s in screenshots:
        print(f'    - {s}')
    print('=' * 50)


if __name__ == '__main__':
    print('=' * 60)
    print('  CAPTURE SCREENSHOTS – CMS SRMS (News & Article + Project)')
    print('=' * 60)
    run()
