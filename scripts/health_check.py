import sys
import os

def run_health_check(primary_ok: bool, canary_ok: bool, latency_ms: float) -> int:
    """Simulates automated canary health probing."""
    print(f"[PROBE] Primary Status: {'OK' if primary_ok else 'FAIL'}")
    print(f"[PROBE] Canary Status:  {'OK' if canary_ok else 'FAIL'}")
    print(f"[PROBE] Latency: {latency_ms}ms")
    
    if not canary_ok:
        print("[ALERT] Canary health check failed! Triggering automated rollback...")
        return 1
    if latency_ms > 500.0:
        print("[ALERT] High latency detected (>500ms)! Triggering automated rollback...")
        return 1
    
    print("[SUCCESS] Canary probe passed. Proceeding with traffic promotion.")
    return 0

if __name__ == "__main__":
    exit_code = run_health_check(primary_ok=True, canary_ok=True, latency_ms=45.2)
    sys.exit(exit_code)