# Bio-Auth Token System

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

**A decentralized biometric identity system inspired by Worldcoin's Proof-of-Personhood. This project demonstrates how to turn a simulated iris scan into a unique, soulbound NFT identity on the blockchain, rewarding the user with ERC-20 tokens upon verification.**

This repository provides a complete, end-to-end implementation, including:
- **Smart Contracts (Solidity)**: An ERC-721 for the soulbound identity NFT and an ERC-20 for the reward token.
- **Biometric Simulator (Python/OpenCV)**: A local application that simulates an iris scan using a webcam, generates a unique biometric hash, and creates a secure QR code token.
- **Blockchain Integration (Python/Web3.py)**: Scripts to deploy the contracts and interact with them from the Python client.
- **Hardhat Environment**: A professional setup for compiling, testing, and deploying the smart contracts.

--- 

## Core Concepts

This project combines several cutting-edge blockchain concepts to create a robust identity system.

1.  **Proof-of-Personhood (PoP)**: The fundamental goal is to prove that a user is a unique human being. The system ensures that a single person can only claim one identity.

2.  **Biometric Hashing**: The iris scan data is not stored. Instead, it is converted into a unique, irreversible hash (`SHA-256`). This hash acts as the biometric fingerprint. The `BioId` smart contract checks this hash to ensure it has never been used before.

3.  **Soulbound NFT (ERC-721)**: Upon successful verification, the user is minted a `BioId` NFT. This NFT is *soulbound*, meaning it is non-transferable. It is permanently tied to the user's wallet as their digital identity credential.

4.  **Reward Token (ERC-20)**: To incentivize participation, the system rewards users with `MyWorldToken` (MWT) tokens after they successfully claim their identity. This is handled by the `BioId` contract, which acts as a distributor.

## Architecture

```mermaid
graph TD
    subgraph User's Computer
        A[1. Python Simulator] -->|Captures Iris| B(OpenCV);
        B -->|Generates Hash| C{Biometric Hash (SHA-256)};
        C -->|Sends to Blockchain| D[Web3.py Middleware];
    end

    subgraph Blockchain (e.g., Sepolia Testnet)
        D -->|Calls claimIdentity()| E[BioId Contract (ERC-721)];
        E -->|Checks Uniqueness| F{Mappings: Hashes & Addresses};
        F -- If Unique --> G[Mints BioId NFT];
        G --> H[User's Wallet];
        E -->|Triggers Transfer| I[MyWorldToken Contract (ERC-20)];
        I -->|Sends 100 MWT| H[User's Wallet];
    end

    subgraph Local Verification (Offline)
        J[2. Python Simulator] -->|Scans Eye| K(Generates Token);
        K --> L[SQLite Database];
        K --> M[Generates QR Code];
        M -- Contains --> N(Reference ID);
        O[3. Verification App] -- Scans --> M;
        O -- Uses ID to Query --> L;
    end

    style A fill:#f9f,stroke:#333,stroke-width:2px
    style E fill:#bbf,stroke:#333,stroke-width:2px
    style I fill:#ccf,stroke:#333,stroke-width:2px
    style J fill:#f9f,stroke:#333,stroke-width:2px
```

## Features

-   **Local Biometric Simulation**: Uses OpenCV to detect an eye via webcam and simulate a scan.
-   **Local Token Generation**: Creates a local authentication token and saves it to a SQLite database for offline verification.
-   **Secure QR Code**: Generates a QR code containing a unique reference ID, not the raw data, for secure verification.
-   **Decentralized Identity**: Deploys a soulbound ERC-721 NFT (`BioId`) as a non-transferable digital identity.
-   **Token Rewards**: Deploys an ERC-20 token (`MyWorldToken`) and automatically distributes it as a reward for identity verification.
-   **Hardhat Project**: Full environment for easy compilation, deployment, and testing of smart contracts.
-   **Modular Scripts**: Clear separation between the biometric simulator and the blockchain interaction logic.

## Project Structure

```
/bio-auth-token
├── contracts/            # Solidity Smart Contracts
│   ├── BioId.sol         # ERC-721 for Identity NFT + Reward Logic
│   └── MyWorldToken.sol  # ERC-20 Reward Token
├── scripts/              # Python & JavaScript Scripts
│   ├── bio_auth_simulator.py # Main Python app for scanning
│   ├── blockchain_integration.py # Python class for Web3 interaction
│   └── deploy.js         # Hardhat script to deploy all contracts
├── test/                 # (Optional) Hardhat tests for contracts
├── .env.example          # Example environment file
├── .gitignore
├── hardhat.config.js     # Hardhat configuration
├── LICENSE
├── package.json          # Node.js dependencies
├── README.md             # This file
├── README.fr.md          # French version of the README
└── requirements.txt      # Python dependencies
```

## Prerequisites

-   **Node.js**: v18 or later ([Download](https://nodejs.org/))
-   **Python**: v3.8 or later ([Download](https://www.python.org/))
-   **Git**: ([Download](https://git-scm.com/))
-   **MetaMask**: A browser extension wallet ([Download](https://metamask.io/))
-   **OpenCV Dependencies**: You may need to install additional system libraries.
    -   On Ubuntu/Debian: `sudo apt-get install -y libgl1-mesa-glx`
    -   On Fedora: `sudo dnf install -y mesa-libGL`

## Step-by-Step Installation & Setup

### 1. Clone the Repository

```bash
git clone <repository_url>
cd bio-auth-token
```

### 2. Install Dependencies

First, install the Node.js dependencies for the Hardhat environment.

```bash
npm install
```

Next, set up a Python virtual environment and install the required packages.

```bash
# Create a virtual environment
python3 -m venv venv

# Activate it
source venv/bin/activate  # On Windows: .\venv\Scripts\activate

# Install Python packages
pip install -r requirements.txt
```

### 3. Set Up Environment Variables

Create a `.env` file by copying the example file.

```bash
cp .env.example .env
```

Now, edit the `.env` file with your own details:

-   **`RPC_URL`**: Get this from a service like [Infura](https://infura.io/) or [Alchemy](https://www.alchemy.com/). **Use a testnet like Sepolia.**
-   **`PRIVATE_KEY`**: Export the private key from your MetaMask wallet. **IMPORTANT: Use a new, empty wallet for testing purposes only. NEVER expose a private key holding real funds.**
-   The contract addresses will be filled in after deployment.

### 4. Get Testnet ETH

To deploy contracts, you'll need testnet currency. Get free Sepolia ETH from a public faucet like:
-   [sepoliafaucet.com](https://sepoliafaucet.com/)
-   [infura.io/faucet/sepolia](https://www.infura.io/faucet/sepolia)

## Usage Guide

### 1. Deploy the Smart Contracts

Run the Hardhat deployment script. It will compile the contracts and deploy them to the configured network (e.g., Sepolia).

```bash
npx hardhat run scripts/deploy.js --network sepolia
```

After a successful deployment, the script will print the contract addresses. **Copy these addresses and paste them into your `.env` file**:

```env
BIO_ID_CONTRACT=0xYourBioIdContractAddress
MWT_CONTRACT=0xYourMwtContractAddress
```

### 2. Run the Biometric Simulator (Local Mode)

This mode simulates the scan and saves the token to a local database. It does **not** interact with the blockchain.

First, download the OpenCV eye detection model:

```bash
wget https://raw.githubusercontent.com/opencv/opencv/master/data/haarcascades/haarcascade_eye.xml
```

Now, run the simulator:

```bash
# Make sure your Python virtual environment is active
source venv/bin/activate

python scripts/bio_auth_simulator.py
```

-   Position your eye in front of the webcam.
-   Press **`S`** to scan and generate a token and QR code.
-   Press **`Q`** to quit.

### 3. Verify a Local Token

After generating a token, a `reference_id` is printed. You can use the `verify` command to look it up in the local database.

```bash
python scripts/bio_auth_simulator.py verify <your_reference_id>
```

### 4. Claim a Decentralized Identity (Blockchain Mode)

To claim a real identity on the blockchain, you would integrate the `blockchain_integration.py` script with the simulator. The example code shows how to call the `claimIdentity` function with the generated biometric hash.

```python
# Inside your application logic...
from scripts.blockchain_integration import BlockchainIntegration

# 1. Generate the biometric hash from the iris scan
biometric_hash = "...your_generated_hash..."

# 2. Initialize the blockchain connection (uses .env)
blockchain = BlockchainIntegration()

# 3. Load the BioId contract
bio_id_contract = blockchain.load_contract(
    os.getenv('BIO_ID_CONTRACT'),
    'artifacts/contracts/BioId.sol/BioId.json' # Path to ABI
)

# 4. Call the claim function
tx_hash = blockchain.claim_identity(bio_id_contract, biometric_hash)

if tx_hash:
    print(f"Success! Identity claimed in transaction: {tx_hash}")
```

## ⚠️ Disclaimer

This project is a **proof-of-concept and an educational tool**, not a production-ready security system. The biometric hashing performed by this script is a simulation. A real-world implementation would require specialized hardware (like the Worldcoin Orb) and advanced cryptographic techniques to be secure.

**Do not use this code for any real-world application involving sensitive data or value.**

## Author

**Bachir Bouhend**

Creator and lead developer of the Bio-Auth Token System.

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

