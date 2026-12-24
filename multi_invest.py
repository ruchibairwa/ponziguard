
from web3 import Web3
import json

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

# Connect to contract
contract = w3.eth.contract(
    address=contract_address,
    abi=abi
)

# Multiple investors
accounts = w3.eth.accounts

investments = [
    (accounts[1], 0.5),
    (accounts[2], 1.0),
    (accounts[3], 1.5)
]

print("\n===== MULTIPLE INVESTOR SIMULATION =====")

for investor, amount in investments:

    tx = contract.functions.invest().transact({
        "from": investor,
        "value": w3.to_wei(amount, "ether")
    })

    receipt = w3.eth.wait_for_transaction_receipt(tx)

    if receipt.status != 1:
        raise Exception("Investment failed!")

    recorded = contract.functions.getInvestment(investor).call()

    print("\nInvestor:", investor)
    print("Amount sent:", amount, "ETH")
    print("Recorded investment:", w3.from_wei(recorded, "ether"), "ETH")
    print("Transaction hash:", tx.hex())
    print("Block number:", receipt.blockNumber)

print("\nAll investments completed!")
