
from web3 import Web3
import json
import networkx as nx
import csv
import statistics
import os

RPC_URL = "http://127.0.0.1:8545"

CONTRACT_ADDRESS = Web3.to_checksum_address(
    open("build/deployed_address.txt").read().strip()
)

w3 = Web3(Web3.HTTPProvider(RPC_URL))

if not w3.is_connected():
    raise Exception("Ganache is not running!")

with open("build/InvestmentContract.abi") as f:
    abi = json.load(f)

contract = w3.eth.contract(
    address=CONTRACT_ADDRESS,
    abi=abi
)

if len(w3.eth.get_code(CONTRACT_ADDRESS)) == 0:
    raise Exception("Contract not found. Check contract address!")

G = nx.DiGraph()
G.add_node("Contract", type="contract")

amounts = []
investors = set()
transaction_count = 0

latest_block = w3.eth.block_number

print("Scanning blockchain...")

for block_number in range(latest_block + 1):
    block = w3.eth.get_block(
        block_number,
        full_transactions=True
    )

    for tx in block.transactions:

        if tx.to is None:
            continue

        if tx.to.lower() != CONTRACT_ADDRESS.lower():
            continue

        try:
            function, params = contract.decode_function_input(
                tx["input"]
            )

            if function.fn_name != "invest":
                continue

            investor = tx["from"]
            amount = float(w3.from_wei(tx["value"], "ether"))

            investors.add(investor)
            amounts.append(amount)
            transaction_count += 1

            investor_node = "Investor_" + investor.lower()
            tx_node = f"Transaction_{transaction_count}"

            G.add_node(investor_node, type="investor")
            G.add_node(tx_node, type="transaction")

            G.add_edge(investor_node, tx_node)
            G.add_edge(tx_node, "Contract")

        except Exception:
            continue

# Calculate graph-level features
investor_count = len(investors)
node_count = G.number_of_nodes()
edge_count = G.number_of_edges()

total_eth = sum(amounts)
average_eth = statistics.mean(amounts) if amounts else 0
max_eth = max(amounts) if amounts else 0
min_eth = min(amounts) if amounts else 0

degrees = [degree for _, degree in G.degree()]

average_degree = statistics.mean(degrees) if degrees else 0
maximum_degree = max(degrees) if degrees else 0

density = nx.density(G)

features = {
    "contract_address": CONTRACT_ADDRESS,
    "investor_count": investor_count,
    "transaction_count": transaction_count,
    "node_count": node_count,
    "edge_count": edge_count,
    "total_eth": total_eth,
    "average_eth": average_eth,
    "maximum_eth": max_eth,
    "minimum_eth": min_eth,
    "average_degree": average_degree,
    "maximum_degree": maximum_degree,
    "graph_density": density
}

os.makedirs("results", exist_ok=True)

file_path = "results/graph_features.csv"

with open(file_path, "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=features.keys())
    writer.writeheader()
    writer.writerow(features)

nx.write_graphml(G, "results/contract_graph.graphml")

print("\n===== GRAPH FEATURE EXTRACTION =====")

for key, value in features.items():
    print(f"{key}: {value}")

print("\nFeature extraction successful!")
print("CSV saved:", file_path)
print("Graph saved: results/contract_graph.graphml")
