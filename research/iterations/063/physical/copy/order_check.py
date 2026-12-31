"""Run the order retrieval, statistical and physical controls, and the master-order SMT cases."""
import master
import order_inventory
import order_review
import order_stats

if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    order_inventory.check()
    order_stats.check()
    order_review.check()
    master.check()
