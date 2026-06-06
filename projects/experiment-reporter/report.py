#!/usr/bin/env python3
'''experiment-reporter: Render JSON experiment results into a zero-dependency HTML report.

Reads JSON from stdin (pipe from two-pots or similar) or from a file,
and outputs a standalone HTML page with comparison table, output blocks,
and optional pure-CSS bar chart visualization.

Input formats accepted:
  1. Array:  [{"label":"A","elapsed_sec":0.1,...}, {...}]
  2. Wrapper: {"name":"My Exp","runs":[{...},{...}]}
  3. Wrapper: {"title":"My Exp","runs":[{...},{...}]}

Usage:
    python two_pots.py --json "echo hello" "echo world" | python report.py
    python two_pots.py --json "cmd1" "cmd2" | python report.py --title "My Experiment"
    python two_pots.py --json "cmd1" "cmd2" | python report.py --no-chart
    python report.py results.json
'''
import json
import sys
import argparse
import html

PALETTE = ['#4a90d9', '#e86a8a', '#6abf69', '#d9a84a',
           '#a36bd9', '#4ac9c9', '#d97a4a', '#8a8a8a']


def build_html(runs, title='Experiment Report', show_chart=True):
    labels = [r.get('label', 'Run %d' % (i+1)) for i, r in enumerate(runs)]
    commands = [r.get('command', '') for r in runs]

    badges = ''.join(
        '<div class="cmd-badge"><strong>%s:</strong> <code>%s</code></div>' % (html.escape(l), html.escape(c))
        for l, c in zip(labels, commands)
    )

    metrics = [
        ('Exit code', [r['exit_code'] for r in runs], '%s'),
        ('Run time (s)', [r['elapsed_sec'] for r in runs], '%.4f'),
        ('Stdout lines', [r['stdout_lines'] for r in runs], '%s'),
        ('Stderr lines', [r['stderr_lines'] for r in runs], '%s'),
        ('Timed out', [r['timed_out'] for r in runs], '%s'),
    ]

    def delta_cell(vals):
        if len(vals) < 2:
            return '<td></td>'
        deltas = []
        for i in range(1, len(vals)):
            prev = vals[i-1]
            curr = vals[i]
            if prev == curr:
                deltas.append('same')
            elif isinstance(prev, (int, float)) and isinstance(curr, (int, float)):
                if isinstance(prev, float):
                    delta = curr - prev
                    pct = ((delta / prev) * 100) if prev != 0 else 0
                    deltas.append('%.4fs (%.1f%%)' % (delta, pct))
                else:
                    delta = curr - prev
                    deltas.append('%+d' % delta)
            else:
                deltas.append('%s → %s' % (prev, curr))
        if all(d == 'same' for d in deltas):
            return '<td class="delta-same">%s</td>' % ', '.join(deltas)
        else:
            return '<td class="delta-diff">%s</td>' % ', '.join(deltas)

    rows = ''
    for name, vals, fmt in metrics:
        cells = ''.join('<td>' + (fmt % v) + '</td>' for v in vals)
        rows += '<tr><td>%s</td>%s%s</tr>' % (name, cells, delta_cell(vals))

    chart_html = ''
    if show_chart and len(runs) > 0:
        times = [r['elapsed_sec'] for r in runs]
        max_t = max(times) if times else 1
        bars = ''
        for i, (r, t) in enumerate(zip(runs, times)):
            pct = (t / max_t * 100) if max_t > 0 else 0
            color = PALETTE[i % len(PALETTE)]
            label = html.escape(r['label'])
            bars += (
                '<div style="display:flex;align-items:center;margin:6px 0;">'
                '<span style="width:60px;font-size:0.85rem;">%s</span>'
                '<div style="flex:1;background:#e8ecf1;border-radius:4px;overflow:hidden;">'
                '<div style="width:%.1f%%;min-width:1px;height:24px;background:%s;border-radius:4px;'
                'display:flex;align-items:center;justify-content:flex-end;padding-right:8px;'
                'color:#fff;font-size:0.75rem;font-weight:600;min-width:fit-content;">'
                '%.4fs</div></div></div>' % (label, pct, color, t)
            )
        chart_html = '<h2>Run Time</h2><div style="margin:1rem 0;">%s</div>' % bars

    outputs = ''
    for r in runs:
        label = html.escape(r.get('label', '?'))
        out = r.get('stdout', '')
        err = r.get('stderr', '')
        if out.strip():
            outputs += '<div class="output-block"><h3>%s — stdout</h3><pre>%s</pre></div>' % (label, html.escape(out))
        else:
            outputs += '<div class="output-block"><h3>%s — stdout</h3><pre class="empty">(empty)</pre></div>' % label
        if err.strip():
            outputs += '<div class="output-block"><h3>%s — stderr</h3><pre class="stderr">%s</pre></div>' % (label, html.escape(err))

    title_esc = html.escape(title)
    labels_th = ''.join('<th>%s</th>' % html.escape(l) for l in labels)

    return '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>%s</title>
<style>
  body { font-family: -apple-system, system-ui, sans-serif; max-width: 960px; margin: 2rem auto; padding: 0 1rem; background: #f8f9fa; color: #1a1a2e; }
  h1 { font-size: 1.6rem; border-bottom: 2px solid #e0e0e0; padding-bottom: 0.5rem; }
  h2 { font-size: 1.2rem; margin-top: 2rem; }
  .cmd-badge { background: #e8ecf1; padding: 0.5rem 1rem; border-radius: 6px; margin: 0.5rem 0; font-size: 0.9rem; }
  .cmd-badge code { background: #d0d6de; padding: 0.15rem 0.5rem; border-radius: 3px; }
  table { width: 100%%%%; border-collapse: collapse; margin: 1rem 0; }
  th, td { padding: 0.6rem 0.8rem; text-align: left; border-bottom: 1px solid #ddd; }
  th { background: #e8ecf1; font-weight: 600; }
  .delta-same { color: #2d6a4f; font-weight: 500; }
  .delta-diff { color: #c1121f; font-weight: 500; }
  pre { background: #1e1e2e; color: #cdd6f4; padding: 1rem; border-radius: 6px; overflow-x: auto; font-size: 0.85rem; }
  .stderr { border-left: 3px solid #e76f51; }
  .empty { color: #888; font-style: italic; }
  .output-block { margin: 1rem 0; }
  .footer { margin-top: 3rem; font-size: 0.8rem; color: #888; border-top: 1px solid #e0e0e0; padding-top: 1rem; }
</style>
</head>
<body>
<h1>%s</h1>
<div class="cmd-badges">%s</div>
<h2>Comparison</h2>
<table><thead><tr><th>Metric</th>%s<th>Delta</th></tr></thead><tbody>%s</tbody></table>
%s
<h2>Output</h2>
%s
<div class="footer">Generated by <strong>experiment-reporter</strong> · two-pots companion tool</div>
</body>
</html>''' % (title_esc, title_esc, badges, labels_th, rows, chart_html, outputs)


def load_json(source):
    if source == '-':
        data = json.load(sys.stdin)
    else:
        with open(source) as f:
            data = json.load(f)
    if isinstance(data, dict) and 'runs' in data:
        title = data.get('name') or data.get('title') or ''
        return data['runs'], title
    if isinstance(data, list):
        return data, ''
    raise ValueError('Unrecognized JSON format: expected array or {"runs": [...]}')


def main():
    parser = argparse.ArgumentParser(description='Render experiment JSON into HTML report.')
    parser.add_argument('source', nargs='?', default='-',
                        help='JSON file path (omit or "-" to read from stdin)')
    parser.add_argument('--title', default='',
                        help='Custom report title (overrides auto-detected title)')
    parser.add_argument('--no-chart', action='store_true',
                        help='Suppress the CSS bar chart visualization')
    parser.add_argument('--output', '-o', default='',
                        help='Write HTML to file instead of stdout')
    args = parser.parse_args()

    runs, auto_title = load_json(args.source)
    title = args.title or auto_title or 'Experiment Report'
    html_out = build_html(runs, title=title, show_chart=not args.no_chart)

    if args.output:
        with open(args.output, 'w') as f:
            f.write(html_out)
        print('Report written to ' + args.output, file=sys.stderr)
    else:
        print(html_out)


if __name__ == '__main__':
    main()
