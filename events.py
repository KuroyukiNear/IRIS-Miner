import random
import time

from logger import log


#
# Individual events
#

def found_share(miner):

    r = random.random()

    if r < 0.98:
        miner.accepted += 1
        miner.lifetime["total_accepted"] += 1
        log("Share accepted.", "SUCCESS")

    elif r < 0.995:
        miner.stale += 1
        miner.lifetime["total_stale"] += 1
        log("Stale share submitted.", "WARNING")

    else:
        miner.rejected += 1
        miner.lifetime["total_rejected"] += 1
        log("Share rejected.", "WARNING")


def new_job(miner):
    miner.job_id += 1
    log(f"New job received (#{miner.job_id}).", "INFO")


def difficulty_changed(miner):
    miner.difficulty += random.uniform(-0.10, 0.10)
    miner.difficulty = max(1.0, miner.difficulty)
    log(f"Difficulty updated to {miner.difficulty:.2f}M.", "INFO")


def pool_latency(miner):
    miner.latency = random.randint(25, 60)
    log(f"Pool latency: {miner.latency} ms", "INFO")


def high_temperature(miner):
    log(f"High temperature detected ({miner.temperature:.1f}°C).", "WARNING")


def fan_adjusted(miner):
    log(f"Fan speed adjusted to {miner.fan_rpm} RPM.", "INFO" )


def reconnect_pool(miner):
    log("Pool connection lost.", "WARNING")
    log("Reconnecting to pool...", "INFO")
    log("Pool connection restored.", "SUCCESS")


#
# Event scheduler
#

def process_events(miner):

    now = time.time()

    # Find a share
    if now >= miner.next_share:
        found_share(miner)
        miner.next_share = now + random.uniform(4, 8)

    # Receive a new job
    if now >= miner.next_job:
        new_job(miner)
        miner.next_job = now + random.uniform(45, 90)

    # Pool latency update
    if now >= miner.next_latency:
        pool_latency(miner)
        miner.next_latency = now + random.uniform(20, 40)

    # Fan adjustment
    if now >= miner.next_fan:
        fan_adjusted(miner)
        miner.next_fan = now + random.uniform(60, 120)

    # Difficulty update
    if now >= miner.next_difficulty:
        difficulty_changed(miner)
        miner.next_difficulty = now + random.uniform(180, 300)

    # Rare reconnect
    if random.random() < 0.0002:
        reconnect_pool(miner)

    # Temperature warning
    if miner.temperature > 75 and random.random() < 0.02:
        high_temperature(miner)