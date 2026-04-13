# Code Style Guidelines

## Table of Contents
- [SPDX License and Pragma](#spdx-license-and-pragma)
- [Import Organization](#import-organization)
- [Line Length and Indentation](#line-length-and-indentation)
- [Bracket Placement](#bracket-placement)

## SPDX License and Pragma

```solidity
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.23;
```

**Requirements**:
- MUST use MIT license identifier
- MUST use Solidity version 0.8.23 or compatible
- MUST include exact version (^0.8.23)

## Import Organization

```solidity
// 1. OpenZeppelin imports
import {ERC721} from "@openzeppelin/contracts/token/ERC721/ERC721.sol";
import {Ownable} from "@openzeppelin/contracts/access/Ownable.sol";

// 2. Solady imports  
import {LibPRNG} from "solady/utils/LibPRNG.sol";
import {LibString} from "solady/utils/LibString.sol";

// 3. Internal interfaces
import {IContractA} from "../interfaces/IContractA.sol";
import {IContractB} from "../interfaces/IContractB.sol";

// 4. Internal libraries
import {Constants} from "../libraries/Constants.sol";
```

**Requirements**:
- MUST group imports by source (external libraries, interfaces, libraries)
- MUST use named imports `{Contract}` instead of wildcard imports
- MUST sort imports alphabetically within each group
- MUST separate groups with blank lines

## Line Length and Indentation

```solidity
// GOOD: Under 120 characters
function longFunctionName(uint256 parameter1, uint256 parameter2) external view returns (bool);

// BAD: Over 120 characters - must wrap
function veryLongFunctionNameThatExceedsTheRecommendedLineLength(
    uint256 parameter1, 
    uint256 parameter2, 
    uint256 parameter3
) external view returns (bool);
```

**Requirements**:
- MUST keep lines under 120 characters
- MUST use 4-space indentation (no tabs)
- MUST break long function signatures across multiple lines
- MUST align parameters when wrapping

## Bracket Placement

```solidity
// GOOD: Opening bracket on same line
contract Example {
    function example() external {
        if (condition) {
            // code here
        }
    }
}

// BAD: Opening bracket on new line
contract Example 
{
    function example() external 
    {
        // code here
    }
}
```
