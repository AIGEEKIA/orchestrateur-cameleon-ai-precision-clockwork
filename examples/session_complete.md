# 🎯 Session Complète - Orchestrateur Caméléon

## 📋 Exemple d'utilisation étape par étape

### 🚀 **Démarrage**

```bash
cd versions/v1
python orchestrateur.py
```

### 📊 **Sortie attendue**

```
🔄 Outil dynamique chargé : creer_fichier
🔄 Outil dynamique chargé : ecrire_dans_fichier
🔄 Outil dynamique chargé : lire_contenu_fichier
🔄 Outil dynamique chargé : ajouter_au_fichier
🔄 Outil dynamique chargé : supprimer_fichier
🦎 Orchestrateur Caméléon - Démarrage du Tour du Chef
==================================================
🔄 Liste vide - Mode Planification
🎯 PHASE ACTUELLE : production
📋 MISSION : Construire un site web portfolio en collaboration avec le Superviseur.
🔄 DERNIÈRE TÂCHE TERMINÉE : Aucune
🏭 PHASE PRODUCTION - Consultation interactive du superviseur
==================== 📋 PROMPT POUR LE PLANIFICATEUR IA 📋 ====================
**Tu es un Planificateur de Projet IA.** Ta seule tâche est de fournir la prochaine instruction pour un agent logiciel, basée sur le contexte ci-dessous.

**Contexte Actuel :**
- Mission : Construire un site web portfolio en collaboration avec le Superviseur.
- Outils Disponibles : ['creer_fichier', 'ecrire_dans_fichier', 'lire_contenu_fichier', 'ajouter_au_fichier', 'supprimer_fichier']
- Dernière Tâche Terminée : Aucune

**Format de Réponse Strict (uniquement la commande) :**
Exemple de réponse attendue : creer_fichier 'index.html'
---
**Prochaine instruction :**
Copiez le bloc, obtenez la réponse du LLM, collez-la ici >
```

## 🎯 **Instructions à donner**

### **1. Créer un fichier HTML**

**Réponse :** `creer_fichier 'portfolio.html'`

**Résultat attendu :**

```
🔧 EXÉCUTION DE : creer_fichier 'portfolio.html'
   Action reconnue : 'creer_fichier', Fichier : 'portfolio.html'
✅ Outil 'creer_fichier' : Fichier 'portfolio.html' vérifié/créé avec succès.
✅ Tâche exécutée avec succès.
💾 Mémoire mise à jour. Tâche terminée : creer_fichier 'portfolio.html'
📊 État: operationnel | Tâches complétées: 1
```

### **2. Écrire du contenu HTML**

**Réponse :** `ecrire_dans_fichier 'portfolio.html'`

**Processus :**

1. La machine demande le contenu
2. Créer le fichier `instruction.txt` avec :

```html
<!DOCTYPE html>
<html lang="fr">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Portfolio - AIGEEKIA (LM)</title>
    <link rel="stylesheet" href="style.css" />
  </head>
  <body>
    <header>
      <h1>🦎 Orchestrateur Caméléon</h1>
      <p>Horlogerie de Précision IA</p>
    </header>

    <main>
      <section>
        <h2>🔬 Innovation Technique</h2>
        <p>Machine autonome auto-apprenante développée par AIGEEKIA (LM)</p>
      </section>

      <section>
        <h2>⚙️ Fonctionnalités</h2>
        <ul>
          <li>Auto-apprentissage</li>
          <li>Persistance d'état</li>
          <li>Planification automatique</li>
          <li>Collaboration intelligente</li>
        </ul>
      </section>
    </main>

    <footer>
      <p>© 2024 AIGEEKIA (LM) - Orchestrateur Caméléon</p>
    </footer>
  </body>
</html>
```

3. Appuyer sur Entrée

**Résultat attendu :**

```
💡 L'action 'ecrire_dans_fichier' nécessite du contenu.
   Veuillez coller le contenu pour 'portfolio.html' dans 'instruction.txt', puis appuyez sur Entrée...
✅ Outil 'ecrire_dans_fichier' : Contenu écrit avec succès dans 'portfolio.html'.
✅ Tâche exécutée avec succès.
💾 Mémoire mise à jour. Tâche terminée : ecrire_dans_fichier 'portfolio.html'
```

### **3. Créer le fichier CSS**

**Réponse :** `creer_fichier 'style.css'`

### **4. Ajouter les styles CSS**

**Réponse :** `ecrire_dans_fichier 'style.css'`

**Contenu pour `instruction.txt` :**

```css
/* Style de base pour le corps de la page */
body {
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica,
    Arial, sans-serif;
  line-height: 1.6;
  margin: 0;
  padding: 20px;
  background-color: #f0f2f5;
  color: #1c1e21;
}

/* Style de l'en-tête */
header {
  background-color: #ffffff;
  border-bottom: 1px solid #dddfe2;
  padding: 20px;
  margin-bottom: 20px;
  text-align: center;
  border-radius: 8px;
}

header h1 {
  margin: 0;
  font-size: 2em;
  color: #0d1d3c;
}

/* Style des sections principales */
main {
  max-width: 800px;
  margin: 0 auto;
}

section {
  background-color: #ffffff;
  padding: 20px;
  margin-bottom: 20px;
  border-radius: 8px;
  border: 1px solid #dddfe2;
}

h2 {
  border-bottom: 2px solid #0d1d3c;
  padding-bottom: 10px;
  color: #0d1d3c;
}

/* Style du pied de page */
footer {
  text-align: center;
  margin-top: 40px;
  font-size: 0.9em;
  color: #606770;
}
```

### **5. Vérifier le résultat**

**Réponse :** `lire_contenu_fichier 'portfolio.html'`

**Résultat attendu :**

```
🔧 EXÉCUTION DE : lire_contenu_fichier 'portfolio.html'
   Action reconnue : 'lire_contenu_fichier', Fichier : 'portfolio.html'
✅ Outil 'lire_contenu_fichier' : Contenu de 'portfolio.html' lu avec succès.
   contenu lu : <!DOCTYPE html>...
✅ Tâche exécutée avec succès.
```

## 🎯 **Séquence complète d'instructions**

1. `creer_fichier 'portfolio.html'`
2. `ecrire_dans_fichier 'portfolio.html'` (avec contenu HTML)
3. `creer_fichier 'style.css'`
4. `ecrire_dans_fichier 'style.css'` (avec contenu CSS)
5. `lire_contenu_fichier 'portfolio.html'`
6. `lire_contenu_fichier 'style.css'`

## 🏆 **Résultat final**

Vous aurez créé un portfolio web complet avec :

- ✅ Fichier HTML structuré
- ✅ Styles CSS modernes
- ✅ Contenu professionnel
- ✅ Attribution à AIGEEKIA (LM)

## 🚀 **Prochaines étapes**

1. Ouvrir `portfolio.html` dans un navigateur
2. Vérifier le rendu
3. Modifier le contenu si nécessaire
4. Partager votre création !

---

**💡 Conseil :** Gardez cette session comme exemple pour vos utilisateurs !
