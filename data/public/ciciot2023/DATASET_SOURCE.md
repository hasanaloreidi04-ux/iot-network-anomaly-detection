# CICIoT2023 Dataset

## Source
Canadian Institute for Cybersecurity (CIC)
University of New Brunswick (UNB)

https://www.unb.ca/cic/datasets/iotdataset-2023.html

## Reference
Neto et al. (2023).
CICIoT2023: A Real-Time Dataset and Benchmark
for Large-Scale Attacks in IoT Environment.
Sensors, 23(13), 5941.

https://doi.org/10.3390/s23135941

## Usage Policy
Dataset use and redistribution require citation
of the dataset and the associated research paper.

https://www.unb.ca/cic/datasets/index.html

## Selected Files
- BenignTraffic.pcap
- Recon-PortScan.pcap

## Project Usage
- Offline network traffic analysis.
- Five-second feature extraction.
- Machine learning research.
- Raspberry Pi feature compatibility testing.

## Limitations
- Initial sample only.
- Capture independence is not yet verified.
- Feature compatibility is not yet verified.
- Public data does not replace required local data.
- No live attacks will be performed.

## Storage
Raw PCAP files are excluded from Git.
File sizes and SHA256 hashes are recorded in
dataset_manifest.csv.

## Phase 2 - Feature Extraction Results

Additional source file:
- Recon-OSScan.pcap

Extraction script:
- extract_pcap_features.py

Python dependency:
- dpkt==1.9.8

Processed dataset:
- processed/network_features_public.csv

Extraction configuration:
- Window duration: 5 seconds
- Target IP: 192.168.137.41
- IPv4 traffic only
- TCP port 22 excluded
- Active target windows only

Extracted features:
- packet_count
- total_bytes
- avg_packet_size
- unique_dst_ports

Results:
- Benign: 5631 windows
- OSScan: 1674 windows
- PortScan: 1515 windows
- Total: 8820 windows

Data quality:
- Missing values: 0
- Duplicate rows: 0
- Duplicate windows: 0
- Negative feature values: 0
- Invalid feature relationships: 0

Label status:
- Normal: 5631
- Unverified: 3189

Remaining limitations:
- Attack labels are not verified at window level.
- Only three source recordings are available.
- Five-fold independent cross-validation is not yet supported.
- Target device identity and attack involvement are unverified.
- Quiet windows are excluded from public features.
- Raspberry Pi feature compatibility remains unverified.
- Required local data collection remains pending.

Redistribution policy:
UNB permits dataset redistribution with attribution
to the dataset and associated research paper.
https://www.unb.ca/cic/datasets/index.html

