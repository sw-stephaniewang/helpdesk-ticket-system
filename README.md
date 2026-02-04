# Help Desk Ticket Management System (Python)

This project is a Python-based help desk ticket management system that models how
support requests can be stored, ordered, and managed using core data structures.
The focus is on system logic and data handling rather than a graphical interface.


## Overview

The system simulates a simple help desk workflow. Tickets are stored and processed
using queue-based logic, and previous actions can be undone using stack behavior.
Data is organized carefully so that only meaningful values are stored, and tree-based
structures are used to support ordering and traversal where needed.


## Design

The project was built incrementally across multiple development phases. As new
features were added, the code was reorganized to keep responsibilities separated
and the logic easy to follow.

Each part of the system has a clear role:
- Ticket handling and ordering
- Undo functionality
- Data storage and traversal logic


## Code Structure

The project is split across several Python files, each responsible for a specific
part of the system. Core application logic handles ticket queues, undo operations,
sparse data storage, and ordering rules. Supporting data structure implementations
are included as dependencies.


## Technologies Used

Python is used throughout the project along with object-oriented design principles.
Core data structures such as queues, stacks, and trees are applied to model system
behavior, with iterators and error handling used where appropriate.


## Notes on Provided Code

Some foundational data structures, such as the linked list and binary search tree,
were provided as course scaffolding. These are used as supporting infrastructure.

All application logic, system behavior, and data-handling rules were implemented
by me on top of these provided components.


## Possible Extensions

With more time, this project could be extended by adding persistent storage,
exposing the system through an API, or building a graphical or web-based interface.
