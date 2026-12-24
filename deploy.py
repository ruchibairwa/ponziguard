from web3 import Web3
import json

# Connect to Ganache
w3 = Web3(Web3.HTTPProvider("http://127.0.0.1:8545"))

print("Connected:", w3.is_connected())

# Ganache account
account = w3.eth.accounts[0]
print("Account:", account)

# Load ABI and bytecode
with open("build/InvestmentContract.abi") as f:
    abi = json.load(f)

with open("build/InvestmentContract.bin") as f:
    bytecode = f.read()

# Create contract
Contract = w3.eth.contract(
    abi=abi,
    bytecode=bytecode
)

# Deploy
tx_hash = Contract.constructor().transact({
    "from": account
})

# Wait for deployment
receipt = w3.eth.wait_for_transaction_receipt(tx_hash)

print("Contract deployed!")
print("Contract address:", receipt.contractAddress)
print("Transaction hash:", tx_hash.hex())

# Save the address so the other scripts can use it
with open("build/deployed_address.txt", "w") as f:
    f.write(receipt.contractAddress)
