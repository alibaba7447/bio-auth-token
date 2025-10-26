// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

import "@openzeppelin/contracts/token/ERC20/ERC20.sol";
import "@openzeppelin/contracts/access/Ownable.sol";

/**
 * @title MyWorldToken
 * @dev Jeton ERC-20 de récompense pour l'authentification biométrique
 * Similaire au jeton WLD de Worldcoin
 */
contract MyWorldToken is ERC20, Ownable {
    
    // Événement émis lors de la création de nouveaux jetons
    event TokensMinted(address indexed to, uint256 amount);
    
    /**
     * @dev Constructeur qui crée l'offre initiale de jetons
     * @param initialSupply Nombre de jetons à créer (sans les décimales)
     */
    constructor(uint256 initialSupply) ERC20("MyWorldToken", "MWT") Ownable(msg.sender) {
        // Créer l'offre initiale et l'attribuer au déployeur
        _mint(msg.sender, initialSupply * 10 ** decimals());
    }
    
    /**
     * @dev Permet au propriétaire de créer de nouveaux jetons
     * @param to Adresse qui recevra les jetons
     * @param amount Nombre de jetons à créer (avec les décimales)
     */
    function mint(address to, uint256 amount) public onlyOwner {
        _mint(to, amount);
        emit TokensMinted(to, amount);
    }
    
    /**
     * @dev Permet de brûler (détruire) des jetons
     * @param amount Nombre de jetons à brûler
     */
    function burn(uint256 amount) public {
        _burn(msg.sender, amount);
    }
}

