# Debug helper — env_sync_check triage
# Added during failure investigation for issue #1
# Branch: feat/vse-boundary-conditions

import os
import json
import logging

logger = logging.getLogger(__name__)

ENV_SNAPSHOT_KEYS = [
    "VSE_SERVICE_HOST",
    "VSE_CONTRACT_ENDPOINT",
    "VSE_HANDSHAKE_CERT",
    "VSE_ENV_VERSION",
    "CI",
    "CI_RUNNER_ID",
    "PIPELINE_NAME",
]


def capture_env_snapshot(label: str) -> dict:
    """
    Captures a snapshot of relevant environment variables for debugging.
    Call before and after sync to compare state.
    """
    snapshot = {k: os.environ.get(k, "<NOT SET>") for k in ENV_SNAPSHOT_KEYS}
    logger.debug(f"[env_snapshot:{label}] {json.dumps(snapshot, indent=2)}")
    return snapshot


def diff_snapshots(before: dict, after: dict) -> list:
    """
    Returns a list of keys whose values changed between snapshots.
    """
    diffs = []
    for k in set(before) | set(after):
        if before.get(k) != after.get(k):
            diffs.append({"key": k, "before": before.get(k), "after": after.get(k)})
    if diffs:
        logger.warning(f"[env_snapshot:diff] State changed for {len(diffs)} key(s): {diffs}")
    else:
        logger.info("[env_snapshot:diff] No state changes detected")
    return diffs
