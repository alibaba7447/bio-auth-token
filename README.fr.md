# Système de Jeton Bio-Auth

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

**Un système d'identité biométrique décentralisé inspiré de la Preuve de Personnalité (Proof-of-Personhood) de Worldcoin. Ce projet démontre comment transformer un scan d'iris simulé en une identité NFT unique et non-transférable (soulbound) sur la blockchain, récompensant l'utilisateur avec des jetons ERC-20 lors de la vérification.**

Ce dépôt fournit une implémentation complète de bout en bout, incluant :
- **Smart Contracts (Solidity)**: Un ERC-721 pour le NFT d'identité non-transférable et un ERC-20 pour le jeton de récompense.
- **Simulateur Biométrique (Python/OpenCV)**: Une application locale qui simule un scan d'iris avec une webcam, génère un hash biométrique unique, et crée un jeton QR code sécurisé.
- **Intégration Blockchain (Python/Web3.py)**: Des scripts pour déployer les contrats et interagir avec eux depuis le client Python.
- **Environnement Hardhat**: Une configuration professionnelle pour compiler, tester et déployer les smart contracts.

---

## Concepts Fondamentaux

Ce projet combine plusieurs concepts de pointe de la blockchain pour créer un système d'identité robuste.

1.  **Preuve de Personnalité (Proof-of-Personhood - PoP)**: L'objectif fondamental est de prouver qu'un utilisateur est un être humain unique. Le système garantit qu'une seule personne ne peut réclamer qu'une seule identité.

2.  **Hachage Biométrique**: Les données du scan de l'iris ne sont pas stockées. Elles sont converties en un hash (`SHA-256`) unique et irréversible. Ce hash agit comme une empreinte biométrique. Le smart contract `BioId` vérifie ce hash pour s'assurer qu'il n'a jamais été utilisé auparavant.

3.  **NFT Soulbound (ERC-721)**: Après une vérification réussie, un NFT `BioId` est créé pour l'utilisateur. Ce NFT est *soulbound* (lié à l'âme), ce qui signifie qu'il est non-transférable. Il est lié en permanence au portefeuille de l'utilisateur comme sa preuve d'identité numérique.

4.  **Jeton de Récompense (ERC-20)**: Pour inciter à la participation, le système récompense les utilisateurs avec des jetons `MyWorldToken` (MWT) après qu'ils ont réclamé leur identité avec succès. Ceci est géré par le contrat `BioId`, qui agit comme un distributeur.

## Architecture

```mermaid
graph TD
    subgraph Ordinateur de l'utilisateur
        A[1. Simulateur Python] -->|Capture l'iris| B(OpenCV);
        B -->|Génère le Hash| C{Hash Biométrique (SHA-256)};
        C -->|Envoie à la Blockchain| D[Middleware Web3.py];
    end

    subgraph Blockchain (ex: Testnet Sepolia)
        D -->|Appelle claimIdentity()| E[Contrat BioId (ERC-721)];
        E -->|Vérifie l'unicité| F{Mappings: Hashs & Adresses};
        F -- Si Unique --> G[Crée le NFT BioId];
        G --> H[Portefeuille de l'utilisateur];
        E -->|Déclenche le transfert| I[Contrat MyWorldToken (ERC-20)];
        I -->|Envoie 100 MWT| H[Portefeuille de l'utilisateur];
    end

    subgraph Vérification Locale (Hors ligne)
        J[2. Simulateur Python] -->|Scanne l'œil| K(Génère le jeton);
        K --> L[Base de données SQLite];
        K --> M[Génère le QR Code];
        M -- Contient --> N(ID de Référence);
        O[3. App de Vérification] -- Scanne --> M;
        O -- Utilise l'ID pour interroger --> L;
    end

    style A fill:#f9f,stroke:#333,stroke-width:2px
    style E fill:#bbf,stroke:#333,stroke-width:2px
    style I fill:#ccf,stroke:#333,stroke-width:2px
    style J fill:#f9f,stroke:#333,stroke-width:2px
```

## Fonctionnalités

-   **Simulation Biométrique Locale**: Utilise OpenCV pour détecter un œil via une webcam et simuler un scan.
-   **Génération de Jeton Local**: Crée un jeton d'authentification local et le sauvegarde dans une base de données SQLite pour une vérification hors ligne.
-   **QR Code Sécurisé**: Génère un QR code contenant un ID de référence unique, et non les données brutes, pour une vérification sécurisée.
-   **Identité Décentralisée**: Déploie un NFT ERC-721 non-transférable (`BioId`) comme identité numérique.
-   **Récompenses en Jetons**: Déploie un jeton ERC-20 (`MyWorldToken`) et le distribue automatiquement comme récompense pour la vérification d'identité.
-   **Projet Hardhat**: Environnement complet pour une compilation, un déploiement et des tests faciles des smart contracts.
-   **Scripts Modulaires**: Séparation claire entre la logique du simulateur biométrique et celle de l'interaction avec la blockchain.

## Structure du Projet

```
/bio-auth-token
├── contracts/            # Smart Contracts Solidity
│   ├── BioId.sol         # ERC-721 pour NFT d'Identité + Logique de Récompense
│   └── MyWorldToken.sol  # Jeton de Récompense ERC-20
├── scripts/              # Scripts Python & JavaScript
│   ├── bio_auth_simulator.py # App Python principale pour le scan
│   ├── blockchain_integration.py # Classe Python pour l'interaction Web3
│   └── deploy.js         # Script Hardhat pour déployer tous les contrats
├── test/                 # (Optionnel) Tests Hardhat pour les contrats
├── .env.example          # Fichier d'environnement d'exemple
├── .gitignore
├── hardhat.config.js     # Configuration Hardhat
├── LICENSE
├── package.json          # Dépendances Node.js
├── README.md             # Version anglaise du README
├── README.fr.md          # Ce fichier
└── requirements.txt      # Dépendances Python
```

## Prérequis

-   **Node.js**: v18 ou plus récent ([Télécharger](https://nodejs.org/))
-   **Python**: v3.8 ou plus récent ([Télécharger](https://www.python.org/))
-   **Git**: ([Télécharger](https://git-scm.com/))
-   **MetaMask**: Un portefeuille en extension de navigateur ([Télécharger](https://metamask.io/))
-   **Dépendances OpenCV**: Vous pourriez avoir besoin d'installer des bibliothèques système supplémentaires.
    -   Sur Ubuntu/Debian: `sudo apt-get install -y libgl1-mesa-glx`
    -   Sur Fedora: `sudo dnf install -y mesa-libGL`

## Installation et Configuration Étape par Étape

### 1. Cloner le Dépôt

```bash
git clone <url_du_depot>
cd bio-auth-token
```

### 2. Installer les Dépendances

D'abord, installez les dépendances Node.js pour l'environnement Hardhat.

```bash
npm install
```

Ensuite, configurez un environnement virtuel Python et installez les paquets requis.

```bash
# Créer un environnement virtuel
python3 -m venv venv

# Activez-le
source venv/bin/activate  # Sous Windows: .\venv\Scripts\activate

# Installer les paquets Python
pip install -r requirements.txt
```

### 3. Configurer les Variables d'Environnement

Créez un fichier `.env` en copiant le fichier d'exemple.

```bash
cp .env.example .env
```

Maintenant, modifiez le fichier `.env` avec vos propres informations :

-   **`RPC_URL`**: Obtenez-la depuis un service comme [Infura](https://infura.io/) ou [Alchemy](https://www.alchemy.com/). **Utilisez un testnet comme Sepolia.**
-   **`PRIVATE_KEY`**: Exportez la clé privée de votre portefeuille MetaMask. **IMPORTANT : Utilisez un portefeuille neuf et vide uniquement à des fins de test. N'exposez JAMAIS une clé privée détenant des fonds réels.**
-   Les adresses des contrats seront remplies après le déploiement.

### 4. Obtenir de l'ETH de Testnet

Pour déployer des contrats, vous aurez besoin de monnaie de testnet. Obtenez des ETH Sepolia gratuits depuis un "faucet" public comme :
-   [sepoliafaucet.com](https://sepoliafaucet.com/)
-   [infura.io/faucet/sepolia](https://www.infura.io/faucet/sepolia)

## Guide d'Utilisation

### 1. Déployer les Smart Contracts

Exécutez le script de déploiement Hardhat. Il compilera les contrats et les déploiera sur le réseau configuré (ex: Sepolia).

```bash
npx hardhat run scripts/deploy.js --network sepolia
```

Après un déploiement réussi, le script affichera les adresses des contrats. **Copiez ces adresses et collez-les dans votre fichier `.env`** :

```env
BIO_ID_CONTRACT=0xVotreAdresseDeContratBioId
MWT_CONTRACT=0xVotreAdresseDeContratMwt
```

### 2. Lancer le Simulateur Biométrique (Mode Local)

Ce mode simule le scan et sauvegarde le jeton dans une base de données locale. Il n'interagit **pas** avec la blockchain.

D'abord, téléchargez le modèle de détection d'œil d'OpenCV :

```bash
wget https://raw.githubusercontent.com/opencv/opencv/master/data/haarcascades/haarcascade_eye.xml
```

Maintenant, lancez le simulateur :

```bash
# Assurez-vous que votre environnement virtuel Python est actif
source venv/bin/activate

python scripts/bio_auth_simulator.py
```

-   Positionnez votre œil devant la webcam.
-   Appuyez sur **`S`** pour scanner et générer un jeton et un QR code.
-   Appuyez sur **`Q`** pour quitter.

### 3. Vérifier un Jeton Local

Après avoir généré un jeton, un `reference_id` est affiché. Vous pouvez utiliser la commande `verify` pour le rechercher dans la base de données locale.

```bash
python scripts/bio_auth_simulator.py verify <votre_reference_id>
```

### 4. Réclamer une Identité Décentralisée (Mode Blockchain)

Pour réclamer une véritable identité sur la blockchain, vous devez intégrer le script `blockchain_integration.py` avec le simulateur. L'exemple de code montre comment appeler la fonction `claimIdentity` avec le hash biométrique généré.

```python
# À l'intérieur de votre logique applicative...
from scripts.blockchain_integration import BlockchainIntegration

# 1. Générer le hash biométrique depuis le scan de l'iris
biometric_hash = "...votre_hash_généré..."

# 2. Initialiser la connexion à la blockchain (utilise .env)
blockchain = BlockchainIntegration()

# 3. Charger le contrat BioId
bio_id_contract = blockchain.load_contract(
    os.getenv("BIO_ID_CONTRACT"),
    "artifacts/contracts/BioId.sol/BioId.json" # Chemin vers l'ABI
)

# 4. Appeler la fonction de réclamation
tx_hash = blockchain.claim_identity(bio_id_contract, biometric_hash)

if tx_hash:
    print(f"Succès ! Identité réclamée dans la transaction : {tx_hash}")
```

## ⚠️ Avertissement

Ce projet est une **preuve de concept et un outil pédagogique**, et non un système de sécurité prêt pour la production. Le hachage biométrique effectué par ce script est une simulation. Une implémentation réelle nécessiterait du matériel spécialisé (comme l'Orb de Worldcoin) et des techniques cryptographiques avancées pour être sécurisée.

**N'utilisez pas ce code pour une application réelle impliquant des données sensibles ou de la valeur.**

## Auteur

**Bachir Bouhend**

Créateur et développeur principal du système Bio-Auth Token.

## Licence

Ce projet est sous licence MIT. Voir le fichier [LICENSE](LICENSE) pour plus de détails.

