
from web3 import Web3
import json

# Connect to Ganache
w3 = Web3(Web3.HTTPProvider("http://127.0.0.1:8545"))

if not w3.is_connected():
    raise Exception("Ganache connection failed!")

# Investor account
account = w3.eth.accounts[0]

# Latest deployed contract address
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

# Read investment
investment = contract.functions.getInvestment(account).call()

# Contract balance
balance = w3.eth.get_balance(contract_address)

# Latest block
latest_block = w3.eth.get_block("latest")

print("\n========== PONZIGUARD RUNTIME DATA ==========")

print("\nBlockchain:", "Ganache")
print("Contract Address:", contract_address)
print("Investor Address:", account)

print("\n========== INVESTMENT DETAILS ==========")

print("Investment:", w3.from_wei(investment, "ether"), "ETH")
print("Contract Balance:", w3.from_wei(balance, "ether"), "ETH")

print("\n========== BLOCK DETAILS ==========")

print("Latest Block:", latest_block.number)
print("Block Hash:", latest_block.hash.hex())
print("Transactions in Latest Block:", len(latest_block.transactions))

print("\n========== RUNTIME BEHAVIOUR ==========")

print("Function Executed: invest()")
print("Value Transferred:", w3.from_wei(investment, "ether"), "ETH")
print("Investor:", account)
print("Contract:", contract_address)

print("\nRuntime data extraction successful!")
print("=============================================")
