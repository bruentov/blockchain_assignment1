# Blockchain Technologies 1: Assignment 1

## Files

- `hash_lib.py` 
- `merkle.py` 
- `blockchain.py` 
- `main.py` 
- `tests.py` 

## Hash algorithm

Custom SHA-256 implemented from scratch without cryptographic libraries.

## How to run
Run two clients in separate terminals sharing `chain.json`:
```bash
python main.py Miner1 chain.json
python main.py Miner2 chain.json