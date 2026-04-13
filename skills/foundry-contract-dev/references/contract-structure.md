# Contract Structure

## Table of Contents
- [Interface-Contract Architecture](#interface-contract-architecture)
- [Required Contract Organization](#required-contract-organization)
- [Section Headers](#section-headers)
- [Function Ordering](#function-ordering)

## Interface-Contract Architecture

When a contract has a corresponding interface, follow these **MANDATORY** architectural rules:

### Events, Errors, and Structs Placement

```solidity
// CORRECT: Interface defines all shared elements
interface IItemManager {
    // Custom errors
    error ItemNotFound(uint256 itemId);
    error InvalidItemDeadline(uint256 deadline);

    // Events
    event ItemCreated(uint256 indexed itemId, address indexed creator);
    event ItemCompleted(uint256 indexed itemId, uint256 submissionId);

    // Structs (if needed in interface)
    struct ItemInfo {
        uint256 id;
        address creator;
        string title;
    }

    // Function signatures
    function createItem(string calldata title) external returns (uint256);
}

// Contract inherits interface and uses defined elements
contract ItemManager is IItemManager {
    // NEVER re-define errors, events, or structs here
    // Use inherited ones directly:

    function createItem(string calldata title) external returns (uint256) {
        if (bytes(title).length == 0) revert InvalidItemTitle(title); // ✓ Uses interface error
        emit ItemCreated(itemId, msg.sender); // ✓ Uses interface event
    }
}
```

### Architecture Rules

- **MUST** define all `errors` in the interface
- **MUST** define all `events` in the interface
- **MUST** define all `structs` used in function signatures in the interface
- **MUST NOT** re-define these in implementing contracts
- **MUST** use inherited definitions directly in implementations
- **MAY** define implementation-specific structs in contract if not part of interface

### Benefits

- Single source of truth for contract API
- Prevents definition duplication
- Ensures interface-implementation consistency
- Enables proper event filtering and error handling
- Improves code maintainability

## Required Contract Organization

All contracts MUST follow this exact structure:

```solidity
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.23;

// === IMPORTS ===
[Import statements organized by groups]

/// @title ContractName
/// @notice Brief description of contract purpose
/// @author Development Team
contract ContractName is ParentContract {
    /*´:°•.°+.*•´.*:˚.°*.˚•´.°:°•.°•.*•´.*:˚.°*.˚•´.°:°•.°+.*•´.*:*/
    /*                         LIBRARIES                          */
    /*.•°:°.´+˚.*°.˚:*.´•*.+°.•°:´*.´•*.•°.•°:°.´:•˚°.*°.˚:*.´+°.•*/
    
    [Library using statements]

    /*´:°•.°+.*•´.*:˚.°*.˚•´.°:°•.°•.*•´.*:˚.°*.˚•´.°:°•.°+.*•´.*:*/
    /*                      CUSTOM ERRORS                        */
    /*.•°:°.´+˚.*°.˚:*.´•*.+°.•°:´*.´•*.•°.•°:°.´:•˚°.*°.˚:*.´+°.•*/
    
    [Error definitions]

    /*´:°•.°+.*•´.*:˚.°*.˚•´.°:°•.°•.*•´.*:˚.°*.˚•´.°:°•.°+.*•´.*:*/
    /*                          EVENTS                           */
    /*.•°:°.´+˚.*°.˚:*.´•*.+°.•°:´*.´•*.•°.•°:°.´:•˚°.*°.˚:*.´+°.•*/
    
    [Event definitions]

    /*´:°•.°+.*•´.*:˚.°*.˚•´.°:°•.°•.*•´.*:˚.°*.˚•´.°:°•.°+.*•´.*:*/
    /*                         STORAGE                            */
    /*.•°:°.´+˚.*°.˚:*.´•*.+°.•°:´*.´•*.•°.•°:°.´:•˚°.*°.˚:*.´+°.•*/
    
    [State variables - mutable]

    /*´:°•.°+.*•´.*:˚.°*.˚•´.°:°•.°•.*•´.*:˚.°*.˚•´.°:°•.°+.*•´.*:*/
    /*                        CONSTANTS                           */
    /*.•°:°.´+˚.*°.˚:*.´•*.+°.•°:´*.´•*.•°.•°:°.´:•˚°.*°.˚:*.´+°.•*/
    
    [Constants and immutable variables]

    /*´:°•.°+.*•´.*:˚.°*.˚•´.°:°•.°•.*•´.*:˚.°*.˚•´.°:°•.°+.*•´.*:*/
    /*                         MODIFIERS                          */
    /*.•°:°.´+˚.*°.˚:*.´•*.+°.•°:´*.´•*.•°.•°:°.´:•˚°.*°.˚:*.´+°.•*/
    
    [Modifier definitions]

    /*´:°•.°+.*•´.*:˚.°*.˚•´.°:°•.°•.*•´.*:˚.°*.˚•´.°:°•.°+.*•´.*:*/
    /*                        CONSTRUCTOR                         */
    /*.•°:°.´+˚.*°.˚:*.´•*.+°.•°:´*.´•*.•°.•°:°.´:•˚°.*°.˚:*.´+°.•*/
    
    [Constructor]

    /*´:°•.°+.*•´.*:˚.°*.˚•´.°:°•.°•.*•´.*:˚.°*.˚•´.°:°•.°+.*•´.*:*/
    /*                  PUBLIC UPDATE FUNCTIONS                  */
    /*.•°:°.´+˚.*°.˚:*.´•*.+°.•°:´*.´•*.•°.•°:°.´:•˚°.*°.˚:*.´+°.•*/
    
    [External/public state-changing functions]

    /*´:°•.°+.*•´.*:˚.°*.˚•´.°:°•.°•.*•´.*:˚.°*.˚•´.°:°•.°+.*•´.*:*/
    /*                     ADMIN FUNCTIONS                       */
    /*.•°:°.´+˚.*°.˚:*.´•*.+°.•°:´*.´•*.•°.•°:°.´:•˚°.*°.˚:*.´+°.•*/
    
    [Owner/admin only functions]

    /*´:°•.°+.*•´.*:˚.°*.˚•´.°:°•.°•.*•´.*:˚.°*.˚•´.°:°•.°+.*•´.*:*/
    /*                   PUBLIC READ FUNCTIONS                   */
    /*.•°:°.´+˚.*°.˚:*.´•*.+°.•°:´*.´•*.•°.•°:°.´:•˚°.*°.˚:*.´+°.•*/
    
    [External/public view/pure functions]

    /*´:°•.°+.*•´.*:˚.°*.˚•´.°:°•.°•.*•´.*:˚.°*.˚•´.°:°•.°+.*•´.*:*/
    /*                    INTERNAL FUNCTIONS                     */
    /*.•°:°.´+˚.*°.˚:*.´•*.+°.•°:´*.´•*.•°.•°:°.´:•˚°.*°.˚:*.´+°.•*/
    
    [Internal functions]

    /*´:°•.°+.*•´.*:˚.°*.˚•´.°:°•.°•.*•´.*:˚.°*.˚•´.°:°•.°+.*•´.*:*/
    /*                     PRIVATE FUNCTIONS                     */
    /*.•°:°.´+˚.*°.˚:*.´•*.+°.•°:´*.´•*.•°.•°:°.´:•˚°.*°.˚:*.´+°.•*/
    
    [Private functions]
}
```

## Section Headers

**MUST** use the exact decorative headers shown above for each section:
- Headers provide visual separation and consistent structure
- All sections must be present even if empty
- Order must be maintained exactly as specified

### Header Template

Use this exact format for section headers:

```
/*´:°•.°+.*•´.*:˚.°*.˚•´.°:°•.°•.*•´.*:˚.°*.˚•´.°:°•.°+.*•´.*:*/
/*                      SECTION NAME                         */
/*.•°:°.´+˚.*°.˚:*.´•*.+°.•°:´*.´•*.•°.•°:°.´:•˚°.*°.˚:*.´+°.•*/
```

Ensure the section name is centered within the header.

## Function Ordering

### PUBLIC UPDATE FUNCTIONS Section

```solidity
// Order by importance/frequency of use:
// 1. Core business functions first
function create() external payable {}
function executeAction() external payable {}

// 2. Coordinator interaction functions
function updateItemDataFromCoordinator() external {}
function updateItemStatusFromCoordinator() external {}

// 3. Less frequently used functions
function setItemName() external {}
```

### PUBLIC READ FUNCTIONS Section

```solidity
// Order by importance/frequency of use:
// 1. Primary getters
function getItem() external view returns (Constants.Item memory) {}
function totalSupply() external view returns (uint256) {}

// 2. Utility getters
function getItemName() external view returns (string memory) {}
function isActionAvailable() external view returns (bool, uint256) {}

// 3. Administrative getters
function getConfiguration() external view returns (address) {}
```
