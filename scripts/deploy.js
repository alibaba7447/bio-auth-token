// Script de déploiement pour les contrats BioId et MyWorldToken
const hre = require("hardhat");
const { ethers } = require("hardhat");

async function main() {
  console.log("\n🚀 Déploiement des contrats Bio-Auth Token System...\n");

  // Récupérer le compte déployeur
  const [deployer] = await ethers.getSigners();
  console.log("📋 Compte déployeur:", deployer.address);
  
  const balance = await ethers.provider.getBalance(deployer.address);
  console.log("💰 Solde:", ethers.formatEther(balance), "ETH\n");

  // 1. Déployer MyWorldToken
  console.log("📦 Déploiement de MyWorldToken...");
  const initialSupply = 1000000; // 1 million de jetons
  
  const MyWorldToken = await ethers.getContractFactory("MyWorldToken");
  const mwt = await MyWorldToken.deploy(initialSupply);
  await mwt.waitForDeployment();
  
  const mwtAddress = await mwt.getAddress();
  console.log("✅ MyWorldToken déployé à:", mwtAddress);
  console.log("   Supply initiale:", initialSupply, "MWT\n");

  // 2. Déployer BioId
  console.log("📦 Déploiement de BioId...");
  
  const BioId = await ethers.getContractFactory("BioId");
  const bioId = await BioId.deploy(mwtAddress);
  await bioId.waitForDeployment();
  
  const bioIdAddress = await bioId.getAddress();
  console.log("✅ BioId déployé à:", bioIdAddress);
  
  // 3. Transférer des MWT au contrat BioId pour les récompenses
  console.log("\n💸 Transfer de MWT au contrat BioId pour les récompenses...");
  const rewardPoolAmount = ethers.parseEther("10000"); // 10,000 MWT
  
  const transferTx = await mwt.transfer(bioIdAddress, rewardPoolAmount);
  await transferTx.wait();
  
  console.log("✅ Transféré:", ethers.formatEther(rewardPoolAmount), "MWT");
  
  // 4. Vérifier les soldes
  const bioIdBalance = await mwt.balanceOf(bioIdAddress);
  console.log("   Solde du contrat BioId:", ethers.formatEther(bioIdBalance), "MWT");
  
  // 5. Afficher le résumé
  console.log("\n" + "=".repeat(60));
  console.log("📋 RÉSUMÉ DU DÉPLOIEMENT");
  console.log("=".repeat(60));
  console.log("MyWorldToken (MWT):", mwtAddress);
  console.log("BioId Contract:    ", bioIdAddress);
  console.log("Network:           ", hre.network.name);
  console.log("=".repeat(60));
  
  console.log("\n💡 Prochaines étapes:");
  console.log("1. Mettez à jour votre fichier .env avec ces adresses:");
  console.log(`   MWT_CONTRACT=${mwtAddress}`);
  console.log(`   BIO_ID_CONTRACT=${bioIdAddress}`);
  console.log("\n2. Si vous êtes sur un testnet, vérifiez vos contrats sur Etherscan:");
  console.log(`   npx hardhat verify --network ${hre.network.name} ${mwtAddress} ${initialSupply}`);
  console.log(`   npx hardhat verify --network ${hre.network.name} ${bioIdAddress} ${mwtAddress}`);
  console.log("\n3. Lancez le simulateur biométrique Python pour tester!\n");
}

// Gestion des erreurs
main()
  .then(() => process.exit(0))
  .catch((error) => {
    console.error("\n❌ Erreur lors du déploiement:", error);
    process.exit(1);
  });

