import hashlib
import os

def calculate_sha256(file_path):
    sha256 = hashlib.sha256()

    with open(file_path, "rb") as f:
        while chunk := f.read(4096):
            sha256.update(chunk)

    return sha256.hexdigest()

pcap_files = [
    "evidence/PCAP01_22040700018.pcap",
    "evidence/PCAP02_220407000018.pcap",
    "evidence/PCAP03_22040700018.pcap",
    "evidence/PCAP04_22040700018.pcap",
    "evidence/PCAP05_22040700018.pcap"
]

for file in pcap_files:
    if os.path.exists(file):
        print(f"File : {file}")
        print(f"SHA-256 : {calculate_sha256(file)}")
        print("-" * 50)
