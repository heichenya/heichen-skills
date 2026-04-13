# Security Guidelines

## Table of Contents
- [Access Control Patterns](#access-control-patterns)
- [Reentrancy Protection](#reentrancy-protection)
- [Input Validation](#input-validation)
- [Integer Overflow/Underflow Protection](#integer-overflowunderflow-protection)
- [Custom Error Handling](#custom-error-handling)
- [Checks-Effects-Interactions Pattern](#checks-effects-interactions-pattern)
- [Hook System Security](#hook-system-security)
- [Pre-deployment Checklist](#pre-deployment-checklist)

## Access Control Patterns

### Modifier-Based Protection

```solidity
/// @notice Modifier to ensure only the token owner can call the function
/// @param tokenId Token ID to check ownership for
modifier onlyTokenOwner(uint256 tokenId) {
    if (ownerOf(tokenId) != msg.sender) revert UnauthorizedAccess();
    _;
}

/// @notice Modifier to ensure the item exists
/// @param itemId Item ID to validate
modifier validItem(uint256 itemId) {
    if (!_exists(itemId)) revert InvalidItemId(itemId);
    _;
}
```

**Requirements**:
- MUST use modifiers for repeated access control logic
- MUST revert with custom errors, not require statements
- MUST validate parameters thoroughly
- SHOULD use specific error types for different failure modes

### Authorization Levels

```solidity
// Level 1: Public functions with validation
function executeAction() external payable validItem(itemId) onlyItemOwner(itemId) {}

// Level 2: Coordinator-only functions
function updateItemDataFromCoordinator() external onlyActionCoordinator {}

// Level 3: Admin-only functions
function setConfiguration() external onlyOwner {}
```

**Requirements**:
- MUST use appropriate authorization level for each function
- MUST NOT allow bypassing of authorization checks
- SHOULD minimize admin functions and clearly document their purpose

## Reentrancy Protection

### ReentrancyGuard Usage

```solidity
// GOOD: Proper reentrancy protection
function create() external payable nonReentrant returns (uint256 itemId) {
    // State changes before external calls
    itemId = _nextItemId;
    unchecked {
        ++_nextItemId;
    }
    _hasCreated[msg.sender] = true;

    // ERC721 mint (external call)
    _mint(msg.sender, itemId);

    // External calls last
    (bool success, ) = address(TREASURY).call{value: Constants.TREASURY_FEE}("");
    if (!success) revert InsufficientTreasuryFunds();
}
```

**Requirements**:
- MUST use `nonReentrant` modifier for all functions making external calls
- MUST update state before external calls (Checks-Effects-Interactions)
- MUST handle external call failures appropriately
- SHOULD minimize external calls within protected functions

## Input Validation

### Comprehensive Validation

```solidity
function setItemName(uint256 itemId, string calldata name)
    external validItem(itemId) onlyItemOwner(itemId) {
    // String validation
    bytes memory nameBytes = bytes(name);
    if (nameBytes.length == 0 || nameBytes.length > 32) {
        revert InvalidItemName();
    }

    // Additional validation for special characters, profanity, etc.
    if (_containsInvalidCharacters(nameBytes)) {
        revert InvalidItemName();
    }

    _customItemNames[itemId] = name;
    emit ItemNameSet(itemId, msg.sender, name);
}
```

**Requirements**:
- MUST validate all user inputs thoroughly
- MUST check string lengths and formats
- MUST validate numeric ranges and boundaries
- SHOULD validate business logic constraints

## Integer Overflow/Underflow Protection

### Safe Arithmetic

```solidity
// GOOD: Use unchecked when overflow is impossible
function totalSupply() external view returns (uint256) {
    unchecked {
        return _nextTokenId - 1;  // _nextTokenId starts at 1, so this is safe
    }
}

// GOOD: Use checked arithmetic for user inputs
function calculateFee(uint256 baseAmount, uint256 multiplier) internal pure returns (uint256) {
    return baseAmount * multiplier;  // Let Solidity 0.8+ check for overflow
}
```

**Requirements**:
- MUST use `unchecked` blocks only when overflow is mathematically impossible
- MUST rely on Solidity 0.8+ automatic overflow checking for user inputs
- SHOULD add explicit comments explaining why overflow is impossible in `unchecked` blocks
- MUST NOT use `unchecked` for user-controlled arithmetic

## Custom Error Handling

```solidity
// GOOD: Specific error with context
error InsufficientPayment(uint256 required, uint256 provided);

function create() external payable {
    if (msg.value < Constants.CREATION_PRICE) {
        revert InsufficientPayment(Constants.CREATION_PRICE, msg.value);
    }
}

// BAD: Generic error without context
error InvalidInput();

function create() external payable {
    require(msg.value >= Constants.CREATION_PRICE, "Insufficient payment");
}
```

**Requirements**:
- MUST use custom errors instead of `require` with string messages
- MUST provide specific error types for different failure modes
- SHOULD include relevant parameters in error data
- MUST use descriptive error names

## Checks-Effects-Interactions Pattern

```solidity
function executeAction(uint256 itemId, uint256 configId, uint32 gasLimit)
    external payable validItem(itemId) onlyItemOwner(itemId) nonReentrant {
    Constants.Item storage item = _items[itemId];

    // 1. CHECKS: Read current state and validate preconditions
    uint256 currentActions = item.totalActions;
    _validateActionEligibility(item, itemId);
    _validateActionPayment(itemId, configId, gasLimit);

    // 2. EFFECTS: Update state BEFORE external calls
    unchecked {
        ++item.totalActions;
    }
    item.lastActionTime = uint64(block.timestamp);

    // 3. INTERACTIONS: External calls last
    ACTION_COORDINATOR.initiateActionAndRequestAuto{value: msg.value}(
        itemId, msg.sender, configId, gasLimit
    );
}
```

**Requirements**:
- MUST follow Checks-Effects-Interactions pattern
- MUST update state before external calls
- MUST use storage references to avoid multiple SLOADs
- MUST use `unchecked` for safe arithmetic operations

## Hook System Security

### Hook Implementation Standards

```solidity
// GOOD: Proper hook implementation with error handling
contract CustomAnalyticsHook is IHook {
    function execute(
        IHookRegistry.HookPhase phase,
        bytes calldata data
    ) external override {
        // Handle specific phases
        if (phase == IHookRegistry.HookPhase.AFTER_ITEM_CREATED) {
            _handleItemCreated(data);
        } else if (phase == IHookRegistry.HookPhase.HERO_ATTRIBUTE_UPDATED) {
            _handleAttributeUpdate(data);
        }
    }
    
    function _handleItemCreated(bytes calldata data) internal {
        try this._decodeItemCreatedData(data) {
            // Process item created data safely
        } catch {
            // Log error but don't revert
            emit HookExecutionFailed("Failed to decode item created data");
        }
    }
}
```

### Hook Security Requirements

- MUST implement proper error handling and never revert unexpectedly
- MUST respect gas limits set during hook registration
- MUST validate input data format before processing
- SHOULD emit events for debugging and monitoring
- MUST NOT modify core game state directly
- SHOULD use minimal gas for execution
- MUST NOT perform external calls to untrusted contracts
- SHOULD implement circuit breakers for critical failures

### Hook Registration Best Practices

```solidity
// Register hook with appropriate gas limit and priority
hookRegistry.registerHook(
    IHookRegistry.HookPhase.AFTER_ITEM_CREATED,
    address(analyticsHook),
    100, // priority (lower = higher priority)
    50000 // gas limit
);
```

**Requirements**:
- MUST set reasonable gas limits based on hook complexity
- SHOULD use priority system to order hook execution
- MUST test hook execution under various conditions
- SHOULD implement hook deactivation mechanisms
- MUST document hook behavior and data requirements

## Pre-deployment Checklist

Before deploying to mainnet, verify:

- [ ] Reentrancy protection implemented
- [ ] Access controls on privileged functions
- [ ] Input validation on all external functions
- [ ] Emergency pause mechanism
- [ ] External calls follow CEI pattern
- [ ] Events emitted for state changes
- [ ] Gas optimizations applied
- [ ] Test coverage ≥95%
- [ ] Slither analysis passed
- [ ] solhint checks passed
- [ ] Professional audit completed for mainnet
