"""Offline checks of projection, printed hole positions and contact alternatives."""
import csv
from pathlib import Path
import landmarks
import marks
import project
import seven


def check():
    if not __debug__:
        raise SystemExit('Assertions required')
    default, _ = marks.check()
    with Path(__file__).with_name('holes.tsv').open(encoding='utf8') as f:
        holes = {int(r['KH']): r for r in csv.DictReader(f, delimiter='\t')}
    assert len(holes) == 17
    assert [k for k,v in holes.items() if int(v['complete_width'])] == [11]
    assert (holes[11]['count'], holes[11]['min_mm'], holes[11]['max_mm']) == ('5','36','44')
    short = [k for k,v in holes.items() if v['reference'].endswith('_edge')
             and int(v['count']) == 1 and int(v['width_mm']) > 2*int(v['max_mm'])]
    assert short == [6]
    assert holes[6]['reference'] == 'right_edge'
    assert holes[22]['reference'] == 'left_break'
    left = default['hole_to_right_mm'] - int(holes[22]['min_mm'])
    assert round(left, 1) == 2.8
    print('17 KH hole notices, 108 drawing poses, only KH 6 defeats strict midpoint')
    landmarks.check()
    seven.check()
    project.check()


if __name__ == '__main__':
    check()
