# RANSOM Project

## Overview

A Python-based school project completed during my Cybersecurity Specialist studies at IT-Högskolan. The project focuses on solving a simulated criminal investigation through decryption, log analysis, location analysis and digital forensics.

## Technologies

- Python
- Visual Studio Code
- uv
- pytest
- Git

## Project Structure

| Task | Focus | Purpose |
|---|---|---|
| Task 1 | Decryption | Recover an encrypted message. |
| Task 2 | Log analysis | Identify potential suspects. |
| Task 3 | Location analysis | Identify an isolated computer. |
| Task 4 | Evidence analysis | Identify the responsible person. |

## Implementation

### Task 1 – Decryption
Used the Atbash cipher to decrypt a message by reversing letters and digits while keeping other characters unchanged.

### Task 2 – Log Analysis
Read and filtered `access.log` based on day, time and direction to identify potential suspects.

### Task 3 – Location Analysis
Compared computer coordinates from `tracking.json` to identify a computer without other computers nearby.

### Task 4 – Evidence Analysis
Combined computer locations, room information and access permissions to identify the responsible person.

## Testing

Used pytest to verify expected results, data types and error handling. Type annotations and docstrings were used to improve code readability and documentation.

## Learnings

- Decrypting messages using character substitution.
- Filtering log entries based on specific conditions.
- Comparing coordinates to identify unusual locations.
- Combining information from different file formats to investigate digital evidence.
- Using exceptions to prevent incorrect results.
- Writing automated tests to verify function behaviour.

## Portfolio

More information, screenshots and project documentation are available on my portfolio:

[View my portfolio](https://viktorialeth.com)