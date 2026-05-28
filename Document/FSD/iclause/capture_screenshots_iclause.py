"""
capture_screenshots_iclause.py
==============================
Mengambil screenshot halaman prototype i-Clause dan Master Process Parameter
menggunakan Playwright.

Run:
    py capture_screenshots_iclause.py

Requirements:
    pip install playwright
    playwright install chromium
"""
import sys, io, os
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

from playwright.sync_api import sync_playwright

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROTOTYPE_DIR = os.path.abspath(os.path.join(SCRIPT_DIR, '..', '..', '..'))
SHOTS_DIR = os.path.join(SCRIPT_DIR, 'screenshoot')
os.makedirs(SHOTS_DIR, exist_ok=True)

WAIT_MS = 3000

def shot(page, filename, full=True):
    path = os.path.join(SHOTS_DIR, filename)
    page.screenshot(path=path, full_page=full)
    print(f'   [OK] {filename}  ({os.path.getsize(path):,} bytes)')


def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        ctx = browser.new_context(viewport={'width': 1440, 'height': 900})

        base_url = 'file:///' + PROTOTYPE_DIR.replace('\\', '/')

        # === MODUL: Master Process Parameter ===
        print('\n=== Master Process Parameter ===')
        pg = ctx.new_page()
        pg.goto(f'{base_url}/master_process_parameter.html',
                wait_until='networkidle', timeout=20000)
        pg.wait_for_timeout(WAIT_MS)

        # List view - action bar
        shot(pg, 'mpp_01_list_action.png', full=False)
        # List view - full
        shot(pg, 'mpp_02_list_full.png', full=True)

        # Click New Config to open form
        pg.click('text=New Config')
        pg.wait_for_timeout(1000)
        shot(pg, 'mpp_03_form_header.png', full=False)

        # Add some parameter rows for screenshot
        pg.select_option('#manufacturer', 'SHP')
        pg.wait_for_timeout(500)
        pg.select_option('#line', 'SHP-Line A')
        pg.click('text=Add Parameter')
        pg.wait_for_timeout(500)
        pg.click('text=Add Parameter')
        pg.wait_for_timeout(500)
        shot(pg, 'mpp_04_form_params.png', full=True)
        pg.close()

        # === MODUL: i-Clause ===
        print('\n=== i-Clause ===')
        pg = ctx.new_page()
        pg.goto(f'{base_url}/i-clause.html',
                wait_until='networkidle', timeout=30000)
        pg.wait_for_timeout(WAIT_MS + 2000)

        # Dashboard cards
        shot(pg, 'ic_01_dashboard_cards.png', full=False)
        # Dashboard full (with table)
        shot(pg, 'ic_02_dashboard_table.png', full=True)

        # Open form - click first task edit button
        pg.click('button[title="Edit/Review"]', timeout=5000)
        pg.wait_for_timeout(2000)

        # Wizard step 1
        shot(pg, 'ic_03_form_wizard.png', full=False)
        shot(pg, 'ic_04_form_project.png', full=True)

        # Scroll to PIC section
        pg.evaluate('document.getElementById("colPIC").scrollIntoView()')
        pg.wait_for_timeout(500)
        shot(pg, 'ic_05_form_pic.png', full=False)

        # Go to Step 2
        pg.click('text=Go to Evaluation Data')
        pg.wait_for_timeout(2000)

        # Evaluation tabs
        shot(pg, 'ic_06_form_tabs.png', full=False)

        # Spec setup (expand if collapsed)
        try:
            pg.click('[data-bs-target="#colSpecSetup"]', timeout=3000)
            pg.wait_for_timeout(1000)
        except:
            pass
        shot(pg, 'ic_07_form_spec_setup.png', full=False)

        # Data Performance section
        pg.evaluate(
            'document.getElementById("colDataPerf").scrollIntoView()')
        pg.wait_for_timeout(1000)
        shot(pg, 'ic_08_form_performance.png', full=False)

        # Issue tracker (expand)
        try:
            pg.click('[data-bs-target="#colIssue"]', timeout=3000)
            pg.wait_for_timeout(1000)
        except:
            pass
        pg.evaluate(
            'document.getElementById("colIssue").scrollIntoView()')
        pg.wait_for_timeout(500)
        shot(pg, 'ic_09_form_issue.png', full=False)

        # Switch to Spec Inline tab
        pg.click('#tab-inline')
        pg.wait_for_timeout(1500)
        shot(pg, 'ic_10_form_inline.png', full=False)

        # Switch to Spec FG tab
        pg.click('#tab-fg')
        pg.wait_for_timeout(1500)
        shot(pg, 'ic_11_form_fg.png', full=False)

        # Switch to Spec Validation tab
        pg.click('#tab-valid')
        pg.wait_for_timeout(1000)
        shot(pg, 'ic_12_form_validation.png', full=False)

        pg.close()
        browser.close()
        print('\n=== SELESAI ===')


if __name__ == '__main__':
    run()
