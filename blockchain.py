import json
import os
import time
from hash_lib import sha256
from merkle import merkle_root

def calc_block_hash(header):
    header_text = (
        f"{header['index']}|{header['timestamp']}|{header['prev_hash']}|"
        f"{header['merkle_root']}|{header['miner']}|{header['nonce']}"
    )
    return sha256(header_text)

def create_genesis():
    records = ["Genesis block - Assignment 1 made by Alizhan Rashid"]
    header = {
        "index": 0,
        "timestamp": int(time.time()),
        "prev_hash": "0" * 64,
        "merkle_root": merkle_root(records),
        "miner": "system",
        "nonce": 0,
    }
    return {
        "header": header,
        "hash": calc_block_hash(header),
        "records": records,
    }

def load_chain(filename):
    if not os.path.exists(filename):
        data = {"blocks": [create_genesis()], "pending": []}
        save_chain(filename, data)
        return data
    with open(filename, "r", encoding="utf-8") as f:
        return json.load(f)

def save_chain(filename, data):
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

def gen_mine_block(filename, miner_name):
    data = load_chain(filename)
    reward = f"reward (generated) -> {miner_name}: 50"
    records = [reward] + data["pending"]
    prev_block = data["blocks"][-1]
    header = {
        "index": prev_block["header"]["index"] + 1,
        "timestamp": int(time.time()),
        "prev_hash": prev_block["hash"],
        "merkle_root": merkle_root(records),
        "miner": miner_name,
        "nonce": 0,
    }
    while True:
        block_hash = calc_block_hash(header)
        if block_hash.startswith("00"):
            break
        header["nonce"] += 1
    new_block = {"header": header, "hash": block_hash, "records": records}
    data["blocks"].append(new_block)
    data["pending"] = []
    save_chain(filename, data)
    return new_block

def check_chain(filename):
    data = load_chain(filename)
    blocks = data["blocks"]
    if len(blocks) == 0:
        return False, "Empty blockchain"
    for i in range(len(blocks)):
        block = blocks[i]
        header = block["header"]
        records = block["records"]
        if header["index"] != i:
            return False, f"Block {i}: wrong index"
        if i > 0 and header["prev_hash"] != blocks[i - 1]["hash"]:
            return False, f"Block {i}: wrong previous hash"
        if merkle_root(records) != header["merkle_root"]:
            return False, f"Block {i}: wrong Merkle root"
        if calc_block_hash(header) != block["hash"]:
            return False, f"Block {i}: wrong block hash"
        if i > 0 and not block["hash"].startswith("00"):
            return False, f"Block {i}: hash does not start with 00"
    return True, "Blockchain is valid"