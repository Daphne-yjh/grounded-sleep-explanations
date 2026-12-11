"""Validate fictional epochs and calculate evidence summaries; no model inference.
Run: python3 validate_repository.py (Python 3.10+, standard library only).
"""
import csv
import json
from pathlib import Path


def summarize(rows, epoch_seconds=30, block_seconds=300):
    visible = [r for r in rows if r['observed'] == '1']
    if not rows or not visible:
        raise ValueError('At least one eligible and observed epoch is required')
    asleep = lambda r: r['predicted_stage'] != 'W'
    fraction = sum(map(asleep, visible)) / len(visible)
    blocks = {int(r['start_seconds']) // block_seconds for r in visible}
    changes = []
    if len(blocks) >= 2:
        for block in blocks:
            retained = [r for r in visible if int(r['start_seconds']) // block_seconds != block]
            if retained:
                changes.append(abs(sum(map(asleep, retained)) / len(retained) - fraction) * 100)
    return {
        'synthetic_only': True,
        'eligible_minutes': len(rows) * epoch_seconds / 60,
        'observed_minutes': len(visible) * epoch_seconds / 60,
        'coverage_fraction': len(visible) / len(rows),
        'estimated_observed_sleep_fraction': fraction,
        'estimated_observed_sleep_minutes': sum(map(asleep, visible)) * epoch_seconds / 60,
        'stability_pp': max(changes) if changes else None,
        'interpretation': 'Sensitivity within observed synthetic epochs; not a confidence interval or clinical result.'
    }


def main():
    root = Path(__file__).resolve().parent
    protocol = json.loads((root / 'protocol.json').read_text())
    assert protocol['planned_reports'] == protocol['target_test_nights'] * protocol['views_per_night'] * len(protocol['conditions'])
    with (root / 'synthetic_epochs.csv').open(newline='') as stream:
        rows = list(csv.DictReader(stream))
    assert len(rows) == 40
    for index, row in enumerate(rows):
        assert row['record_key'] == 'SYNTHETIC_001'
        assert int(row['epoch_index']) == index
        assert int(row['start_seconds']) == 30 * index
        assert row['observed'] in {'0', '1'}
        if row['observed'] == '1':
            assert row['predicted_stage'] in {'W', 'N1', 'N2', 'N3', 'REM'}
        else:
            assert row['predicted_stage'] == ''
    result = summarize(rows)
    assert result['coverage_fraction'] == 0.75
    assert result['observed_minutes'] == 15
    assert result['estimated_observed_sleep_minutes'] == 12
    assert summarize(rows[:10])['stability_pp'] is None
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
