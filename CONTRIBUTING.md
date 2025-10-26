# Guide de Contribution / Contributing Guide

[English version below](#english-version)

---

## 🇫🇷 Version Française

Merci de votre intérêt pour contribuer au projet **Bio-Auth Token System** ! Nous accueillons toutes les contributions, qu'il s'agisse de corrections de bugs, de nouvelles fonctionnalités, d'améliorations de la documentation ou de suggestions.

### Comment Contribuer

#### 1. Forker le Dépôt

Cliquez sur le bouton "Fork" en haut à droite de la page du dépôt GitHub pour créer votre propre copie du projet.

#### 2. Cloner Votre Fork

```bash
git clone https://github.com/VOTRE_NOM_UTILISATEUR/bio-auth-token.git
cd bio-auth-token
```

#### 3. Créer une Branche

Créez une nouvelle branche pour votre contribution :

```bash
git checkout -b feature/ma-nouvelle-fonctionnalite
```

Utilisez un nom descriptif :
- `feature/` pour les nouvelles fonctionnalités
- `fix/` pour les corrections de bugs
- `docs/` pour les modifications de documentation

#### 4. Faire Vos Modifications

Effectuez vos modifications en suivant les bonnes pratiques du projet.

#### 5. Tester Vos Modifications

Assurez-vous que votre code fonctionne correctement :

```bash
# Pour les smart contracts
npx hardhat test

# Pour le code Python
python scripts/bio_auth_simulator.py
```

#### 6. Commiter Vos Changements

```bash
git add .
git commit -m "feat: description claire de votre modification"
```

Utilisez des messages de commit conventionnels :
- `feat:` pour une nouvelle fonctionnalité
- `fix:` pour une correction de bug
- `docs:` pour la documentation
- `style:` pour le formatage du code
- `refactor:` pour la refactorisation
- `test:` pour l'ajout de tests

#### 7. Pousser Vers Votre Fork

```bash
git push origin feature/ma-nouvelle-fonctionnalite
```

#### 8. Créer une Pull Request

Allez sur votre fork sur GitHub et cliquez sur "New Pull Request". Décrivez clairement vos modifications et leur objectif.

### Directives de Code

#### Python

- Suivez les conventions [PEP 8](https://peps.python.org/pep-0008/)
- Utilisez des docstrings pour documenter les fonctions
- Ajoutez des commentaires pour les sections complexes

#### Solidity

- Suivez le [Solidity Style Guide](https://docs.soliditylang.org/en/latest/style-guide.html)
- Documentez les fonctions avec NatSpec
- Optimisez pour la sécurité et l'efficacité du gas

#### JavaScript

- Utilisez ES6+ moderne
- Suivez les conventions de nommage cohérentes
- Commentez les sections non évidentes

### Signaler des Bugs

Si vous trouvez un bug, veuillez créer une issue avec :
- Une description claire du problème
- Les étapes pour reproduire le bug
- Le comportement attendu vs le comportement observé
- Votre environnement (OS, versions de Node.js/Python, etc.)

### Proposer des Fonctionnalités

Pour proposer une nouvelle fonctionnalité :
1. Créez une issue avec le label "enhancement"
2. Décrivez clairement la fonctionnalité et son utilité
3. Attendez les retours avant de commencer l'implémentation

### Code de Conduite

Soyez respectueux, inclusif et professionnel dans toutes vos interactions. Ce projet suit le [Contributor Covenant Code of Conduct](https://www.contributor-covenant.org/).

---

## 🇬🇧 English Version

Thank you for your interest in contributing to the **Bio-Auth Token System** project! We welcome all contributions, whether bug fixes, new features, documentation improvements, or suggestions.

### How to Contribute

#### 1. Fork the Repository

Click the "Fork" button at the top right of the GitHub repository page to create your own copy of the project.

#### 2. Clone Your Fork

```bash
git clone https://github.com/YOUR_USERNAME/bio-auth-token.git
cd bio-auth-token
```

#### 3. Create a Branch

Create a new branch for your contribution:

```bash
git checkout -b feature/my-new-feature
```

Use a descriptive name:
- `feature/` for new features
- `fix/` for bug fixes
- `docs/` for documentation changes

#### 4. Make Your Changes

Make your modifications following the project's best practices.

#### 5. Test Your Changes

Ensure your code works correctly:

```bash
# For smart contracts
npx hardhat test

# For Python code
python scripts/bio_auth_simulator.py
```

#### 6. Commit Your Changes

```bash
git add .
git commit -m "feat: clear description of your change"
```

Use conventional commit messages:
- `feat:` for a new feature
- `fix:` for a bug fix
- `docs:` for documentation
- `style:` for code formatting
- `refactor:` for refactoring
- `test:` for adding tests

#### 7. Push to Your Fork

```bash
git push origin feature/my-new-feature
```

#### 8. Create a Pull Request

Go to your fork on GitHub and click "New Pull Request". Clearly describe your changes and their purpose.

### Code Guidelines

#### Python

- Follow [PEP 8](https://peps.python.org/pep-0008/) conventions
- Use docstrings to document functions
- Add comments for complex sections

#### Solidity

- Follow the [Solidity Style Guide](https://docs.soliditylang.org/en/latest/style-guide.html)
- Document functions with NatSpec
- Optimize for security and gas efficiency

#### JavaScript

- Use modern ES6+
- Follow consistent naming conventions
- Comment non-obvious sections

### Reporting Bugs

If you find a bug, please create an issue with:
- A clear description of the problem
- Steps to reproduce the bug
- Expected behavior vs observed behavior
- Your environment (OS, Node.js/Python versions, etc.)

### Proposing Features

To propose a new feature:
1. Create an issue with the "enhancement" label
2. Clearly describe the feature and its usefulness
3. Wait for feedback before starting implementation

### Code of Conduct

Be respectful, inclusive, and professional in all your interactions. This project follows the [Contributor Covenant Code of Conduct](https://www.contributor-covenant.org/).

