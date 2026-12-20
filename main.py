import sys
from blockchain import (
    load_chain,
    save_chain,
    gen_mine_block,
    check_chain,
)
from merkle import merkle_proof, verify_merkle_proof

def print_menu(miner_name, filename, blocks_count):
    print("\n=== My Blockchain ===")
    print("interface: automatic")
    print("author: Alizhan Rashid")
    print(f"Miner: {miner_name} | file: {filename} | blocks: {blocks_count}")
    print("1. Add a record")
    print("2. Show waiting records")
    print("3. Mine")
    print("4. Verify")
    print("5. Show blocks and block details")
    print("6. Check a record with a Merkle proof")
    print("0. Exit")

def main():
    if len(sys.argv) >= 2:
        miner_name = sys.argv[1]
    else:
        miner_name = input("Enter miner name: ").strip() or "Miner1_artificial"
    filename = sys.argv[2] if len(sys.argv) >= 3 else "chain.json"

    while True:
        data = load_chain(filename)
        print_menu(miner_name, filename, len(data["blocks"]))
        choice = input("Choose: ").strip()

        if choice == "1":
            rec = input("Enter record (e.g. Alice -> Bob: 30): ").strip()
            if rec:
                data = load_chain(filename)
                data["pending"].append(rec)
                save_chain(filename, data)
                print("Record added.")

        elif choice == "2":
            data = load_chain(filename)
            print("Waiting records:", data["pending"])

        elif choice == "3":
            block = gen_mine_block(filename, miner_name)
            print(f"Mined Block #{block['header']['index']}")
            print(f"Records count: {len(block['records'])}")
            print(f"Merkle root: {block['header']['merkle_root']}")
            print(f"Nonce found: {block['header']['nonce']}")
            print(f"Block hash: {block['hash']}")

        elif choice == "4":
            ok, msg = check_chain(filename)
            print(msg)

        elif choice == "5":
            data = load_chain(filename)
            for b in data["blocks"]:
                h = b["header"]
                print(f"\nBlock #{h['index']} | Miner: {h['miner']} | Nonce: {h['nonce']}")
                print(f"Prev:   {h['prev_hash']}")
                print(f"Merkle: {h['merkle_root']}")
                print(f"Hash:   {b['hash']}")
                print(f"Records: {b['records']}")

        elif choice == "6":
            data = load_chain(filename)
            try:
                b_idx = int(input("Block number: ").strip())
                records = data["blocks"][b_idx]["records"]
                for idx, r in enumerate(records):
                    print(f"  [{idx}] {r}")
                r_idx = int(input("Record index: ").strip())
                root = data["blocks"][b_idx]["header"]["merkle_root"]
                proof = merkle_proof(records, r_idx)
                valid = verify_merkle_proof(records[r_idx], proof, root)
                print(f"Proof steps: {len(proof)}")
                for step in proof:
                    print(f"  {step}")
                print("Valid proof!" if valid else "Invalid proof!")
            except (ValueError, IndexError):
                print("Invalid block or record index.")

        elif choice == "0":
            break

        else:
            print("Unknown option.")

if __name__ == "__main__":
    main()