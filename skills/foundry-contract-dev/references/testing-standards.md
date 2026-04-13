# Testing Standards

## Table of Contents
- [Test Structure Organization](#test-structure-organization)
- [Test Coverage Requirements](#test-coverage-requirements)
- [Test Categories](#test-categories)
- [Test Helper Functions](#test-helper-functions)
- [Foundry Testing Patterns](#foundry-testing-patterns)

## Test Structure Organization

### Test File Naming

```
test/
├── unit/                           # Unit tests for individual functions
│   ├── ExampleContract.t.sol
│   ├── ActionCoordinator.t.sol
│   └── ActionEffects.t.sol
├── integration/                    # Multi-contract interaction tests
│   ├── ActionHandling.t.sol
│   ├── StatusTransition.t.sol
│   └── ERC6551Integration.t.sol
├── security/                       # Security-focused tests
│   ├── ReentrancyTests.t.sol
│   ├── EconomicAttacks.t.sol
│   └── AccessControl.t.sol
└── gas/                           # Gas optimization tests
    ├── GasOptimization.t.sol
    └── BatchOperations.t.sol
```

### Test Contract Structure

```solidity
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.23;

import {Test} from "forge-std/Test.sol";
import {ExampleContract} from "../src/core/ExampleContract.sol";

/// @title ExampleContractTest
/// @notice Comprehensive tests for ExampleContract
contract ExampleContractTest is Test {
    // Test constants
    address constant ALICE = address(0x1);
    address constant BOB = address(0x2);
    uint256 constant CREATION_PRICE = 0.00033 ether;

    // Contract instances
    ExampleContract public exampleContract;
    
    // Test setup
    function setUp() public {
        // Deploy and initialize contracts
    }
    
    // === MINT TESTS ===
    
    function test_Mint_Success() public {
        // Test successful minting
    }
    
    function test_Mint_RevertWhen_AlreadyMinted() public {
        // Test revert conditions
    }
    
    // === ACTION TESTS ===
    
    function test_Action_Success() public {
        // Test successful action execution
    }
    
    // === FUZZ TESTS ===
    
    function testFuzz_MintWithDifferentPayments(uint256 payment) public {
        // Fuzz testing
    }
}
```

## Test Coverage Requirements

### Function Coverage

**MUST achieve minimum 95% line coverage for all contracts**

**MUST test all function paths**:
- Success cases
- All revert conditions  
- Edge cases and boundary conditions
- Access control restrictions

## Test Categories

### 1. Unit Tests

```solidity
function test_Mint_Success() public {
    vm.deal(ALICE, 1 ether);
    vm.prank(ALICE);

    uint256 itemId = exampleContract.create{value: CREATION_PRICE}();

    assertEq(itemId, 1);
    assertEq(exampleContract.ownerOf(itemId), ALICE);
    assertEq(exampleContract.totalSupply(), 1);
    assertTrue(exampleContract.hasCreated(ALICE));
}

function test_Mint_RevertWhen_InsufficientPayment() public {
    vm.deal(ALICE, 1 ether);
    vm.prank(ALICE);
    
    vm.expectRevert(
        abi.encodeWithSelector(
            IExampleContract.InsufficientPayment.selector,
            CREATION_PRICE,
            CREATION_PRICE - 1
        )
    );
    exampleContract.create{value: CREATION_PRICE - 1}();
}
```

### 2. Integration Tests

```solidity
function test_CompleteActionFlow() public {
    // 1. Create item
    uint256 itemId = _createItemFor(ALICE);

    // 2. Execute action
    vm.deal(ALICE, 1 ether);
    vm.prank(ALICE);
    exampleContract.executeAction{value: 0.01 ether}(itemId, 1, 100000);

    // 3. Verify external request
    // 4. Fulfill external request
    // 5. Verify action completion
}
```

### 3. Security Tests

```solidity
function test_Reentrancy_CannotReenter_Create() public {
    ReentrantAttacker attacker = new ReentrantAttacker(exampleContract);
    vm.deal(address(attacker), 1 ether);

    vm.expectRevert("ReentrancyGuard: reentrant call");
    attacker.attack();
}
```

### 4. Fuzz Tests

```solidity
function testFuzz_AttributeModification(
    uint256 tokenId,
    uint8 attributeIndex, 
    uint32 value
) public {
    tokenId = bound(tokenId, 1, 1000);
    attributeIndex = uint8(bound(attributeIndex, 0, 9));
    value = uint32(bound(value, 1, 10000));
    
    // Test attribute modification with random valid inputs
}
```

### 5. Invariant Tests

```solidity
function invariant_SumOfBalancesEqualsTotalSupply() public {
    assertEq(token.totalSupply(), handler.sumOfBalances());
}
```

## Test Helper Functions

### Common Test Utilities

```solidity
/// @notice Helper to create item for specific address
function _createItemFor(address user) internal returns (uint256 itemId) {
    vm.deal(user, 1 ether);
    vm.prank(user);
    return exampleContract.create{value: CREATION_PRICE}();
}

/// @notice Helper to advance time for testing cooldowns
function _advanceTime(uint256 seconds_) internal {
    vm.warp(block.timestamp + seconds_);
}

/// @notice Helper to setup oracle mock responses
function _mockOracleResponse(bytes32 requestId, uint256 randomSeed) internal {
    vm.mockCall(
        address(oracle),
        abi.encodeWithSelector(IOracle.fulfillRandomness.selector),
        abi.encode(randomSeed)
    );
}
```

**Requirements**:
- MUST create reusable helper functions for common test setup
- SHOULD mock external dependencies consistently
- MUST use descriptive helper function names
- SHOULD document complex test helper logic

## Foundry Testing Patterns

### Mainnet Forking

Test against real deployed contracts:

```solidity
contract ForkTest is Test {
    IERC20 constant USDC = IERC20(0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48);

    function setUp() public {
        vm.createSelectFork("mainnet", 18_000_000);
    }

    function test_InteractWithRealProtocol() public {
        // Test with actual mainnet state
    }
}
```

```bash
forge test --fork-url $MAINNET_RPC_URL
```

### Gas Testing

```solidity
/// @notice Test gas usage for critical functions
function test_Gas_CreateItem() public {
    vm.deal(ALICE, 1 ether);

    uint256 gasBefore = gasleft();
    vm.prank(ALICE);
    exampleContract.create{value: CREATION_PRICE}();
    uint256 gasUsed = gasBefore - gasleft();

    // Assert gas usage is within acceptable bounds
    assertLt(gasUsed, 200_000, "Create gas usage too high");
    emit log_named_uint("Create gas used", gasUsed);
}
```

**Requirements**:
- MUST test gas usage for all critical functions
- MUST set maximum acceptable gas limits for functions
- SHOULD log gas usage in tests for monitoring
- MUST fail tests if gas usage exceeds limits

### Test Commands

```bash
forge test              # Run all tests
forge test -vvv         # Verbose output
forge test --gas-report # Include gas costs
forge coverage          # Coverage report
forge test --match-test test_Transfer    # Run specific test
forge test --match-contract MyTest       # Run specific contract
forge snapshot          # Gas snapshot
```
