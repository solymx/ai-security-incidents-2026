# -*- coding: utf-8 -*-
"""各類別隨時間變化的圖表（小倍數圖、熱圖、成長比較、堆疊總量圖）。

由 data/events.csv 的公開揭露日計算。可單獨執行，也可由
build_monthly_trends.py / build_statistics.py 呼叫。

用法：
    python3 scripts/plot_category_trends.py
產出：
    images/monthly-trend.png                         堆疊長條（總量與組成）
    images/category-trend-small-multiples.png        小倍數圖（共用縱軸）
    images/category-trend-small-multiples-free-yaxis.png  小倍數圖（獨立縱軸）
    images/category-month-heatmap.png                類別 × 月份熱圖
    images/category-period-avg.png                   1–8 月 vs 9–11 月月均比較
"""
from __future__ import annotations
import os, re, collections, sys

MONTHS = [f'2026-{i:02d}' for i in range(1, 13)]
MLAB = ['1月', '2月', '3月', '4月', '5月', '6月', '7月', '8月', '9月', '10月', '11月', '12月*']
CATS = ['AI代理自動化入侵', '政府警示/評估報告', 'AI輔助攻擊/惡意程式',
        '針對AI系統/平台的攻擊', '深偽詐騙/語音複製', 'AI認知作戰/影響力行動', 'AI供應鏈攻擊']
CSH = {'AI代理自動化入侵': '代理入侵', '政府警示/評估報告': '警示／評估',
       'AI輔助攻擊/惡意程式': 'AI輔助', '針對AI系統/平台的攻擊': '針對AI系統',
       '深偽詐騙/語音複製': '深偽詐騙', 'AI認知作戰/影響力行動': '認知作戰',
       'AI供應鏈攻擊': 'AI供應鏈'}
# Okabe–Ito 色盲友善色盤（略過過亮的黃）
COLS = {
    'AI代理自動化入侵': '#D55E00',
    '政府警示/評估報告': '#0072B2',
    'AI輔助攻擊/惡意程式': '#E69F00',
    '針對AI系統/平台的攻擊': '#CC79A7',
    '深偽詐騙/語音複製': '#009E73',
    'AI認知作戰/影響力行動': '#56B4E9',
    'AI供應鏈攻擊': '#333333',
}


def setup_font():
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    from matplotlib import font_manager as fm
    cand = [f for f in fm.findSystemFonts() if re.search(
        r'NotoSansCJK|NotoSansTC|Noto Sans CJK|wqy|PingFang|JhengHei', f, re.I)]
    if not cand:
        raise RuntimeError('找不到 CJK 字型（Noto Sans CJK 等）')
    fm.fontManager.addfont(cand[0])
    fam = fm.FontProperties(fname=cand[0]).get_name()
    plt.rcParams['font.sans-serif'] = [fam]
    plt.rcParams['font.family'] = 'sans-serif'
    plt.rcParams['axes.unicode_minus'] = False
    return plt, fam


def compute_motion(catm, months=None, cats=None):
    """各類別的首見月、1–8 月與 9–11 月合計／月均、倍率。12 月不納入比較。"""
    months = months or MONTHS
    cats = cats or CATS
    out = []
    for c in cats:
        vals = [int(catm[m][c]) for m in months]
        first_i = next((i for i, v in enumerate(vals) if v), None)
        ja, sn, dec = sum(vals[:8]), sum(vals[8:11]), vals[11]
        ja_avg, sn_avg = ja / 8, sn / 3
        ratio = (sn_avg / ja_avg) if ja_avg else None
        out.append({
            'cat': c, 'short': CSH[c], 'vals': vals,
            'first_i': first_i,
            'first_lab': None if first_i is None else f'{first_i + 1} 月',
            'ja': ja, 'sn': sn, 'dec': dec,
            'ja_avg': ja_avg, 'sn_avg': sn_avg, 'ratio': ratio,
            'total': sum(vals),
        })
    return out


def _ratio_txt(r):
    if r is None:
        return '—'
    if r >= 10:
        return f'{r:.0f} 倍'
    return f'{r:.1f} 倍'


def _annot(st):
    return f'首見 {st["first_lab"]}｜1–8月 {st["ja"]} 件｜9–11月 {st["sn"]} 件'


def _plot_one_line(ax, st, ymax=None):
    vals = st['vals']
    col = COLS[st['cat']]
    xs = list(range(12))
    ax.plot(xs[:11], vals[:11], '-', color=col, lw=2.0, marker='o', ms=5.5,
            markerfacecolor=col, markeredgecolor='white', markeredgewidth=0.6, zorder=3)
    ax.plot(xs[10:], vals[10:], ':', color=col, lw=2.0, zorder=3)
    ax.plot(11, vals[11], 'o', color=col, ms=7, mfc='white', mec=col, mew=1.6, zorder=4)
    if st['first_i'] is not None:
        ax.axvline(st['first_i'], color=col, ls='--', lw=0.7, alpha=0.35, zorder=1)
    ax.set_xticks(xs)
    ax.set_xticklabels(MLAB, fontsize=8)
    ax.set_xlim(-0.4, 11.4)
    if ymax is not None:
        ax.set_ylim(0, ymax)
    else:
        ax.set_ylim(0, max(vals + [1]) * 1.28 + 0.6)
    ax.spines[['top', 'right']].set_visible(False)
    from matplotlib.ticker import MaxNLocator
    ax.yaxis.set_major_locator(MaxNLocator(integer=True, nbins=6))
    ax.tick_params(axis='y', labelsize=8)
    ax.grid(axis='y', color='#e6e6e6', lw=0.6, zorder=0)
    ax.set_title(st['short'], fontsize=11, loc='left', color=col, pad=3, fontweight='bold')
    ax.text(0.03, 0.97, _annot(st), transform=ax.transAxes, va='top', ha='left',
            fontsize=7.8, color='#222',
            bbox=dict(boxstyle='round,pad=0.22', facecolor='white', edgecolor='#ddd', alpha=0.92))


def plot_small_multiples(motion, maxd, outpath, shared_y=True):
    import matplotlib.pyplot as plt
    from matplotlib.gridspec import GridSpec
    fig = plt.figure(figsize=(13.2, 8.4), dpi=150)
    gs = GridSpec(2, 12, figure=fig, hspace=0.42, wspace=0.55,
                  left=0.06, right=0.985, top=0.82, bottom=0.09)
    slots = [gs[0, 0:3], gs[0, 3:6], gs[0, 6:9], gs[0, 9:12],
             gs[1, 1:4], gs[1, 4:7], gs[1, 7:10]]
    ymax = (max(max(s['vals']) for s in motion) // 5 + 1) * 5
    if ymax < 10:
        ymax = 10
    axes = []
    for i, st in enumerate(motion):
        ax = fig.add_subplot(slots[i])
        _plot_one_line(ax, st, ymax=ymax if shared_y else None)
        axes.append(ax)
    if shared_y:
        # 同一列共用縱軸刻度：只在每列最左顯示
        for i, ax in enumerate(axes):
            if i not in (0, 4):
                ax.tick_params(labelleft=False)
        fig.suptitle(f'各類別每月事件數（小倍數圖，共用縱軸；12 月僅至 {maxd}）',
                     fontsize=14, y=0.98)
        fig.text(0.5, 0.915,
                 '七個圖共用同一縱軸，可直接比較各類的高低與起伏。實心點為完整月份，空心點為 12 月（部分月份，不可與整月比）。'
                 '虛直線為該類在資料庫中的首見月。1–8 月與 9–11 月為件數合計。',
                 ha='center', va='top', fontsize=9, color='#333')
    else:
        fig.suptitle(f'各類別每月事件數（小倍數圖，獨立縱軸；12 月僅至 {maxd}）',
                     fontsize=14, y=0.98)
        fig.text(0.5, 0.915,
                 '注意：各圖縱軸尺度不同，只適於看該類自己的起伏，不能用線的高低比較不同類的件數。'
                 '要比較各類高低，請看「共用縱軸」那一張。空心點＝12 月（部分月份）。',
                 ha='center', va='top', fontsize=9, color='#333')
    fig.text(0.5, 0.015,
             '資料：data/events.csv，依公開揭露日（不是事件發生日）。9–11 月為深度蒐集期，月間比較含蒐集偏誤。',
             ha='center', fontsize=8, color='#555')
    fig.savefig(outpath)
    plt.close(fig)
    return outpath


def plot_heatmap(motion, maxd, outpath):
    import matplotlib.pyplot as plt
    import numpy as np
    data = np.array([s['vals'] for s in motion], dtype=float)
    fig, ax = plt.subplots(figsize=(12.2, 5.2), dpi=150)
    im = ax.imshow(data, cmap='cividis', aspect='auto', vmin=0)
    ax.set_xticks(range(12))
    ax.set_xticklabels(MLAB, fontsize=10)
    ax.set_yticks(range(len(motion)))
    ax.set_yticklabels([s['short'] for s in motion], fontsize=10)
    vmax = data.max() if data.max() else 1
    for i, s in enumerate(motion):
        for j, v in enumerate(s['vals']):
            # cividis：低值偏深藍、高值偏黃，用亮度決定字色
            t = v / vmax
            color = '#111' if t > 0.55 else '#f7f7f7'
            ax.text(j, i, str(int(v)), ha='center', va='center', fontsize=10,
                    color=color, fontweight='medium')
    cb = fig.colorbar(im, ax=ax, fraction=0.046, pad=0.02)
    cb.set_label('件數', fontsize=10)
    cb.ax.tick_params(labelsize=8)
    ax.set_title(f'類別 × 月份熱圖（格內為件數；12 月僅至 {maxd}）', fontsize=13, pad=10)
    ax.tick_params(length=0)
    for sp in ax.spines.values():
        sp.set_visible(False)
    fig.text(0.01, 0.01,
             '資料：data/events.csv，依公開揭露日。9–11 月為深度蒐集期，月間比較含蒐集偏誤。',
             fontsize=8, color='#555')
    fig.tight_layout(rect=(0, 0.04, 1, 1))
    fig.savefig(outpath)
    plt.close(fig)
    return outpath


def plot_period_avg(motion, maxd, outpath):
    """1–8 月月均 vs 9–11 月月均的分組長條（12 月不納入）。"""
    import matplotlib.pyplot as plt
    import numpy as np
    n = len(motion)
    x = np.arange(n)
    w = 0.36
    ja = [s['ja_avg'] for s in motion]
    sn = [s['sn_avg'] for s in motion]
    fig, ax = plt.subplots(figsize=(11.4, 5.6), dpi=150)
    ax.bar(x - w / 2, ja, w, label='1–8 月月均（8 個月）', color='#0072B2', edgecolor='white')
    ax.bar(x + w / 2, sn, w, label='9–11 月月均（3 個月）', color='#D55E00', edgecolor='white')
    for i, s in enumerate(motion):
        ax.text(i - w / 2, s['ja_avg'] + 0.25, f'{s["ja_avg"]:.1f}', ha='center', va='bottom', fontsize=8, color='#0072B2')
        ax.text(i + w / 2, s['sn_avg'] + 0.25, f'{s["sn_avg"]:.1f}', ha='center', va='bottom', fontsize=8, color='#D55E00')
        # 倍率標在 9–11 月柱上方再高一點
        ax.text(i + w / 2, s['sn_avg'] + max(sn) * 0.10 + 0.15,
                _ratio_txt(s['ratio']).replace(' 倍', '×'),
                ha='center', va='bottom', fontsize=9, fontweight='bold', color='#333')
    ax.set_xticks(x)
    ax.set_xticklabels([s['short'] for s in motion], fontsize=10)
    ax.set_ylabel('月均件數')
    top = max(sn + ja)
    ax.set_ylim(0, top * 1.35)
    ax.legend(frameon=False, fontsize=9, loc='upper right')
    ax.spines[['top', 'right']].set_visible(False)
    ax.grid(axis='y', color='#e6e6e6', lw=0.6, zorder=0)
    ax.set_axisbelow(True)
    ax.set_title('各類別月均件數：1–8 月相對 9–11 月（柱頂為 9–11 月／1–8 月的倍率）', fontsize=13, pad=10)
    fig.text(0.01, 0.01,
             f'12 月僅至 {maxd}，不納入比較。倍率以月均計算（不是合計），因兩段期間月數不同。'
             '9–11 月為深度蒐集期，倍率含蒐集偏誤，不能直接當成真實攻擊量的倍數。',
             fontsize=8, color='#555')
    fig.tight_layout(rect=(0, 0.06, 1, 1))
    fig.savefig(outpath)
    plt.close(fig)
    return outpath


def plot_stacked(catm, months, maxd, n_events, outpath):
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots(figsize=(11.2, 5.7), dpi=150)
    bottom = [0] * 12
    for c in CATS:
        vals = [catm[m][c] for m in months]
        ax.bar(MLAB, vals, bottom=bottom, label=CSH[c], color=COLS[c],
               edgecolor='white', linewidth=0.5)
        bottom = [b + v for b, v in zip(bottom, vals)]
    for i, b in enumerate(bottom):
        ax.text(i, b + 1.2, str(b), ha='center', fontsize=9)
    ax.set_ylim(0, max(bottom) + 10)
    ax.set_ylabel('件數')
    ax.legend(ncol=4, fontsize=8, loc='upper left', frameon=False)
    ax.spines[['top', 'right']].set_visible(False)
    ax.set_title(f'每月事件總量與類別組成（堆疊長條；12 月僅至 {maxd}）', fontsize=13)
    fig.text(0.01, 0.01,
             f'資料：data/events.csv（共 {n_events} 件），依公開揭露日。本圖適於看總量與組成，不適於看單一類別走勢。'
             '9–11 月為深度蒐集期，月間比較含蒐集偏誤。',
             fontsize=8, color='#555')
    fig.tight_layout(rect=(0, 0.05, 1, 1))
    fig.savefig(outpath)
    plt.close(fig)
    return outpath


def analysis_markdown(motion):
    """〔分析〕短文，數字全部來自 compute_motion。"""
    by_ratio = sorted(motion, key=lambda s: -(s['ratio'] or 0))
    fastest = by_ratio[:3]
    # 「相對穩定」：倍率最低的兩至三類（且 1–8 月已有一定件數或全年都偏低）
    stable = list(reversed(by_ratio[-3:]))  # lowest ratio first? show in ratio order low to mid
    stable = sorted(by_ratio, key=lambda s: (s['ratio'] or 0))[:3]
    # 「近期才顯著增加」：首見較晚，或 1–8 月很少、9–11 月才大量出現
    emerged = [s for s in motion if s['first_i'] is not None and (s['first_i'] >= 5 or (s['ja'] <= 5 and s['sn'] >= 15))]
    # unique preserve order
    seen = set()
    emerged_u = []
    for s in emerged:
        if s['cat'] not in seen:
            emerged_u.append(s); seen.add(s['cat'])

    def desc(s, extra=''):
        return (f'{s["short"]}（首見 {s["first_lab"]}；1–8 月 {s["ja"]} 件、月均 {s["ja_avg"]:.1f}；'
                f'9–11 月 {s["sn"]} 件、月均 {s["sn_avg"]:.1f}，約 {_ratio_txt(s["ratio"])}）')

    lines = []
    lines.append('〔分析〕以下皆以公開揭露日計算，並以 **9–11 月月均 ÷ 1–8 月月均** 的倍率比較各類變化（12 月為部分月份，不納入）。')
    lines.append('')
    lines.append('- **成長最快**：' + '、'.join(desc(s) for s in fastest) + '。')
    lines.append('- **相對穩定**（倍率最低，未隨 9–11 月總量同步膨脹）：' + '、'.join(desc(s) for s in stable) + '。')
    if emerged_u:
        bits = []
        for s in emerged_u:
            if s['first_i'] >= 5:
                bits.append(f'{s["short"]}在資料庫中 {s["first_lab"]}才首見，其後在 9–11 月陡升（{s["sn"]} 件，占該類全年 {s["sn"] * 100 / s["total"]:.0f}%）')
            else:
                bits.append(f'{s["short"]}雖 {s["first_lab"]}已有紀錄，但 1–8 月僅 {s["ja"]} 件，9–11 月才增至 {s["sn"]} 件')
        lines.append('- **近期才顯著增加**：' + '；'.join(bits) + '。')
    lines.append('- **蒐集偏誤**：9–11 月是深度蒐集期，1–8 月較淺，故上述倍率**不能**直接當成真實攻擊量的倍數；方向判斷（代理入侵與針對 AI 系統在後期占比明顯上升）與各國官方對 9–11 月浪潮的描述相符，但倍數本身含蒐集深度的差異。')
    return '\n'.join(lines)


def render_all(catm, maxd, n_events, outdir='images'):
    """產生全部圖檔，回傳 {name: path} 與 motion 列。"""
    os.makedirs(outdir, exist_ok=True)
    setup_font()
    motion = compute_motion(catm)
    paths = {
        'stacked': os.path.join(outdir, 'monthly-trend.png'),
        'small': os.path.join(outdir, 'category-trend-small-multiples.png'),
        'small_free': os.path.join(outdir, 'category-trend-small-multiples-free-yaxis.png'),
        'heatmap': os.path.join(outdir, 'category-month-heatmap.png'),
        'period': os.path.join(outdir, 'category-period-avg.png'),
    }
    plot_stacked(catm, MONTHS, maxd, n_events, paths['stacked'])
    plot_small_multiples(motion, maxd, paths['small'], shared_y=True)
    plot_small_multiples(motion, maxd, paths['small_free'], shared_y=False)
    plot_heatmap(motion, maxd, paths['heatmap'])
    plot_period_avg(motion, maxd, paths['period'])
    return paths, motion


def load_catm_from_csv(path='data/events.csv'):
    import csv
    rows = list(csv.DictReader(open(path, encoding='utf-8-sig', newline='')))
    mo = lambda r: r['date'][:7]
    catm = {m: collections.Counter(r['category'] for r in rows if mo(r) == m) for m in MONTHS}
    maxd = max(r['date'] for r in rows)
    return catm, maxd, len(rows)


if __name__ == '__main__':
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    os.chdir(root)
    catm, maxd, n = load_catm_from_csv('data/events.csv')
    paths, motion = render_all(catm, maxd, n, 'images')
    for k, p in paths.items():
        print(k, p, os.path.getsize(p) if os.path.exists(p) else 'MISSING')
    print(analysis_markdown(motion))
