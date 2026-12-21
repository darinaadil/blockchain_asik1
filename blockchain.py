# Contains machine-generated lines (AI). Learning project only.
import json, os, time # suggested
from sha256_generated import sha256_borrowed # suggested
from merkle_generated import merkle_root_synthetic, merkle_proof_synthetic, verify_proof_synthetic # synthetic

CHAIN_FILE_suggested = "chain.json" # suggested

def calc_block_hash_suggested(header): # suggested
    raw = f"{header['index']}|{header['timestamp']}|{header['prev_hash']}|{header['merkle_root']}|{header['miner']}|{header['nonce']}" # suggested
    return sha256_borrowed(raw) # suggested

def make_genesis_suggested(): # suggested
    records = ["Genesis block - assisted by Gemini"] # suggested
    header = {"index": 0, "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"), "prev_hash": "0" * 64, "merkle_root": merkle_root_synthetic(records), "miner": "genesis", "nonce": 0} # suggested
    return {"header": header, "records": records, "hash": calc_block_hash_suggested(header)} # suggested

def load_chain_suggested(): # suggested
    if not os.path.exists(CHAIN_FILE_suggested): # suggested
        data = {"blocks": [make_genesis_suggested()], "pending": []} # suggested
        save_chain_suggested(data) # suggested
        return data # suggested
    with open(CHAIN_FILE_suggested, "r", encoding="utf-8") as f: # suggested
        return json.load(f) # suggested

def save_chain_suggested(data): # suggested
    with open(CHAIN_FILE_suggested, "w", encoding="utf-8") as f: # suggested
        json.dump(data, f, indent=2, ensure_ascii=False) # suggested

def gen_mine_block(miner): # generated
    data = load_chain_suggested() # generated
    prev = data["blocks"][-1] # generated
    records = [f"reward (generated) -> {miner}: 50"] + data["pending"] # generated
    root = merkle_root_synthetic(records) # generated
    nonce = 0 # generated
    while True: # generated
        header = {"index": prev["header"]["index"] + 1, "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"), "prev_hash": prev["hash"], "merkle_root": root, "miner": miner, "nonce": nonce} # generated
        h = calc_block_hash_suggested(header) # generated
        if h.startswith("00"): # generated
            break # generated
        nonce += 1 # generated
    data["blocks"].append({"header": header, "records": records, "hash": h}) # generated
    data["pending"] = [] # generated
    save_chain_suggested(data) # generated
    print(f"Mined block #{header['index']} | records: {len(records)} | nonce: {nonce} | hash: {h}") # generated

def check_chain_neural(): # neural
    data = load_chain_suggested() # neural
    blocks = data["blocks"] # neural
    for i, b in enumerate(blocks): # neural
        hdr = b["header"] # neural
        if hdr["index"] != i or (i > 0 and hdr["prev_hash"] != blocks[i - 1]["hash"]): # neural
            print(f"Block {i}: wrong chain link (neural)"); return # neural
        if merkle_root_synthetic(b["records"]) != hdr["merkle_root"]: # neural
            print(f"Block {i}: wrong Merkle root (neural)"); return # neural
        if calc_block_hash_suggested(hdr) != b["hash"]: # neural
            print(f"Block {i}: wrong block hash (neural)"); return # neural
        if i > 0 and not b["hash"].startswith("00"): # neural
            print(f"Block {i}: proof of work missing (neural)"); return # neural
    print("Blockchain is valid (neural)") # neural

def auto_menu(): # auto
    miner = input("Miner name: ").strip() or "Miner1_artificial" # auto
    while True: # auto
        data = load_chain_suggested() # auto
        print(f"\n=== My Blockchain ===\ninterface: automatic\nMiner: {miner} | file: {CHAIN_FILE_suggested} | blocks: {len(data['blocks'])}") # auto
        print("1. Add a record\n2. Show waiting records\n3. Mine\n4. Verify\n5. Show blocks\n6. Check Merkle proof\n0. Exit") # auto
        c = input("Choose: ").strip() # auto
        if c == "1": # auto
            data = load_chain_suggested(); data["pending"].append(input("Record: ").strip()); save_chain_suggested(data) # auto
        elif c == "2": # auto
            print("Pending:", load_chain_suggested()["pending"]) # auto
        elif c == "3": # auto
            gen_mine_block(miner) # auto
        elif c == "4": # auto
            check_chain_neural() # auto
        elif c == "5": # auto
            for b in load_chain_suggested()["blocks"]: print(json.dumps(b, indent=2, ensure_ascii=False)) # auto
        elif c == "6": # auto
            data = load_chain_suggested(); bi = int(input("Block: ")); ri = int(input("Record: ")) # auto
            b = data["blocks"][bi]; proof = merkle_proof_synthetic(b["records"], ri) # auto
            print("Valid:", verify_proof_synthetic(b["records"][ri], proof, b["header"]["merkle_root"])) # auto
        elif c == "0": # auto
            break # auto

if __name__ == "__main__": # auto
    auto_menu() # auto
