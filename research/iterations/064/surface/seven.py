"""KH 7a. Transfer the printed ten and a hypothetical staff to the ERC preview."""
from math import sqrt
from landmarks import fit

# III p.28 drawing (x,y), then INSCRIBE KH_007.PNG (u,v).
# First eight are local landmarks around the arm and tally cluster.
# Widen to adjacent rows including less certain stroke endpoints.
PICKS = (
    (537,1203,484,612), (585,1198,560,600), (545,1249,496,676),
    (664,1204,690,614), (714,1207,767,614), (733,1207,800,614),
    (690,1206,726,614), (752,1260,834,689), (641,1198,640,594),
    (547,1140,494,522), (740,1295,828,747), (700,1269,747,696),
    (480,1245,388,659), (532,1179,476,572), (713,1268,767,697),
    (679,1270,714,705), (640,1152,642,538))
PROBES = ((608,1221), (639,1221), (587,1198), (587,1244))
EXPECTED = {
    8: ((598,636), (648,635), (563,603), (565,668)),
    12: ((598,635), (648,635), (561,602), (567,668)),
    17: ((597,633), (647,634), (561,601), (565,665)),
}


def check():
    if not __debug__:
        raise SystemExit('Assertions required')
    for n, expected in EXPECTED.items():
        apply = fit(PICKS[:n])
        residual = [(u-a, v-b) for x,y,u,v in PICKS[:n] for a,b in [apply(x,y)]]
        rms = tuple(round(sqrt(sum(v*v for v in es)/n), 1)
                    for es in zip(*residual))
        actual = tuple(tuple(round(t) for t in apply(x,y)) for x,y in PROBES)
        assert actual == expected
        print('KH 7a', n, 'picks, ten and staff', actual, 'rms', rms)


if __name__ == '__main__':
    check()
