import csv
import socket
import dpkt

from pathlib import Path
from datetime import datetime, timezone
from collections import defaultdict

WINDOW_SECONDS = 5
TARGET_IP = "192.168.137.41"

BASE_DIR = Path("data/public/ciciot2023")
RAW_DIR = BASE_DIR / "raw"
OUTPUT_DIR = BASE_DIR / "processed"

FILES = {
    "BenignTraffic.pcap": "benign",
    "Recon-OSScan.pcap": "os_scan",
    "Recon-PortScan.pcap": "port_scan"
}

FIELDS = [
    "window_start_utc",
    "session_id",
    "packet_count",
    "total_bytes",
    "avg_packet_size",
    "unique_dst_ports",
    "label",
    "scenario",
    "source_file",
    "target_ip",
    "segment_id"
]


def extract_features(filename, scenario):
    path = RAW_DIR / filename
    windows = defaultdict(
        lambda: {
            "packets": 0,
            "bytes": 0,
            "ports": set()
        }
    )

    capture_windows = set()
    skipped = 0

    print(f"\nProcessing: {filename}", flush=True)

    with path.open("rb") as f:
        reader = dpkt.pcap.Reader(f)

        if reader.datalink() != 1:
            raise ValueError("Unsupported link type")

        for timestamp, packet in reader:
            window = int(float(timestamp) // WINDOW_SECONDS)
            capture_windows.add(window)

            try:
                eth = dpkt.ethernet.Ethernet(packet)
                ip = eth.data

                if not isinstance(ip, dpkt.ip.IP):
                    continue

                src = socket.inet_ntoa(ip.src)
                dst = socket.inet_ntoa(ip.dst)

                if TARGET_IP not in (src, dst):
                    continue

                transport = ip.data

                if isinstance(transport, dpkt.tcp.TCP):
                    if 22 in (transport.sport, transport.dport):
                        continue

                if ip.len < ip.hl * 4:
                    skipped += 1
                    continue

                stats = windows[window]
                stats["packets"] += 1
                stats["bytes"] += ip.len

                if isinstance(
                    transport,
                    (dpkt.tcp.TCP, dpkt.udp.UDP)
                ):
                    stats["ports"].add(transport.dport)

            except (dpkt.UnpackError, ValueError):
                skipped += 1

    segment = 0
    previous = None
    rows = []

    for window in sorted(capture_windows):
        if previous is None or window > previous + 1:
            segment += 1

        previous = window

        if window not in windows:
            continue

        stats = windows[window]

        rows.append({
            "window_start_utc": datetime.fromtimestamp(
                window * WINDOW_SECONDS,
                timezone.utc
            ).isoformat(),
            "session_id": path.stem,
            "packet_count": stats["packets"],
            "total_bytes": stats["bytes"],
            "avg_packet_size": round(
                stats["bytes"] / stats["packets"], 4
            ),
            "unique_dst_ports": len(stats["ports"]),
            "label": (
                "normal" if scenario == "benign"
                else "unverified"
            ),
            "scenario": scenario,
            "source_file": filename,
            "target_ip": TARGET_IP,
            "segment_id": f"{path.stem}-{segment:03d}"
        })

    print("Extracted windows:", len(rows))
    print("Capture segments:", segment)
    print("Skipped malformed packets:", skipped)

    return rows


def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    output = OUTPUT_DIR / "network_features_public.csv"

    if output.exists():
        raise FileExistsError(
            f"Output already exists: {output}"
        )

    all_rows = []

    for filename, scenario in FILES.items():
        all_rows.extend(
            extract_features(filename, scenario)
        )

    with output.open(
        "x", newline="", encoding="utf-8"
    ) as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(all_rows)

    print("\nExtraction completed.")
    print("Total rows:", len(all_rows))
    print("Output:", output)


if __name__ == "__main__":
    main()
