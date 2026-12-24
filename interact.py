
from web3 import Web3
import json

# Connect to Ganache
w3 = Web3(Web3.HTTPProvider("http://127.0.0.1:8545"))

if not w3.is_connected():
    raise Exception("Ganache connection failed!")

print("Connected to Ganache!")

# Investor account
account = w3.eth.accounts[0]

# Latest deployed contract address
contract_address = Web3.to_checksum_address(
    open("build/deployed_address.txt").read().strip()
)

# Load ABI
with open("build/InvestmentContract.abi") as f:
    abi = json.load(f)

# Check contract deployment
code = w3.eth.get_code(contract_address)

if len(code) == 0:
    raise Exception("No contract found! Check Ganache and deployment.")

# Connect to contract
contract = w3.eth.contract(
    address=contract_address,
    abi=abi
)

print("Contract:", contract_address)
print("Investor:", account)

# Invest 1 ETH
tx = contract.functions.invest().transact({
    "from": account,
    "value": w3.to_wei(1, "ether")
})

# Wait for transaction
receipt = w3.eth.wait_for_transaction_receipt(tx)

if receipt.status != 1:
    raise Exception("Investment transaction failed!")

print("\nInvestment successful!")
print("Transaction hash:", tx.hex())
print("Block number:", receipt.blockNumber)

# Read investment
amount = contract.functions.getInvestment(account).call()

print("Investment recorded:", w3.from_wei(amount, "ether"), "ETH")
print(
    "Contract balance:",
    w3.from_wei(w3.eth.get_balance(contract_address), "ether"),
    "ETH"
)
