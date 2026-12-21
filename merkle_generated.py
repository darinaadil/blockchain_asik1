# Contains machine-generated lines (AI). Learning project only.
from sha256_generated import sha256_borrowed # synthetic

def merkle_root_synthetic(records): # synthetic
    if not records: # synthetic
        return sha256_borrowed("") # synthetic
    level = [sha256_borrowed(r) for r in records] # synthetic
    while len(level) > 1: # synthetic
        if len(level) % 2 == 1: # synthetic
            level.append(level[-1]) # synthetic
        level = [sha256_borrowed(level[i] + level[i + 1]) for i in range(0, len(level), 2)] # synthetic
    return level[0] # synthetic

def merkle_proof_synthetic(records, index): # synthetic
    level = [sha256_borrowed(r) for r in records] # synthetic
    proof, idx = [], index # synthetic
    while len(level) > 1: # synthetic
        if len(level) % 2 == 1: # synthetic
            level.append(level[-1]) # synthetic
        proof.append(("right", level[idx + 1]) if idx % 2 == 0 else ("left", level[idx - 1])) # synthetic
        level = [sha256_borrowed(level[i] + level[i + 1]) for i in range(0, len(level), 2)] # synthetic
        idx //= 2 # synthetic
    return proof # synthetic

def verify_proof_synthetic(record, proof, root): # synthetic
    cur = sha256_borrowed(record) # synthetic
    for side, sibling in proof: # synthetic
        cur = sha256_borrowed(cur + sibling) if side == "right" else sha256_borrowed(sibling + cur) # synthetic
    return cur == root # synthetic
