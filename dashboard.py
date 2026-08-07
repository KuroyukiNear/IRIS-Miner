from collections import deque
import time

from rich.layout import Layout
from rich.console import Group
from rich.table import Table
from rich.panel import Panel
from rich.text import Text


logs = deque(maxlen=100)


def add_log(entry):
    logs.append(entry)


def make_dashboard(miner):

    #
    # Miner Status
    #

    status = Table.grid(padding=(0, 1))

    status.add_row("Status", "[green]Mining[/green]")
    status.add_row("Hashrate", f"{miner.hashrate:.2f} TH/s")
    status.add_row("Temperature", f"{miner.temperature:.1f} °C")
    status.add_row("Power", f"{miner.power:.1f} W")
    status.add_row("Fan", f"{miner.fan_rpm} RPM")


    #
    # Mining Statistics
    #

    stats = Table.grid(padding=(0, 1))

    uptime = int(time.time() - miner.start_time)

    hours = uptime // 3600
    minutes = (uptime % 3600) // 60
    seconds = uptime % 60

    stats.add_row("Accepted", str(miner.accepted))
    stats.add_row("Rejected", str(miner.rejected))
    stats.add_row("Job ID", str(miner.job_id))
    stats.add_row("Uptime", f"{hours:02}:{minutes:02}:{seconds:02}")


    #
    # Pool Information
    #

    pool = Table.grid(padding=(0, 1))

    pool.add_row("Pool", "public-pool.io")
    pool.add_row("Worker", "IRIS-Miner-01")
    pool.add_row(
        "Latency",
        f"{miner.latency} ms"
    )
    pool.add_row(
        "Difficulty",
        f"{miner.difficulty:.2f}M"
    )


    #
    # Logs
    #

    log_lines = []

    colours = {
        "INFO": "cyan",
        "SUCCESS": "green",
        "WARNING": "yellow",
        "ERROR": "red",
    }

    for entry in list(logs)[-15:]:

        colour = colours.get(
            entry["level"],
            "white"
        )

        log_lines.append(
            Text.from_markup(
                f"[{entry['timestamp']}] "
                f"[{colour}]{entry['level']}[/] "
                f"{entry['message']}"
            )
        )


    log_panel = Panel(
        Group(*log_lines),
        title="Logs"
    )


    # -----------------
    # Layout
    # -----------------

    layout = Layout()

    layout.split_column(

        Layout(
            name="top",
            size=12
        ),

        Layout(
            log_panel,
            name="logs"
        )
    )


    layout["top"].split_row(

        Layout(
            Panel(status, title="Miner Status")
        ),

        Layout(
            Panel(stats, title="Mining Stats")
        ),

        Layout(
            Panel(pool, title="Pool")
        )
    )


    return layout