# Gas Optimization Guidelines

## Table of Contents
- [Storage Optimization](#storage-optimization)
- [Computation Optimization](#computation-optimization)
- [Call Optimization](#call-optimization)
- [Gas Testing](#gas-testing)

## Storage Optimization

### Struct Packing

```solidity
// GOOD: Packed struct (fits in 2-3 storage slots)
struct Item {
    address itemBoundAccount;    // 20 bytes (slot 1)
    uint64 lastActionTime;       // 8 bytes  (slot 1)
    uint32 totalActions;         // 4 bytes  (slot 1)
    uint64 creationTime;         // 8 bytes  (slot 2)
    ItemType typeId;             // 1 byte   (slot 2)
    ItemStatus status;           // 1 byte   (slot 2)
    ItemData data;               // 30 bytes (slot 2-3)
} // Total: 72 bytes = 3 slots

// BAD: Unpacked struct (uses 6 storage slots)
struct ItemBad {
    uint256 totalActions;        // 32 bytes (slot 1)
    address itemBoundAccount;    // 32 bytes (slot 2)
    uint256 lastActionTime;      // 32 bytes (slot 3)
    uint256 creationTime;        // 32 bytes (slot 4)
    ItemType typeId;             // 32 bytes (slot 5)
    ItemStatus status;           // 32 bytes (slot 6)
} // Total: 192 bytes = 6 slots
```

**Requirements**:
- MUST pack structs to minimize storage slots
- MUST order fields by size (group smaller types together)
- SHOULD use smallest appropriate integer types (uint32, uint64, etc.)
- MUST document storage layout for complex structs

### Mapping Optimization

```solidity
// GOOD: Packed mapping values
mapping(uint256 => Token) private _tokens;  // Token struct is packed

// GOOD: Direct value mappings for simple state
mapping(address => bool) private _hasMinted;  // Simple boolean

// BAD: Unpacked mapping values
mapping(uint256 => TokenBad) private _tokensBad;  // Unpacked struct
```

## Computation Optimization

### Safe Unchecked Arithmetic

```solidity
// GOOD: Unchecked when mathematically safe
function totalSupply() external view returns (uint256) {
    unchecked {
        return _nextTokenId - 1;  // _nextTokenId starts at 1
    }
}

// GOOD: Loop increment optimization
for (uint256 i = 0; i < items.length;) {
    // loop body
    unchecked {
        ++i;  // Pre-increment is cheaper than post-increment
    }
}

// BAD: Unnecessary checked arithmetic
function totalSupply() external view returns (uint256) {
    return _nextTokenId - 1;  // Solidity will check for underflow unnecessarily
}
```

**Requirements**:
- MUST use `unchecked` blocks for mathematically safe operations
- MUST use pre-increment (`++i`) instead of post-increment (`i++`)
- SHOULD combine multiple arithmetic operations in single unchecked block where safe
- MUST document why arithmetic is safe in comments

### Loop Optimization

```solidity
// GOOD: Cache array length and use unchecked increments
function processItems(uint256[] calldata items) external {
    uint256 length = items.length;
    for (uint256 i = 0; i < length;) {
        // Process items[i]
        unchecked {
            ++i;
        }
    }
}

// BAD: Repeated array length access
function processItemsBad(uint256[] calldata items) external {
    for (uint256 i = 0; i < items.length; i++) {
        // Process items[i] 
    }
}
```

**Requirements**:
- MUST cache array lengths in variables
- MUST use unchecked increment in loops
- SHOULD minimize storage reads within loops
- MAY use assembly for high-performance loops when necessary

### Storage References

```solidity
// GOOD: Use storage reference to avoid multiple SLOADs
function updateItem(uint256 itemId) internal {
    Item storage item = _items[itemId];  // Single SLOAD
    item.totalActions += 1;
    item.lastActionTime = uint64(block.timestamp);
    // Both changes write to already-loaded storage slot
}

// BAD: Multiple SLOADs
function updateItemBad(uint256 itemId) internal {
    _items[itemId].totalActions += 1;     // SLOAD 1
    _items[itemId].lastActionTime = uint64(block.timestamp);  // SLOAD 2
}
```

## Call Optimization

### External Call Batching

```solidity
// GOOD: Batch related external calls
function batchUpdate(uint256[] calldata tokenIds, uint256[] calldata values) external {
    uint256 length = tokenIds.length;
    for (uint256 i = 0; i < length;) {
        _updateAttribute(tokenIds[i], values[i]);
        unchecked {
            ++i;
        }
    }
    emit BatchUpdateCompleted(tokenIds.length);
}

// BAD: Individual external calls
function updateMultiple(uint256[] calldata tokenIds, uint256[] calldata values) external {
    uint256 length = tokenIds.length;
    for (uint256 i = 0; i < length;) {
        updateAttribute(tokenIds[i], values[i]);  // External call in loop
        unchecked {
            ++i;
        }
    }
}
```

**Requirements**:
- SHOULD provide batch functions for repeated operations
- MUST minimize external calls in loops
- MAY use assembly for gas-critical operations
- SHOULD emit summary events for batch operations

### calldata vs memory

```solidity
// GOOD: Use calldata for read-only parameters
function processData(bytes calldata data) external pure returns (bytes32) {
    return keccak256(data);
}

// BAD: Unnecessary memory copy
function processDataBad(bytes memory data) external pure returns (bytes32) {
    return keccak256(data);
}
```

### Custom Errors vs require

```solidity
// GOOD: Custom error (cheaper)
error InsufficientBalance(uint256 required, uint256 available);

function withdraw(uint256 amount) external {
    if (balances[msg.sender] < amount) {
        revert InsufficientBalance(amount, balances[msg.sender]);
    }
}

// BAD: require with string (more expensive)
function withdrawBad(uint256 amount) external {
    require(balances[msg.sender] >= amount, "Insufficient balance");
}
```

## Gas Testing

### Gas Measurement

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

### Gas Reporting Commands

```bash
# Generate gas report for all tests
forge test --gas-report

# Create gas snapshot for comparison
forge snapshot

# Compare against previous snapshot
forge snapshot --check
```

**Requirements**:
- MUST test gas usage for all critical functions
- MUST set maximum acceptable gas limits for functions
- SHOULD log gas usage in tests for monitoring
- MUST fail tests if gas usage exceeds limits
