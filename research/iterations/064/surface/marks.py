"""C064. Does a close lateral placement force overlapping or continuous marks?

Only hand-picked landmarks from the GORILA III drawings. This is not the independent
photo test. Contact here means a limiting non-overlap of two planar polylines.
"""
from itertools import product
from math import cos, radians, sin

# Absolute (x,y) pixels from upper left. Rightmost or leftmost stipple,
# with a few-pixel interpretation uncertainty. No model data.
RIGHT22 = (
    (1077, 1026), (1076, 1038), (1071, 1050), (1061, 1063),
    (1060, 1081), (1059, 1097), (1054, 1114), (1045, 1134),
    (1036, 1154), (1030, 1174), (1025, 1190), (1018, 1213), (1013, 1230))
LEFT41 = (
    (873, 679), (862, 692), (856, 715), (847, 742), (843, 760),
    (838, 775), (833, 789), (826, 805), (820, 820), (813, 841), (809, 863))


def at(line, y):
    for (x0, y0), (x1, y1) in zip(line, line[1:]):
        if y0 <= y <= y1:
            return x0 + (x1 - x0) * (y - y0) / (y1 - y0)
    raise ValueError(y)


def register(degrees, drop, scale):
    a = radians(degrees)

    def place(x, y):
        u, v = (x - 873) * scale, (y - 679) * scale
        return (u * cos(a) - v * sin(a),
                1026 + drop + u * sin(a) + v * cos(a))

    other = [place(*point) for point in LEFT41]
    assert all(y < z for (_, y), (_, z) in zip(other, other[1:]))
    # A piecewise linear difference reaches its extreme at a breakpoint.
    levels = sorted({y for _, y in (*RIGHT22, *other)
                     if max(1026, other[0][1]) <= y <= min(1230, other[-1][1])})
    required = [at(RIGHT22, y) - at(other, y) for y in levels]
    shift = max(required)

    def x(u, v):
        return shift + place(u, v)[0]

    # The left part of KA is a hypothesis. A near-mirror of the surviving
    # right arc, traversed by a damaged central vertical, would place the
    # leftmost centreline about 24 px from (838,820). Positive clearance
    # means no trace of this arc need lie on the surviving KH 22 silhouette.
    # An unrotated half-ellipse is sampled every degree, then transformed.
    def arc_clearance(rx):
        samples = [place(838 - rx * cos(radians(i)), 820 + 22 * sin(radians(i)))
                   for i in range(-90, 91)]
        return min(shift + u - at(RIGHT22, v) for u, v in samples)

    # Absolute widths in page pixels, including a hypothetical symmetrical KA.
    return {
        'corner': shift,
        'min_clearance': shift - max(required),
        'max_clearance': shift - min(required),
        'upper_min': x(874, 707) - 1059,  # nearest to the extra right stroke
        'upper_cluster': x(874, 707) - 1046,  # beyond A626's longest ray
        'lower_seen': x(834, 839) - 1030,  # to the surviving lower KA
        'thin_to_face': arc_clearance(18),
        'ka_to_face': arc_clearance(24),
        'broad_to_face': arc_clearance(30),
        'lower_ka': x(814, 820) - 1030,  # if a mirrored KA extends this far
        'offset_top_marks': place(883, 707)[1] - 1053,
        'offset_second_tier': place(884, 749)[1] - 1102,
        'offset_second_line': place(843, 798)[1] - 1140,
        'hole_to_right_mm': (x(973, 819) - 769) / 5.9 - 34,
    }


def check(verbose=False):
    if not __debug__:
        raise SystemExit('Assertions required')
    default = register(0, 0, 1)
    trials = [register(*pose) for pose in
              product(range(-4, 5), (-6, 0, 6, 12), (.97, 1, 1.03))]
    if verbose:
        for field, value in default.items():
            values = [t[field] for t in trials]
            print(field, *(round(x, 2) for x in (value, min(values), max(values))))
    assert len(trials) == 108
    assert abs(default['corner'] - 1086.77778) < 0.001
    assert abs(default['lower_ka'] + 2.22222) < 0.001
    assert min(t['upper_min'] for t in trials) > 23.5
    assert min(t['lower_seen'] for t in trials) > 12
    assert sum(t['lower_ka'] < 0 for t in trials) == 68
    # Use the minimum observed pitch in the first two KH 22 tally bands as a
    # comparison, not a universal minimum for a separate sign.
    pitch = min(b - a for row in ((912, 927, 942, 956), (908, 928, 942))
                for a, b in zip(row, row[1:]))
    assert pitch == 14
    assert all(t['lower_ka'] < pitch <= t['lower_ka'] + 4 * 5.9 for t in trials)
    assert sum(t['ka_to_face'] < 0 for t in trials) == 87
    assert sum(t['ka_to_face'] < -3 for t in trials) == 70
    assert max(t['broad_to_face'] for t in trials) < -1.3
    assert abs(default['ka_to_face'] + 5.21) < .01
    assert default['thin_to_face'] > .5
    # Every intervening point is at most half a degree along the curve from
    # a sampled point. Horizontal clearance x - boundary(y) is Lipschitz.
    slope = max(abs(x - u) / (v - y)
                for (x, y), (u, v) in zip(RIGHT22, RIGHT22[1:]))
    limit = (1 + slope**2)**.5 * 1.03 * 30 * radians(.5)
    assert limit < .36
    assert min(t['ka_to_face'] for t in trials) + 1.2 * 5.9 > limit
    counter = register(-3, 0, 1)
    assert counter['ka_to_face'] > 1.64
    assert max(abs(v) for k, v in counter.items() if k.startswith('offset')) < 6.7
    assert all(35.5 < t['hole_to_right_mm'] < 39.1 for t in trials)
    return default, trials


if __name__ == '__main__':
    check(verbose=True)
