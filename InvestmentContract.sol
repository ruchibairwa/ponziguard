// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract InvestmentContract {

    mapping(address => uint256) public investment;

    function invest() public payable {
        investment[msg.sender] += msg.value;
    }

    function getInvestment(address user)
        public
        view
        returns (uint256)
    {
        return investment[user];
    }
}
