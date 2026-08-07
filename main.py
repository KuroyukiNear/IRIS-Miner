from threading import Thread
from rich.live import Live
from time import sleep

from dashboard import make_dashboard
from miner import FakeMiner


miner = FakeMiner()

Thread(target=miner.start, daemon=True).start() # Start the miner.

try: # Refresh the dashboard.
    with Live(make_dashboard(miner), refresh_per_second=10) as live:
        while True:
            live.update(make_dashboard(miner))
            sleep(0.1)
except KeyboardInterrupt: # Save stats on keyboard interrupt.
    miner.stop()