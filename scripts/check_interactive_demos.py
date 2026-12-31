#!/usr/bin/env python3
"""Run registered pilot lessons against real Jekyll output in Chromium (CI)."""
from __future__ import annotations

import argparse
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import json
import os
import re
from pathlib import Path
import threading
import traceback
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
WIDTHS = (320, 390, 1280)


class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, *_):
        pass


def contained(page, root):
    """Inspect inputs, choices and action buttons, not intentionally scrollable tables."""
    result = page.locator(root).evaluate('''root => {
      const bounds = root.getBoundingClientRect();
      const overflow = Array.from(root.querySelectorAll('input,select,fieldset,button')).filter(el => {
        if (el.closest('.fe-cpu-demo__scroll')) return false;
        const r = el.getBoundingClientRect();
        return r.width && (r.left < bounds.left - 1 || r.right > bounds.right + 1);
      }).map(el => el.id || el.textContent);
      return {overflow, left: bounds.left, right: bounds.right, viewport: innerWidth};
    }''')
    assert not result['overflow'], f'Controls outside lesson: {result}'
    assert result['left'] >= -1 and result['right'] <= result['viewport'] + 1, result
    if page.viewport_size['width'] <= 360 and page.locator(root + ' .study-demo__actions').count():
        layout = page.locator(root + ' .study-demo__actions').evaluate('''group => {
          const buttons = Array.from(group.querySelectorAll('button')).map(b => b.getBoundingClientRect());
          return buttons.every((b, i) => !i || b.top >= buttons[i-1].bottom - 1);
        }''')
        assert layout, 'Narrow action buttons should occupy separate rows'


def selection(page, root, value):
    buttons = page.locator(root + ' [data-demo-choice]')
    actual = buttons.evaluate_all('buttons => buttons.filter(b => b.getAttribute("aria-pressed") === "true").map(b => b.dataset.demoChoice)')
    assert actual == ([] if value is None else [value]), actual
    if value is not None:
        styles = page.locator(root + f' [data-demo-choice="{value}"]').evaluate('''b => ({
          background: getComputedStyle(b).backgroundColor, color: getComputedStyle(b).color,
          marker: getComputedStyle(b, '::after').content
        })''')
        assert styles == {'background': 'rgb(30, 64, 175)', 'color': 'rgb(255, 255, 255)', 'marker': '"選択中"'}, styles


def ddl_dml(page, expect):
    root = page.locator('#ds-ddl-dml-demo')
    operation = root.locator('[data-operation]')
    execute = root.locator('[data-execute]')
    classification = root.locator('[data-kind]')
    history = root.locator('[data-history] li').last
    rows = root.locator('[data-row-count]')
    expect(operation).to_have_value('create')
    execute.press('Enter')
    expect(classification).to_have_text('分類：DDL（実行）')
    expect(rows).to_have_text('0行')

    operation.select_option('update')
    expect(classification).to_have_text('分類：実行後に表示')
    execute.click()
    expect(classification).to_have_text('分類：DML（実行）')
    expect(root.locator('[data-feedback]')).to_contain_text('更新対象は0行')
    expect(history).to_have_text('UPDATE（DML）：実行')
    expect(rows).to_have_text('0行')

    operation.select_option('insert')
    execute.click()
    expect(rows).to_have_text('1行')
    execute.click()
    expect(classification).to_have_text('分類：DML（実行できず）')
    expect(rows).to_have_text('1行')

    operation.select_option('delete')
    execute.click()
    expect(rows).to_have_text('0行')
    expect(root.locator('[data-columns]')).to_have_text('id / name')
    operation.select_option('drop')
    execute.click()
    expect(root.locator('[data-columns]')).to_have_text('テーブルなし')

    root.locator('[data-reset]').click()
    expect(operation).to_have_value('create')
    expect(classification).to_have_text('分類：実行後に表示')
    expect(root.locator('[data-sql]')).to_contain_text('PRIMARY KEY')
    expect(history).to_have_text('まだ実行していません。')
    contained(page, '#ds-ddl-dml-demo')


def lock(page, expect):
    root = '#fe-lock-compat-demo'
    selection(page, root, 'SS')
    # Native keyboard activation must update the same state as a pointer click.
    page.locator('[data-lock-case="SX"]').focus()
    page.locator('[data-lock-case="SX"]').press('Enter')
    selection(page, root, 'SX')
    page.locator('input[name="fe-lock-guess"][value="no"]').check()
    expect(page.locator('#fe-lock-guide')).to_contain_text('T1がロック取得')
    page.locator('#fe-lock-next').click()
    expect(page.locator('#fe-lock-guide')).to_contain_text('T2がロック要求')
    page.locator('#fe-lock-next').click()
    expect(page.locator('#fe-lock-feedback')).to_contain_text('予想正解')
    expect(page.locator('#fe-lock-state-t2')).to_contain_text('待機中')
    expect(page.locator('#fe-lock-guide')).to_contain_text('T1がロック解放')
    page.locator('#fe-lock-next').click()
    expect(page.locator('#fe-lock-state-t2')).to_contain_text('T1解放後に専有ロック')
    expect(page.locator('#fe-lock-next')).to_be_disabled()
    page.locator('#fe-lock-prev').click()
    expect(page.locator('#fe-lock-state-t2')).to_contain_text('待機中')
    page.locator('#fe-lock-reset').click()
    selection(page, root, 'SX')
    expect(page.locator('#fe-lock-prev')).to_be_disabled()
    # Correctness is defined from the lesson, separately from the UI helper.
    for case in ('SS', 'SX', 'XS', 'XX'):
        page.locator(f'[data-lock-case="{case}"]').click()
        selection(page, root, case)
        page.locator('input[name="fe-lock-guess"][value="yes"]').check()
        page.locator('#fe-lock-next').click()
        page.locator('#fe-lock-next').click()
        expect(page.locator('#fe-lock-state-t2')).to_contain_text('取得済み' if case == 'SS' else '待機中')
        expect(page.locator('#fe-lock-feedback')).to_contain_text('予想正解' if case == 'SS' else '予想と異なりました')
    page.locator('#fe-lock-reset').click()
    page.locator('#fe-lock-t1').select_option('S')
    page.locator('#fe-lock-t2').select_option('S')
    selection(page, root, 'SS')
    contained(page, root)


def two_phase(page, expect):
    root = '#fe-2pc-demo'
    selection(page, root, 'all')
    graph = page.locator(root + ' .fe-2pc-demo__graph')

    def check_graph(phase, preset):
        expect(graph.locator('[data-2pc-phase]')).to_have_text(
            ['開始前', '第1相：準備確認（未確定）', '第2相：最終決定'][phase])
        for name in 'ABC':
            node = graph.locator(f'[data-2pc-node="{name}"]')
            expected = 'idle' if phase == 0 else (
                ('no' if preset == 'one' and name == 'B' else 'ready') if phase == 1
                else ('abort' if preset == 'one' else 'commit'))
            expect(node).to_have_attribute('data-state', expected)
            expect(node.locator('[data-2pc-status]')).to_have_text(
                {'idle': '未確認', 'no': '準備NG', 'ready': '準備OK',
                 'abort': '中止', 'commit': 'コミット'}[expected])
            expect(node.locator('[data-2pc-detail]')).to_have_text(
                '' if phase == 0 else '未確定' if phase == 1 else
                'ロールバック' if preset == 'one' else '確定')
            expect(graph.locator(f'[data-2pc-request="{name}"]')).to_have_attribute(
                'visibility', 'hidden' if phase == 0 else 'visible')
            expect(graph.locator(f'[data-2pc-reply="{name}"]')).to_have_attribute(
                'visibility', 'visible' if phase == 1 else 'hidden')
        expect(graph.locator('.fe-2pc-demo__phases [aria-current="step"]')).to_have_count(1)
        expect(graph.locator(f'#fe-2pc-phase-{phase}')).to_have_attribute('aria-current', 'step')
        expect(page.locator(root + ' .fe-2pc-demo__cards')).to_have_count(0)
        expect(page.locator(root + ' .fe-2pc-demo__sr-only')).to_have_count(1)
        assert graph.evaluate('el => el.scrollWidth <= el.clientWidth + 1')
        assert page.locator('#fe-2pc-next').evaluate(
            "el => getComputedStyle(el).backgroundColor === 'rgb(23, 100, 160)'")
        assert page.locator('#fe-2pc-next').evaluate(
            "el => Math.abs(el.getBoundingClientRect().width - el.parentElement.clientWidth) <= 2")
        assert graph.evaluate("""el => Boolean(el.compareDocumentPosition(
            document.querySelector('#fe-2pc-next')) & Node.DOCUMENT_POSITION_FOLLOWING)""")

    check_graph(0, 'all')
    for preset, guess, verdict in [('one', 'abort', 'ABORT'), ('all', 'commit', 'COMMIT')]:
        page.locator(f'[data-preset="{preset}"]').click()
        selection(page, root, preset)
        check_graph(0, preset)
        page.locator(f'input[name="fe-2pc-guess"][value="{guess}"]').check()
        expect(page.locator('#fe-2pc-guide')).to_contain_text('第1相へ：準備確認')
        page.locator('#fe-2pc-next').click()
        check_graph(1, preset)
        expect(page.locator('#fe-2pc-guide')).to_contain_text('第2相へ：最終決定')
        expect(page.locator('#fe-2pc-status-A')).to_contain_text('未確定')
        page.locator('#fe-2pc-next').click()
        check_graph(2, preset)
        expect(graph.locator('[data-2pc-message]')).to_contain_text(verdict)
        expect(page.locator('#fe-2pc-decision')).to_contain_text(verdict)
        expect(page.locator('#fe-2pc-feedback')).to_contain_text('予想正解')
        expect(page.locator('#fe-2pc-next')).to_be_disabled()
        page.locator('#fe-2pc-prev').click()
        check_graph(1, preset)
        expect(page.locator('#fe-2pc-status-A')).to_contain_text('未確定')
        page.locator('#fe-2pc-reset').click()
        check_graph(0, preset)
        selection(page, root, preset)
    page.locator('[data-participant="A"]').select_option('no')
    selection(page, root, None)
    page.locator('[data-participant="A"]').select_option('yes')
    selection(page, root, 'all')
    # Incorrect prediction and skipped prediction also remain operable.
    page.locator('input[value="abort"]').check()
    page.locator('#fe-2pc-next').click()
    page.locator('#fe-2pc-next').click()
    expect(page.locator('#fe-2pc-feedback')).to_contain_text('予想と違いました')
    page.locator('#fe-2pc-reset').click()
    page.locator('#fe-2pc-next').click()
    page.locator('#fe-2pc-next').click()
    expect(page.locator('#fe-2pc-decision')).to_contain_text('COMMIT')
    page.locator('#fe-2pc-reset').click()
    contained(page, root)


def disk(page, expect):
    root = '#fe-disk-demo'
    for method, first, total in [('fcfs', 120, 220), ('sstf', 95, 130), ('scan', 110, 120)]:
        page.locator('#fe-disk-method').select_option(method)
        contained(page, root)  # Includes the longest SCAN label.
        page.locator('#fe-disk-guess').fill(str(first))
        expect(page.locator('#fe-disk-guide')).to_contain_text('1要求進める')
        page.locator('#fe-disk-next').click()
        expect(page.locator('#fe-disk-current')).to_have_text(str(first))
        expect(page.locator('#fe-disk-feedback')).to_contain_text('予想正解')
        page.locator('#fe-disk-prev').click()
        expect(page.locator('#fe-disk-current')).to_have_text('100')
        page.locator('#fe-disk-all').click()
        expect(page.locator('#fe-disk-distance')).to_have_text(str(total))
        expect(page.locator('#fe-disk-next')).to_be_disabled()
        page.locator('#fe-disk-reset').click()
        expect(page.locator('#fe-disk-distance')).to_have_text('0')
    page.locator('#fe-disk-guess').fill('199')
    page.locator('#fe-disk-next').click()
    expect(page.locator('#fe-disk-feedback')).to_contain_text('予想と異なりました')
    for requests, start, total in [('0,199', '0', 199), ('199,0', '199', 199)]:
        page.locator('#fe-disk-start').fill(start)
        page.locator('#fe-disk-start').press('Tab')
        page.locator('#fe-disk-requests').fill(requests)
        page.locator('#fe-disk-requests').press('Tab')
        page.locator('#fe-disk-all').click()
        expect(page.locator('#fe-disk-distance')).to_have_text(str(total))
    page.locator('#fe-disk-requests').fill('')
    page.locator('#fe-disk-requests').press('Tab')
    expect(page.locator('#fe-disk-feedback')).to_contain_text('入力を確認')
    expect(page.locator('#fe-disk-next')).to_be_disabled()
    expect(page.locator('#fe-disk-guide')).to_contain_text('入力内容を修正')
    page.locator('#fe-disk-start').fill('100')
    page.locator('#fe-disk-requests').fill('120,95,70,130,140,110,60')
    page.locator('#fe-disk-requests').press('Tab')
    contained(page, root)


def cpu(page, expect):
    for method, task in [('fcfs', 'A'), ('sjf', 'B'), ('priority', 'C'), ('rr', 'A')]:
        page.locator('#fe-cpu-kind').select_option(method)
        page.locator(f'input[name="fe-cpu-prediction"][value="{task}"]').check()
        page.locator('#fe-cpu-next').click()
        expect(page.locator('#fe-cpu-feedback')).to_contain_text('正解')
        expect(page.locator('#fe-cpu-timeline [data-task]').first).to_have_attribute('data-task', task)
        page.locator('#fe-cpu-prev').click()
        expect(page.locator('#fe-cpu-prev')).to_be_disabled()
        page.locator('#fe-cpu-all').click()
        expect(page.locator('#fe-cpu-status')).to_contain_text('時刻10')
        expect(page.locator('#fe-cpu-next')).to_be_disabled()
        page.locator('#fe-cpu-reset').click()
    page.locator('#fe-cpu-quantum').select_option('1')
    page.locator('#fe-cpu-next').click()
    page.locator('#fe-cpu-next').click()
    assert page.locator('#fe-cpu-timeline [data-task]').evaluate_all('es=>es.map(e=>e.dataset.task)') == ['A', 'B']
    page.locator('#fe-cpu-reset').click()
    contained(page, '#fe-cpu-demo')
    if page.viewport_size['width'] <= 560:
        for selector in ('.fe-cpu-demo__conditions', '.fe-cpu-demo__comparison'):
            table = page.locator(selector)
            expect(table.locator('thead th')).to_have_count(4)
            assert table.evaluate("""table => {
                const scroller = table.parentElement;
                return scroller.scrollWidth <= scroller.clientWidth + 1
                    && table.scrollWidth <= table.clientWidth + 1;
            }"""), f'Scheduling table overflows at narrow width: {selector}'


def matrix(page, expect):
    # Root containment alone misses fields hidden by the table's own scroll port.
    clipped = page.locator('.gk-matrix-guided').evaluate('''table => {
      const b = table.getBoundingClientRect();
      return Array.from(table.querySelectorAll('label,input')).filter(el => {
        const r = el.getBoundingClientRect();
        return r.left < b.left - 1 || r.right > b.right + 1 || el.scrollWidth > el.clientWidth + 1;
      }).map(el => el.textContent || el.dataset);
    }''')
    assert not clipped, f'Matrix fields or labels clipped: {clipped}'
    page.locator('[data-fn]').fill('12')
    expect(page.locator('[data-results]')).to_contain_text('Recall 40.0%')
    expect(page.locator('[data-results]')).to_contain_text('Precision 80.0%')
    page.locator('[data-fn]').fill('2')
    page.locator('[data-fp]').fill('12')
    expect(page.locator('[data-results]')).to_contain_text('Precision 40.0%')
    expect(page.locator('[data-results]')).to_contain_text('Recall 80.0%')
    for key in ('tp', 'fn', 'fp', 'tn'):
        page.locator(f'[data-{key}]').fill('0')
    expect(page.locator('[data-results]')).to_have_text('Precision — ／ Recall — ／ Accuracy — ／ F1 —')
    page.locator('[data-tp]').fill('')
    expect(page.locator('[data-results]')).to_contain_text('入力を確認')
    for key, value in [('tp', '8'), ('fn', '2'), ('fp', '2'), ('tn', '88')]:
        page.locator(f'[data-{key}]').fill(value)
    contained(page, '[data-gk-matrix]')


def attention(page, expect):
    # A second consumer of gk-interactive-pilot.css must retain its own layout.
    for query, weights in [('0', [10, 10, 20, 60]), ('2', [5, 10, 70, 15]), ('3', [5, 10, 65, 20])]:
        page.locator('[data-gk-attention] select').select_option(query)
        bars = page.locator('.gk-attention-bar')
        assert bars.count() == 4
        for i, weight in enumerate(weights):
            expect(bars.nth(i)).to_contain_text(f'{weight}%')
        expect(page.locator('[data-summary]')).to_contain_text('QとKで重みを決め')
        contained(page, '[data-gk-attention]')


def binary_search(page, expect):
    root = '[data-fe-binary-demo]'
    for rapid in (False, True):
        page.locator('[data-binary-reset]').click()
        for left, right, reason, excluded in [
            ('4', '6', '16は12より大きいので、中央を含む左側', 4),
            ('4', '4', '16は23より小さいので、中央を含む右側', 6),
        ]:
            page.locator('[data-binary-next]').press('Enter')
            expect(page.locator('[data-binary-left]')).to_have_text(left)
            expect(page.locator('[data-binary-right]')).to_have_text(right)
            expect(page.locator('[data-binary-status]')).to_contain_text(reason)
            expect(page.locator(root + ' .is-discarded')).to_have_count(excluded)
            if not rapid:
                page.wait_for_timeout(250)
        page.locator('[data-binary-next]').click()
        # The former 180ms callback must not erase the completed state.
        page.wait_for_timeout(250)
        expect(page.locator('[data-binary-cell]').nth(4)).to_have_class(re.compile(r'\bis-found\b'))
        expect(page.locator('[data-binary-mid]')).to_have_text('4')
        expect(page.locator('[data-binary-count]')).to_have_text('3回')
        expect(page.locator('[data-binary-status]')).to_contain_text('発見')
        expect(page.locator('[data-binary-next]')).to_be_disabled()
    page.locator('[data-binary-reset]').click()
    page.locator('[data-binary-next]').click()
    page.locator('[data-binary-reset]').click()  # Reset while a repaint is pending.
    page.wait_for_timeout(250)
    expect(page.locator('[data-binary-count]')).to_have_text('0回')
    expect(page.locator('[data-binary-mid]')).to_have_text('-')
    expect(page.locator('[data-binary-next]')).to_be_enabled()
    for _ in range(3):
        page.locator('[data-binary-next]').click()
    page.wait_for_timeout(250)
    expect(page.locator('[data-binary-mid]')).to_have_text('4')
    expect(page.locator('[data-binary-cell]').nth(4)).to_have_class(re.compile(r'\bis-found\b'))
    contained(page, root)


def cnn(page, expect):
    root = '[data-gk-cnn-demo]'
    def values(n='7', k='3', s='2', p='1'):
        for key, value in [('n', n), ('k', k), ('s', s), ('p', p)]:
            page.locator(f'[data-field="{key}"]').fill(value)
    expect(page.locator('[data-output]')).to_contain_text('4 × 4（窓の位置 1 / 16）')
    page.locator('[data-next]').click()
    expect(page.locator('[data-note]')).to_contain_text('(1, -1)')
    for n, size in [('11', '7'), ('10', '6')]:
        values(n=n, p='2')
        expect(page.locator('[data-output]')).to_contain_text(f'{size} × {size}')
    values(n='5', s='3', p='0')
    page.locator('[data-next]').click()
    expect(page.locator('[data-output]')).to_contain_text('1 × 1（窓の位置 1 / 1）')
    values(n='12', k='1', s='1', p='2')
    expect(page.locator('[data-output]')).to_contain_text('16 × 16')
    values(p='0')
    for _ in range(9):
        page.locator('[data-next]').click()
    expect(page.locator('[data-output]')).to_contain_text('3 × 3（窓の位置 1 / 9）')
    values()
    invalid = [(key, '') for key in ('n', 'k', 's', 'p')]
    invalid += [('n', '4'), ('n', '13'), ('k', '0'), ('k', '4'),
                ('s', '0'), ('s', '4'), ('p', '-1'), ('p', '3')]
    invalid += [(key, '1.5' if key != 'n' else '7.5') for key in ('n', 'k', 's', 'p')]
    for key, value in invalid:
        field = page.locator(f'[data-field="{key}"]')
        field.fill(value)
        expect(field).to_have_value(value)
        expect(field).to_have_attribute('aria-invalid', 'true')
        expect(page.locator('[data-output]')).to_have_text('入力を確認してください。')
        expect(page.locator('[data-next]')).to_be_disabled()
        assert page.locator(root + ' svg rect').count() == 0
        expect(page.locator(root + ' svg')).not_to_be_visible()
        assert not re.search('Infinity|NaN', page.locator(root).inner_text())
        contained(page, root)
        values()
        expect(page.locator('[data-output]')).to_contain_text('4 × 4（窓の位置 1 / 16）')
        expect(page.locator('[data-next]')).to_be_enabled()
        expect(page.locator(root + ' svg')).to_be_visible()
        for field in page.locator(root + ' input').all():
            expect(field).to_have_attribute('aria-invalid', 'false')
        page.locator('[data-next]').click()
        expect(page.locator('[data-output]')).to_contain_text('窓の位置 2 / 16')
    # The final screenshot records the readable input guidance, not an invalid result.
    page.locator('[data-field="n"]').fill('')
    expect(page.locator('[data-output]')).to_have_text('入力を確認してください。')
    contained(page, root)


def adjacency(page, expect):
    root = '[data-fe-adj-demo]'
    # Check the table's own scroll port as well as the lesson boundary.
    clipped = page.locator('.fe-adj-demo__matrix').evaluate('''table => {
      const b = table.getBoundingClientRect();
      return Array.from(table.querySelectorAll('button')).some(button => {
        const r = button.getBoundingClientRect();
        return r.left < b.left - 1 || r.right > b.right + 1;
      }) || table.scrollWidth > table.clientWidth + 1;
    }''')
    assert not clipped, 'Adjacency controls should be visible without table scrolling'
    readable = page.locator('.fe-adj-demo__matrix').evaluate('''table => {
      const headers = Array.from(table.querySelectorAll('th')).filter(th => th.textContent.trim());
      return headers.every(th => {
        const range = document.createRange();
        range.selectNodeContents(th);
        return range.getClientRects().length === 1;
      }) && (innerWidth > 520 || Array.from(table.querySelectorAll('button')).every(b => b.getBoundingClientRect().width >= 24));
    }''')
    assert readable, 'Short matrix labels should remain on one line; narrow-screen buttons must be at least 24px wide'

    # This is a second consumer of fe-visualizer.js; the matrix and graph stay in sync.
    for edge in ('12', '13', '24', '34'):
        page.locator(f'[data-adj-edge="{edge}"]').first.press('Enter')
        for button in page.locator(f'[data-adj-edge="{edge}"]').all():
            expect(button).to_have_text('0')
            expect(button).to_have_attribute('aria-pressed', 'false')
        expect(page.locator(f'[data-graph-edge="{edge}"]')).to_have_class(re.compile(r'\bis-off\b'))
    expect(page.locator('[data-adj-status]')).to_contain_text('辺はありません')
    page.locator('[data-adj-edge="14"]').first.click()
    expect(page.locator('[data-adj-status]')).to_contain_text('V1―V4')
    page.locator('[data-adj-reset]').click()
    for edge in ('12', '13', '24', '34'):
        expect(page.locator(f'[data-graph-edge="{edge}"]')).not_to_have_class(re.compile(r'\bis-off\b'))
    for edge in ('14', '23'):
        expect(page.locator(f'[data-graph-edge="{edge}"]')).to_have_class(re.compile(r'\bis-off\b'))
    contained(page, root)


def binary_tree_traversal(page, expect):
    root = '#fe-tree-traversal-demo'
    sequences = {
        'pre': 'ABDGECF',
        'inside': 'GDBEACF',
        'post': 'GDEBFCA',
    }
    expect(page.locator('#fe-tree-progress')).to_contain_text('0 / 7')
    expect(page.locator('#fe-tree-back')).to_be_disabled()
    # Each traversal: correct guess, incorrect guess, skipped prediction, 7 steps, rollback, reset.
    for mode, sequence in sequences.items():
        page.locator('#fe-tree-mode').select_option(mode)
        expect(page.locator('#fe-tree-output')).to_have_text('まだ記録していません。')
        for i, letter in enumerate(sequence):
            if i == 0:
                page.locator('#fe-tree-guess').select_option(letter)
            elif i == 1:
                page.locator('#fe-tree-guess').select_option('A' if letter != 'A' else 'G')
            page.locator('#fe-tree-next').click()
            expect(page.locator('#fe-tree-output')).to_have_text(' → '.join(sequence[:i + 1]))
            expect(page.locator(f'[data-tree-node="{letter}"]')).to_have_attribute('data-state', 'current')
            if i == 0:
                expect(page.locator('#fe-tree-feedback')).to_contain_text('予想正解')
            if i == 1:
                expect(page.locator('#fe-tree-feedback')).to_contain_text('予想とは違いました')
        expect(page.locator('#fe-tree-next')).to_be_disabled()
        expect(page.locator('#fe-tree-progress')).to_contain_text('7 / 7')
        page.locator('#fe-tree-back').click()
        expect(page.locator('#fe-tree-next')).to_be_enabled()
        expect(page.locator('#fe-tree-output')).to_have_text(' → '.join(sequence[:-1]))
        page.locator('#fe-tree-reset').click()
        expect(page.locator('#fe-tree-output')).to_have_text('まだ記録していません。')
        expect(page.locator('#fe-tree-back')).to_be_disabled()
        expect(page.locator('#fe-tree-next')).to_be_enabled()
    # Native keyboard activation and mobile-size control containment.
    page.locator('#fe-tree-next').focus()
    page.locator('#fe-tree-next').press('Enter')
    expect(page.locator('#fe-tree-output')).to_have_text('G')
    expect(page.locator('#fe-tree-reason')).to_contain_text('左右の部分木を両方調べ終えた後')
    contained(page, root)


def twos_complement(page, expect):
    root = '#fe-twos-demo'
    cases = [
        ('00110110', '11001001', '11001010', '-54'),
        ('11001101', '00110010', '00110011', '51'),
        ('10000000', '01111111', '10000000', '-128'),
        ('00000000', '11111111', '00000000', '0'),
        ('11111111', '00000000', '00000001', '1'),
        ('01111111', '10000000', '10000001', '-127'),
    ]
    expect(page.locator('#fe-twos-back')).to_be_disabled()
    advanced = page.locator('#fe-twos-advanced')
    expect(page.locator('#fe-twos-input')).to_be_hidden()
    advanced.locator('summary').press('Enter')
    expect(page.locator('#fe-twos-input')).to_be_visible()
    advanced.locator('summary').press('Enter')
    expect(page.locator('#fe-twos-input')).to_be_hidden()
    for source, inverted, final, signed in cases:
        page.locator('#fe-twos-preset').select_option(source)
        expect(page.locator('#fe-twos-output')).to_have_text(source)
        expect(page.locator('#fe-twos-source .fe-twos-demo__bit')).to_have_text(list(source))
        expect(page.locator('#fe-twos-predict-source')).to_have_count(0)
        assert page.locator('#fe-twos-source').evaluate('el => !!(el.compareDocumentPosition(document.getElementById("fe-twos-prediction")) & Node.DOCUMENT_POSITION_FOLLOWING)')
        expect(page.locator('#fe-twos-inversion')).to_be_hidden()
        expect(page.locator('#fe-twos-addition')).to_be_hidden()
        page.locator('#fe-twos-prediction').fill(final)
        # The answer is not revealed until both operations have been performed.
        expect(page.locator('#fe-twos-result')).to_contain_text('元の値')
        page.locator('#fe-twos-next').click()
        expect(page.locator('#fe-twos-output')).to_have_text(inverted)
        expect(page.locator('#fe-twos-result')).to_contain_text('まだ表示していません')
        expect(page.locator('#fe-twos-inverted .fe-twos-demo__bit')).to_have_text(list(inverted))
        expect(page.locator('#fe-twos-inversion')).to_be_visible()
        expect(page.locator('#fe-twos-addition')).to_be_hidden()
        page.locator('#fe-twos-next').click()
        expect(page.locator('#fe-twos-output')).to_have_text(final)
        expect(page.locator('#fe-twos-addition')).to_be_visible()
        expect(page.locator('#fe-twos-bits .fe-twos-demo__bit')).to_have_text(list(final))
        expect(page.locator('#fe-twos-bits [data-changed="true"]')).to_have_count(sum(x != y for x, y in zip(inverted, final)))
        if source == '00000000':
            expect(page.locator('#fe-twos-carry')).to_contain_text('9ビット目の1は捨てます')
        assert page.locator('.fe-twos-demo__trace').evaluate('el => el.scrollWidth <= el.clientWidth + 1')
        expect(page.locator('#fe-twos-result')).to_contain_text('整数：' + signed)
        expect(page.locator('#fe-twos-feedback')).to_contain_text('予想正解')
        expect(page.locator('#fe-twos-next')).to_be_disabled()
        if source == '10000000':
            expect(page.locator('#fe-twos-reason')).to_contain_text('+128は8ビット')
        if source == '00000000':
            expect(page.locator('#fe-twos-reason')).to_contain_text('9ビット目への桁上がり')
        page.locator('#fe-twos-back').click()
        expect(page.locator('#fe-twos-output')).to_have_text(inverted)
        expect(page.locator('#fe-twos-addition')).to_be_hidden()
        page.locator('#fe-twos-reset').click()
        expect(page.locator('#fe-twos-output')).to_have_text(source)
        expect(page.locator('#fe-twos-back')).to_be_disabled()
    # Incorrect prediction, skipped prediction, invalid input, recovery and keyboard use.
    page.locator('#fe-twos-preset').select_option('00110110')
    page.locator('#fe-twos-prediction').fill('00000000')
    page.locator('#fe-twos-next').click()
    page.locator('#fe-twos-next').click()
    expect(page.locator('#fe-twos-feedback')).to_contain_text('予想とは異なりました')
    page.locator('#fe-twos-reset').click()
    page.locator('#fe-twos-next').focus()
    page.locator('#fe-twos-next').press('Enter')
    expect(page.locator('#fe-twos-output')).to_have_text('11001001')
    page.locator('#fe-twos-reset').click()
    advanced.locator('summary').click()
    expect(page.locator('#fe-twos-input')).to_be_visible()
    page.locator('#fe-twos-input').fill('0000012')
    expect(page.locator('#fe-twos-next')).to_be_disabled()
    expect(page.locator('#fe-twos-error')).to_be_visible()
    page.locator('#fe-twos-input').fill('00000001')
    expect(page.locator('#fe-twos-next')).to_be_enabled()
    page.locator('#fe-twos-next').click()
    page.locator('#fe-twos-next').click()
    expect(page.locator('#fe-twos-output')).to_have_text('11111111')
    expect(page.locator('#fe-twos-feedback')).to_contain_text('予想を省略')
    advanced.locator('summary').click()
    expect(page.locator('#fe-twos-input')).to_be_hidden()
    expect(page.locator('#fe-twos-output')).to_have_text('11111111')
    expect(page.locator('#fe-twos-preset')).to_have_value('')
    page.locator('#fe-twos-preset').select_option('11001101')
    expect(page.locator('#fe-twos-output')).to_have_text('11001101')
    expect(page.locator('#fe-twos-input')).to_be_hidden()
    contained(page, root)


def absolute_relative_path(page, expect):
    root = '#fe-path-demo'
    expect(page.locator('#fe-path-current')).to_have_text('¥a¥a¥b¥c')
    expect(page.locator('#fe-path-back')).to_be_disabled()
    cases = [
        ('example', ['¥a¥a¥b¥c', '¥a¥a¥b', '¥a¥a', '¥a¥a¥a', '¥a¥a¥a¥b', '¥a¥a¥a¥b¥file'],
         ['same', 'up', 'up', 'down', 'down', 'file']),
        ('parent', ['¥a¥a¥b', '¥a¥a'], ['up', 'up']),
        ('same', ['¥a¥a¥b¥c'], ['same']),
    ]
    for case, expected, guesses in cases:
        page.locator('#fe-path-case').select_option(case)
        expect(page.locator('#fe-path-current')).to_have_text('¥a¥a¥b¥c')
        for i, (destination, guess) in enumerate(zip(expected, guesses)):
            page.locator('#fe-path-guess').select_option(guess)
            page.locator('#fe-path-next').click()
            expect(page.locator('#fe-path-current')).to_have_text(destination)
            expect(page.locator('#fe-path-feedback')).to_contain_text('予想正解')
            expect(page.locator('#fe-path-progress')).to_contain_text(str(i + 1) + ' / ')
        expect(page.locator('#fe-path-next')).to_be_disabled()
        page.locator('#fe-path-back').click()
        expect(page.locator('#fe-path-next')).to_be_enabled()
        page.locator('#fe-path-reset').click()
        expect(page.locator('#fe-path-current')).to_have_text('¥a¥a¥b¥c')
        expect(page.locator('#fe-path-back')).to_be_disabled()
    page.locator('#fe-path-case').select_option('example')
    page.locator('#fe-path-guess').select_option('up')  # Incorrect prediction for '.'.
    page.locator('#fe-path-next').click()
    expect(page.locator('#fe-path-feedback')).to_contain_text('予想とは異なりました')
    page.locator('#fe-path-reset').click()
    page.locator('#fe-path-next').focus()
    page.locator('#fe-path-next').press('Enter')
    expect(page.locator('#fe-path-current')).to_have_text('¥a¥a¥b¥c')
    expect(page.locator('#fe-path-feedback')).to_contain_text('予想を省略')
    page.locator('#fe-path-next').click()
    expect(page.locator('#fe-path-current')).to_have_text('¥a¥a¥b')
    expect(page.locator('[data-path-node="b1"]')).to_have_attribute('data-state', 'current')
    contained(page, root)


def er_diagram(page, expect):
    root = '#fe-er-demo'
    cases = [
        ('customer', 'one-many', 3, '1対多', 'C01 → O02'),
        ('product', 'many-many', 4, '多対多', 'O02 → P02'),
        ('badge', 'one-one', 2, '1対1', 'E02 → K02'),
    ]
    expect(page.locator('#fe-er-back')).to_be_disabled()
    for case, guess, count, label, pair in cases:
        page.locator('#fe-er-case').select_option(case)
        expect(page.locator('[data-er-link]')).to_have_count(0)
        page.locator('#fe-er-guess').select_option(guess)
        expect(page.locator('#fe-er-reason')).not_to_contain_text('判定：')
        for n in range(1, count + 1):
            page.locator('#fe-er-next').click()
            expect(page.locator('[data-er-link]')).to_have_count(n)
            expect(page.locator('#fe-er-pairs li')).to_have_count(n)
        expect(page.locator('#fe-er-pairs')).to_contain_text(pair)
        expect(page.locator('#fe-er-reason')).to_contain_text('判定：' + label)
        expect(page.locator('#fe-er-feedback')).to_contain_text('予想正解')
        expect(page.locator('#fe-er-next')).to_be_disabled()
        if case == 'product':
            expect(page.locator('#fe-er-reason')).to_contain_text('中間テーブル')
        page.locator('#fe-er-back').click()
        expect(page.locator('[data-er-link]')).to_have_count(count - 1)
        expect(page.locator('#fe-er-next')).to_be_enabled()
        page.locator('#fe-er-reset').click()
        expect(page.locator('[data-er-link]')).to_have_count(0)
        expect(page.locator('#fe-er-back')).to_be_disabled()
    # Wrong guess, no guess, keyboard activation and a mid-way scenario change.
    page.locator('#fe-er-case').select_option('customer')
    page.locator('#fe-er-guess').select_option('one-one')
    for _ in range(3):
        page.locator('#fe-er-next').click()
    expect(page.locator('#fe-er-feedback')).to_contain_text('予想とは異なりました')
    page.locator('#fe-er-case').select_option('product')
    expect(page.locator('[data-er-link]')).to_have_count(0)
    page.locator('#fe-er-next').focus()
    page.locator('#fe-er-next').press('Enter')
    expect(page.locator('[data-er-link]')).to_have_count(1)
    for _ in range(3):
        page.locator('#fe-er-next').click()
    expect(page.locator('#fe-er-feedback')).to_contain_text('予想を省略')
    contained(page, root)


def logic_circuit_boolean_expression(page, expect):
    root = '#fe-logic-demo'
    # Android/Chromium: NOT must have a drawn overline, not a combining mark.
    overbars = page.locator('.fe-logic-overbar')
    assert overbars.count() >= 20, 'Missing NOT markers in explanations'
    for selector in ('.fe-logic-equation .fe-logic-overbar',
                     '#fe-logic-demo .fe-logic-overbar',
                     'table .fe-logic-overbar'):
        marker = page.locator(selector).first
        expect(marker).to_be_visible()
        style = marker.evaluate('el => ({line:getComputedStyle(el).textDecorationLine, letter:el.textContent, width:el.getBoundingClientRect().width})')
        assert 'overline' in style['line'] and style['letter'] in ('X', 'A') and style['width'] > 0, style
    assert not page.locator('body').evaluate("el => /[AX]\\u0305/.test(el.textContent)"), 'Combining overline remains'
    expect(page.locator('#fe-logic-original')).to_have_text('？')
    expect(page.locator('#fe-logic-count')).to_have_text('0 / 8 通りを確認済み')
    combos = [(x, y, z) for x in (0, 1) for y in (0, 1) for z in (0, 1)]
    for x, y, z in combos:
        key = f'{x}{y}{z}'
        result = y & z
        page.locator('#fe-logic-x').select_option(str(x))
        page.locator('#fe-logic-y').select_option(str(y))
        page.locator('#fe-logic-z').select_option(str(z))
        expect(page.locator('#fe-logic-original')).to_have_text('？')
        expect(page.locator('#fe-logic-simplified')).to_have_text('？')
        page.locator('#fe-logic-guess').select_option(str(result))
        page.locator('#fe-logic-check').click()
        expect(page.locator('#fe-logic-original')).to_have_text(str(result))
        expect(page.locator('#fe-logic-simplified')).to_have_text(str(result))
        expect(page.locator('#fe-logic-feedback')).to_contain_text('予想正解')
        expect(page.locator('#fe-logic-details')).to_contain_text('両方の出力は一致')
        row = page.locator(f'[data-logic-combination="{key}"]')
        expect(row.locator('[data-logic-original]')).to_have_text(str(result))
        expect(row.locator('[data-logic-simple]')).to_have_text(str(result))
        expect(row).to_have_attribute('data-selected', 'true')
    expect(page.locator('#fe-logic-count')).to_have_text('8 / 8 通りを確認済み')
    # Wrong prediction and skipped prediction.
    page.locator('#fe-logic-x').select_option('0')
    page.locator('#fe-logic-y').select_option('1')
    page.locator('#fe-logic-z').select_option('1')
    page.locator('#fe-logic-guess').select_option('0')
    page.locator('#fe-logic-check').click()
    expect(page.locator('#fe-logic-feedback')).to_contain_text('予想とは異なりました')
    page.locator('#fe-logic-next').click()
    expect(page.locator('#fe-logic-original')).to_have_text('？')
    expect(page.locator('#fe-logic-guess')).to_have_value('')
    page.locator('#fe-logic-check').focus()
    page.locator('#fe-logic-check').press('Enter')
    expect(page.locator('#fe-logic-feedback')).to_contain_text('予想を省略')
    page.locator('#fe-logic-reset').click()
    expect(page.locator('#fe-logic-count')).to_have_text('0 / 8 通りを確認済み')
    expect(page.locator('#fe-logic-original')).to_have_text('？')
    for row in page.locator('[data-logic-combination]').all():
        expect(row.locator('[data-logic-original]')).to_have_text('—')
    contained(page, root)


def parity_check(page, expect):
    root = '#fe-parity-demo'
    expect(page.locator('#fe-parity-send')).to_be_enabled()
    expect(page.locator('#fe-parity-one')).to_be_disabled()
    scenarios = [
        ('1011010', 'even', '0', '01011010'),
        ('1111010', 'even', '1', '11111010'),
        ('0000000', 'odd', '1', '10000000'),
        ('1111111', 'odd', '0', '01111111'),
    ]
    for source, kind, bit, expected in scenarios:
        page.locator('#fe-parity-preset').select_option(source)
        page.locator('#fe-parity-mode').select_option(kind)
        page.locator('#fe-parity-guess-bit').select_option(bit)
        page.locator('#fe-parity-send').click()
        expect(page.locator('#fe-parity-sent-text')).to_have_text(expected)
        expect(page.locator('#fe-parity-feedback')).to_contain_text('予想正解')
        expect(page.locator('#fe-parity-sent .fe-parity-demo__bit')).to_have_count(8)
        expect(page.locator('#fe-parity-one')).to_be_enabled()
        # No bit corruption: the receiver accepts the word.
        page.locator('#fe-parity-none').click()
        page.locator('#fe-parity-guess-detect').select_option('no')
        page.locator('#fe-parity-check').click()
        expect(page.locator('#fe-parity-verdict')).to_contain_text('検出しませんでした')
        expect(page.locator('#fe-parity-feedback')).to_contain_text('予想正解')
        # One-bit corruption: change the overall parity, always detected.
        page.locator('#fe-parity-one').click()
        page.locator('#fe-parity-guess-detect').select_option('yes')
        page.locator('#fe-parity-check').click()
        expect(page.locator('#fe-parity-verdict')).to_contain_text('誤りを検出しました')
        expect(page.locator('#fe-parity-feedback')).to_contain_text('予想正解')
        expect(page.locator('#fe-parity-received [data-flipped="true"]')).to_have_count(1)
        # Two-bit corruption: changes the message without changing parity.
        page.locator('#fe-parity-two').click()
        page.locator('#fe-parity-guess-detect').select_option('yes')
        page.locator('#fe-parity-check').click()
        expect(page.locator('#fe-parity-verdict')).to_contain_text('検出しませんでした')
        expect(page.locator('#fe-parity-verdict')).to_contain_text('2ビット反転')
        expect(page.locator('#fe-parity-feedback')).to_contain_text('予想とは異なりました')
        expect(page.locator('#fe-parity-received [data-flipped="true"]')).to_have_count(2)
        assert page.locator('#fe-parity-sent-text').inner_text() != page.locator('#fe-parity-received-text').inner_text()
    # Invalid input, valid recovery, ignored prediction and native keyboard.
    page.locator('#fe-parity-data').fill('0101012')
    expect(page.locator('#fe-parity-send')).to_be_disabled()
    expect(page.locator('#fe-parity-error')).to_be_visible()
    page.locator('#fe-parity-data').fill('1111010')
    page.locator('#fe-parity-mode').select_option('even')
    expect(page.locator('#fe-parity-send')).to_be_enabled()
    page.locator('#fe-parity-send').focus()
    page.locator('#fe-parity-send').press('Enter')
    expect(page.locator('#fe-parity-sent-text')).to_have_text('11111010')
    expect(page.locator('#fe-parity-feedback')).to_contain_text('予想を省略')
    page.locator('#fe-parity-one').click()
    page.locator('#fe-parity-check').click()
    expect(page.locator('#fe-parity-feedback')).to_contain_text('予想を省略')
    page.locator('#fe-parity-reset').click()
    expect(page.locator('#fe-parity-one')).to_be_disabled()
    expect(page.locator('#fe-parity-sent-text')).to_contain_text('送信前')
    contained(page, root)


def cache_hit_rate_average_access_time(page, expect):
    root = '#fe-cache-demo'
    cases = [
        (0, '300 ns', '420 ns', 'a'),
        (50, '180 ns', '220 ns', 'a'),
        (75, '120 ns', '120 ns', 'equal'),
        (100, '60 ns', '20 ns', 'b'),
    ]
    for p, expected_a, expected_b, winner in cases:
        page.locator('#fe-cache-hit-number').fill(str(p))
        expect(page.locator('#fe-cache-a-value')).to_have_text('？')
        page.locator('#fe-cache-guess').select_option(winner)
        page.locator('#fe-cache-check').click()
        expect(page.locator('#fe-cache-a-value')).to_have_text(expected_a)
        expect(page.locator('#fe-cache-b-value')).to_have_text(expected_b)
        expect(page.locator('#fe-cache-feedback')).to_contain_text('予想正解')
        expect(page.locator('#fe-cache-a-formula')).to_contain_text('ns')
        if p == 75:
            expect(page.locator('#fe-cache-answer')).to_contain_text('同じ')
    # Slider and the numeric input are synchronized; results are hidden again.
    page.locator('#fe-cache-hit').evaluate(
        "el => { el.value = '80'; el.dispatchEvent(new Event('input', {bubbles:true})); }")
    expect(page.locator('#fe-cache-hit-number')).to_have_value('80')
    expect(page.locator('#fe-cache-b-value')).to_have_text('？')
    page.locator('#fe-cache-guess').select_option('a')
    page.locator('#fe-cache-check').click()
    expect(page.locator('#fe-cache-feedback')).to_contain_text('予想とは異なりました')
    # The same-as average intersection from the original article is 75%.
    page.locator('#fe-cache-equal').click()
    expect(page.locator('#fe-cache-hit-number')).to_have_value('75')
    expect(page.locator('#fe-cache-a-value')).to_have_text('？')
    page.locator('#fe-cache-check').focus()
    page.locator('#fe-cache-check').press('Enter')
    expect(page.locator('#fe-cache-answer')).to_contain_text('同じ')
    # Change time assumptions and test invalid input / recovery.
    page.locator('#fe-cache-a-cache').fill('40')
    expect(page.locator('#fe-cache-a-value')).to_have_text('？')
    page.locator('#fe-cache-a-cache').fill('-1')
    expect(page.locator('#fe-cache-check')).to_be_disabled()
    expect(page.locator('#fe-cache-error')).to_be_visible()
    page.locator('#fe-cache-a-cache').fill('60')
    expect(page.locator('#fe-cache-check')).to_be_enabled()
    # Degenerate intersection cases must not divide by zero or invent a solution.
    page.locator('#fe-cache-a-cache').fill('20')
    page.locator('#fe-cache-a-memory').fill('420')
    page.locator('#fe-cache-equal').click()
    expect(page.locator('#fe-cache-feedback')).to_contain_text('どのヒット率でも同じ')
    page.locator('#fe-cache-b-cache').fill('30')
    page.locator('#fe-cache-b-memory').fill('430')
    page.locator('#fe-cache-equal').click()
    expect(page.locator('#fe-cache-feedback')).to_contain_text('直線が平行')
    page.locator('#fe-cache-reset').click()
    expect(page.locator('#fe-cache-hit-number')).to_have_value('0')
    expect(page.locator('#fe-cache-a-cache')).to_have_value('60')
    expect(page.locator('#fe-cache-a-value')).to_have_text('？')
    contained(page, root)


def five_stage_pipeline(page, expect):
    root = '#fe-pipe-demo'
    expect(page.locator('#fe-pipe-cycle')).to_have_text('0 / 10 サイクル')
    expect(page.locator('#fe-pipe-back')).to_be_disabled()
    for n in (1, 3, 6, 10):
        page.locator('#fe-pipe-count').select_option(str(n))
        expect(page.locator('#fe-pipe-table tbody tr')).to_have_count(n)
        expect(page.locator('#fe-pipe-cycle')).to_have_text(f'0 / {n+4} サイクル')
        page.locator('#fe-pipe-guess').select_option('0')
        page.locator('#fe-pipe-next').click()
        expect(page.locator('#fe-pipe-feedback')).to_contain_text('予想正解')
        expect(page.locator('[data-instruction="1"][data-stage="IF"]')).to_have_attribute('data-active', 'true')
        for cycle in range(2, n+5):
            page.locator('#fe-pipe-next').click()
            expect(page.locator('#fe-pipe-cycle')).to_have_text(f'{cycle} / {n+4} サイクル')
            expect(page.locator('#fe-pipe-completed')).to_have_text(
                f'{max(0, min(n, cycle-4))} / {n} 命令完了')
            active = max(0, min(n, cycle) - max(1, cycle-4) + 1)
            expect(page.locator('#fe-pipe-table td[data-active="true"]')).to_have_count(active)
            if cycle == 5 and n >= 5:
                expect(page.locator('[data-instruction="1"][data-stage="WB"]')).to_have_attribute('data-active', 'true')
                expect(page.locator('[data-instruction="5"][data-stage="IF"]')).to_have_attribute('data-active', 'true')
        expect(page.locator('#fe-pipe-next')).to_be_disabled()
        expect(page.locator('#fe-pipe-completed')).to_have_text(f'{n} / {n} 命令完了')
        page.locator('#fe-pipe-back').click()
        expect(page.locator('#fe-pipe-next')).to_be_enabled()
        page.locator('#fe-pipe-reset').click()
        expect(page.locator('#fe-pipe-cycle')).to_have_text(f'0 / {n+4} サイクル')
    # Incorrect prediction and keyboard.
    page.locator('#fe-pipe-count').select_option('6')
    page.locator('#fe-pipe-guess').select_option('1')
    page.locator('#fe-pipe-next').focus()
    page.locator('#fe-pipe-next').press('Enter')
    expect(page.locator('#fe-pipe-feedback')).to_contain_text('予想とは異なりました')
    page.locator('#fe-pipe-finish').click()
    expect(page.locator('#fe-pipe-cycle')).to_have_text('10 / 10 サイクル')
    expect(page.locator('#fe-pipe-completed')).to_have_text('6 / 6 命令完了')
    contained(page, root)


def sql_group_by_aggregate_functions(page, expect):
    root = '#fe-group-demo'
    def choose(where, kind, having):
        page.locator('#fe-group-where').select_option(str(where))
        page.locator('#fe-group-kind').select_option(kind)
        page.locator('#fe-group-having').select_option(str(having))
        expect(page.locator('#fe-group-stage')).to_contain_text('FROM')
        expect(page.locator('#fe-group-table tbody tr')).to_have_count(5)

    def advance():
        for stage in ('WHERE', 'GROUP BY', 'HAVING', 'SELECT'):
            page.locator('#fe-group-next').click()
            expect(page.locator('#fe-group-stage')).to_contain_text(stage)

    choose(0, 'SUM', 0)
    page.locator('#fe-group-guess').select_option('3')
    advance()
    expect(page.locator('#fe-group-table tbody tr')).to_have_count(3)
    expect(page.locator('#fe-group-table tbody')).to_contain_text('30')
    expect(page.locator('#fe-group-table tbody')).to_contain_text('20')
    expect(page.locator('#fe-group-table tbody')).to_contain_text('8')
    expect(page.locator('#fe-group-feedback')).to_contain_text('予想正解')
    expect(page.locator('#fe-group-next')).to_be_disabled()
    # Back from SELECT re-exposes HAVING result with excluded rows.
    page.locator('#fe-group-back').click()
    expect(page.locator('#fe-group-stage')).to_contain_text('HAVING')
    page.locator('#fe-group-next').click()
    choose(10, 'SUM', 20)
    page.locator('#fe-group-guess').select_option('1')
    page.locator('#fe-group-next').click()
    expect(page.locator('#fe-group-table tbody tr[data-selected="true"]')).to_have_count(3)
    expect(page.locator('#fe-group-table tbody tr[data-selected="false"]')).to_have_count(2)
    page.locator('#fe-group-next').click()
    expect(page.locator('#fe-group-table tbody tr')).to_have_count(2)
    page.locator('#fe-group-next').click()
    expect(page.locator('#fe-group-table tbody tr[data-selected="true"]')).to_have_count(1)
    page.locator('#fe-group-next').click()
    expect(page.locator('#fe-group-table tbody tr')).to_have_count(1)
    expect(page.locator('#fe-group-table tbody')).to_contain_text('8月1日')
    expect(page.locator('#fe-group-table tbody')).to_contain_text('30')
    expect(page.locator('#fe-group-feedback')).to_contain_text('予想正解')
    # AVG is calculated from rows surviving WHERE, and HAVING uses the aggregate.
    choose(0, 'AVG', 10)
    page.locator('#fe-group-guess').select_option('1')
    advance()
    expect(page.locator('#fe-group-table tbody tr')).to_have_count(1)
    expect(page.locator('#fe-group-table tbody')).to_contain_text('15')
    # COUNT counts rows, not summed quantities.
    choose(0, 'COUNT', 0)
    page.locator('#fe-group-guess').select_option('3')
    advance()
    expect(page.locator('#fe-group-table tbody tr')).to_have_count(3)
    expect(page.locator('#fe-group-table tbody')).to_contain_text('8月3日')
    expect(page.locator('#fe-group-table tbody')).to_contain_text('1')
    # Empty input after WHERE: no phantom group and zero-result feedback.
    choose(25, 'SUM', 0)
    page.locator('#fe-group-guess').select_option('0')
    advance()
    expect(page.locator('#fe-group-table tbody tr')).to_have_count(0)
    expect(page.locator('#fe-group-explanation')).to_contain_text('0グループ')
    expect(page.locator('#fe-group-feedback')).to_contain_text('予想正解')
    # Wrong guess, keyboard Enter, reset and responsive containment.
    choose(0, 'SUM', 0)
    page.locator('#fe-group-guess').select_option('0')
    page.locator('#fe-group-next').focus()
    page.locator('#fe-group-next').press('Enter')
    for _ in range(3):
        page.locator('#fe-group-next').click()
    expect(page.locator('#fe-group-feedback')).to_contain_text('予想とは異なりました')
    page.locator('#fe-group-reset').click()
    expect(page.locator('#fe-group-stage')).to_contain_text('FROM')
    expect(page.locator('#fe-group-where')).to_have_value('0')
    expect(page.locator('#fe-group-kind')).to_have_value('SUM')
    expect(page.locator('#fe-group-guess')).to_have_value('')
    contained(page, root)


def packet_filtering_port_rules(page, expect):
    root = '#fe-port-demo'
    rules = page.locator('[data-fe-port-rule]')
    expect(rules).to_have_count(3)
    fixed_table = page.locator('.fe-port-demo__rules').inner_text()
    cases = [
        # TCP, fixed policy R1, R2 and R3 each genuinely match.
        ('80', '50000', 'request', 'TCP', 'allow', 'R1',
         '192.0.2.10:50000', '198.51.100.20:80'),
        ('80', '50000', 'reply', 'TCP', 'allow', 'R2',
         '198.51.100.20:80', '192.0.2.10:50000'),
        ('443', '51000', 'request', 'TCP', 'allow', 'R3',
         '192.0.2.10:51000', '198.51.100.20:443'),
        # Only packet fields change, but policy remains unchanged.
        ('80', '51000', 'request', 'TCP', 'deny', None,
         '192.0.2.10:51000', '198.51.100.20:80'),
        ('443', '50000', 'request', 'TCP', 'deny', None,
         '192.0.2.10:50000', '198.51.100.20:443'),
        ('443', '51000', 'reply', 'TCP', 'deny', None,
         '198.51.100.20:443', '192.0.2.10:51000'),
        ('80', '50000', 'request', 'UDP', 'deny', None,
         '192.0.2.10:50000', '198.51.100.20:80'),
    ]
    for service, client, direction, protocol, expected, rule, src, dst in cases:
        page.locator('#fe-port-service').select_option(service)
        page.locator('#fe-port-client').select_option(client)
        page.locator('#fe-port-direction').select_option(direction)
        page.locator('#fe-port-protocol').select_option(protocol)
        expect(page.locator('#fe-port-verdict')).to_contain_text('判定前')
        expect(page.locator('#fe-port-packet')).to_contain_text(protocol)
        expect(page.locator('#fe-port-packet')).to_contain_text('送信元 ' + src)
        expect(page.locator('#fe-port-packet')).to_contain_text('宛先 ' + dst)
        assert page.locator('.fe-port-demo__rules').inner_text() == fixed_table
        expect(page.locator('[data-matched="true"]')).to_have_count(0)
        page.locator('#fe-port-guess').select_option(expected)
        page.locator('#fe-port-check').click()
        expect(page.locator('#fe-port-verdict')).to_have_text(
            '判定：許可' if expected == 'allow' else '判定：拒否')
        expect(page.locator('#fe-port-feedback')).to_contain_text('予想正解')
        if rule:
            expect(page.locator('#fe-port-explanation')).to_contain_text(rule)
            expect(page.locator('[data-matched="true"]')).to_have_count(1)
            expect(page.locator(f'[data-fe-port-rule="{rule}"]')).to_have_attribute('data-matched', 'true')
        else:
            expect(page.locator('#fe-port-explanation')).to_contain_text('一致しません')
            expect(page.locator('[data-matched="true"]')).to_have_count(0)
    # A wrong prediction and concrete mismatch reason for changing only client port.
    page.locator('#fe-port-protocol').select_option('TCP')
    page.locator('#fe-port-service').select_option('80')
    page.locator('#fe-port-client').select_option('51000')
    page.locator('#fe-port-direction').select_option('request')
    page.locator('#fe-port-guess').select_option('allow')
    page.locator('#fe-port-check').click()
    expect(page.locator('#fe-port-feedback')).to_contain_text('予想とは異なりました')
    expect(page.locator('#fe-port-explanation')).to_contain_text('送信元ポート')
    # A change to a single header field hides the old answer before prediction.
    page.locator('#fe-port-client').select_option('50000')
    expect(page.locator('#fe-port-verdict')).to_contain_text('判定前')
    expect(page.locator('#fe-port-guess')).to_have_value('')
    page.locator('#fe-port-check').focus()
    page.locator('#fe-port-check').press('Enter')
    expect(page.locator('#fe-port-feedback')).to_contain_text('予想を省略')
    expect(page.locator('#fe-port-verdict')).to_have_text('判定：許可')
    page.locator('#fe-port-reset').click()
    expect(page.locator('#fe-port-service')).to_have_value('80')
    expect(page.locator('#fe-port-client')).to_have_value('50000')
    expect(page.locator('#fe-port-direction')).to_have_value('request')
    expect(page.locator('#fe-port-protocol')).to_have_value('TCP')
    expect(page.locator('#fe-port-verdict')).to_contain_text('判定前')
    assert page.locator('.fe-port-demo__rules').inner_text() == fixed_table
    contained(page, root)

def response_time(page, expect):
    root = page.locator('#fe-response-demo')
    def result(r, total, start, first):
        expect(root.locator('[data-response]')).to_contain_text(f'レスポンスタイム：{r}秒')
        expect(root.locator('[data-turnaround]')).to_contain_text(f'ターンアラウンドタイム：{total}秒')
        expect(root.locator('[data-response-endpoints]')).to_have_text(f'入力完了{start}秒 → 出力開始{first}秒')
        expect(root.locator('[data-turnaround-endpoints]')).to_have_text(f'入力開始0秒 → 全出力完了{total}秒')
        # Check rendered measurement geometry against the shared timeline.
        ranges = root.evaluate("""root => {
          const axis = root.querySelector('[data-timeline]').getBoundingClientRect();
          const r = root.querySelector('[data-response-range]').getBoundingClientRect();
          return {width: axis.width, offset: r.left - axis.left, response: r.width};
        }""")
        assert abs(ranges['offset'] - ranges['width'] * start / total) < 2
        assert abs(ranges['response'] - ranges['width'] * r / total) < 2
    def value(name, number):
        slider = root.locator('#fe-response-' + name)
        slider.focus()
        slider.press('Home')
        minimum = int(slider.get_attribute('min'))
        for _ in range(number - minimum):
            slider.press('ArrowRight')
        expect(slider).to_have_value(str(number))
        expect(root.locator('#fe-response-' + name + '-value')).to_have_text(f'{number}秒')
    apply = root.locator('[data-apply]')
    result(7, 14, 2, 9)
    value('input', 5)
    expect(root.locator('[data-feedback]')).to_contain_text('反映前')
    result(7, 14, 2, 9)
    apply.press('Enter')
    result(7, 17, 5, 12)
    value('output', 8)
    root.locator('input[value="turnaround"]').check()
    apply.click()
    result(7, 20, 5, 12)
    expect(root.locator('[data-feedback]')).to_contain_text('予想は正しい')
    root.locator('input[value="both"]').check()
    apply.click()
    expect(root.locator('[data-feedback]')).to_contain_text('出力だけを延ばす場合はターンアラウンドタイムだけ')
    for name, number in [('input', 0), ('wait', 0), ('work', 1), ('output', 0)]:
        value(name, number)
    apply.click()
    result(1, 1, 0, 1)
    expect(root.locator('[data-bar="input"]')).to_be_hidden()
    expect(root.locator('[data-bar="wait"]')).to_be_hidden()
    expect(root.locator('[data-bar="output"]')).to_be_hidden()
    for name in ['input', 'wait', 'work', 'output']:
        value(name, 10)
    apply.click()
    result(20, 40, 10, 30)
    root.locator('[data-reset]').click()
    result(7, 14, 2, 9)
    expect(root.locator('input[name="fe-response-guess"]:checked')).to_have_count(0)
    apply.click()  # prediction may be omitted
    result(7, 14, 2, 9)
    contained(page, '#fe-response-demo')


def csma_cd(page, expect):
    root = page.locator('#fe-csma-cd-demo')
    scenario = root.locator('[data-scenario]')
    medium = root.locator('.fe-csma-demo__medium')
    step = root.locator('[data-step]')
    next_step = root.locator('[data-next]')
    expect(step).to_have_text('1 / 7')
    idle_background = medium.evaluate('el => getComputedStyle(el).backgroundColor')
    next_step.press('Enter')
    next_step.click()
    expect(medium).to_have_attribute('data-condition', 'collision')
    expect(medium.locator('[data-medium]')).to_have_text('衝突')
    expect(medium).to_have_css('background-color', 'rgb(255, 240, 223)')
    expect(root.locator('[data-trace] li').first).to_have_text('初期状態')

    root.locator('[data-back]').click()
    expect(medium).to_have_attribute('data-condition', 'idle')
    expect(medium).to_have_css('background-color', idle_background)
    scenario.select_option('staggered')
    expect(step).to_have_text('1 / 5')
    contained(page, '#fe-csma-cd-demo')
    next_step.click()
    next_step.click()
    expect(medium).to_have_attribute('data-condition', 'busy')
    expect(medium).to_have_css('background-color', 'rgb(229, 242, 255)')
    next_step.click()
    next_step.click()
    expect(next_step).to_be_disabled()
    root.locator('[data-reset]').click()
    expect(scenario).to_have_value('staggered')
    expect(step).to_have_text('1 / 5')
    expect(medium).to_have_attribute('data-condition', 'idle')


def raid_first_step(page, expect):
    root = page.locator('[data-first-step="raid"]')
    root.locator('[data-action="fail"]').press('Enter')
    expect(root.locator('.is-failed')).to_contain_text('ディスク1：故障')
    expect(root.locator('[data-result]')).to_contain_text('復元できません')
    for mode, evidence in [('1', '複製'), ('5', 'パリティ')]:
        root.locator(f'input[value="{mode}"]').check()
        expect(root.locator('.is-failed')).to_have_count(1)
        expect(root.locator('[data-result]')).to_contain_text('復元できます')
        expect(root.locator('[data-result]')).to_contain_text(evidence)
    root.locator('[data-action="reset"]').click()
    expect(root.locator('.is-failed')).to_have_count(0)


    # The capacity lesson is independent of the disk failure lesson above.
    selector = '[data-raid-capacity]'
    capacity = page.locator(selector)
    expect(capacity).to_be_visible()
    result = capacity.locator('[data-result]')
    count = capacity.locator('[data-count]')
    cards = capacity.locator('[data-board] li')
    decrease = capacity.locator('[data-action="decrease"]')
    increase = capacity.locator('[data-action="increase"]')
    def mode(value):
        capacity.locator(f'input[name="raid-capacity-mode"][value="{value}"]').check()
    def size(value):
        capacity.locator(f'input[name="raid-capacity-size"][value="{value}"]').check()
    def state(n, total, usable, efficiency, data_cards):
        expect(count).to_have_text(f'{n}台')
        expect(result).to_have_text(f'総容量：{total}TB ／ 実効容量：{usable}TB ／ 容量効率：{efficiency}%')
        expect(cards).to_have_count(n)
        expect(capacity.locator('[data-board] .is-included')).to_have_count(data_cards)
        contained(page, selector)

    state(8, 8, 4, 50, 4)
    expect(cards.nth(1)).to_contain_text('複製')
    mode(0)
    state(8, 8, 8, 100, 8)
    mode(5)
    state(8, 8, 7, 87.5, 7)
    expect(cards.last).to_contain_text('パリティ相当')
    for _ in range(5):
        decrease.click()
    state(3, 3, 2, 66.7, 2)
    expect(decrease).to_be_disabled()
    mode(1)
    state(4, 4, 2, 50, 2)
    increase.press('Enter')
    state(6, 6, 3, 50, 3)
    size(4)
    state(6, 24, 12, 50, 3)
    expect(capacity.locator('[data-calculation]')).to_contain_text('6 × 4 ÷ 2 = 12TB')
    decrease.click()
    decrease.click()
    state(2, 8, 4, 50, 1)
    expect(decrease).to_be_disabled()
    for _ in range(5):
        increase.click()
    state(12, 48, 24, 50, 6)
    expect(increase).to_be_disabled()
    capacity.locator('[data-action="reset"]').click()
    state(8, 8, 4, 50, 4)
    expect(capacity.locator('input[name="raid-capacity-mode"][value="1"]')).to_be_checked()
    expect(capacity.locator('input[name="raid-capacity-size"][value="1"]')).to_be_checked()
    expect(root.locator('.is-failed')).to_have_count(0)


def join_first_step(page, expect):
    root = page.locator('[data-first-step="join"]')
    sql = root.locator('.first-step-demo__sql')
    clause = sql.locator('mark[data-join-clause]')
    rows = root.locator('[data-board] li')
    expect(sql).to_contain_text('ON E.id = P.employee_id')
    expect(clause).to_have_text("AND P.status = 'active';")
    expect(rows).to_have_text(['佐藤：進行中の案件', '鈴木：NULL', '田中：NULL'])
    root.locator('input[value="where"]').check()
    expect(clause).to_have_text("WHERE P.status = 'active';")
    expect(rows).to_have_text(['佐藤：進行中の案件'])
    expect(root.locator('[data-result]')).to_contain_text('WHEREで結合後に絞る')
    assert sql.evaluate('el => el.scrollWidth <= el.clientWidth + 1'), 'SQL example overflows'
    root.locator('input[value="on"]').check()
    expect(clause).to_have_text("AND P.status = 'active';")
    expect(rows).to_have_count(3)


def kmeans_first_step(page, expect):
    root = page.locator('[data-first-step="kmeans"]')
    next_step = root.locator('[data-action="next"]')
    result = root.locator('[data-result]')
    next_step.press('Enter')
    expect(result).to_contain_text('Aは1・2、Bは4・6・9・10')
    expect(next_step).to_have_text('重心を更新する')
    next_step.click()
    expect(result).to_contain_text('A＝1.5、B＝7.25')
    expect(root.locator('svg line').first).to_have_attribute('x1', '57.5')
    next_step.click()
    expect(result).to_contain_text('Aは1・2・4、Bは6・9・10')
    next_step.click()
    next_step.click()
    expect(result).to_contain_text('完了')
    expect(next_step).to_be_disabled()
    root.locator('[data-action="reset"]').click()
    expect(result).to_contain_text('A＝1、B＝4')


def time_split_first_step(page, expect):
    root = page.locator('[data-first-step="time"]')
    next_step = root.locator('[data-action="next"]')
    result = root.locator('[data-result]')
    next_step.press('Enter')
    expect(result).to_have_text('1〜4月で学習し、5月で検証します。')
    next_step.click()
    expect(next_step).to_be_disabled()
    root.locator('input[value="mixed"]').check()
    months = root.locator('[data-board] li')
    expect(months.nth(2)).to_have_text('3月：学習（未来）')
    expect(result).to_contain_text('未来の情報')
    expect(next_step).to_have_text('固定例の理由を見る')
    expect(next_step).to_be_enabled()
    reason = root.locator('[data-fixed-reason]')
    expect(reason).to_be_empty()
    fixed_months = months.all_text_contents()
    next_step.press('Enter')
    expect(reason).to_contain_text('月の配置を固定しています')
    expect(months).to_have_text(fixed_months)
    root.locator('[data-action="reset"]').click()
    expect(reason).to_be_empty()
    expect(next_step).to_have_text('次の分割')
    expect(result).to_have_text('1〜3月で学習し、4月で検証します。')


def hamming_first_step(page, expect):
    root = page.locator('[data-first-step="hamming"]')
    bit = root.locator('[data-bit="6"]')
    received = root.locator('[data-received]')
    checks = root.locator('[data-checks] li')
    result = root.locator('[data-result]')
    guide = root.locator('[data-hamming-guide]')
    expect(received).to_have_text('0110011')
    expect(guide).to_contain_text('位置6：1')
    expect(checks.nth(1)).to_contain_text('1が4個（偶数）→ 一致')
    bit.press('Enter')
    expect(bit).to_have_attribute('aria-pressed', 'true')
    expect(received).to_have_text('0110001')
    expect(checks.nth(0)).to_contain_text('1が2個（偶数）→ 一致')
    expect(checks.nth(1)).to_contain_text('1101 → 1が3個（奇数）→ 不一致')
    expect(checks.nth(2)).to_contain_text('0001 → 1が1個（奇数）→ 不一致')
    expect(result).to_contain_text('110（不一致＝1）。4＋2＝6 → 左から位置6')
    expect(guide).to_contain_text('誤りを訂正')
    root.locator('[data-action="correct"]').click()
    expect(result).to_contain_text('位置6を訂正しました')
    expect(received).to_have_text('0110011')
    expect(bit).to_have_text('位置6：1')
    root.locator('[data-bit="7"]').click()
    expect(result).to_contain_text('位置7')
    root.locator('[data-action="reset"]').click()
    expect(result).to_contain_text('最初の状態に戻しました')
    expect(guide).to_contain_text('位置6：1')
    expect(received).to_have_text('0110011')
    expect(root.locator('[data-action="correct"]')).to_be_disabled()


def conditional_first_step(page, expect):
    root = page.locator('[data-first-step="conditional"]')
    result = root.locator('[data-result]')
    expect(result).to_contain_text('分子40 ÷ 分母200 ＝ 20%')
    root.locator('input[value="member"]').check()
    expect(result).to_contain_text('分子24 ÷ 分母80 ＝ 30%')
    expect(root.locator('.is-included')).to_have_count(2)
    root.locator('input[value="coupon"]').check()
    expect(result).to_contain_text('分子24 ÷ 分母40 ＝ 60%')
    expect(root.locator('.is-selected')).to_have_count(1)


def markov_first_step(page, expect):
    root = page.locator('[data-first-step="markov"]')
    step = root.locator('[data-action="next"]')
    calculation = root.locator('[data-calculation]')
    cards = calculation.locator('.markov-calc-card')
    graph = root.locator('.first-step-demo__markov-graph')
    result = root.locator('[data-result]')

    def check_state(time, a, b):
        expect(graph.locator('[data-markov-time]')).to_have_text(f'時点{time}')
        expect(graph.locator('[data-markov-a]')).to_have_text(a)
        expect(graph.locator('[data-markov-b]')).to_have_text(b)
        expect(graph.locator('.markov-edge-labels text')).to_have_text(
            ['70%', '60%', '30%', '40%'])
        expect(result).to_contain_text(f'状態A：{a}、状態B：{b}')

    def check_calculation(time, formulas_a, formulas_b, sum_a, sum_b):
        expect(calculation.locator('.markov-calc-heading')).to_have_text(
            f'時点{time - 1} → 時点{time} の計算内訳')
        expect(cards).to_have_count(2)
        for target, formulas, total in [('a', formulas_a, sum_a), ('b', formulas_b, sum_b)]:
            card = calculation.locator(f'.markov-calc-card--{target}')
            expect(card.locator('.markov-calc-title')).to_have_text(
                f'状態{target.upper()}への到達確率')
            expect(card.locator('.markov-calc-route')).to_have_text(
                [f'A → {target.upper()}', f'B → {target.upper()}'])
            expect(card.locator('.markov-calc-formula')).to_have_text(formulas)
            expect(card.locator('.markov-calc-sum strong')).to_have_text(total)
            assert card.evaluate('el => el.scrollWidth <= el.clientWidth + 1')
        expect(calculation.locator('.markov-calc-total')).to_have_text('状態A・Bの合計： 100%')
        assert calculation.evaluate('el => el.scrollWidth <= el.clientWidth + 1')

    check_state(0, '100%', '0%')
    expect(cards).to_have_count(0)
    expect(step).to_be_enabled()
    expect(root.locator('[data-board]')).to_have_count(0)
    step.press('Enter')
    check_state(1, '70%', '30%')
    check_calculation(1, ['100% × 0.7 ＝ 70%', '0% × 0.4 ＝ 0%'],
                      ['100% × 0.3 ＝ 30%', '0% × 0.6 ＝ 0%'],
                      '70% ＋ 0% ＝ 70%', '30% ＋ 0% ＝ 30%')
    step.click()
    check_state(2, '61%', '39%')
    check_calculation(2, ['70% × 0.7 ＝ 49%', '30% × 0.4 ＝ 12%'],
                      ['70% × 0.3 ＝ 21%', '30% × 0.6 ＝ 18%'],
                      '49% ＋ 12% ＝ 61%', '21% ＋ 18% ＝ 39%')
    step.click()
    check_state(3, '58.3%', '41.7%')
    check_calculation(3, ['61% × 0.7 ＝ 42.7%', '39% × 0.4 ＝ 15.6%'],
                      ['61% × 0.3 ＝ 18.3%', '39% × 0.6 ＝ 23.4%'],
                      '42.7% ＋ 15.6% ＝ 58.3%', '18.3% ＋ 23.4% ＝ 41.7%')
    expect(step).to_be_disabled()
    expect(result).to_contain_text('3回まで')
    root.locator('[data-action="reset"]').click()
    check_state(0, '100%', '0%')
    expect(calculation).to_be_empty()
    expect(step).to_be_enabled()


def adder_first_step(page, expect):
    root = page.locator('[data-first-step="adder"]')
    result = root.locator('[data-result]')
    root.locator('[data-action="a"]').press('Enter')
    expect(result).to_contain_text('C＝0、S＝1')
    root.locator('[data-action="cin"]').click()
    expect(result).to_contain_text('2進数 10')
    expect(root.locator('[data-board]')).to_contain_text('(A XOR B) AND Cin ＝ 1')
    root.locator('[data-action="b"]').click()
    expect(result).to_contain_text('C＝1、S＝1')
    root.locator('[data-action="reset"]').click()
    expect(result).to_contain_text('C＝0、S＝0')


def dropout_first_step(page, expect):
    root = page.locator('[data-first-step="dropout"]')
    result = root.locator('[data-result]')
    next_sample = root.locator('[data-action="next"]')
    expect(root.locator('.is-failed')).to_have_count(2)
    initial = root.locator('.is-failed').all_text_contents()
    next_sample.press('Enter')
    assert root.locator('.is-failed').all_text_contents() != initial
    root.locator('[data-rate]').select_option('75')
    expect(result).to_contain_text('確率75%')
    root.locator('input[value="infer"]').check()
    expect(root.locator('.is-failed')).to_have_count(0)
    expect(next_sample).to_be_disabled()
    expect(result).to_contain_text('配置は変わりません')
    root.locator('[data-rate]').select_option('50')
    expect(root.locator('.is-failed')).to_have_count(0)
    root.locator('[data-action="reset"]').click()
    expect(root.locator('[data-rate]')).to_have_value('25')
    expect(next_sample).to_be_enabled()


def impurity_first_step(page, expect):
    root = page.locator('[data-first-step="impurity"]')
    board = root.locator('[data-board]')
    expect(root).to_have_css('border-top-width', '1px')
    expect(board).to_have_css('display', 'grid')
    assert board.evaluate("""el => getComputedStyle(el).gridTemplateColumns.split(' ').length === 5""")
    expect(root.locator('[data-calculation] .impurity-metric')).to_have_count(2)
    expect(root.locator('[data-gini]')).to_have_text('0.5')
    expect(root.locator('[data-entropy]')).to_have_text('1')
    increase = root.locator('[data-action="increase"]')
    increase.press('Enter')
    expect(root.locator('[data-proportions]')).to_have_text('10個中 A：6個（60%）、B：4個（40%）')
    expect(root.locator('[data-gini]')).to_have_text('0.48')
    expect(root.locator('[data-entropy]')).to_have_text('0.971')
    expect(root.locator('[data-entropy-formula]')).to_contain_text('0.442 ＋ Bの項 0.529')
    expect(root.locator('.is-selected')).to_have_count(6)
    for _ in range(4):
        increase.click()
    expect(increase).to_be_disabled()
    expect(root.locator('[data-gini]')).to_have_text('0')
    expect(root.locator('[data-entropy]')).to_have_text('0')
    expect(root.locator('[data-result]')).to_contain_text('両方0')
    root.locator('[data-action="reset"]').click()
    expect(root.locator('.is-selected')).to_have_count(5)
    assert root.locator('[data-calculation]').evaluate('el => el.scrollWidth <= el.clientWidth + 1')


def deadlock_wait_graph(page, expect):
    root = page.locator('#fe-deadlock-demo')
    graph = root.locator('.fe-deadlock-demo__graph')
    step = root.locator('#fe-deadlock-step')
    prev = root.locator('#fe-deadlock-prev')
    reset = root.locator('#fe-deadlock-reset')
    selector = root.locator('#fe-deadlock-case')
    judgment = root.locator('#fe-deadlock-judgment')

    def check(a, b, status):
        expect(graph.locator('[data-deadlock-edge="A"]')).to_have_attribute(
            'visibility', 'visible' if a else 'hidden')
        expect(graph.locator('[data-deadlock-edge="B"]')).to_have_attribute(
            'visibility', 'visible' if b else 'hidden')
        expect(graph.locator('[data-deadlock-graph-status]')).to_have_text(status)
        assert graph.evaluate('el => el.scrollWidth <= el.clientWidth + 1')

    check(False, False, '待ち関係なし')
    expect(prev).to_be_disabled()
    step.press('Enter')
    expect(graph.locator('[data-deadlock-held="A"]')).to_have_text('保持：X')
    step.click()
    expect(graph.locator('[data-deadlock-held="B"]')).to_have_text('保持：Y')
    step.click()
    check(True, False, '一方向の待ち')
    expect(graph.locator('[data-deadlock-edge-label="A"]')).to_have_text('Yを待つ')
    expect(judgment).to_contain_text('通常のロック待ち')
    root.locator('input[value="blocked"]').check()
    step.click()
    check(True, True, '循環待ち：A → B → A')
    expect(graph.locator('[data-deadlock-edge-label="B"]')).to_have_text('Xを待つ')
    expect(judgment).to_contain_text('デッドロック発生')
    expect(step).to_be_disabled()
    expect(root.locator('#fe-deadlock-result')).to_contain_text('正解')
    prev.click()
    check(True, False, '一方向の待ち')
    expect(step).to_be_enabled()
    reset.click()
    check(False, False, '待ち関係なし')
    expect(graph.locator('[data-deadlock-held="A"]')).to_have_text('保持：なし')
    selector.select_option('single')
    step.click()
    step.click()
    check(False, True, '一方向の待ち')
    step.click()
    check(False, False, '解放済み・再要求待ち')
    step.click()
    expect(graph.locator('[data-deadlock-held="B"]')).to_have_text('保持：X')
    check(False, False, '待ち関係なし')
    step.click()
    expect(step).to_be_disabled()
    selector.select_option('ordered')
    check(False, False, '待ち関係なし')
    for _ in range(7):
        step.click()
        assert not graph.evaluate("el => el.classList.contains('is-cycle')")
    expect(step).to_be_disabled()
    check(False, False, '待ち関係なし')


def lstm_gates(page, expect):
    root = page.locator('[data-gk-lstm]')
    graph = root.locator('.lstm-flow')

    def check(cell, hidden, retained, added):
        expect(graph.locator('[data-lstm-value="cell"]')).to_have_text(cell)
        expect(graph.locator('[data-lstm-value="hidden"]')).to_have_text(hidden)
        expect(graph.locator('[data-lstm-value="retained"]')).to_have_text('残す：' + retained)
        expect(graph.locator('[data-lstm-value="added"]')).to_have_text('追加：' + added)
        expect(root.locator('[data-lstm-calc="cell"]')).to_contain_text(cell)
        expect(root.locator('[data-lstm-calc="hidden"]')).to_contain_text(hidden)
        expect(root.locator('[data-result]')).to_contain_text(hidden)
        expect(root.locator('[data-lstm-summary="cell"]')).to_have_text(cell)
        expect(root.locator('[data-lstm-summary="hidden"]')).to_have_text(hidden)
        assert root.locator('.lstm-summary').evaluate('el => el.scrollWidth <= el.clientWidth + 1')
        assert graph.evaluate('el => el.scrollWidth <= el.clientWidth + 1')
        assert root.locator('.lstm-calculations').evaluate('el => el.scrollWidth <= el.clientWidth + 1')

    check('0.680', '0.414', '0.480', '0.200')
    assert root.locator('.lstm-summary').evaluate("""el => Boolean(
        el.compareDocumentPosition(el.closest('[data-gk-lstm]').querySelector('.lstm-flow'))
        & Node.DOCUMENT_POSITION_FOLLOWING)""")
    for gate, color in [('forget', 'rgb(82, 123, 165)'), ('input', 'rgb(76, 128, 109)'),
                        ('candidate', 'rgb(100, 116, 139)'), ('output', 'rgb(148, 107, 25)')]:
        assert root.locator(f'[data-{gate}]').evaluate(
            'el => getComputedStyle(el).accentColor') == color
    root.locator('[data-output]').press('Home')
    check('0.680', '0.000', '0.480', '0.200')
    root.locator('[data-lstm-reset]').click()
    check('0.680', '0.414', '0.480', '0.200')
    forget = root.locator('[data-forget]')
    forget.press('Home')
    expect(root.locator('[data-value-forget]')).to_have_text('0%')
    check('0.200', '0.138', '0.000', '0.200')
    root.locator('[data-output]').press('Home')
    check('0.200', '0.000', '0.000', '0.200')
    root.locator('[data-input]').press('Home')
    check('0.000', '0.000', '0.000', '0.000')
    root.locator('[data-lstm-reset]').click()
    check('0.680', '0.414', '0.480', '0.200')
    root.locator('[data-candidate]').press('End')
    check('0.980', '0.527', '0.480', '0.500')
    root.locator('[data-lstm-reset]').click()
    check('0.680', '0.414', '0.480', '0.200')
    contained(page, '[data-gk-lstm]')


def dummy_activity(page, expect):
    root = page.locator('#sg-dummy-demo')
    a = root.locator('[data-dummy-a]')
    b = root.locator('[data-dummy-b]')
    edge = root.locator('[data-dummy-edge]')
    def check(dummy, c, d):
        expect(edge).to_have_attribute('visibility', 'visible' if dummy else 'hidden')
        for key, ready in [('c', c), ('d', d)]:
            expect(root.locator(f'[data-dummy-{key}]')).to_have_text('開始可能' if ready else '開始不可')
            expect(root.locator(f'[data-dummy-label-{key}]')).to_have_text('開始可' if ready else '待ち')
        assert root.locator('figure').evaluate('el => el.scrollWidth <= el.clientWidth + 1')
    check(True, False, False)
    root.locator('input[value="off"]').press('Space')
    check(False, False, True)
    a.check()
    check(False, True, True)
    b.uncheck()
    check(False, True, False)
    root.locator('input[value="on"]').check()
    check(True, True, False)
    b.check()
    check(True, True, True)
    a.uncheck()
    check(True, False, False)
    b.uncheck()
    check(True, False, False)
    root.locator('[data-dummy-reset]').click()
    check(True, False, False)
    expect(b).to_be_checked()
    expect(a).not_to_be_checked()
    contained(page, '#sg-dummy-demo')


def gru_gates(page, expect):
    root = page.locator('[data-gk-gru]')
    z = root.locator('[data-gru-z]')
    r = root.locator('[data-gru-r]')
    def check(candidate, hidden, past, keep, mix):
        for key, value in [('candidate', candidate), ('hidden', hidden)]:
            expect(root.locator(f'[data-gru-value="{key}"]')).to_have_text(value)
            expect(root.locator(f'[data-gru-svg="{key}"]')).to_contain_text(value)
            expect(root.locator(f'[data-gru-calc="{key}"]')).to_contain_text(value)
        for key, value in [('past', past), ('keep', keep), ('mix', mix)]:
            expect(root.locator(f'[data-gru-svg="{key}"]')).to_have_text(value)
            expect(root.locator(f'[data-gru-calc="{key}"]')).to_contain_text(value)
        expect(root.locator('[data-gru-live]')).to_contain_text(hidden)
        for selector in ['.gru-summary', '.gru-flow', '.gru-calculations']:
            assert root.locator(selector).evaluate('el => el.scrollWidth <= el.clientWidth + 1')
    check('0.604', '0.601', '0.300', '0.420', '0.181')
    r.press('Home')
    check('0.380', '0.534', '0.000', '0.420', '0.114')
    r.press('End')
    check('0.762', '0.648', '0.600', '0.420', '0.228')
    z.press('End')
    check('0.762', '0.600', '0.600', '0.600', '0.000')
    r.press('Home')
    check('0.380', '0.600', '0.000', '0.600', '0.000')
    z.press('Home')
    check('0.380', '0.380', '0.000', '0.000', '0.380')
    root.locator('[data-gru-reset]').click()
    check('0.604', '0.601', '0.300', '0.420', '0.181')
    expect(z).to_have_value('70')
    expect(r).to_have_value('50')
    contained(page, '[data-gk-gru]')


def hierarchical_linkage(page, expect):
    root = page.locator('#ds-linkage-demo')
    select = root.locator('select')
    for mode, value, endpoints in [
        ('single', '3.00', ['112', '134', '208', '134']),
        ('complete', '7.00', ['48', '166', '272', '166']),
        ('centroid', '5.00', ['80', '134', '240', '134']),
        ('ward', '37.50', None),
    ]:
        select.select_option(mode)
        expect(root.locator('[data-linkage-number]')).to_have_text(value)
        expect(root.locator('[data-linkage-formula]')).to_contain_text(value)
        expect(root.locator('[data-linkage-line]')).to_have_attribute('visibility', 'hidden' if mode == 'ward' else 'visible')
        expect(root.locator('[data-linkage-ward-lines]')).to_have_attribute('visibility', 'visible' if mode == 'ward' else 'hidden')
        expect(root.locator('[data-linkage-centers]')).to_have_attribute('visibility', 'visible' if mode == 'centroid' else 'hidden')
        if endpoints:
            for attr, coord in zip(['x1', 'y1', 'x2', 'y2'], endpoints):
                expect(root.locator('[data-linkage-line]')).to_have_attribute(attr, coord)
        assert root.locator('figure').evaluate('el => el.scrollWidth <= el.clientWidth + 1')
    root.locator('[data-linkage-reset]').click()
    expect(select).to_have_value('single')
    expect(root.locator('[data-linkage-number]')).to_have_text('3.00')
    contained(page, '#ds-linkage-demo')


def virtual_memory_flow(page, expect):
    root = page.locator('#fe-vmem-demo')
    def check(event, removed, transfer, faults, hits, replacements):
        expect(root.locator('[data-vmem-event]')).to_contain_text(event)
        expect(root.locator('[data-vmem-removed]')).to_contain_text(removed)
        expect(root.locator('[data-vmem-transfer]')).to_have_attribute('visibility', 'visible' if transfer else 'hidden')
        for key, count in [('faults', faults), ('hits', hits), ('replacements', replacements)]:
            expect(root.locator('#fe-vmem-' + key)).to_have_text(str(count) + '回')
        assert root.locator('.fe-vmem-demo__flow').evaluate('el => el.scrollWidth <= el.clientWidth + 1')
    def context(target, processed, ram):
        expect(root.locator('#fe-vmem-target')).to_have_text(target)
        expect(root.locator('#fe-vmem-before .fe-vmem-demo__page')).to_have_text(ram)
        if processed is not None:
            expect(root.locator('#fe-vmem-progress')).to_have_text(processed)
        if target.startswith('P'):
            expect(root.locator('#fe-vmem-question')).to_have_text('予想：' + target + 'はRAMにありますか？')
        else:
            expect(root.locator('#fe-vmem-question')).to_have_text('予想：参照完了' if target == '参照完了' else '予想：入力を修正してください')
        assert root.locator('.fe-vmem-demo__context').evaluate('el => el.scrollWidth <= el.clientWidth + 1')
    next_button = root.locator('#fe-vmem-next')
    advanced = root.locator('#fe-vmem-advanced')
    sequence_input = root.locator('#fe-vmem-sequence')
    expect(advanced.locator('summary')).to_be_visible()
    expect(sequence_input).to_be_hidden()
    assert not advanced.evaluate('el => el.open')
    advanced.locator('summary').press('Enter')
    expect(sequence_input).to_be_visible()
    advanced.locator('summary').press('Enter')
    expect(sequence_input).to_be_hidden()
    for selector in ['#fe-vmem-trace', '#fe-vmem-virtual', '#fe-vmem-ram', '#fe-vmem-pending']:
        expect(root.locator(selector)).to_have_count(0)
    assert root.locator('.fe-vmem-demo__stats').evaluate('el => el.scrollWidth <= el.clientWidth + 1')
    context('P0', '処理済み：0 / 9', ['空き', '空き', '空き'])
    check('まだ参照', 'RAMは空', False, 0, 0, 0)
    root.locator('input[value="fault"]').check()
    next_button.click()
    check('P0を読み込み', '空き枠', True, 1, 0, 0)
    context('P1', '処理済み：1 / 9', ['P0', '空き', '空き'])
    expect(root.locator('[data-vmem-slot="0"] text')).to_have_text('P0')
    next_button.click()
    next_button.click()
    context('P0', '処理済み：3 / 9', ['P0', 'P1', 'P2'])
    root.locator('input[value="hit"]').check()
    next_button.click()
    check('ヒット', '置換なし', False, 3, 1, 0)
    next_button.click()
    next_button.click()
    check('P3を読み込み', 'P0をRAMから', True, 4, 2, 1)
    expect(root.locator('[data-vmem-slot="2"] text')).to_have_text('P3')
    root.locator('#fe-vmem-prev').click()
    check('ヒット', '置換なし', False, 3, 2, 0)
    context('P3', '処理済み：5 / 9', ['P0', 'P1', 'P2'])
    root.locator('#fe-vmem-all').click()
    check('P1を読み込み', 'P3をRAMから', True, 7, 2, 4)
    context('参照完了', '処理済み：9 / 9', ['P0', 'P4', 'P1'])
    expect(next_button).to_be_disabled()
    root.locator('#fe-vmem-reset').click()
    check('まだ参照', 'RAMは空', False, 0, 0, 0)
    root.locator('#fe-vmem-frames').select_option('4')
    expect(root.locator('[data-vmem-slot="3"]')).to_have_attribute('visibility', 'visible')
    context('P0', '処理済み：0 / 9', ['空き'] * 4)
    root.locator('#fe-vmem-frames').select_option('2')
    expect(root.locator('[data-vmem-slot="2"]')).to_have_attribute('visibility', 'hidden')
    advanced.locator('summary').click()
    expect(sequence_input).to_be_visible()
    sequence_input.fill('9')
    root.locator('#fe-vmem-sequence').press('Tab')
    expect(next_button).to_be_disabled()
    check('まだ参照', 'RAMは空', False, 0, 0, 0)
    context('入力エラー', None, ['空き', '空き'])
    expect(sequence_input).to_be_visible()
    root.locator('#fe-vmem-sequence').fill('5,5,2')
    root.locator('#fe-vmem-sequence').press('Tab')
    context('P5', '処理済み：0 / 3', ['空き', '空き'])
    next_button.click()
    context('P5', '処理済み：1 / 3', ['P5', '空き'])
    advanced.locator('summary').click()
    expect(sequence_input).to_be_hidden()
    context('P5', '処理済み：1 / 3', ['P5', '空き'])
    advanced.locator('summary').click()
    root.locator('#fe-vmem-default-sequence').click()
    expect(sequence_input).to_have_value('0,1,2,0,1,3,0,4,1')
    context('P0', '処理済み：0 / 9', ['空き', '空き'])
    advanced.locator('summary').click()
    expect(sequence_input).to_be_hidden()
    contained(page, '#fe-vmem-demo')


def lru_criteria(page, expect):
    root = page.locator('#fe-lru-compare')
    select = root.locator('#fe-lru-mode')
    for mode, col, target, reason, after in [
        ('LRU', 2, 'C', '09:11', ['A', 'B', 'E', 'D']),
        ('FIFO', 1, 'A', '09:00', ['E', 'B', 'C', 'D']),
        ('LFU', 3, 'B', '2回', ['A', 'E', 'C', 'D']),
        ('LRU', 2, 'C', '09:11', ['A', 'B', 'E', 'D']),
    ]:
        select.select_option(mode)
        expect(root.locator('#fe-lru-result')).to_have_text('置換対象：' + target)
        expect(root.locator('#fe-lru-reason')).to_contain_text(reason)
        expect(root.locator('tbody tr.is-target th')).to_have_text(target)
        expect(root.locator('tbody td.is-answer')).to_contain_text(reason)
        assert root.locator('thead th.is-criterion').evaluate('el => el.cellIndex') == col
        expect(root.locator('[data-lru-after] text')).to_have_text(after)
        expect(root.locator('#fe-lru-transition')).to_contain_text(target + 'を取り除きE')
        expect(root.locator('[data-lru-before] rect[stroke="#a43d36"]')).to_have_count(1)
        expect(root.locator('[data-lru-after] rect[stroke="#4c806d"]')).to_have_count(1)
        assert root.evaluate('el => el.scrollWidth <= el.clientWidth + 1')
    select.focus()
    select.press('ArrowDown')
    expect(select).to_have_value('FIFO')
    expect(root.locator('#fe-lru-result')).to_have_text('置換対象：A')
    contained(page, '#fe-lru-compare')


def roc_auc_threshold(page, expect):
    root = page.locator('#gk-roc-demo')
    slider = root.locator('#gk-roc-threshold')
    curve = root.locator('#gk-roc-curve').get_attribute('d')
    for value, tp, fp, x, y, labels in [
        (80, 1, 0, 48, 129, ['陽性（TP）','陰性（TN）','陰性（FN）','陰性（TN）']),
        (100, 0, 0, 48, 234, ['陰性（FN）','陰性（TN）','陰性（FN）','陰性（TN）']),
        (90, 1, 0, 48, 129, ['陽性（TP）','陰性（TN）','陰性（FN）','陰性（TN）']),
        (70, 1, 1, 153, 129, ['陽性（TP）','陽性（FP）','陰性（FN）','陰性（TN）']),
        (69, 1, 1, 153, 129, ['陽性（TP）','陽性（FP）','陰性（FN）','陰性（TN）']),
        (60, 2, 1, 153, 24, ['陽性（TP）','陽性（FP）','陽性（TP）','陰性（TN）']),
        (20, 2, 2, 258, 24, ['陽性（TP）','陽性（FP）','陽性（TP）','陽性（FP）']),
        (0, 2, 2, 258, 24, ['陽性（TP）','陽性（FP）','陽性（TP）','陽性（FP）']),
    ]:
        slider.fill(str(value))
        expect(root.locator('#gk-roc-value')).to_have_text(f'{value/100:.2f}')
        expect(root.locator('#gk-roc-tpr')).to_have_text(f'{tp*50}%')
        expect(root.locator('#gk-roc-fpr')).to_have_text(f'{fp*50}%')
        expect(root.locator('#gk-roc-point')).to_have_attribute('cx', str(x))
        expect(root.locator('#gk-roc-point')).to_have_attribute('cy', str(y))
        expect(root.locator('[data-result]')).to_have_text(labels)
        expect(root.locator('#gk-roc-curve')).to_have_attribute('d', curve)
        expect(root.locator('svg')).to_contain_text('AUC = 0.75')
    root.locator('#gk-roc-reset').click()
    expect(slider).to_have_value('80')
    expect(root.locator('#gk-roc-fpr')).to_have_text('0%')
    slider.focus()
    slider.press('ArrowLeft')
    expect(slider).to_have_value('79')
    assert root.evaluate('el => el.scrollWidth <= el.clientWidth + 1')
    contained(page, '#gk-roc-demo')


def pooling_comparison(page, expect):
    root = page.locator('#gk-pooling-demo')
    mode = root.locator('#gk-pool-mode')
    region = root.locator('#gk-pool-region')
    expect(mode).to_have_value('max')
    for kind, outputs, calcs in [
        ('max', ['7','8','8','7'], ['max(1, 3, 5, 7) = 7','max(2, 4, 6, 8) = 8','max(2, 4, 6, 8) = 8','max(1, 3, 5, 7) = 7']),
        ('avg', ['4','5','5','4'], ['(1 + 3 + 5 + 7) ÷ 4 = 4','(2 + 4 + 6 + 8) ÷ 4 = 5','(2 + 4 + 6 + 8) ÷ 4 = 5','(1 + 3 + 5 + 7) ÷ 4 = 4']),
    ]:
        mode.select_option(kind)
        expect(root.locator('[data-pool-output] text')).to_have_text(outputs)
        for i in range(4):
            region.select_option(str(i))
            expect(root.locator('#gk-pool-calc')).to_have_text(calcs[i])
            expect(root.locator('#gk-pool-window')).to_have_attribute('x', str(62 + i % 2 * 76))
            expect(root.locator('#gk-pool-window')).to_have_attribute('y', str(26 + i // 2 * 68))
            expect(root.locator('[data-pool-output] rect[stroke="#94601e"]')).to_have_count(1)
            expect(root.locator(f'[data-pool-output="{i}"] rect')).to_have_attribute('stroke', '#94601e')
            expect(root.locator('[data-pool-input] text[font-weight="700"]')).to_have_count(1 if kind == 'max' else 0)
    root.locator('#gk-pool-reset').click()
    expect(mode).to_have_value('max')
    expect(region).to_have_value('0')
    expect(root.locator('[data-pool-output] text')).to_have_text(['7','8','8','7'])
    mode.focus()
    mode.press('ArrowDown')
    expect(mode).to_have_value('avg')
    expect(root.locator('#gk-pool-calc')).to_have_text('(1 + 3 + 5 + 7) ÷ 4 = 4')
    assert root.evaluate('el => el.scrollWidth <= el.clientWidth + 1')
    contained(page, '#gk-pooling-demo')


def sigma_probability_regions(page, expect):
    root = page.locator('#sigma-viz')
    expected = {1: ['68.27', '34.135', '15.865'], 2: ['95.45', '47.725', '2.275'], 3: ['99.73', '49.865', '0.135']}
    curve = root.locator('#sigma-viz-curve').get_attribute('points')
    for k, values in expected.items():
        root.locator(f'[data-sigma="{k}"]').click()
        for mode, value in zip(['center', 'half', 'tail'], values):
            root.locator(f'[data-mode="{mode}"]').click()
            expect(root.locator('#sigma-viz-value')).to_have_text('約' + value + '%')
            expect(root.locator(f'[data-mode="{mode}"]')).to_have_attribute('aria-pressed', 'true')
            expect(root.locator('#sigma-viz-curve')).to_have_attribute('points', curve)
            bounds = root.locator('#sigma-viz-fill').get_attribute('points').split()
            left = 180 - 40*k if mode == 'center' else (180 if mode == 'half' else 180 + 40*k)
            right = 340 if mode == 'tail' else 180 + 40*k
            assert float(bounds[0].split(',')[0]) == left
            assert float(bounds[-1].split(',')[0]) == right
            expect(root.locator('.sigma-viz__guide--active')).to_have_count(1 if mode == 'tail' else 2)
    root.locator('#sigma-viz-reset').click()
    expect(root.locator('#sigma-viz-value')).to_have_text('約95.45%')
    root.locator('[data-mode="tail"]').press('Enter')
    expect(root.locator('#sigma-viz-value')).to_have_text('約2.275%')
    assert root.evaluate('el => el.scrollWidth <= el.clientWidth + 1')
    contained(page, '#sigma-viz')



def atrous_position(page, expect):
    root = page.locator('[data-gk-atrous-demo]')
    def field(name):
        return root.locator('[data-atrous-' + name + ']')
    def check(size, pos, row, col, x, y, real, step):
        expect(field('position')).to_have_text(f'{pos+1} / {size*size}（{row+1}行目・{col+1}列目）')
        expect(field('offset')).to_contain_text(f'右へ{x}マス、下へ{y}マス')
        expect(field('output').locator('[data-position]')).to_have_count(size*size)
        expect(field('output').locator('[data-selected]')).to_have_attribute('data-position', str(pos))
        expect(field('input').locator('[data-reference]')).to_have_count(9)
        expect(field('input').locator('[data-reference="input"]')).to_have_count(real)
        expect(field('input').locator('[data-reference="padding"]')).to_have_count(9-real)
        window = field('input').locator('[data-atrous-window]')
        padded = 7 + 2*int(field('p').input_value())
        assert abs(float(window.get_attribute('x')) - x*240/padded) < 1e-6
        assert abs(float(window.get_attribute('y')) - y*240/padded) < 1e-6
        expect(field('offset')).to_contain_text(f'ストライド {step}')
    check(7, 0, 0, 0, 0, 0, 4, 1)
    expect(field('prev')).to_be_disabled()
    field('p').select_option('0')
    check(3, 0, 0, 0, 0, 0, 9, 1)
    field('next').press('Enter')
    check(3, 1, 0, 1, 1, 0, 9, 1)
    field('output').locator('[data-position="8"]').click()
    check(3, 8, 2, 2, 2, 2, 9, 1)
    expect(field('next')).to_be_disabled()
    field('prev').click()
    check(3, 7, 2, 1, 1, 2, 9, 1)
    field('s').select_option('2')
    check(2, 0, 0, 0, 0, 0, 9, 2)
    field('next').click()
    check(2, 1, 0, 1, 2, 0, 9, 2)
    field('next').click()
    check(2, 2, 1, 0, 0, 2, 9, 2)
    field('d').select_option('3')
    check(1, 0, 0, 0, 0, 0, 9, 2)
    expect(field('next')).to_be_disabled()
    expect(field('prev')).to_be_disabled()
    field('d').select_option('1')
    field('p').select_option('3')
    field('s').select_option('1')
    check(11, 0, 0, 0, 0, 0, 0, 1)
    field('output').locator('[data-position="120"]').click()
    check(11, 120, 10, 10, 10, 10, 0, 1)
    expect(field('next')).to_be_disabled()
    field('reset').click()
    check(7, 0, 0, 0, 0, 0, 4, 1)
    expect(field('d')).to_have_value('2')
    expect(field('p')).to_have_value('2')
    expect(field('s')).to_have_value('1')
    assert root.evaluate('el => el.scrollWidth <= el.clientWidth + 1')
    contained(page, '[data-gk-atrous-demo]')


def cio_quiz(page, expect):
    selector = '#fe-cio-quiz'
    root = page.locator(selector)
    progress = root.locator('[data-counter]')
    question = root.locator('[data-scenario]')
    feedback = root.locator('[data-feedback]')
    choices = root.locator('[data-answer]')
    next_button = root.locator('[data-next]')
    reset = root.locator('[data-reset]')
    expect(page.locator('[data-cio-fallback]')).to_be_hidden()
    expect(root.locator('[data-prev]')).to_be_hidden()
    cases = [('IT投資計画', 'CIO'), ('研究開発方針', 'CTO'),
             ('資金調達方針', 'CFO'), ('経営方針', 'CEO'), ('情報セキュリティ方針', 'CISO')]
    for wrong_first, expected_score in [(True, 4), (False, 5)]:
        score = 0
        for i, (phrase, answer) in enumerate(cases):
            expect(progress).to_have_text(f'問題 {i+1} / 5　正解数：{score}')
            expect(question).to_contain_text(phrase)
            expect(feedback).to_have_text('')
            expect(next_button).to_be_hidden()
            expect(choices).to_have_count(5)
            assert choices.evaluate_all('es => es.every(e => !e.hasAttribute("aria-disabled") && !e.hasAttribute("data-result"))')
            chosen = 'CEO' if wrong_first and i == 0 else answer
            button = root.locator(f'[data-answer="{chosen}"]')
            if i == 0:
                button.press('Enter')
            else:
                button.click()
            score += int(chosen == answer)
            expect(root.locator(f'[data-answer="{answer}"]')).to_have_attribute('data-result', 'correct')
            expect(feedback).to_contain_text('不正解。' if chosen != answer else '正解です！')
            if chosen != answer:
                expect(button).to_have_attribute('data-result', 'incorrect')
            assert choices.evaluate_all('es => es.every(e => e.getAttribute("aria-disabled")==="true")')
            root.locator(f'[data-answer="{answer}"]').evaluate('el => el.click()')
            expect(progress).to_have_text(f'問題 {i+1} / 5　正解数：{score}')
            contained(page, selector)
            if i < 4:
                expect(next_button).to_be_focused()
                next_button.press('Enter')
                expect(question).to_be_focused()
            else:
                expect(next_button).to_be_hidden()
                expect(reset).to_be_focused()
                expect(feedback).to_contain_text(f'{expected_score} / 5問正解')
        reset.press('Enter')
        expect(progress).to_have_text('問題 1 / 5　正解数：0')
    contained(page, selector)


def stored_procedure(page, expect):
    selector = '[data-fe-proc-demo]'
    root = page.locator(selector)
    count = root.locator('[data-proc-count]')
    individual = root.locator('input[value="individual"]')
    procedure = root.locator('input[value="procedure"]')
    def check(n, bundled):
        expect(root.locator('[data-proc-requests]')).to_have_text(f'{1 if bundled else n}回')
        expect(root.locator('[data-proc-sql]')).to_have_text(f'{n}件')
        expect(root.locator('[data-proc-flow] li')).to_have_count(n+2 if bundled else n)
        expect(root.locator('[data-proc-flow] [data-internal]')).to_have_count(n if bundled else 0)
        contained(page, selector)
    expect(count).to_have_value('3')
    expect(individual).to_be_checked()
    check(3, False)
    procedure.check()
    check(3, True)
    for n in (1, 5):
        count.select_option(str(n))
        check(n, True)
    individual.check()
    check(5, False)
    root.locator('[data-proc-reset]').press('Enter')
    expect(count).to_have_value('3')
    expect(individual).to_be_checked()
    check(3, False)


def hexadecimal_fraction(page, expect):
    selector = '[data-fe-hex-fraction]'
    root = page.locator(selector)
    def field(name):
        return root.locator('[data-hex-' + name + ']')
    def step(index, delta):
        return root.locator(f'button[data-hex-index="{index}"][data-hex-step="{delta}"]')
    expect(field('value')).to_have_text('2B.6C')
    expect(field('common')).to_have_text('11116/256')
    expect(field('reduced')).to_have_text('2779/64')
    expect(field('decimal')).to_have_text('43.421875')
    step(3, 1).press('Enter')
    expect(field('value')).to_have_text('2B.6D')
    expect(field('common')).to_have_text('11117/256')
    expect(field('reduced')).to_have_text('11117/256')
    expect(field('decimal')).to_have_text('43.42578125')
    expect(field('change')).to_contain_text('1/256')
    step(2, 1).click()
    expect(field('value')).to_have_text('2B.7D')
    expect(field('common')).to_have_text('11133/256')
    expect(field('change')).to_contain_text('1/16')
    field('reset').click()
    expect(field('value')).to_have_text('2B.6C')
    for _ in range(3):
        step(3, 1).click()
    expect(field('value')).to_have_text('2B.6F')
    expect(step(3, 1)).to_be_disabled()
    field('reset').click()
    for i, count in enumerate((2, 11, 6, 12)):
        for _ in range(count):
            step(i, -1).click()
        expect(step(i, -1)).to_be_disabled()
    expect(field('value')).to_have_text('00.00')
    expect(field('reduced')).to_have_text('0')
    expect(field('decimal')).to_have_text('0')
    field('reset').click()
    expect(field('reduced')).to_have_text('2779/64')
    contained(page, selector)
    assert root.evaluate('el => el.scrollWidth <= el.clientWidth + 1')
    assert root.locator('button').evaluate_all('buttons => buttons.every(b => b.getBoundingClientRect().height >= 44)')


def database_index(page, expect):
    selector = '[data-fe-dbidx]'
    root = page.locator(selector)
    target = root.locator('[data-target]')
    scan = root.locator('input[value="scan"]')
    indexed = root.locator('input[value="index"]')
    next_button = root.locator('[data-next]')
    reset = root.locator('[data-reset]')
    count = root.locator('[data-count]')
    status = root.locator('[data-status]')
    expect(target).to_have_value('107')
    expect(scan).to_be_checked()
    expect(count).to_have_text('0')
    for i in range(1, 6):
        if i == 1:
            next_button.press('Enter')
        else:
            next_button.click()
        expect(count).to_have_text(str(i))
    expect(status).to_contain_text('発見！ 5行目')
    expect(next_button).to_be_disabled()
    indexed.check()
    expect(count).to_have_text('0')
    expect(root.locator('[data-index]')).to_contain_text('5行目')
    next_button.click()
    expect(count).to_have_text('1')
    expect(status).to_contain_text('発見！ 5行目')
    reset.click()
    expect(count).to_have_text('0')
    expect(indexed).to_be_checked()
    expect(target).to_have_value('107')
    expect(next_button).to_be_enabled()
    target.select_option('999')
    expect(count).to_have_text('0')
    expect(status).to_contain_text('該当なし')
    expect(next_button).to_be_disabled()
    scan.check()
    for i in range(1, 9):
        next_button.click()
        expect(count).to_have_text(str(i))
    expect(status).to_contain_text('該当なし')
    expect(next_button).to_be_disabled()
    target.select_option('105')
    next_button.click()
    expect(count).to_have_text('1')
    expect(status).to_contain_text('発見！ 1行目')
    contained(page, selector)


def inspection_choice_quizzes(page, expect):
    method = page.locator('#fe-review-method-quiz')
    role = page.locator('#fe-inspection-role-quiz')
    def field(root, name):
        return root.locator('[data-' + name + ']')
    def initial(root, count):
        expect(field(root, 'counter')).to_have_text(f'問題 1 / {count}')
        expect(field(root, 'feedback')).to_be_hidden()
        expect(field(root, 'prev')).to_be_disabled()
        expect(root.locator('.study-choice-quiz__fallback')).to_be_hidden()
    initial(method, 4)
    initial(role, 5)
    for root, answers, wrong, count in (
        (method, ['walkthrough', 'inspection', 'roundrobin', 'passaround'], 'inspection', 4),
        (role, ['inspector', 'moderator', 'scribe', 'owner', 'presenter'], 'owner', 5),
    ):
        root.locator(f'[data-answer="{wrong}"]').press('Enter')
        expect(field(root, 'feedback')).to_have_attribute('data-result', 'incorrect')
        expect(field(root, 'feedback')).to_contain_text('不正解')
        for i, answer in enumerate(answers):
            expect(field(root, 'counter')).to_have_text(f'問題 {i+1} / {count}')
            root.locator(f'[data-answer="{answer}"]').click()
            expect(field(root, 'feedback')).to_have_attribute('data-result', 'correct')
            expect(field(root, 'feedback')).to_contain_text('正解です！')
            expect(root.locator(f'[data-answer="{answer}"]')).to_have_attribute('aria-pressed', 'true')
            assert root.evaluate('el => el.scrollWidth <= el.clientWidth + 1')
            if i == 0:
                other, total = (role, 5) if root is method else (method, 4)
                initial(other, total)
                field(root, 'reset').click()
                expect(field(root, 'feedback')).to_be_hidden()
                expect(root.locator('[aria-pressed="true"]')).to_have_count(0)
            if i == count - 1:
                expect(field(root, 'next')).to_have_text('最初の問題に戻る')
            field(root, 'next').click()
            expect(field(root, 'feedback')).to_be_hidden()
        initial(root, count)
        field(root, 'next').click()
        field(root, 'prev').click()
        initial(root, count)
        contained(page, '#' + root.get_attribute('id'))
    # Re-run a response with dark-mode media settings on the same local page.
    page.emulate_media(color_scheme='dark')
    role.locator('[data-answer="owner"]').click()
    expect(field(role, 'feedback')).to_have_attribute('data-result', 'incorrect')
    assert role.evaluate('el => el.scrollWidth <= el.clientWidth + 1')
    page.emulate_media(color_scheme='light')

 
def inspection_static_fallback(page, expect, method_static=True):
    method = page.locator('#fe-review-method-quiz')
    role = page.locator('#fe-inspection-role-quiz')
    if method_static:
        expect(method.locator('.study-choice-quiz__interactive')).to_be_hidden()
        expect(method.locator('.study-choice-quiz__fallback')).to_be_visible()
    expect(role.locator('.study-choice-quiz__interactive')).to_be_hidden()
    expect(role.locator('.study-choice-quiz__fallback')).to_be_visible()
    disclosure = role.locator('.study-choice-quiz__fallback details')
    expect(disclosure).to_have_count(1)
    assert disclosure.get_attribute('open') is None
    summary = disclosure.locator('summary')
    summary.focus()
    summary.press('Enter')
    expect(disclosure).to_have_attribute('open', '')
    expect(disclosure).to_contain_text('正解：イ')
    summary.press('Enter')
    assert disclosure.get_attribute('open') is None


def inspection_failure_cases(browser, url, expect, records):
    # Local rendered HTML only. Fault injection never changes deployed files.
    for mode in ('asset-blocked', 'invalid-role-data'):
        record = {'page': 'software-review-inspection', 'width': 390,
                  'mode': mode, 'status': 'failed'}
        records.append(record)
        context = browser.new_context(viewport={'width': 390, 'height': 900}, service_workers='block')
        def route_local(route):
            parsed = urlsplit(route.request.url)
            if parsed.hostname != '127.0.0.1':
                route.abort()
            elif mode == 'asset-blocked' and parsed.path.endswith('/study-choice-quiz.js'):
                route.abort()
            elif mode == 'invalid-role-data' and route.request.resource_type == 'document':
                response = route.fetch()
                html = response.text()
                import re
                html, count = re.subn(r'(<script[^>]*id="fe-inspection-role-quiz-data"[^>]*>).*?(</script>)',
                                      lambda m: m.group(1) + '{invalid JSON' + m.group(2), html,
                                      flags=re.S)
                assert count == 1, 'fault injection target missing'
                route.fulfill(response=response, body=html)
            else:
                route.continue_()
        context.route('**/*', route_local)
        page = context.new_page()
        try:
            response = page.goto(url, wait_until='load')
            assert response and response.status == 200
            inspection_static_fallback(page, expect, method_static=(mode == 'asset-blocked'))
            if mode == 'invalid-role-data':
                method = page.locator('#fe-review-method-quiz')
                expect(method.locator('.study-choice-quiz__interactive')).to_be_visible()
                method.locator('[data-answer="walkthrough"]').click()
                expect(method.locator('[data-feedback]')).to_have_attribute('data-result', 'correct')
            record['status'] = 'passed'
        except Exception:
            record['error'] = traceback.format_exc()
        finally:
            context.close()
        print(f"{record['status'].upper()}: inspection / {mode}", flush=True)


def facilitator_choice_quiz(page, expect):
    selector = '#fe-facilitator-demo'
    root = page.locator(selector)
    progress = root.locator('[data-counter]')
    feedback = root.locator('[data-feedback]')
    options = root.locator('[data-answer]')
    cases = [
        (0, 1, 'ある参加者だけ', 'まだ話していない人', '独断で結論'),
        (1, 0, '仕様の話合い', '会議の目的と論点', '好みだけ'),
        (2, 1, '現場担当と開発担当', '対立する理由', '特定の立場'),
    ]
    expect(root.locator('.study-choice-quiz__fallback')).to_be_hidden()
    for index, answer, prompt, label, wrong_reason in cases:
        scene = root.locator(f'[data-scene="{index}"]')
        scene.press('Enter')
        expect(scene).to_have_attribute('aria-pressed', 'true')
        expect(progress).to_have_text(f'問題 {index+1} / 3')
        expect(root.locator('[data-scenario]')).to_contain_text(prompt)
        expect(feedback).to_be_hidden()
        expect(options).to_have_count(3)
        expect(options.nth(answer)).to_contain_text(label)
        options.nth(1 if answer == 0 else 0).click()
        expect(feedback).to_have_attribute('data-result', 'incorrect')
        expect(feedback).to_contain_text(wrong_reason)
        options.nth(answer).press('Enter')
        expect(feedback).to_have_attribute('data-result', 'correct')
        root.locator('[data-reset]').click()
        expect(feedback).to_be_hidden()
        expect(root.locator('[data-answer][aria-pressed="true"]')).to_have_count(0)
        contained(page, selector)
    root.locator('[data-next]').click()
    expect(progress).to_have_text('問題 1 / 3')
    root.locator('[data-next]').click()
    root.locator('[data-prev]').click()
    expect(progress).to_have_text('問題 1 / 3')
    expect(root.locator('[data-prev]')).to_be_disabled()
    page.emulate_media(color_scheme='dark')
    options.nth(1).click()
    expect(feedback).to_have_attribute('data-result', 'correct')
    contained(page, selector)
    page.emulate_media(color_scheme='light')


def lan_scored_choice_quiz(page, expect):
    selector = '#fe-lan-device-quiz'
    root = page.locator(selector)
    counter = root.locator('[data-counter]')
    question = root.locator('[data-scenario]')
    feedback = root.locator('[data-feedback]')
    options = root.locator('[data-answer]')
    next_button = root.locator('[data-next]')
    reset = root.locator('[data-reset]')
    expect(root.locator('.study-choice-quiz__fallback')).to_be_hidden()
    expect(root.locator('[data-prev]')).to_be_hidden()
    answers = [0, 1, 2, 3, 0]
    labels = ['リピータ', 'ブリッジ', 'ルータ', 'ゲートウェイ']
    for wrong_first in (True, False):
        score = 0
        for i, answer in enumerate(answers):
            expect(counter).to_have_text(f'問題 {i+1} / 5　正解数：{score}')
            expect(feedback).to_be_hidden()
            expect(next_button).to_be_hidden()
            expect(options).to_have_text(labels)
            assert options.evaluate_all('es => es.every(e => !e.hasAttribute("aria-disabled") && !e.hasAttribute("data-result"))')
            chosen = 1 if i == 0 and wrong_first else answer
            options.nth(chosen).press('Enter')
            score += int(chosen == answer)
            expect(counter).to_have_text(f'問題 {i+1} / 5　正解数：{score}')
            expect(feedback).to_have_attribute('data-result', 'correct' if chosen == answer else 'incorrect')
            expect(options.nth(answer)).to_have_attribute('data-result', 'correct')
            expect(options.nth(answer)).to_contain_text('（正解）')
            assert options.evaluate_all('es => es.every(e => e.getAttribute("aria-disabled")==="true")')
            # aria-disabled retains focus; handler must independently reject repeated input.
            options.nth(answer).evaluate('el => el.click()')
            expect(counter).to_have_text(f'問題 {i+1} / 5　正解数：{score}')
            expect(feedback).to_have_attribute('data-result', 'correct' if chosen == answer else 'incorrect')
            contained(page, selector)
            if i < 4:
                next_button.press('Enter')
                expect(question).to_be_focused()
            else:
                expect(next_button).to_be_hidden()
                expect(feedback).to_contain_text(f'{score} / 5問正解')
        reset.press('Enter')
        expect(question).to_be_focused()
    expect(counter).to_have_text('問題 1 / 5　正解数：0')
    page.emulate_media(color_scheme='dark')
    options.nth(1).press('Enter')
    expect(feedback).to_have_attribute('data-result', 'incorrect')
    contained(page, selector)
    reset.click()
    page.emulate_media(color_scheme='light')


def cc_scored_choice_quiz(page, expect):
    selector = '#cc-quiz-ui'
    root = page.locator(selector)
    counter = root.locator('[data-counter]')
    question = root.locator('[data-scenario]')
    feedback = root.locator('[data-feedback]')
    choices = root.locator('[data-answer]')
    next_button = root.locator('[data-next]')
    reset = root.locator('[data-reset]')
    expect(root.locator('.study-choice-quiz__fallback')).to_be_hidden()
    for wrong_first in (True, False):
        score = 0
        for i, answer, phrase, reason in ((0, 1, '許可された通信', '安全性の保証ではありません'),
                                          (1, 0, '不審な通信を検知', '検知機能ではありません')):
            expect(counter).to_have_text(f'問題 {i+1} / 2　正解数：{score}')
            expect(question).to_contain_text(phrase)
            expect(choices).to_have_count(2)
            expect(feedback).to_be_hidden()
            expect(next_button).to_be_hidden()
            assert choices.evaluate_all('es => es.every(e => !e.hasAttribute("aria-disabled") && !e.hasAttribute("data-result"))')
            chosen = 0 if i == 0 and wrong_first else answer
            choices.nth(chosen).press('Enter')
            score += int(chosen == answer)
            expect(feedback).to_have_attribute('data-result', 'correct' if chosen == answer else 'incorrect')
            expect(feedback).to_contain_text(reason)
            expect(choices.nth(answer)).to_have_attribute('data-result', 'correct')
            assert choices.evaluate_all('es => es.every(e => e.getAttribute("aria-disabled")==="true")')
            choices.nth(answer).evaluate('el => el.click()')
            expect(counter).to_have_text(f'問題 {i+1} / 2　正解数：{score}')
            contained(page, selector)
            if i == 0:
                expect(next_button).to_be_focused()
                next_button.press('Enter')
                expect(question).to_be_focused()
            else:
                expect(next_button).to_be_hidden()
                expect(reset).to_be_focused()
                expect(feedback).to_contain_text(f'{score} / 2問正解')
        reset.press('Enter')
        expect(question).to_be_focused()
    page.emulate_media(color_scheme='dark')
    choices.nth(1).press('Enter')
    expect(feedback).to_have_attribute('data-result', 'correct')
    contained(page, selector)
    page.emulate_media(color_scheme='light')


def categorical_variable_quiz(page, expect):
    selector = '#ds-categorical-variable-quiz'
    root = page.locator(selector)
    question = root.locator('[data-scenario]')
    counter = root.locator('[data-counter]')
    feedback = root.locator('[data-feedback]')
    next_button = root.locator('[data-next]')
    reset = root.locator('[data-reset]')
    cases = (
        ('nominal', '設備番号', '識別するラベル'),
        ('ordinal', '劣化レベル', '順序があります'),
        ('discrete', '故障件数', '数えられる量'),
        ('continuous', '振動速度', '連続的に変化'),
    )

    def check_role_colors():
        styles = root.evaluate("""el => {
            const bg = sel => getComputedStyle(el.querySelector(sel)).backgroundColor;
            const grid = sel => getComputedStyle(el.querySelector(sel)).gridTemplateColumns.split(' ').length;
            return {
                colors: [bg('[data-scenario]'), bg('[data-answer]'), bg('[data-next]'), bg('[data-reset]')],
                choices: grid('.study-choice-quiz__choices'),
                nav: grid('.study-choice-quiz__nav')
            };
        }""")
        assert len(set(styles['colors'])) == 4, styles
        columns = 1 if page.viewport_size['width'] <= 640 else 2
        assert styles['choices'] == columns and styles['nav'] == columns, styles
        assert root.locator('[data-answer]').evaluate_all(
            'buttons => buttons.every(b => b.getBoundingClientRect().height >= 44)'
        )
        contained(page, selector)

    page.emulate_media(color_scheme='light')
    expect(root).to_have_attribute('data-ready', 'true')
    expect(root.locator('.study-choice-quiz__fallback')).to_be_hidden()
    check_role_colors()
    for wrong_first in (True, False):
        score = 0
        for i, (answer, prompt, reason) in enumerate(cases):
            expect(counter).to_have_text(f'問題 {i+1} / 4　正解数：{score}')
            expect(question).to_contain_text(prompt)
            expect(root.locator('[data-answer]')).to_have_count(4)
            expect(feedback).to_be_hidden()
            expect(next_button).to_be_hidden()
            chosen = 'ordinal' if i == 0 and wrong_first else answer
            root.locator(f'[data-answer="{chosen}"]').press('Enter')
            score += int(chosen == answer)
            expect(feedback).to_have_attribute('data-result', 'correct' if chosen == answer else 'incorrect')
            expect(feedback).to_contain_text(reason)
            correct = root.locator(f'[data-answer="{answer}"]')
            expect(correct).to_have_attribute('data-result', 'correct')
            correct.evaluate('el => el.click()')
            expect(counter).to_have_text(f'問題 {i+1} / 4　正解数：{score}')
            contained(page, selector)
            if i < 3:
                expect(next_button).to_be_focused()
                next_button.press('Enter')
                expect(question).to_be_focused()
            else:
                expect(next_button).to_be_hidden()
                expect(reset).to_be_focused()
                expect(feedback).to_contain_text(f'{score} / 4問正解')
        reset.press('Enter')
        expect(question).to_be_focused()
    expect(counter).to_have_text('問題 1 / 4　正解数：0')
    page.emulate_media(color_scheme='dark')
    check_role_colors()
    root.locator('[data-answer="nominal"]').press('Enter')
    expect(feedback).to_have_attribute('data-result', 'correct')
    contained(page, selector)
    reset.click()
    page.emulate_media(color_scheme='light')


CHECKS = {'categorical-variable': categorical_variable_quiz, 'command-and-control': cc_scored_choice_quiz, 'router-bridge-repeater-gateway': lan_scored_choice_quiz, 'facilitator': facilitator_choice_quiz, 'software-review-inspection': inspection_choice_quizzes, 'cio': cio_quiz, 'stored-procedure': stored_procedure,
          'database-index': database_index,
          'hexadecimal-fraction': hexadecimal_fraction,
          'atrous-convolution': atrous_position,
          'variance-standard-deviation': sigma_probability_regions,
          'pooling': pooling_comparison,
          'roc-auc': roc_auc_threshold,
          'lru': lru_criteria,
          'virtual-memory': virtual_memory_flow,
          'hierarchical-clustering': hierarchical_linkage,
          'gru': gru_gates,
          'dummy-activity': dummy_activity,
          'lstm': lstm_gates,
          'deadlock': deadlock_wait_graph,
          'conditional-probability': conditional_first_step,
          'markov-process': markov_first_step,
          'full-adder': adder_first_step,
          'dropout': dropout_first_step,
          'gini-vs-entropy': impurity_first_step,
          'raid-levels': raid_first_step,
          'left-join-where': join_first_step,
          'k-means': kmeans_first_step,
          'time-series-cross-validation': time_split_first_step,
          'hamming-code': hamming_first_step,
          'shared-exclusive-lock': lock, 'two-phase-commit': two_phase, 'disk-scheduling': disk,
          'sql-ddl-dml': ddl_dml, 'cpu-scheduling': cpu, 'confusion-matrix': matrix, 'attention': attention,
          'binary-search': binary_search, 'cnn-output-size': cnn, 'adjacency-matrix': adjacency,
          'binary-tree-traversal': binary_tree_traversal,
          'twos-complement': twos_complement,
          'absolute-relative-path': absolute_relative_path,
          'er-diagram': er_diagram,
          'logic-circuit-boolean-expression': logic_circuit_boolean_expression,
          'parity-check': parity_check,
          'cache-hit-rate-average-access-time': cache_hit_rate_average_access_time,
          'five-stage-pipeline': five_stage_pipeline,
          'sql-group-by-aggregate-functions': sql_group_by_aggregate_functions,
          'packet-filtering-port-rules': packet_filtering_port_rules,
          'response-time': response_time, 'csma-cd': csma_cd}


def run(args):
    # A missing build or missing dependency is a failure, never a skipped success.
    from playwright.sync_api import sync_playwright, expect
    registry = json.loads((ROOT / 'tests/browser/pilot.json').read_text())
    plan = json.loads(args.selection.read_text())
    args.artifacts.mkdir(parents=True, exist_ok=True)
    records = []
    report = {'commit': os.environ.get('GITHUB_SHA', 'local-uncommitted'),
              'records': records, 'uncovered_articles': plan['uncovered_articles'],
              'manual_follow_up': ['Instruction clarity and prediction/state proximity',
                                   'Real Android/iOS browser and screen-reader checks',
                                   'Deployed-page confirmation after merge'],
              'environment': 'Chromium, local HTTP server, actual Jekyll output; external requests blocked'}
    server = ThreadingHTTPServer(('127.0.0.1', 0), partial(QuietHandler, directory=str(args.site.resolve())))
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch()
            report['browser_version'] = browser.version
            for slug in plan['pages']:
                if slug not in CHECKS or slug not in registry:
                    raise ValueError(f'Unknown pilot: {slug}')
                url = registry[slug]['url']
                if not (args.site / url.strip('/') / 'index.html').is_file():
                    raise FileNotFoundError(f'Missing rendered page: {slug}')
                for width in WIDTHS:
                    record = {'page': slug, 'width': width, 'status': 'failed'}
                    records.append(record)
                    context = browser.new_context(viewport={'width': width, 'height': 900})
                    context.route('**/*', lambda route: route.continue_() if urlsplit(route.request.url).hostname == '127.0.0.1' else route.abort())
                    context.tracing.start(screenshots=True, snapshots=True)
                    page = context.new_page()
                    errors = []
                    page.on('pageerror', lambda error: errors.append(str(error)))
                    try:
                        response = page.goto(f'http://127.0.0.1:{server.server_port}{url}', wait_until='load')
                        assert response and response.status == 200
                        expect(page.locator(registry[slug]['root'])).to_be_visible()
                        contained(page, registry[slug]['root'])
                        if slug == 'cnn-output-size':
                            page.locator(registry[slug]['root']).screenshot(path=str(args.artifacts / f'{slug}-{width}-initial.png'))
                        CHECKS[slug](page, expect)
                        assert not errors, errors
                        page.locator(registry[slug]['root']).screenshot(path=str(args.artifacts / f'{slug}-{width}.png'))
                        record['status'] = 'passed'
                    except Exception:
                        record['error'] = traceback.format_exc()
                        page.screenshot(path=str(args.artifacts / f'{slug}-{width}-failure.png'), full_page=True)
                    finally:
                        context.tracing.stop(path=str(args.artifacts / f'{slug}-{width}.zip'))
                        context.close()
                    print(f"{record['status'].upper()}: {slug} / {width}px", flush=True)
                    if 'error' in record:
                        print(record['error'], flush=True)
                # Static learning fallback is independently checked with scripting off.
                context = browser.new_context(java_script_enabled=False, viewport={'width': 390, 'height': 900})
                context.route('**/*', lambda route: route.continue_() if urlsplit(route.request.url).hostname == '127.0.0.1' else route.abort())
                page = context.new_page()
                try:
                    page.goto(f'http://127.0.0.1:{server.server_port}{url}', wait_until='load')
                    fallback = registry[slug].get('static', {'selector': 'noscript'})
                    expect(page.locator(fallback['selector'])).to_be_visible()
                    expect(page.locator(fallback['selector'])).not_to_be_empty()
                    if 'text' in fallback:
                        expect(page.locator(fallback['selector'])).to_contain_text(fallback['text'])
                    if slug == 'software-review-inspection':
                        inspection_static_fallback(page, expect)
                    if slug == 'cio':
                        details = page.locator('[data-cio-fallback] details')
                        expect(details).to_have_count(5)
                        for i, answer in enumerate(('CIO', 'CTO', 'CFO', 'CEO', 'CISO')):
                            detail = details.nth(i)
                            assert detail.get_attribute('open') is None
                            detail.locator('summary').press('Enter')
                            expect(detail).to_have_attribute('open', '')
                            expect(detail).to_contain_text(answer)
                            detail.locator('summary').press('Enter')
                            assert detail.get_attribute('open') is None
                    if slug == 'categorical-variable':
                        details = page.locator('#ds-categorical-variable-quiz .study-choice-quiz__fallback details')
                        expect(details).to_have_count(4)
                        for i, answer in enumerate(('名義尺度', '順序尺度', '離散変数', '連続変数')):
                            detail = details.nth(i)
                            assert detail.get_attribute('open') is None
                            detail.locator('summary').press('Enter')
                            expect(detail).to_have_attribute('open', '')
                            expect(detail).to_contain_text(answer)
                            detail.locator('summary').press('Enter')
                            assert detail.get_attribute('open') is None
                    if slug == 'command-and-control':
                        details = page.locator('#cc-quiz-fallback details')
                        expect(details).to_have_count(2)
                        for i in range(2):
                            detail = details.nth(i)
                            assert detail.get_attribute('open') is None
                            detail.locator('summary').press('Enter')
                            expect(detail).to_have_attribute('open', '')
                            expect(detail).to_contain_text('正解：' + ('イ' if i == 0 else 'ア'))
                            detail.locator('summary').press('Enter')
                            assert detail.get_attribute('open') is None
                    records.append({'page': slug, 'width': 390, 'mode': 'javascript-disabled', 'status': 'passed'})
                except Exception:
                    records.append({'page': slug, 'mode': 'javascript-disabled', 'status': 'failed', 'error': traceback.format_exc()})
                finally:
                    context.close()
                if slug == 'software-review-inspection':
                    inspection_failure_cases(browser, f'http://127.0.0.1:{server.server_port}{url}', expect, records)
            browser.close()
    finally:
        server.shutdown()
        server.server_close()
        (args.artifacts / 'report.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n')
    return 1 if any(r['status'] != 'passed' for r in records) else 0


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--site', type=Path, default=ROOT / '_site')
    parser.add_argument('--selection', type=Path, required=True)
    parser.add_argument('--artifacts', type=Path, default=ROOT / 'artifacts/interactive-demo')
    raise SystemExit(run(parser.parse_args()))
