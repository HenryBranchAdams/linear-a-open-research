"""Run the independent arithmetic, order, roster and changed-sign audits."""
import forecast
import ledger
import rows

if __name__=="__main__":
    rows.check()
    forecast.check()
    ledger.check()
