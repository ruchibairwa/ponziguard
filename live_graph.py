
from web3 import Web3
import json
import networkx as nx
import matplotlib.pyplot as plt

# Connect to Ganache
w3 = Web3(Web3.HTTPProvider("http://127.0.0.1:8545"))

if not w3.is_connected():
    raise Exception("Ganache connection failed!")

# Contract address
contract_address = Web3.to_checksum_address(
    open("build/deployed_address.txt").read().strip()
)

# Load ABI
with open("build/InvestmentContract.abi") as f:
    abi = json.load(f)

contract = w3.eth.contract(
    address=contract_address,
    abi=abi
)

# Create directed graph
G = nx.DiGraph()

G.add_node("Contract", type="contract")

total_eth = 0
transaction_count = 0
investors = set()

# Scan blockchain
latest_block = w3.eth.block_number

for block_number in range(latest_block + 1):

    block = w3.eth.get_block(
        block_number,
        full_transactions=True
    )

    for tx in block.transactions:

        if tx.to is None:
            continue

        if tx.to.lower() != contract_address.lower():
            continue

        try:
            function, params = contract.decode_function_input(tx["input"])

            if function.fn_name != "invest":
                continue

            investor = tx["from"]
            amount = w3.from_wei(tx["value"], "ether")

            investors.add(investor)
            total_eth += float(amount)
            transaction_count += 1

            tx_node = f"Transaction_{transaction_count}"
            investor_node = f"Investor_{investor[:8]}"

            G.add_node(investor_node, type="investor")
            G.add_node(tx_node, type="transaction")

            G.add_edge(investor_node, tx_node, label=f"{amount} ETH")
            G.add_edge(tx_node, "Contract", label="calls invest()")

        except Exception:
            continue

# Add current investment balances
for investor in investors:

    balance = contract.functions.getInvestment(investor).call()
    balance_eth = w3.from_wei(balance, "ether")

    balance_node = f"Balance_{investor[:8]}"

    G.add_node(balance_node, type="balance")

    G.add_edge(
        "Contract",
        balance_node,
        label=f"{balance_eth} ETH"
    )

# Print graph information
print("\n===== TRANSACTION GRAPH ANALYSIS =====")
print("Transactions detected:", transaction_count)
print("Total ETH invested:", total_eth)
print("Graph nodes:", G.number_of_nodes())
print("Graph edges:", G.number_of_edges())

# Draw graph
plt.figure(figsize=(14, 9))
pos = nx.spring_layout(G, seed=42)

colors = []

for node in G.nodes():
    node_type = G.nodes[node]["type"]

    if node_type == "investor":
        colors.append("skyblue")
    elif node_type == "transaction":
        colors.append("lightgreen")
    elif node_type == "contract":
        colors.append("orange")
    else:
        colors.append("plum")

nx.draw(
    G,
    pos,
    with_labels=True,
    node_color=colors,
    node_size=2200,
    font_size=7,
    arrows=True
)

edge_labels = nx.get_edge_attributes(G, "label")

nx.draw_networkx_edge_labels(
    G,
    pos,
    edge_labels=edge_labels,
    font_size=7
)

plt.title("PonziGuard - Transaction Graph")
plt.axis("off")
plt.tight_layout()

plt.savefig("results/live_graph.png", dpi=300)
print("Graph saved: results/live_graph.png")

plt.show()
