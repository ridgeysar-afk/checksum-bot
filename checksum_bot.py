#!/usr/bin/env python3
"""
Checksum Audit Bot — Page 42 Protocol
Usage: python checksum_bot.py "Your claim here"
"""

import sys, json, difflib, datetime, hashlib

# --- Rule Store (Page 42 mini set) ---
RULES = [
    {"id": "R1", "text": "Apply dilation universally—clocks, rulers, energy, momentum."},
    {"id": "R2", "text": "Leakage makes causality, confinement makes memory."},
    {"id": "R3", "text": "Causality–memory balance constrains wavefunction accretion models."}
]

def norm(s):
    return "".join(ch.lower() if ch.isalnum() or ch.isspace() else " " for ch in s).strip()

def best_match_score(claim, rule_texts):
    scores = [difflib.SequenceMatcher(None, claim, r).ratio() for r in rule_texts]
    best = max(scores) if scores else 0.0
    idx = scores.index(best) if scores else -1
    return best, idx

def contradiction_check(claim, rules):
    neg_words = ["only", "not", "never", "no", "cannot", "can't"]
    claim_l = claim.lower()
    if any(w in claim_l for w in neg_words):
        for r in rules:
            for tok in ["clocks", "rulers", "dilation", "time"]:
                if tok in r["text"].lower() and tok in claim_l:
                    return True, r["id"]
    return False, None

def entropy_score(similarity):
    return 1.0 - similarity

def checksum_audit(claim):
    tstamp = datetime.datetime.now(datetime.timezone.utc).astimezone().isoformat()
    c_norm = norm(claim)
    rule_texts = [norm(r["text"]) for r in RULES]
    best_sim, best_idx = best_match_score(c_norm, rule_texts)
    contrad, contrad_rule = contradiction_check(claim, RULES)

    if contrad:
        verdict = "❌ Out of Context (Contradiction)"
        supporting = contrad_rule
    else:
        if best_sim >= 0.80:
            verdict = "✅ Supported"
            supporting = RULES[best_idx]["id"]
        elif best_sim >= 0.40:
            verdict = "❌ Incomplete"
            supporting = RULES[best_idx]["id"]
        else:
            verdict = "❌ Out of Context"
            supporting = RULES[best_idx]["id"] if best_idx >= 0 else "—"

    ent = round(entropy_score(best_sim), 2)
    confidence = round(min(1.0, best_sim + 0.1), 2)
    h = hashlib.sha256((claim + tstamp).encode()).hexdigest()[:10]

    return {
        "claim": claim,
        "verdict": verdict,
        "supporting_rule": supporting,
        "entropy": ent,
        "confidence": confidence,
        "timestamp": tstamp,
        "proof_hash": h
    }

def pretty_print(card):
    print("---")
    print("🔍 Einstein Says No — Protocol Audit Thread")
    print("Claim:", card["claim"])
    print("Checksum Verdict:", card["verdict"])
    print("Supporting Rule:", card["supporting_rule"])
    print(f"Entropy score: {card['entropy']}  Confidence: {card['confidence']}")
    print("Timestamp:", card["timestamp"])
    print("#EinsteinSaysNo  proof:", card["proof_hash"])
    print("---\n")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python checksum_bot.py \"Your claim here\"")
        sys.exit(1)
    claim = " ".join(sys.argv[1:])
    card = checksum_audit(claim)
    pretty_print(card)
