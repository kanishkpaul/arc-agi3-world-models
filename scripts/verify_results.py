"""Check public outcome-table arithmetic and checksums; never run a solver."""

from __future__ import annotations

import csv
import hashlib
import json
import math
import statistics
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read_rows(path: Path) -> list[dict]:
    with path.open(newline='') as f:
        rows = list(csv.DictReader(f))
    if not rows or len({r['game_id'] for r in rows}) != len(rows):
        raise ValueError(f'{path.name}: empty table or duplicate game IDs')
    return rows


def calculate(bundle: Path) -> dict[str, dict]:
    tcca = read_rows(bundle / 'tcca-per-game.csv')
    npass = read_rows(bundle / 'npass-per-game.csv')
    for row in npass:
        discovery = float(row['discovery_score_percent'])
        replay = float(row['replay_score_percent'])
        if not math.isclose(float(row['best_score_percent']), max(discovery, replay), abs_tol=1e-12):
            raise ValueError(f"{row['game_id']}: maximum does not match its plays")
    for rows in (tcca, npass):
        for row in rows:
            if not 0 <= int(row['levels_completed']) <= int(row['levels_total']):
                raise ValueError(f"{row['game_id']}: invalid completion count")
    def coverage(rows):
        return dict(games=len(rows), levels_total=sum(int(r['levels_total']) for r in rows), levels_completed=sum(int(r['levels_completed']) for r in rows), full_game_wins=sum(int(r['full_game_win']) for r in rows))
    return {
        'tcca-public25': {**coverage(tcca), 'scoring_games': sum(float(r['score_percent']) > 0 for r in tcca), 'score_percent': statistics.mean(float(r['score_percent']) for r in tcca), 'actions': sum(int(r['actions']) for r in tcca)},
        'virgil-npass': {**coverage(npass), 'scoring_games': sum(float(r['best_score_percent']) > 0 for r in npass), 'discovery_mean_percent': statistics.mean(float(r['discovery_score_percent']) for r in npass), 'replay_mean_percent': statistics.mean(float(r['replay_score_percent']) for r in npass), 'per_game_best_mean_percent': statistics.mean(float(r['best_score_percent']) for r in npass), 'physical_actions': sum(int(r['physical_actions']) for r in npass), 'sum_per_game_wall_seconds': sum(float(r['wall_seconds']) for r in npass), 'replay_regression_count': sum(float(r['replay_score_percent']) < float(r['discovery_score_percent']) for r in npass)},
    }


def verify(bundle: Path) -> dict[str, dict]:
    manifest = json.loads((bundle / 'manifest.json').read_text())
    for name, expected in manifest['checksums'].items():
        if hashlib.sha256((bundle / name).read_bytes()).hexdigest() != expected:
            raise ValueError(f'{name}: checksum mismatch')
    records = {r['id']: r for r in json.loads((bundle / 'records.json').read_text())['records']}
    derived = calculate(bundle)
    for name, metrics in derived.items():
        for key, value in metrics.items():
            expected = records[name]['metrics'][key]
            if not math.isclose(value, expected, rel_tol=1e-10, abs_tol=1e-10):
                raise ValueError(f'{name}.{key}: {value} != {expected}')
    return derived


V2_STATUSES = {'replayable_observation_record', 'recalculable_summary', 'documented_historical_aggregate', 'leaderboard_record'}
V2_REQUIRED = ('id', 'label', 'measurement_date', 'protocol', 'evidence_status', 'source_record', 'metrics')


def _close(name: str, key: str, value, expected) -> None:
    if value is None or expected is None:
        if value != expected:
            raise ValueError(f'{name}.{key}: {value} != {expected}')
    elif not math.isclose(value, expected, rel_tol=1e-10, abs_tol=1e-10):
        raise ValueError(f'{name}.{key}: {value} != {expected}')


def calculate_v2(bundle: Path) -> dict[str, dict]:
    """Recompute every per-run aggregate of the v2 public-game table."""
    with (bundle / 'public25-per-game.csv').open(newline='') as f:
        rows = list(csv.DictReader(f))
    runs: dict[str, list[dict]] = {}
    for row in rows:
        runs.setdefault(row['run_id'], []).append(row)
    derived = {}
    for run_id, table in runs.items():
        if len({r['game_id'] for r in table}) != len(table):
            raise ValueError(f'{run_id}: duplicate game IDs')
        for row in table:
            levels, total = int(row['levels_completed']), int(row['levels_total'])
            if not 0 <= levels <= total:
                raise ValueError(f"{run_id} {row['game_id']}: invalid completion count")
            if int(row['full_game_win']) != int(levels == total):
                raise ValueError(f"{run_id} {row['game_id']}: full-game win does not match its levels")
        scores = [float(r['score_percent']) for r in table]
        derived[run_id] = dict(
            games=len(table),
            levels_total=sum(int(r['levels_total']) for r in table),
            levels_completed=sum(int(r['levels_completed']) for r in table),
            full_game_wins=sum(int(r['full_game_win']) for r in table),
            scoring_games=sum(s > 0 for s in scores),
            score_percent=statistics.mean(scores),
            median_score_percent=statistics.median(scores),
            actions=sum(int(r['actions']) for r in table),
        )
    return derived


def _check_internal(record: dict) -> str:
    """Arithmetic that must hold inside a record without a per-game table."""
    name, m = record['id'], record['metrics']
    if 'points' in m:
        solved = [p['tasks_solved'] for p in m['points']]
        dates = [p['date'] for p in m['points']]
        if dates != sorted(dates) or not all(0 <= v <= m['tasks'] for v in solved):
            raise ValueError(f'{name}: progression points out of order or out of range')
        return ' -> '.join(f"{v}" for v in solved) + f" of {m['tasks']}"
    if 'tasks' in m:
        _close(name, 'solved_percent', 100 * m['solved'] / m['tasks'], m.get('solved_percent', 100 * m['solved'] / m['tasks']))
        if 'credit' in m:
            _close(name, 'credit_percent', 100 * m['credit'] / m['tasks'], m['credit_percent'])
        _close(name, 'gain', m['solved'] - m['reference_solved'], m['gain_wins'] - m['gain_losses'])
        if 'strict_tasks' in m and not (m['strict_tasks'] == m['tasks'] - 1 and m['strict_solved'] in (m['solved'], m['solved'] - 1)):
            raise ValueError(f'{name}: strict score does not follow from the headline')
        if 'tasks_excluding_overlap' in m:
            _close(name, 'tasks_excluding_overlap', m['tasks'] - m['overlap_tasks_excluded'], m['tasks_excluding_overlap'])
            if not 0 <= m['solved_excluding_overlap'] <= m['solved']:
                raise ValueError(f'{name}: overlap-excluded score exceeds the raw score')
            return f"{m['solved_excluding_overlap']}/{m['tasks_excluding_overlap']} excluding overlap ({m['solved']}/{m['tasks']} raw)"
        return f"{m['solved']}/{m['tasks']} (strict {m['strict_solved']}/{m['strict_tasks']}), +{m['gain_wins']}/-{m['gain_losses']} vs reference"
    if 'differing_answers' in m:
        return f"{m['differing_answers']} differing answers in {m['identity_task_runs']} runs; {m['c_source_bytes']} B source, {m['binary_bytes']} B binary"
    return f"aggregate only, score {m['score_percent']}"


def verify_v2(bundle: Path) -> dict[str, str]:
    """Check the v2 bundle: checksums, record shape, per-game and leaderboard tables. Returns one summary line per record."""
    manifest = json.loads((bundle / 'manifest.json').read_text())
    for name, expected in manifest['checksums'].items():
        if hashlib.sha256((bundle / name).read_bytes()).hexdigest() != expected:
            raise ValueError(f'{name}: checksum mismatch')
    document = json.loads((bundle / 'records.json').read_text())
    if document['schema_version'] != 2 or manifest['schema_version'] != 2:
        raise ValueError('schema_version must be 2')
    records = {}
    for record in document['records']:
        missing = [k for k in V2_REQUIRED if k not in record]
        if missing or record['evidence_status'] not in V2_STATUSES or record['id'] in records:
            raise ValueError(f"{record.get('id')}: malformed record")
        records[record['id']] = record

    lines: dict[str, str] = {}
    derived = calculate_v2(bundle)
    tabled = {k for k, r in records.items() if r.get('public_table') == 'public25-per-game.csv'}
    if set(derived) != tabled:
        raise ValueError(f'public25 table runs {sorted(set(derived) ^ tabled)} do not match records')
    with (bundle / 'public25-per-game.csv').open(newline='') as f:
        game_sets = {}
        for row in csv.DictReader(f):
            game_sets.setdefault(row['run_id'], set()).add(row['game_id'])
    if len({frozenset(s) for s in game_sets.values()}) != 1:
        raise ValueError('public25 runs do not cover the same games')
    for name, metrics in derived.items():
        for key, value in metrics.items():
            if key in records[name]['metrics']:
                _close(name, key, value, records[name]['metrics'][key])
        lines[name] = f"verified {metrics['games']} games, {metrics['levels_completed']}/{metrics['levels_total']} levels, mean {metrics['score_percent']:.5f}"

    with (bundle / 'kaggle-leaderboard.csv').open(newline='') as f:
        board = list(csv.DictReader(f))
    boarded = {k for k, r in records.items() if r['evidence_status'] == 'leaderboard_record'}
    if sorted(r['run_id'] for r in board) != sorted(boarded):
        raise ValueError('kaggle-leaderboard.csv rows do not match leaderboard records')
    for row in board:
        record = records[row['run_id']]
        m = record['metrics']
        if row['date'] != record['measurement_date'] or row['entry'] != record['label'] or row['leaderboard'] != record['leaderboard']:
            raise ValueError(f"{row['run_id']}: leaderboard row does not match its record")
        if record['leaderboard'] not in document['leaderboards']:
            raise ValueError(f"{row['run_id']}: undefined leaderboard")
        _close(row['run_id'], 'score_percent', float(row['score_percent']), m['score_percent'])
        for key in ('rank', 'field_size'):
            _close(row['run_id'], key, int(row[key]) if row[key] else None, m[key])
        if m['rank'] is not None and not 1 <= m['rank'] <= m['field_size']:
            raise ValueError(f"{row['run_id']}: rank outside field")
        place = f", rank {m['rank']}/{m['field_size']}" if m['rank'] else ''
        lines[row['run_id']] = f"leaderboard row matches ({row['score_percent']} on {row['leaderboard']}{place})"

    for name, record in records.items():
        if name not in lines:
            lines[name] = _check_internal(record)
    return {name: lines[name] for name in records}


def _npass_game_scores(level_scores: list[float]) -> tuple[float, float]:
    """Score one play over all levels and over completed levels only."""
    weights = range(1, len(level_scores) + 1)
    if not level_scores or not all(0 <= score <= 115 for score in level_scores):
        raise ValueError('npass: invalid level scores')
    completed_weight = sum(weight for weight, score in zip(weights, level_scores) if score > 0)
    if not completed_weight:
        return 0.0, 0.0
    weighted_score = sum(weight * score for weight, score in zip(weights, level_scores))
    bounded_score = min(weighted_score, 100 * completed_weight)
    return bounded_score / sum(weights), bounded_score / completed_weight


def npass_matrix(games: list[dict], historical_rows: list[dict]) -> dict[tuple[str, str, str], tuple[float, int]]:
    """Recompute the 12 aggregation variants from sanitized level scores."""
    historical = {row['game_id']: row for row in historical_rows}
    if len(games) != 25 or {row['game_id'] for row in games} != set(historical):
        raise ValueError('npass: game set does not match the public-25 record')
    plays = {'discovery': [], 'replay': [], 'best': []}
    for game in games:
        game_id = game['game_id']
        old = historical[game_id]
        for play in ('discovery', 'replay'):
            if len(game[play]) != int(old['levels_total']):
                raise ValueError(f'npass: level count differs for {game_id}')
        if game['physical_actions'] != int(old['physical_actions']):
            raise ValueError(f'npass: action count differs for {game_id}')
        discovery = _npass_game_scores(game['discovery'])
        replay = _npass_game_scores(game['replay'])
        best = max((discovery, replay), key=lambda pair: pair[0])
        for label, score in (('discovery', discovery), ('replay', replay), ('best', best)):
            _close(game_id, label, score[0], float(old[f'{label}_score_percent']))
            plays[label].append(score)

    matrix = {}
    for play, rows in plays.items():
        for game_scope, selected in (('all', rows), ('scoring', [row for row in rows if row[0] > 0])):
            for index, level_scope in enumerate(('all', 'completed')):
                mean = statistics.mean(row[index] for row in selected) if selected else 0.0
                matrix[play, level_scope, game_scope] = mean, len(selected)
    return matrix


def _verify_ls20_evidence(root: Path) -> int:
    bundle = root / 'evidence/virgil-ls20-v1'
    manifest = json.loads((bundle / 'manifest.json').read_text())
    for name, record in manifest['artifacts'].items():
        if hashlib.sha256((bundle / name).read_bytes()).hexdigest() != record['sha256']:
            raise ValueError(f'LS20 {name}: checksum mismatch')
    trace = [json.loads(line) for line in (bundle / 'trace.jsonl').read_text().splitlines()]
    if [row['step'] for row in trace] != list(range(1, manifest['run']['actions_to_first_level'] + 1)):
        raise ValueError('LS20: trace length or step order differs from manifest')
    if any(before['observed_after_sha256'] != after['observed_before_sha256']
           for before, after in zip(trace, trace[1:])):
        raise ValueError('LS20: broken frame-hash chain')
    if trace[-1]['levels_after'] != manifest['run']['levels_after']:
        raise ValueError('LS20: final level differs from manifest')
    return len(trace)


def verify_v3(root: Path) -> dict[str, dict]:
    bundle = root / 'evidence/results-v3'
    manifest = json.loads((bundle / 'manifest.json').read_text())
    if manifest['schema_version'] != 3 or set(manifest['checksums']) != {'outcomes.json', 'scores.json', 'npass-matrix.csv'}:
        raise ValueError('results-v3: unexpected manifest')
    for name, expected in manifest['checksums'].items():
        if hashlib.sha256((bundle / name).read_bytes()).hexdigest() != expected:
            raise ValueError(f'{name}: checksum mismatch')
    outcomes = json.loads((bundle / 'outcomes.json').read_text())
    scores = json.loads((bundle / 'scores.json').read_text())

    tcca = outcomes['tcca_games']
    iwm = outcomes['iwm_games']
    cat = outcomes['cat_prediction_counts']
    cat_games = outcomes['cat_frontier_games']
    cat_official = outcomes['cat_official_games']
    public = outcomes['kaggle']['public_receipts']
    private = outcomes['kaggle']['zerostar_final_private']
    v2 = root / 'evidence/results-v2'
    earlier = {row['id']: row['metrics'] for row in json.loads((v2 / 'records.json').read_text())['records']}
    public25 = calculate_v2(v2)

    historical_kaggle_ids = {
        'tcca-public': 'kaggle-tcca-2026-07-14',
        'virgil-cc-public': 'kaggle-virgil-cc-floor-v2',
        'virgil-cx-public': 'kaggle-virgil-cx-competition',
        **{f'zerostar-public-{i}': f'kaggle-zerostar-attempt-{i}' for i in (1, 2, 3)},
    }
    for receipt, record in historical_kaggle_ids.items():
        _close('Kaggle', receipt, public[receipt]['score'], earlier[record]['score_percent'])
    _close('Kaggle', 'Zerostar private score', private['score'],
           outcomes['kaggle']['zerostar_attempt1_private_receipt'])

    for rows in (tcca, iwm, cat_games, cat_official):
        if not rows or len({row['game_id'] for row in rows}) != len(rows):
            raise ValueError('results-v3: empty or duplicate game rows')
    for profile in cat.values():
        if not all(0 <= profile[key] <= profile['transitions'] for key in ('exact', 'identity_exact')):
            raise ValueError('Categorical Cat: invalid prediction counts')
    if not 1 <= private['position'] <= private['teams']:
        raise ValueError('Zerostar: private standing outside field')

    matrix = npass_matrix(outcomes['npass_games'], read_rows(root / 'evidence/results-v1/npass-per-game.csv'))
    with (bundle / 'npass-matrix.csv').open(newline='') as file:
        matrix_rows = list(csv.DictReader(file))
    expected_matrix = {(row['play'], row['level_scope'], row['game_scope']): row for row in matrix_rows}
    if len(matrix_rows) != len(matrix) or set(expected_matrix) != set(matrix):
        raise ValueError('npass: incomplete or duplicate score matrix')
    for key, (value, count) in matrix.items():
        row = expected_matrix[key]
        _close('npass', str(key), round(value, 5), float(row['rhae_percent']))
        _close('npass', str(key) + ' games', count, int(row['game_count']))

    arc1 = outcomes['arc1_76_gate']
    batches = arc1['solved_by_batch_and_run']
    if len(batches) != 3 or any(run != batches[0] for run in batches[1:]) or any(
        not 0 <= n <= arc1['batch_size'] for n in batches[0]
    ):
        raise ValueError('0SR: invalid or inconsistent replicate counts')
    arc2 = outcomes['arc2_november_30']
    if not 0 <= arc2['solved'] <= arc2['tasks']:
        raise ValueError('0SR: ARC-AGI-2 count outside dataset size')

    measurements = {
        'tcca': dict(rhae_percent=statistics.mean(row['score_percent'] for row in tcca),
                     games=len(tcca), levels=sum(row['levels'] for row in tcca),
                     levels_total=sum(row['levels_total'] for row in tcca),
                     actions=sum(row['actions'] for row in tcca), kaggle_public=public['tcca-public']['score'],
                     kaggle_private=public['tcca-public']['private_score']),
        'iwm': dict(games=len(iwm), levels=sum(row['levels'] for row in iwm),
                    actions=sum(row['actions'] for row in iwm), probes=sum(row['probes'] for row in iwm),
                    official_score=None),
        'categorical_cat': dict(
            held_out_toy_exact_percent=100 * cat['held_out_toy']['exact'] / cat['held_out_toy']['transitions'],
            ls20_masked_log_exact_percent=100 * cat['ls20_masked_log']['exact'] / cat['ls20_masked_log']['transitions'],
            frontier_levels=sum(row['levels'] for row in cat_games), frontier_games=len(cat_games),
            official_score=statistics.mean(row['score'] for row in cat_official)),
        'virgil': dict(
            cc_public25_rhae_percent=earlier['public25-virgil-cc-floor-v3']['score_percent'],
            cc_kaggle_public=public['virgil-cc-public']['score'],
            cx_research_rhae_percent=public25['public25-virgil-cx-regression-2026-09-24']['score_percent'],
            cx_competition_style_rhae_percent=public25['public25-virgil-cx-competition-2026-09-24']['score_percent'],
            cx_kaggle_public=public['virgil-cx-public']['score'], ls20_actions=_verify_ls20_evidence(root)),
        'virgil_npass': dict(
            all_games_all_levels_best_percent=matrix['best', 'all', 'all'][0],
            scoring_games_completed_levels_best_percent=round(matrix['best', 'completed', 'scoring'][0], 5),
            games=len(outcomes['npass_games']),
            levels_total=sum(len(row['discovery']) for row in outcomes['npass_games']),
            physical_actions=sum(row['physical_actions'] for row in outcomes['npass_games'])),
        'zerostar': dict(
            public25_rhae_percent=[public25[f'public25-zerostar-r{i}']['score_percent'] for i in (1, 2, 3)],
            kaggle_public=[public[f'zerostar-public-{i}']['score'] for i in (1, 2, 3)],
            kaggle_final_private=private['score'], final_position=private['position'], final_teams=private['teams']),
        '0sr': {
            'arc1': {'solved': sum(batches[0]), 'tasks': len(batches[0]) * arc1['batch_size']},
            'arc2': {key: arc2[key] for key in ('solved', 'tasks')},
            'november_7_c_port': {'source_bytes': earlier['0sr-c-port']['c_source_bytes'],
                                  'binary_bytes': earlier['0sr-c-port']['binary_bytes']},
        },
    }
    for architecture, metrics in measurements.items():
        for key, value in metrics.items():
            expected = scores[architecture][key]
            if isinstance(value, list):
                if len(value) != len(expected):
                    raise ValueError(f'{architecture}.{key}: unexpected number of scores')
                for actual_item, expected_item in zip(value, expected):
                    _close(architecture, key, actual_item, expected_item)
            elif isinstance(value, dict):
                if value != expected:
                    raise ValueError(f'{architecture}.{key}: {value} != {expected}')
            else:
                _close(architecture, key, value, expected)
    return measurements


if __name__ == '__main__':
    print('Checking the earlier runs (v1 and v2)')
    summaries = verify(ROOT / 'evidence/results-v1')
    for name, metrics in summaries.items():
        print(f"{name}: verified {metrics['games']} games, {metrics['levels_completed']}/{metrics['levels_total']} levels")
    for name, line in verify_v2(ROOT / 'evidence/results-v2').items():
        print(f'{name}: {line}')
    latest = verify_v3(ROOT)
    print('\nChecking all seven (v3)')
    tcca = latest['tcca']
    print(f"TCCA: {tcca['rhae_percent']:.5f}% on public games. "
          f"Kaggle {tcca['kaggle_public']:.2f} public and {tcca['kaggle_private']:.2f} private.")
    print(f"IWM: {latest['iwm']['levels']} levels in {latest['iwm']['actions']} actions from run counts.")
    print(f"Categorical Cat: {latest['categorical_cat']['held_out_toy_exact_percent']:.0f}% toy exact match "
          f"and {latest['categorical_cat']['ls20_masked_log_exact_percent']:.1f}% masked-log exact match.")
    print(f"Virgil CC/CX: {latest['virgil']['cc_public25_rhae_percent']:.5f}% historical CC result, "
          f"{latest['virgil']['cx_research_rhae_percent']:.5f}% recalculated CX research result, "
          f"and {latest['virgil']['ls20_actions']} actions in the LS20 trace.")
    print(f"Virgil N-pass: {latest['virgil_npass']['scoring_games_completed_levels_best_percent']:.5f}% "
          'on completed levels in scoring games. Checked all 12 scores.')
    print(f"Zerostar: {max(latest['zerostar']['public25_rhae_percent']):.2f}% from public-game rows; "
          f"{latest['zerostar']['kaggle_final_private']:.2f} from recorded Kaggle receipts.")
    arc1, arc2 = latest['0sr']['arc1'], latest['0sr']['arc2']
    print(f"0SR: {arc1['solved']}/{arc1['tasks']} ARC-AGI-1 from archived counts; "
          f"{arc2['solved']}/{arc2['tasks']} ARC-AGI-2.")
    print('The saved scores and file hashes match. Use the LS20 replay script to check the game run.')
