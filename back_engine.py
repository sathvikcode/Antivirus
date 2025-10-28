# back_engine.py
import os
import hashlib

# ✅ Demo virus signatures (can be expanded)
VIRUS_SIGNATURES = [
    "malware_signature",
    "virus_payload",
    "trojan_code",
    "infected_sample"
]

def get_file_hash(file_path):
    """Return MD5 hash of file content."""
    try:
        with open(file_path, "rb") as f:
            file_hash = hashlib.md5(f.read()).hexdigest()
        return file_hash
    except Exception:
        return None

def scan_file(file_path):
    """Scan a single file for suspicious content."""
    try:
        with open(file_path, 'r', errors='ignore') as f:
            content = f.read().lower()
            for signature in VIRUS_SIGNATURES:
                if signature in content:
                    return {
                        "file": os.path.basename(file_path),
                        "status": "infected",
                        "detail": f"Found signature: {signature}"
                    }
        return {
            "file": os.path.basename(file_path),
            "status": "clean",
            "detail": "No threat detected"
        }
    except Exception as e:
        return {
            "file": os.path.basename(file_path),
            "status": "error",
            "detail": str(e)
        }

def scan_folder(folder_path):
    """Scan all files in a folder recursively."""
    results = []
    for root, _, files in os.walk(folder_path):
        for file in files:
            path = os.path.join(root, file)
            result = scan_file(path)
            results.append(result)
    return results
