"""Run with Playwright: python test.py [optional Chromium executable]."""
from pathlib import Path
import json
import sys
from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parent
executable = sys.argv[1] if len(sys.argv) > 1 else None
results = []
with sync_playwright() as playwright:
    browser = playwright.chromium.launch(executable_path=executable)
    for width, height in [(320, 640), (390, 844), (768, 900), (1440, 900)]:
        context = browser.new_context(viewport={'width': width, 'height': height}, offline=True,
                                      reduced_motion='reduce', has_touch=width < 700)
        page = context.new_page()
        requests, errors = [], []
        page.on('request', lambda request: requests.append(request.url))
        page.on('pageerror', lambda error: errors.append(str(error)))
        url = (root / 'index.html').as_uri()
        page.goto(url)
        first = page.locator('#branches .row').first.bounding_box()
        assert first['y'] + first['height'] <= height
        assert page.get_by_role('radio', name='Birch Street Library Unavailable').is_disabled()
        page.screenshot(path=str(root / f'opening-{width}.png'))
        widths = []
        def measure():
            sizes = page.evaluate('''() => ({
               viewport:innerWidth, scroll:document.documentElement.scrollWidth
            })''')
            assert sizes['viewport'] == sizes['scroll'], sizes
            widths.append(sizes['scroll'])
        measure()
        page.get_by_role('button', name='Review pickup').click()
        assert page.get_by_role('alert').inner_text() == 'Choose an available pickup branch.'
        assert page.locator(':focus').get_attribute('value') == 'central'
        page.keyboard.press('Space')
        assert page.get_by_role('radio', name='11:30 a.m. Full').is_disabled()
        page.keyboard.press('Tab')
        page.keyboard.press('ArrowRight')
        assert page.locator(':focus').get_attribute('value') == '2:15 p.m.'
        assert page.locator('[name=time]:checked').get_attribute('value') == '2:15 p.m.'
        assert page.locator('label:has(input:focus-visible)').evaluate(
            "(el) => getComputedStyle(el).outlineWidth === '2px'")
        page.keyboard.press('Tab')
        page.keyboard.press('Enter')
        assert page.locator(':focus').get_attribute('id') == 'review-title'
        assert page.locator('#review-time').inner_text().endswith('2:15 p.m.')
        page.keyboard.press('Tab')
        page.keyboard.press('Tab')
        page.keyboard.press('Enter')
        assert page.locator(':focus').get_attribute('value') == 'central'
        page.keyboard.press('ArrowRight')
        assert page.locator('[name=branch]:checked').get_attribute('value') == 'north'
        assert page.get_by_role('radio', name='2:15 p.m. Full').is_disabled()
        assert page.locator('[name=time]:checked').count() == 0
        assert 'Your previous time is unavailable here' in page.locator('#slot-info').inner_text()
        if width in (320,1440):
            page.screenshot(path=str(root / f'changed-{width}.png'), full_page=True)
        measure()
        page.keyboard.press('Tab')
        page.keyboard.press('ArrowRight')
        assert page.locator(':focus').get_attribute('value') == '4:30 p.m.'
        page.keyboard.press('Tab')
        page.keyboard.press('Enter')
        assert page.locator('#review-branch').inner_text().endswith('Community Reading Room')
        assert page.locator('#review-time').inner_text().endswith('4:30 p.m.')
        measure()
        page.keyboard.press('Tab')
        page.keyboard.press('Enter')
        assert page.locator(':focus').get_attribute('id') == 'done-title'
        assert page.locator('#done-branch').inner_text().endswith('Community Reading Room')
        assert page.locator('#done-time').inner_text().endswith('4:30 p.m.')
        assert page.get_by_text('No reservation was made. Nothing was sent.').is_visible()
        assert requests == [url], requests
        assert not errors, errors
        measure()
        if width in (390,1440):
            page.screenshot(path=str(root / f'confirmed-{width}.png'), full_page=True)
        page.keyboard.press('Tab')
        page.keyboard.press('Enter')
        assert page.locator(':focus').get_attribute('id') == 'choose-title'
        assert page.locator('input:checked').count() == 0
        results.append({'viewport': [width,height], 'scroll_width_initial_edit_review_done': widths,
                        'first_choice_bounds': first, 'requests': len(requests), 'script_errors': len(errors),
                        'keyboard':'branch → 2:15 → review → changed branch skips disabled, clears time → 4:30 → confirmed → reset'})
        context.close()
    narrow = browser.new_context(viewport={'width':320,'height':640}, offline=True).new_page()
    narrow.goto((root / 'index.html').as_uri())
    long_branch = narrow.get_by_role('radio',name='North Juniper Neighborhood Library and Community Reading Room Available')
    long_branch.check()
    assert narrow.locator(':focus').get_attribute('value') == 'north'
    cue = narrow.get_by_role('button',name='See available times ↓')
    bounds = cue.bounding_box()
    assert bounds['y'] >= 0 and bounds['y'] + bounds['height'] <= 640, bounds
    cue.click()
    assert narrow.locator(':focus').get_attribute('value') == '9:45 a.m.'
    assert narrow.locator('input[name=time]:checked').count() == 0
    fallback = browser.new_context(java_script_enabled=False, offline=True).new_page()
    fallback.goto((root / 'index.html').as_uri())
    assert fallback.locator('noscript p').is_visible()
    assert not fallback.get_by_role('button', name='Review pickup').is_visible()
    touch = browser.new_context(viewport={'width':390,'height':844}, is_mobile=True, has_touch=True, offline=True).new_page()
    touch.goto((root / 'index.html').as_uri())
    touch.get_by_text('Central Library', exact=True).tap()
    touch.get_by_text('10:00 a.m.', exact=True).tap()
    touch.get_by_role('button', name='Review pickup').tap()
    touch.get_by_role('button', name='Change branch or time').tap()
    assert touch.locator('input[name=time]:checked').get_attribute('value') == '10:00 a.m.'
    touch.get_by_role('button', name='Review pickup').tap()
    touch.get_by_role('button', name='Confirm sample pickup').tap()
    assert touch.locator('#done-time').inner_text().endswith('10:00 a.m.')
    assert touch.locator('#done-branch').inner_text() == 'Central Library'
    print(json.dumps({'touch':'390px tap path confirmed; unchanged time retained', 'browser':browser.version, 'runs':results, 'no_javascript':'static hold with honest limitation', 'dependent_choice':'320px continuation control is visible; focus moves only on explicit activation, without selecting a time'}, indent=2))
