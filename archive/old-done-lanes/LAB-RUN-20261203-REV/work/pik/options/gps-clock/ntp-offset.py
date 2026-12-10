#!/usr/bin/env python3
"""ntp-offset.py — standalone NTP offset measurement (instrument side).

One 48-byte NTP query against the master (default: the LAN master at
MASTER, else $NTP_SERVER), returns the instrument's offset in ms.
Portable: stdlib only, works on any seat with UDP. No dongle needed —
the dongle lives on the master; the instrument only needs the master.

Usage: MASTER=192.168.1.179 python3 ntp-offset.py  ->  OFFSET <ms> [VERDICT]
"""
import os, socket, struct, time

MASTER = os.environ.get("MASTER", os.environ.get("NTP_SERVER", "192.168.1.179"))
PORT = 123
TIMEOUT = 3.0

def ntp_request(host, port, timeout):
    # NTP v4 client packet: LI=0 VN=4 Mode=3, then zeros
    pkt = b"\x1b" + b"\x00" * 47
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    s.settimeout(timeout)
    t1 = time.time()
    s.sendto(pkt, (host, port))
    data, _ = s.recvfrom(1024)
    t4 = time.time()
    s.close()
    if len(data) < 48:
        raise ValueError("short NTP reply")
    # server transmit timestamp (seconds since 1900) at bytes 40..47
    tx = struct.unpack("!Q", data[40:48])[0]
    tx_s = (tx >> 32) + (tx & 0xFFFFFFFF) / 2**32 - 2_208_988_800.0  # to unix
    t2t3 = tx_s  # server's transmit = t3 (its send time, second resolution)
    # round = (t4 - t1); offset = t3 - ((t1 + t4)/2)  (second-resolution server stamp)
    local_mid = (t1 + t4) / 2.0
    offset = t2t3 - local_mid
    return offset, (t4 - t1)

try:
    off, rtt = ntp_request(MASTER, PORT, TIMEOUT)
    off_ms = off * 1000.0
    verdict = "CLOCK-VERIFIED" if abs(off_ms) < 100.0 else "CLOCK-DRIFT"
    print(f"OFFSET {off_ms:.2f} ms  RTT {rtt*1000:.1f} ms  VERDICT={verdict}  master={MASTER}")
except Exception as e:
    print(f"OFFSET n/a  VERDICT=CLOCK-UNVERIFIED  master={MASTER}  err={e}")
    raise SystemExit(1)
