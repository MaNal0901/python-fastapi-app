# Security notes – TP7

**Q3. Pourquoi faut-il épingler une version (@v4) plutôt que @main ?**
`@main` pointe vers la dernière version du code de l'action : elle peut changer à tout moment, sans que je m'en rende compte. Un changement cassant peut faire échouer mon workflow, et un code malveillant (compte du mainteneur piraté, dépendance compromise) serait exécuté automatiquement dans mon pipeline, avec accès au dépôt et aux secrets. `@v4` fige une version précise : le workflow est reproductible et le code exécuté ne change pas sans ma décision. Pour une sécurité maximale, on épingle même sur le SHA complet d'un commit.

**Q4. Le badge « créateur vérifié » garantit-il qu'une action est sûre ?**
Non. Le badge confirme seulement l'identité de l'éditeur, pas la qualité ni la sécurité du code. Le compte d'un éditeur vérifié peut être compromis, une version peut contenir une faille ou une dépendance vulnérable, et le code peut évoluer après la vérification. Il faut donc toujours épingler la version et rester vigilant.

**Q5. Deux vérifications avant d'utiliser, en production, une action d'un fournisseur inconnu**
1. Lire le code source de l'action (`action.yml` et les scripts) pour voir ce qu'elle fait réellement : appels réseau, accès aux secrets, commandes exécutées.
2. Évaluer le dépôt (étoiles, activité récente, issues ouvertes, licence, nombre de mainteneurs) et épingler la version sur le SHA complet d'un commit.