import csv, hashlib, io, math, statistics
from pathlib import Path


def replay_official(tables, original_tables, output):
    """Validate pinned official CSVs against original development rows and export a matched comparison."""
    def require(ok, msg):
        if not ok:
            raise RuntimeError(msg)

    def read(entry):
        raw = entry['text'].encode('utf-8')
        digest = hashlib.sha1(f'blob {len(raw)}\0'.encode() + raw).hexdigest()
        require(digest == entry['sha'], 'Evidence blob mismatch')
        return list(csv.DictReader(io.StringIO(entry['text'])))

    def close(a, b):
        return math.isclose(float(a), float(b), rel_tol=0, abs_tol=1e-9)

    seeds = [42, 123, 2026]
    keys = ('clean_train_accuracy', 'validation_accuracy', 'test_accuracy',
            'generalisation_gap_pp', 'train_loss', 'validation_loss', 'test_loss',
            'trainable_parameters', 'training_seconds')
    training_keys = ('selected_epoch', 'train_loss', 'validation_loss', 'validation_accuracy',
                     'clean_train_accuracy', 'clean_train_loss', 'trainable_parameters', 'training_seconds')
    summary, paired = [], []
    selected = {}
    for model, parameters in [('MLP', 1707274), ('CNN', 60362)]:
        rows = read(tables[model]['selected_metrics.csv'])
        aggregate = read(tables[model]['aggregate_metrics.csv'])
        original = read(original_tables[model])
        require([int(r['seed']) for r in rows] == seeds and
                [int(r['seed']) for r in original] == seeds, 'Seed inventory mismatch: ' + model)
        for row, old in zip(rows, original):
            require(all(close(row[k], old[k]) for k in training_keys), 'Development mismatch: ' + model)
            require(int(row['trainable_parameters']) == parameters and
                    0 <= float(row['test_accuracy']) <= 100 and
                    math.isfinite(float(row['test_loss'])) and float(row['test_loss']) >= 0 and
                    close(float(row['clean_train_accuracy']) - float(row['test_accuracy']), row['generalisation_gap_pp']),
                    'Official metric mismatch: ' + model)
        require(len(aggregate) == len(keys) and {r['metric'] for r in aggregate} == set(keys),
                'Aggregate inventory mismatch: ' + model)
        for row in aggregate:
            values = [float(r[row['metric']]) for r in rows]
            require(int(row['n']) == 3 and close(statistics.mean(values), row['mean']) and
                    close(statistics.stdev(values), row['sample_sd']), 'Aggregate mismatch: ' + model)
            summary.append({'model': model, **row})
        selected[model] = rows
    for a, b in zip(selected['MLP'], selected['CNN']):
        paired.append({'seed': int(a['seed']), 'cnn_minus_mlp_test_accuracy_pp': float(b['test_accuracy']) - float(a['test_accuracy']),
                       'cnn_minus_mlp_train_test_gap_pp': float(b['generalisation_gap_pp']) - float(a['generalisation_gap_pp'])})
    output = Path(output)
    output.mkdir(exist_ok=False)
    for model in ('MLP', 'CNN'):
        for name, entry in tables[model].items():
            (output / (model.lower() + '_' + name)).write_bytes(entry['text'].encode('utf-8'))
    for name, rows in [('matched_official_aggregate.csv', summary), ('paired_seed_differences.csv', paired)]:
        with (output / name).open('x', encoding='utf-8', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=list(rows[0]))
            writer.writeheader()
            writer.writerows(rows)
    return summary, paired
