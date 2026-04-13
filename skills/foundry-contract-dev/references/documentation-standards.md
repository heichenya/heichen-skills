# Documentation Standards (NatSpec)

## Table of Contents
- [Contract-Level Documentation](#contract-level-documentation)
- [Function Documentation](#function-documentation)
- [Event Documentation](#event-documentation)
- [Error Documentation](#error-documentation)
- [Modifier Documentation](#modifier-documentation)

## Contract-Level Documentation

```solidity
/// @title ExampleContract
/// @notice Example NFT contract with dynamic on-chain metadata and action system
/// @dev This contract implements ERC721 with additional mechanics including:
///      - Action execution system with cooldowns
///      - Dynamic data system
///      - ERC-6551 token-bound account integration
///      - Hook system integration for extensibility
/// @author Development Team
contract ExampleContract is ERC721, Ownable, ReentrancyGuard, IExampleContract {
```

**Requirements**:
- MUST include `@title` with contract name
- MUST include `@notice` with user-facing description
- SHOULD include `@dev` with technical implementation details
- MUST include `@author` as "Development Team"
- SHOULD list key features or capabilities in `@dev`

## Function Documentation

### External/Public Functions

```solidity
/// @notice Execute action for an item
/// @dev This function initiates the complete action execution:
///      1. Validates action eligibility (cooldown, status, no pending requests)
///      2. Validates payment matches configuration requirements
///      3. Updates item state (totalActions, lastActionTime)
///      4. Initiates action through ActionCoordinator
/// @param itemId Item ID to execute action on
/// @param configId Configuration ID to use
/// @param gasLimit Gas limit for the external call
/// @return requestId The generated request ID for tracking
/// @custom:security This function is protected against reentrancy and validates ownership
/// @custom:economy Requires payment of execution fees, updates on success only
function executeAction(
    uint256 itemId,
    uint256 configId,
    uint32 gasLimit
) external payable validItem(itemId) onlyItemOwner(itemId) nonReentrant returns (bytes32 requestId) {
```

**Requirements**:
- MUST include `@notice` with user-facing description
- SHOULD include `@dev` with implementation details for complex functions
- MUST document all parameters with `@param`
- MUST document return values with `@return` (if any)
- SHOULD include custom tags for security/economic considerations
- MAY include `@custom:` tags for additional context

### Internal/Private Functions

```solidity
/// @dev Validates that the item is eligible for action execution
/// @param item Storage reference to the item
/// @param itemId Item ID for error reporting
function _validateActionEligibility(
    Constants.Item storage item,
    uint256 itemId
) internal view {
```

**Requirements**:
- MUST include `@dev` (not `@notice` for internal functions)
- MUST document all parameters with `@param`
- SHOULD document return values with `@return`

## Event Documentation

```solidity
/// @notice Emitted when a new item is created
/// @param owner The address that owns the newly created item
/// @param itemId The item ID of the newly created item
/// @param itemType The type of the item (e.g., "TypeA", "TypeB")
event ItemCreated(address indexed owner, uint256 indexed itemId, string itemType);

/// @notice Emitted when an action is successfully completed
/// @param itemId The item that completed the action
/// @param actionId The unique action identifier
/// @param actionType The type of action executed (1=TypeA, 2=TypeB, etc.)
event ActionCompleted(uint256 indexed itemId, uint256 indexed actionId, uint256 indexed actionType);
```

**Requirements**:
- MUST include `@notice` with description of when event is emitted
- MUST document all parameters with `@param`
- SHOULD explain the meaning/format of complex parameters
- SHOULD document enum values inline if applicable

## Error Documentation

```solidity
/// @notice Error thrown when insufficient payment is provided for an operation
/// @param required The required payment amount in wei
/// @param provided The actual payment amount provided in wei
error InsufficientPayment(uint256 required, uint256 provided);

/// @notice Error thrown when attempting to execute action on item that is not ready
/// @param timeLeft The number of seconds until the item can execute action again
error ActionNotReady(uint256 timeLeft);

/// @notice Error thrown when caller is not the item owner
error UnauthorizedAccess();
```

**Requirements**:
- MUST include `@notice` with description of error condition
- MUST document all error parameters with `@param`
- SHOULD explain how to avoid or resolve the error condition

## Modifier Documentation

```solidity
/// @notice Modifier to ensure only the token owner can call the function
/// @param tokenId Token ID to check ownership for
modifier onlyTokenOwner(uint256 tokenId) {
    if (ownerOf(tokenId) != msg.sender) revert UnauthorizedAccess();
    _;
}

/// @notice Modifier to ensure the item exists and is valid
/// @param itemId Item ID to validate
modifier validItem(uint256 itemId) {
    if (!_exists(itemId)) revert InvalidItemId(itemId);
    _;
}
```

**Requirements**:
- MUST include `@notice` with description of what modifier validates
- MUST document all parameters with `@param`

## NatSpec Tags Reference

| Tag | Usage | Required |
|-----|-------|----------|
| `@title` | Contract name | Contract: MUST |
| `@author` | Author info ("Development Team") | Contract: MUST |
| `@notice` | User-facing description | External: MUST |
| `@dev` | Technical implementation details | Complex: SHOULD |
| `@param` | Parameter description | All params: MUST |
| `@return` | Return value description | All returns: MUST |
| `@custom:security` | Security considerations | Sensitive: SHOULD |
| `@custom:economy` | Economic/payment considerations | Payable: SHOULD |
| `@inheritdoc` | Inherit docs from interface | Override: MAY |

## Quick Template

```solidity
/// @notice [User-facing description]
/// @dev [Technical details - optional for simple functions]
/// @param paramName [Parameter description]
/// @return returnName [Return value description]
function functionName(uint256 paramName) external returns (uint256 returnName) {
```
