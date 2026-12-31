"""Map the two GORILA III p.54 trace locations to the published INSCRIBE preview.

This small affine fit transfers points between a drawing and a shaded view of
ONE object. It is never used to change the fit between two physical objects.
With a locally supplied official KH_022.PNG, Pillow can check shadow connectivity.
The default arithmetic uses only the standard library. No image written.
"""
from fractions import Fraction
from hashlib import sha256
from math import cos, radians, sin, sqrt
from pathlib import Path
import sys

# x,y in the 1232 x 1624 page raster, then u,v in the 1347 x 968 preview.
# Approximate centres at ends of uncontroversial strokes. Both traces excluded.
PICKS = (
    (859,1043,441,207), (857,1097,432,387), (889,1041,531,202),
    (913,1042,620,192), (942,1069,708,275), (958,1044,760,192),
    (943,1114,713,439), (978,1076,839,297), (1015,1045,944,211),
    (1045,1041,1032,202), (1009,1104,928,398), (1003,1128,907,490),
    (989,1086,865,333), (986,1128,852,478), (998,1143,893,527),
    (1029,1147,1007,531), (973,1166,819,588), (1010,1178,949,630),
    (980,1216,844,743), (954,1143,758,517), (945,1211,743,727))
TRACES = ((1059, 1040), (1056, 1047), (1052, 1058),
          (1008, 1228), (995, 1243))
REFERENCE = ((1084, 193), (1075, 215), (1064, 250), (941, 788), (901, 836))


def fit(picks=PICKS):
    data = [(x, y, 1, u, v) for x, y, u, v in picks]
    matrix = [[Fraction(sum(row[i] * row[j] for row in data))
               for j in range(5)] for i in range(3)]
    for i in range(3):
        matrix[i] = [c / matrix[i][i] for c in matrix[i]]
        for k in range(3):
            if k != i:
                matrix[k] = [a - matrix[k][i] * b
                             for a, b in zip(matrix[k], matrix[i])]
    return lambda x, y: tuple(sum(row[i] * value
                                  for row, value in zip(matrix, (x, y, 1)))
                              for i in (3, 4))


def component(image, xy, threshold):
    # Search within seven pixels for a dark point nearest the mapped landmark.
    u, v = xy
    _, x, y = min(((i-u)**2+(j-v)**2, i, j)
                  for i in range(u-7, u+8) for j in range(v-7, v+8)
                  if image.getpixel((i,j)) < threshold)
    stack = [(x,y)]
    seen = set(stack)
    while stack:
        x, y = stack.pop()
        for i in range(x-1, x+2):
            for j in range(y-1, y+2):
                if (i,j) not in seen and 0 <= i < image.width and 0 <= j < image.height:
                    if image.getpixel((i,j)) < threshold:
                        stack.append((i,j))
                        seen.add((i,j))
    return seen


def hypothetical_arc():
    """Map the visible-side prediction of a nominal closed KA to the preview."""
    from marks import register
    centre = register(0, 0, 1)['corner'] - 35
    transform = fit()
    return tuple(tuple(round(t) for t in transform(centre - 24 * cos(radians(i)),
                                                 1167 + 22 * sin(radians(i))))
                 for i in range(-50, 21, 10))


def inspect(path):
    from PIL import Image
    assert sha256(path.read_bytes()).hexdigest() == (
        'a1d3b1388799a2a5e00df2f1ea1c8ad0935e173d517af9f4eb25bba2524475ea')
    with Image.open(path) as src:
        assert src.size == (1347, 968)
        image = src.convert('L')
    controls = ((971,547), (950,559), (925,627), (850,691))
    for r in (5, 8):
        ranges = [image.crop((u-r,v-r,u+r+1,v+r+1)).getextrema()
                  for u,v in (*hypothetical_arc(), *controls)]
        print('radius', r, 'ranges along hypothetical KA then *303', ranges)
        assert min(lo for lo,hi in ranges[2:6]) > 160
        assert max(lo for lo,hi in ranges[8:]) < 70
    for level in (110, 120, 125, 135, 145, 150, 165):
        fields = [component(image, p, level)
                  for p in (*REFERENCE, (668,241), (758,245), (621,199))]
        print('threshold', level, 'component sizes', [len(s) for s in fields])
        assert fields[0] == fields[1] == fields[2]
        assert (fields[3] == fields[4]) == (level >= 125)
        assert len(fields[0]) > 6700
        assert all(len(s) < 940 for s in fields[5:7])
        # The mark near the fracture through a tally also merges into a larger field.
        assert len(fields[7]) > 780


def check():
    if not __debug__:
        raise SystemExit('Assertions required')
    transform = fit()
    errors = [(u-a, v-b) for x,y,u,v in PICKS for a,b in [transform(x,y)]]
    rms = tuple(sqrt(sum(e*e for e in group)/len(group)) for group in zip(*errors))
    assert tuple(round(x, 1) for x in rms) == (5.6, 8.3)
    points = tuple(tuple(round(x) for x in transform(*p)) for p in TRACES)
    assert points == REFERENCE
    arc = hypothetical_arc()
    assert arc == ((1024, 542), (1014, 550), (1007, 560), (1002, 571),
                   (999, 583), (998, 595), (1000, 607), (1003, 619))
    print('Nominal KA at 10 degree steps', arc)
    print('Mapped KH 22 trace endpoints', points, 'rms', tuple(round(x,1) for x in rms))


if __name__ == '__main__':
    check()
    if len(sys.argv) > 1:
        inspect(Path(sys.argv[1]))
