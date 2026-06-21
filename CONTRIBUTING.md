# Contributing to TelcoSec Wordlists

First off, thank you for considering contributing to the TelcoSec Wordlists! The telecom security community grows stronger when we share our knowledge, tools, and payloads.

## How Can I Contribute?

### 1. Adding New Wordlists or Payloads
If you have new dictionaries, APNs, default credentials, or fuzzing payloads specific to cellular infrastructure (RAN, Core, Signaling), we'd love to have them.

*   Ensure that the data is structured logically.
*   Check that the file doesn't already contain duplicate entries.
*   **Format Requirement**: Every wordlist (`.txt`) file *must* begin with our standard header on the first line:
    ```text
    # TelcoSec Academy - https://app.telcosec.net/
    ```
*   Ensure there are no trailing whitespaces on the lines.

### 2. Adding Utility Scripts
If you have written a utility script (e.g., in Python or Bash) that generates or converts cellular parameters (like IMSIs, APNs, or SS7 Point Codes), you can submit it to the `scripts/` directory.

### 3. Reporting Issues
If you find incorrect data, broken scripts, or missing documentation, please open an Issue using the appropriate Issue Template.

## Pull Request Process

1.  **Fork** the repo and create your branch from `main`.
2.  If you've added a new file, run the validation script locally if possible, or ensure it matches the format of other files.
3.  Update the `README.md` if your contribution warrants a new entry in the reference tables.
4.  Ensure your commit messages are descriptive.
5.  Open a Pull Request using the provided PR template. Our automated GitHub Actions will check your submission for duplicates, trailing whitespaces, and the required header.

## Master Your Skills

Want to learn how to actively use these wordlists in real-world 5G and SS7 auditing scenarios? We encourage all contributors to sharpen their skills at the **[TelcoSec Academy](https://app.telcosec.net/)**. Master 5G Core, SS7/Diameter signaling, and RAN air interface vulnerabilities using our virtual lab sandboxes.

Thank you for contributing!
