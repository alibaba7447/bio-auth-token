#!/usr/bin/env python3
"""
Blockchain Integration Script
Permet d'interagir avec les smart contracts BioId et MyWorldToken
"""

import os
import json
from web3 import Web3
from eth_account import Account
from dotenv import load_dotenv

# Charger les variables d'environnement
load_dotenv()

class BlockchainIntegration:
    """Classe pour gérer l'interaction avec la blockchain"""
    
    def __init__(self, rpc_url=None, private_key=None):
        """
        Initialise la connexion à la blockchain
        
        Args:
            rpc_url: URL du nœud RPC (par défaut depuis .env)
            private_key: Clé privée du compte (par défaut depuis .env)
        """
        self.rpc_url = rpc_url or os.getenv('RPC_URL', 'https://sepolia.infura.io/v3/YOUR_INFURA_KEY')
        self.private_key = private_key or os.getenv('PRIVATE_KEY')
        
        # Connexion à Web3
        self.w3 = Web3(Web3.HTTPProvider(self.rpc_url))
        
        if not self.w3.is_connected():
            raise Exception("❌ Impossible de se connecter à la blockchain")
        
        print(f"✓ Connecté à la blockchain")
        
        # Configurer le compte
        if self.private_key:
            self.account = Account.from_key(self.private_key)
            self.w3.eth.default_account = self.account.address
            print(f"✓ Compte configuré: {self.account.address}")
        else:
            print("⚠️  Aucune clé privée configurée")
            self.account = None
    
    def load_contract(self, contract_address, abi_file):
        """
        Charge un contrat depuis son adresse et son ABI
        
        Args:
            contract_address: Adresse du contrat déployé
            abi_file: Chemin vers le fichier ABI JSON
        
        Returns:
            Instance du contrat Web3
        """
        with open(abi_file, 'r') as f:
            abi = json.load(f)
        
        return self.w3.eth.contract(address=contract_address, abi=abi)
    
    def claim_identity(self, bio_id_contract, biometric_hash):
        """
        Réclame une identité sur le contrat BioId
        
        Args:
            bio_id_contract: Instance du contrat BioId
            biometric_hash: Hash biométrique (hex string)
        
        Returns:
            Transaction hash
        """
        if not self.account:
            raise Exception("Aucun compte configuré")
        
        # Convertir le hash en bytes32
        hash_bytes = bytes.fromhex(biometric_hash) if isinstance(biometric_hash, str) else biometric_hash
        
        print(f"\n🔄 Préparation de la transaction...")
        print(f"   Hash biométrique: 0x{biometric_hash[:16]}...")
        
        # Construire la transaction
        tx = bio_id_contract.functions.claimIdentity(hash_bytes).build_transaction({
            'from': self.account.address,
            'nonce': self.w3.eth.get_transaction_count(self.account.address),
            'gas': 500000,
            'gasPrice': self.w3.eth.gas_price
        })
        
        # Signer la transaction
        signed_tx = self.w3.eth.account.sign_transaction(tx, private_key=self.private_key)
        
        # Envoyer la transaction
        tx_hash = self.w3.eth.send_raw_transaction(signed_tx.rawTransaction)
        
        print(f"✓ Transaction envoyée: {tx_hash.hex()}")
        print(f"⏳ En attente de confirmation...")
        
        # Attendre la confirmation
        tx_receipt = self.w3.eth.wait_for_transaction_receipt(tx_hash)
        
        if tx_receipt['status'] == 1:
            print(f"✅ Transaction confirmée!")
            print(f"   Block: {tx_receipt['blockNumber']}")
            print(f"   Gas utilisé: {tx_receipt['gasUsed']}")
            
            # Extraire le tokenId depuis les événements
            event_signature_hash = self.w3.keccak(text="IdentityClaimed(address,uint256,bytes32,uint256)")
            for log in tx_receipt['logs']:
                if log['topics'][0] == event_signature_hash:
                    token_id = int(log['topics'][2].hex(), 16)
                    print(f"   NFT Token ID: {token_id}")
                    break
            
            return tx_hash.hex()
        else:
            print(f"❌ Transaction échouée")
            return None
    
    def check_identity_status(self, bio_id_contract, address):
        """
        Vérifie si une adresse a déjà réclamé une identité
        
        Args:
            bio_id_contract: Instance du contrat BioId
            address: Adresse à vérifier
        
        Returns:
            Tuple (has_claimed, token_id)
        """
        has_claimed = bio_id_contract.functions.hasClaimedIdentity(address).call()
        token_id = 0
        
        if has_claimed:
            token_id = bio_id_contract.functions.getTokenIdByAddress(address).call()
        
        return has_claimed, token_id
    
    def get_token_balance(self, token_contract, address):
        """
        Récupère le solde de jetons MWT d'une adresse
        
        Args:
            token_contract: Instance du contrat MyWorldToken
            address: Adresse à vérifier
        
        Returns:
            Solde en MWT (converti depuis wei)
        """
        balance_wei = token_contract.functions.balanceOf(address).call()
        balance_mwt = self.w3.from_wei(balance_wei, 'ether')
        return float(balance_mwt)


def main():
    """Fonction principale pour tester l'intégration"""
    
    print("\n" + "="*60)
    print("🔗 Test d'intégration Blockchain")
    print("="*60 + "\n")
    
    # Vérifier la configuration
    if not os.path.exists('.env'):
        print("⚠️  Fichier .env non trouvé")
        print("   Créez un fichier .env avec:")
        print("   RPC_URL=https://sepolia.infura.io/v3/YOUR_KEY")
        print("   PRIVATE_KEY=your_private_key")
        print("   BIO_ID_CONTRACT=contract_address")
        print("   MWT_CONTRACT=contract_address")
        return
    
    try:
        # Initialiser la connexion
        blockchain = BlockchainIntegration()
        
        # Charger les adresses des contrats
        bio_id_address = os.getenv('BIO_ID_CONTRACT')
        mwt_address = os.getenv('MWT_CONTRACT')
        
        if not bio_id_address or not mwt_address:
            print("⚠️  Adresses des contrats non configurées dans .env")
            return
        
        print(f"\n📋 Configuration:")
        print(f"   BioId Contract: {bio_id_address}")
        print(f"   MWT Contract: {mwt_address}")
        
        # Charger les contrats (nécessite les fichiers ABI)
        # bio_id = blockchain.load_contract(bio_id_address, 'contracts/BioId.abi.json')
        # mwt = blockchain.load_contract(mwt_address, 'contracts/MyWorldToken.abi.json')
        
        print("\n✓ Configuration valide")
        print("   Utilisez cette classe dans votre script de scan biométrique")
        
    except Exception as e:
        print(f"\n❌ Erreur: {e}")


if __name__ == "__main__":
    main()

