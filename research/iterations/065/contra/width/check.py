"""Re-run the width study. Optional first argument is the GORILA I PDF."""
import sys
import width
import pitches
import trace

if __name__=="__main__":
    assert __debug__
    width.check()
    pitches.check()
    trace.check(sys.argv[1] if len(sys.argv)>1 else None)
