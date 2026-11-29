"""Three independent loopback-only UDP relays for the M1 ENet impairment profiles."""
import argparse
import asyncio
import math
import random

PROFILES = {"A": (0, 0, 0), "B": (30, 10, 0.005), "C": (60, 25, 0.02), "D": (60, 25, 0.02)}


class Seat(asyncio.DatagramProtocol):
    def __init__(self, host, profile, seed, blackout):
        self.host = ("127.0.0.1", host)
        self.delay, self.jitter, self.loss = PROFILES[profile]
        self.rng = random.Random(seed)
        self.loop = asyncio.get_running_loop()
        self.start = self.loop.time()
        self.blackout = blackout
        self.client = None
        self.pending = self.seen = self.dropped = 0

    def connection_made(self, transport):
        self.transport = transport

    def datagram_received(self, data, sender):
        if sender == self.host:
            destination = self.client
        else:
            self.client = sender
            destination = self.host
        if destination is None:
            return
        self.seen += 1
        elapsed = self.loop.time() - self.start
        if (self.blackout[0] <= elapsed < self.blackout[1] or
                self.rng.random() < self.loss or self.pending >= 4096):
            self.dropped += 1
            return
        delay = (self.delay + self.rng.uniform(-self.jitter, self.jitter)) / 1000
        self.pending += 1
        self.loop.call_later(delay, self.forward, data, destination)

    def forward(self, data, destination):
        self.pending -= 1
        elapsed = self.loop.time() - self.start
        if self.blackout[0] <= elapsed < self.blackout[1]:
            self.dropped += 1
        elif not self.transport.is_closing():
            self.transport.sendto(data, destination)


async def run(args):
    slots = []
    loop = asyncio.get_running_loop()
    blackout = (args.blackout_at, args.blackout_at + args.blackout_for) if args.profile == "D" else (0, 0)
    try:
        for seat in range(3):
            transport, relay = await loop.create_datagram_endpoint(
                lambda: Seat(args.host_port, args.profile, args.seed + seat, blackout),
                local_addr=("127.0.0.1", args.first_port + seat))
            slots.append((transport, relay))
        print(f"Ready: 127.0.0.1:{args.first_port}..{args.first_port + 2} to host {args.host_port}, profile {args.profile}", flush=True)
        if args.seconds:
            await asyncio.sleep(args.seconds)
        else:
            await asyncio.Event().wait()
    finally:
        for index, (transport, relay) in enumerate(slots, 1):
            transport.close()
            print(f"Seat {index}: {relay.seen} received, {relay.dropped} dropped", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--profile", choices=PROFILES, default="B")
    parser.add_argument("--host-port", type=int, default=24567)
    parser.add_argument("--first-port", type=int, default=24571)
    parser.add_argument("--seed", type=int, default=71)
    parser.add_argument("--blackout-at", type=float, default=30)
    parser.add_argument("--blackout-for", type=float, default=5)
    parser.add_argument("--seconds", type=float, default=0)
    args = parser.parse_args()
    if not (0 < args.host_port <= 65535 and 0 < args.first_port <= 65533
            and args.host_port not in range(args.first_port, args.first_port + 3)):
        parser.error("Choose distinct valid host and relay ports")
    if not all(math.isfinite(v) and v >= 0 for v in (args.blackout_at, args.blackout_for, args.seconds)):
        parser.error("Durations must be finite and nonnegative")
    try:
        asyncio.run(run(args))
    except KeyboardInterrupt:
        pass
