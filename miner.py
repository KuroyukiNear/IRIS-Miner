from pathlib import Path
import random
import time
import json
import sys

from events import process_events
from logger import log


class FakeMiner:

    def __init__(self):

        # Runtime
        self.running = False
        self.start_time = None

        # Hardware stats
        self.hashrate = 2.50       # TH/s
        self.temperature = 35.0    # °C
        self.power = 40.0          # W
        self.fan_rpm = 1800        # RPM

        # Mining stats
        self.job_id = 1

        # Session stats
        self.accepted = 0
        self.rejected = 0
        self.stale = 0

        # Pool stats
        self.pool = "public-pool.io"
        self.worker = "IRIS-Miner-01"
        self.latency = 34
        self.difficulty = 16.8

        # Timers
        self.next_share = time.time() + random.uniform(4, 8)
        self.next_job = time.time() + random.uniform(45, 90)
        self.next_latency = time.time() + random.uniform(20, 40)
        self.next_fan = time.time() + random.uniform(60, 120)
        self.next_difficulty = time.time() + random.uniform(180, 300)

        # Lifetime stats
        if getattr(sys, "frozen", False):
            base_dir = Path(sys.executable).parent
        else:
            base_dir = Path(__file__).parent

        self.stats_file = base_dir / "data" / "stats.json"

        self.stats_file.parent.mkdir(parents=True, exist_ok=True)

        self.stats_file.parent.mkdir(exist_ok=True)

        self.load_stats()


    #
    # Lifetime stats
    #

    def load_stats(self):
        # Default stats for first run or missing values.
        default_stats = {
            "total_runtime": 0,
            "total_accepted": 0,
            "total_rejected": 0,
            "total_stale": 0,
            "sessions": 0
        }

        if self.stats_file.exists():

            with open(self.stats_file, "r", encoding="utf-8") as f:

                self.lifetime = json.load(f)

            # Add missing values from newer versions
            for key, value in default_stats.items():
                if key not in self.lifetime:
                    self.lifetime[key] = value

        else:

            self.lifetime = default_stats.copy()

    # Save stats to file. Code is pretty self-explanatory.
    def save_stats(self):

        with open(self.stats_file, "w", encoding="utf-8") as f:

            json.dump(self.lifetime, f, indent=4)


    #
    # Miner control
    #

    def start(self): # Start the miner. Where it all begins.

        self.running = True
        self.start_time = time.time()

        # Reset session
        self.accepted = 0
        self.rejected = 0
        self.stale = 0

        self.lifetime["sessions"] += 1


        log("Loading configuration...")

        time.sleep(1)

        log("Detecting mining hardware...")

        time.sleep(1)

        log("Initialising mining engine...")

        time.sleep(1)

        log("Connecting to pool...")

        time.sleep(2)

        log("Pool connection established.", "SUCCESS")

        log("Worker authorised.", "SUCCESS")

        log(f"Job #{self.job_id} received.", "SUCCESS")

        log("Mining started.","SUCCESS")


        self.mine()



    def stop(self): # Save stats and stop the miner.

        self.running = False

        self.save_stats()

        log("Miner stopped.", "WARNING")


    #
    # Mining loop
    #

    def mine(self):

        last_save = time.time()
        last_runtime_update = int(time.time())

        while self.running:

            self.update_stats()

            process_events(self)

            now = int(time.time())

            # Runtime
            if now > last_runtime_update:
                self.lifetime["total_runtime"] += (now - last_runtime_update)
                last_runtime_update = now

            # Save every minute
            if time.time() - last_save >= 60:
                self.save_stats()
                last_save = time.time()

            time.sleep(1)



    #
    # Simulation
    #

    def update_stats(self):

        # Hashrate
        self.hashrate += random.uniform(-0.05, 0.05)

        self.hashrate = max(2.20, min(2.80, self.hashrate))


        # Temperature

        target = (35 + self.hashrate * 6)

        self.temperature += (target - self.temperature) * 0.15


        self.temperature += random.uniform(-0.2, 0.2)


        # Power

        self.power = (self.hashrate * 16 + random.uniform(-0.5, 0.5))


        # Fan

        self.fan_rpm = int(1200 + (self.temperature - 30) * 70)


        # Network

        self.latency = random.randint(25, 80)


        # Difficulty

        self.difficulty += random.uniform(-0.05, 0.05)
        self.difficulty = max(1.0, self.difficulty)