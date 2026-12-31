"""Replay the SA-RA₂ sign, switch, external-transfer and oil tests."""
import sara
import switch
import outside
import mix

if __name__=="__main__":
    sara.check()
    switch.check()
    outside.check()
    mix.check()
