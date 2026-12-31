"""Transport the hypothetical KH 41.2 left KA arc to the KH 22 drawing.
Follow-up after the independent drawing measurement in marks.py.
Uses the coordinate conversion in C064 challenge/REGISTRATION.md.
"""
from math import cos, radians, sin
from marks import LEFT41, RIGHT22, at

K = 1624/4200
CASES = {
    'least_squares': (.97677381, .01691023, 44.44706749, 1.21492403),
    'noncrossing': (.97677381, .01691023, 45.13247442, 1.26491332),
    'local_A': (1, 0, 43.95, .75),
    'local_B': (1, 0, 44.64, .75),
}


def map_to22(kind, x, y):
    # Native 1232 x 1624 full-page points -> mm -> full-page points.
    x = (x/K - 2090)*28/433
    y = (y/K - 1754)*35/541
    a, c, e, f = CASES[kind]
    u = a*x - c*y + e
    v = c*x + a*y + f
    return K*(1988 + 797*u/53), K*(2643 + 612*v/39)


def assess(kind):
    line = [map_to22(kind, x, y) for x, y in LEFT41]
    levels = {y for _, y in (*line, *RIGHT22)
              if max(line[0][1], 1026) <= y <= min(line[-1][1], 1230)}
    edge = min(at(line, y) - at(RIGHT22, y) for y in levels)
    result = [edge]
    for rx in (18, 24, 30):
        arc = [map_to22(kind, 838 - rx*cos(radians(i)), 820 + 22*sin(radians(i)))
               for i in range(-90, 91)]
        result.append(min(x - at(RIGHT22, y) for x, y in arc))
    return tuple(result)


def check():
    if not __debug__:
        raise SystemExit('Assertions required')
    expected = {
        'least_squares': (3.14, 3.84, -1.63, -7.20),
        'noncrossing': (7.19, 7.91, 2.44, -3.13),
        'local_A': (1.67, 3.48, -2.06, -7.71),
        'local_B': (5.68, 7.49, 1.96, -3.70)}
    for kind in CASES:
        values = tuple(round(v, 2) for v in assess(kind))
        assert values == expected[kind]
        print('KH 41 onto KH 22', kind, values)


if __name__ == '__main__':
    check()
