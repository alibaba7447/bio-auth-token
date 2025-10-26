// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

import "@openzeppelin/contracts/token/ERC721/ERC721.sol";
import "@openzeppelin/contracts/token/ERC20/IERC20.sol";
import "@openzeppelin/contracts/access/Ownable.sol";
import "@openzeppelin/contracts/utils/ReentrancyGuard.sol";

/**
 * @title BioId
 * @dev Système d'identité biométrique décentralisée
 * Émet un NFT unique pour chaque personne vérifiée et distribue des jetons MWT
 * Inspiré du système Proof of Personhood de Worldcoin
 */
contract BioId is ERC721, Ownable, ReentrancyGuard {
    
    // Compteur pour les IDs de NFT
    uint256 private _nextTokenId;
    
    // Le jeton ERC-20 distribué comme récompense
    IERC20 public immutable myWorldToken;
    
    // Montant de la récompense en MWT (avec 18 décimales)
    uint256 public claimAmount = 100 * 10**18; // 100 MWT
    
    // Mapping pour s'assurer qu'un hash biométrique n'est utilisé qu'une fois
    mapping(bytes32 => bool) private _isBiometricHashClaimed;
    
    // Mapping pour s'assurer qu'une adresse ne réclame qu'une fois
    mapping(address => bool) private _hasAddressClaimed;
    
    // Mapping pour lier un tokenId à son hash biométrique (pour audit)
    mapping(uint256 => bytes32) private _tokenIdToBiometricHash;
    
    // Mapping pour lier une adresse à son tokenId
    mapping(address => uint256) private _addressToTokenId;
    
    // Événements
    event IdentityClaimed(
        address indexed claimant, 
        uint256 indexed tokenId, 
        bytes32 indexed biometricHash,
        uint256 rewardAmount
    );
    
    event RewardAmountUpdated(uint256 oldAmount, uint256 newAmount);
    
    /**
     * @dev Constructeur
     * @param tokenAddress Adresse du contrat MyWorldToken
     */
    constructor(address tokenAddress) 
        ERC721("BioId NFT", "BID") 
        Ownable(msg.sender) 
    {
        require(tokenAddress != address(0), "Token address cannot be zero");
        myWorldToken = IERC20(tokenAddress);
        _nextTokenId = 1; // Commence à 1
    }
    
    /**
     * @dev Fonction principale pour réclamer une identité
     * @param biometricHash Hash SHA-256 des données biométriques de l'iris
     */
    function claimIdentity(bytes32 biometricHash) 
        public 
        nonReentrant 
    {
        require(biometricHash != bytes32(0), "Invalid biometric hash");
        require(!_hasAddressClaimed[msg.sender], "Address has already claimed an identity");
        require(!_isBiometricHashClaimed[biometricHash], "Biometric data has already been used");
        
        // Vérifier que le contrat a assez de jetons pour la récompense
        uint256 balance = myWorldToken.balanceOf(address(this));
        require(balance >= claimAmount, "Not enough MWT in contract for reward");
        
        // Marquer le hash et l'adresse comme utilisés
        _isBiometricHashClaimed[biometricHash] = true;
        _hasAddressClaimed[msg.sender] = true;
        
        // 1. Créer le NFT d'identité pour l'utilisateur
        uint256 tokenId = _nextTokenId++;
        _safeMint(msg.sender, tokenId);
        
        // Enregistrer les associations
        _tokenIdToBiometricHash[tokenId] = biometricHash;
        _addressToTokenId[msg.sender] = tokenId;
        
        // 2. Transférer les MWT de récompense
        require(
            myWorldToken.transfer(msg.sender, claimAmount),
            "Token transfer failed"
        );
        
        emit IdentityClaimed(msg.sender, tokenId, biometricHash, claimAmount);
    }
    
    /**
     * @dev Vérifie si une adresse a déjà réclamé une identité
     * @param account Adresse à vérifier
     * @return bool True si l'adresse a déjà réclamé
     */
    function hasClaimedIdentity(address account) public view returns (bool) {
        return _hasAddressClaimed[account];
    }
    
    /**
     * @dev Vérifie si un hash biométrique a déjà été utilisé
     * @param biometricHash Hash à vérifier
     * @return bool True si le hash a déjà été utilisé
     */
    function isBiometricHashUsed(bytes32 biometricHash) public view returns (bool) {
        return _isBiometricHashClaimed[biometricHash];
    }
    
    /**
     * @dev Récupère le tokenId associé à une adresse
     * @param account Adresse à vérifier
     * @return uint256 Le tokenId (0 si aucun)
     */
    function getTokenIdByAddress(address account) public view returns (uint256) {
        return _addressToTokenId[account];
    }
    
    /**
     * @dev Permet au propriétaire de mettre à jour le montant de la récompense
     * @param newAmount Nouveau montant (avec 18 décimales)
     */
    function setClaimAmount(uint256 newAmount) public onlyOwner {
        uint256 oldAmount = claimAmount;
        claimAmount = newAmount;
        emit RewardAmountUpdated(oldAmount, newAmount);
    }
    
    /**
     * @dev Permet au propriétaire de retirer les jetons MWT du contrat
     * @param amount Montant à retirer
     */
    function withdrawTokens(uint256 amount) public onlyOwner {
        require(
            myWorldToken.transfer(owner(), amount),
            "Token transfer failed"
        );
    }
    
    /**
     * @dev Retourne le nombre total d'identités créées
     * @return uint256 Nombre total de NFT émis
     */
    function totalIdentities() public view returns (uint256) {
        return _nextTokenId - 1;
    }
    
    /**
     * @dev Override pour empêcher le transfert des NFT d'identité
     * Les identités sont liées à une personne et ne peuvent pas être transférées
     */
    function _update(address to, uint256 tokenId, address auth)
        internal
        override
        returns (address)
    {
        address from = _ownerOf(tokenId);
        
        // Autoriser seulement le mint (from == address(0))
        // Bloquer tous les transferts après le mint
        if (from != address(0)) {
            require(to == address(0), "BioId NFTs are soulbound and cannot be transferred");
        }
        
        return super._update(to, tokenId, auth);
    }
}

