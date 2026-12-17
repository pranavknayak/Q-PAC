"""Run the existing Q-PAC pipeline on the bundled inputs only."""
from pathlib import Path
import contextlib, csv, io, os, sys, traceback

root = Path(__file__).resolve().parent
src = root.parent / 'src'
sys.path.insert(0, str(src))
os.chdir(src)
from main import BugInvestigator, CodeProcessor, infer_label, remove_comments

writer = csv.writer(sys.stdout)
writer.writerow(['split', 'id', 'annotation', 'prediction', 'status', 'intent'])
errors = 0
for split, expected in [('targeted',190), ('open',40), ('upstream',14)]:
    cases = sorted((root / split).glob('*/label.txt'))
    if len(cases) != expected:
        raise SystemExit(f'{split} has {len(cases)} cases, expected {expected}')
    exact = known = unknown = failed = 0
    for label in cases:
        d = label.parent
        truth = set(label.read_text().splitlines())
        pred = set()
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                pair = CodeProcessor(*(remove_comments((d / f).read_text()) for f in ('buggy.py','fixed.py')))
                investigator = BugInvestigator('BugDetectors/config.json')
                investigator.build_class_hierarchy()
                pred = set(infer_label(investigator.detect_pattern(pair)))
            if truth == {'UnknownPattern'}:
                status = 'unscored'
                unknown += 1
            else:
                known += 1
                exact += pred == truth
                status = 'match' if pred == truth else 'mismatch'
        except Exception:
            traceback.print_exc()
            status = 'error'
            errors += 1
            failed += 1
        writer.writerow([split,d.name,'|'.join(sorted(truth)),'|'.join(sorted(pred)),status,(d/'intent.txt').read_text().strip()])
    print(f'{split}: {exact}/{known} exact label sets, {unknown} unscored, {failed} errors', file=sys.stderr)
sys.exit(int(errors > 0))
