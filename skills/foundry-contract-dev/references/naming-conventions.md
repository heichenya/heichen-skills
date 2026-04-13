# Naming Conventions

## Table of Contents
- [Contract Naming](#contract-naming)
- [Interface Naming](#interface-naming)
- [Library Naming](#library-naming)
- [Variable Naming](#variable-naming)
- [Function Naming](#function-naming)
- [Event Naming](#event-naming)
- [Enum and Struct Naming](#enum-and-struct-naming)

## Contract Naming

```solidity
// GOOD: PascalCase for contracts
contract TokenContract {}
contract ManagerContract {}
contract UtilityContract {}

// BAD: Other naming styles
contract token_contract {}  // snake_case
contract tokenContract {}   // camelCase
```

**Requirements**:
- MUST use PascalCase for contract names
- MUST use descriptive, business-focused names
- SHOULD include the primary function or domain (e.g., "Token", "Manager", "Registry")

## Interface Naming

```solidity
// GOOD: Interface prefix
interface IExampleContract {}
interface IManagerContract {}
interface IRegistryContract {}

// ACCEPTABLE: Without prefix if clearly an interface
interface ExampleContractInterface {}
```

**Requirements**:
- MUST prefix interfaces with "I"
- MUST use PascalCase after prefix
- MUST match corresponding implementation name

## Library Naming

```solidity
// GOOD: Library naming
library Constants {}
library UtilityLib {}
library MathUtils {}

// BAD: Library naming
library constants {}  // camelCase
library CONSTANTS {} // SCREAMING_SNAKE_CASE
```

## Variable Naming

### State Variables

```solidity
contract Example {
    // Private variables with underscore prefix
    uint256 private _nextTokenId;
    mapping(address => bool) private _hasMinted;
    ISVGRenderer private _svgRenderer;
    
    // Public/external variables without prefix
    uint256 public totalSupply;
    address public immutable TREASURY;
}
```

**Requirements**:
- MUST use underscore prefix for private variables (`_variableName`)
- MUST use camelCase for variable names
- MUST use SCREAMING_SNAKE_CASE for constants and immutable variables
- SHOULD use descriptive names that indicate purpose

### Function Parameters and Local Variables

```solidity
// GOOD: Clear, descriptive names
function exampleFunction(
    address recipient,
    Constants.ItemType itemType,
    uint256 randomSeed
) external returns (uint256 itemId) {
    uint256 nextId = _nextItemId;
    Constants.Item memory newItem = Constants.Item({
        // ... initialization
    });
}

// BAD: Unclear, abbreviated names
function exampleFunction(address r, uint256 c, uint256 s) external returns (uint256 t) {
    uint256 n = _nextItemId;
    // unclear variable names
}
```

**Requirements**:
- MUST use camelCase for parameters and local variables
- MUST use descriptive names (no single-letter variables except loop counters)
- SHOULD avoid abbreviations unless universally understood
- MAY use short names for temporary variables in very short scopes

### Mapping Variables

```solidity
// GOOD: Descriptive mapping names
mapping(uint256 => Constants.Item) private _items;
mapping(address => bool) private _hasProcessed;
mapping(bytes32 => ActionRequest) private _actionRequests;
mapping(uint256 => bytes32) private _itemToPendingRequest;

// BAD: Generic mapping names
mapping(uint256 => Constants.Item) private _data;
mapping(address => bool) private _flags;
```

**Requirements**:
- MUST use descriptive names that indicate both key and value types
- SHOULD use format `_keyTypeToValueType` for complex mappings
- MUST follow private variable underscore convention

## Function Naming

```solidity
// GOOD: Descriptive function names
function createItem() external payable returns (uint256 itemId) {}
function executeAction(uint256 itemId, uint256 configId) external payable {}
function getItemData(uint256 itemId) external view returns (Constants.ItemData memory) {}
function isActionAvailable(uint256 itemId) external view returns (bool available, uint256 timeLeft) {}

// Internal functions with underscore prefix
function _generateRandomValue(uint256 seed) internal view returns (uint256) {}
function _validateActionEligibility(uint256 itemId) internal view {}
function _updateItemData(Constants.ItemData storage data) internal {}
```

**Requirements**:
- MUST use camelCase for function names
- MUST prefix internal/private functions with underscore (`_functionName`)
- MUST use descriptive, action-oriented names
- SHOULD start with verb (get, set, check, validate, execute, etc.)
- MUST clearly indicate return type in name for view functions

### Modifier Names

```solidity
// GOOD: Descriptive modifier names
modifier onlyItemOwner(uint256 itemId) {}
modifier validItem(uint256 itemId) {}
modifier onlyActionCoordinator() {}

// BAD: Generic modifier names
modifier onlyAuthorized() {}  // Too generic
modifier check(uint256 id) {} // Not descriptive
```

**Requirements**:
- MUST use camelCase for modifier names
- SHOULD start with condition type (only, valid, ensure, require)
- MUST be descriptive about what they validate

## Event Naming

```solidity
// GOOD: PascalCase event names with descriptive parameters
event ItemCreated(address indexed owner, uint256 indexed itemId, string itemType);
event ActionCompleted(uint256 indexed itemId, uint256 indexed actionId, uint256 indexed actionType);
event DataUpdated(uint256 indexed itemId, Constants.ItemData newData);

// Parameter naming
event Transfer(address indexed from, address indexed to, uint256 indexed itemId);
```

**Requirements**:
- MUST use PascalCase for event names
- MUST use past tense verbs (Minted, Completed, Updated)
- MUST index primary keys and frequently queried parameters
- SHOULD limit to 3 indexed parameters maximum
- MUST use descriptive parameter names

## Enum and Struct Naming

### Enum Types and Values

```solidity
// GOOD: PascalCase for enum types, SCREAMING_SNAKE_CASE for values
enum ItemStatus {
    PENDING,
    ACTIVE,
    COMPLETED
}

enum Priority {
    LOW,
    MEDIUM,
    HIGH,
    CRITICAL
}
```

**Requirements**:
- MUST use PascalCase for enum type names
- MUST use SCREAMING_SNAKE_CASE for enum values
- SHOULD use descriptive, domain-specific names
- MUST be singular for the enum type name

### Struct Naming

```solidity
// GOOD: PascalCase for struct names, camelCase for fields
struct ItemData {
    uint32 value1;
    uint32 value2;
    uint32 value3;
    uint32 value4;
    uint16 parameter1;
    uint16 parameter2;
}

struct ActionRequest {
    uint256 itemId;
    address requester;
    uint64 requestTime;
    bool fulfilled;
}
```

**Requirements**:
- MUST use PascalCase for struct names
- MUST use camelCase for struct field names
- SHOULD group related fields together
- SHOULD order fields by size for gas optimization when possible
