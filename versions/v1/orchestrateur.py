import json
import time
import os
import re
import sys
from datetime import datetime

# ROADMAP DE FORMATION - Programme de formation de l'Orchestrateur
ROADMAP_FORMATION = [
    "Construire l'outil : creer_fichier",
    "Construire l'outil : ecrire_dans_fichier",
    "Construire l'outil : lire_contenu_fichier",
    "Construire l'outil : ajouter_au_fichier",
    "Construire l'outil : supprimer_fichier"
]

# TOOLBOX - Caisse à outils de l'Orchestrateur Caméléon
def creer_fichier(nom_fichier):
    """Crée réellement un fichier vide"""
    try:
        with open(nom_fichier, 'w', encoding='utf-8') as f:
            f.write("")
        print(f"✅ Fichier créé avec succès : {nom_fichier}")
        return True
    except Exception as e:
        print(f"❌ Erreur lors de la création du fichier {nom_fichier}: {e}")
        return False

def ecrire_dans_fichier(nom_fichier, contenu=""):
    """Écrit du contenu dans un fichier"""
    try:
        with open(nom_fichier, 'w', encoding='utf-8') as f:
            f.write(contenu)
        print(f"✅ Contenu écrit dans le fichier : {nom_fichier}")
        return True
    except Exception as e:
        print(f"❌ Erreur lors de l'écriture dans {nom_fichier}: {e}")
        return False

def lire_contenu_fichier(nom_fichier):
    """Lit le contenu d'un fichier"""
    try:
        with open(nom_fichier, 'r', encoding='utf-8') as f:
            contenu = f.read()
        print(f"✅ Contenu lu du fichier : {nom_fichier}")
        return contenu
    except Exception as e:
        print(f"❌ Erreur lors de la lecture de {nom_fichier}: {e}")
        return None

def ajouter_au_fichier(nom_fichier, contenu=""):
    """Ajoute du contenu à la fin d'un fichier"""
    try:
        with open(nom_fichier, 'a', encoding='utf-8') as f:
            f.write(contenu)
        print(f"✅ Contenu ajouté au fichier : {nom_fichier}")
        return True
    except Exception as e:
        print(f"❌ Erreur lors de l'ajout dans {nom_fichier}: {e}")
        return False

def supprimer_fichier(nom_fichier):
    """Supprime un fichier"""
    try:
        os.remove(nom_fichier)
        print(f"✅ Fichier supprimé : {nom_fichier}")
        return True
    except Exception as e:
        print(f"❌ Erreur lors de la suppression de {nom_fichier}: {e}")
        return False

# Dictionnaire des outils disponibles
toolbox = {
    "creer_fichier": creer_fichier,
    "ecrire_dans_fichier": ecrire_dans_fichier,
    "lire_contenu_fichier": lire_contenu_fichier,
    "ajouter_au_fichier": ajouter_au_fichier,
    "supprimer_fichier": supprimer_fichier
}

class OrchestrateurCameleon:
    def __init__(self):
        self.etat_fichier = "project_state.json"
        self.etat_projet = self.charger_etat()
        self.derniere_tache_completee = None
        self.charger_tools_dynamiques()
    
    def charger_tools_dynamiques(self):
        """Charge les outils dynamiques depuis tools.py s'il existe"""
        try:
            if os.path.exists("tools.py"):
                import importlib.util
                spec = importlib.util.spec_from_file_location("tools", "tools.py")
                tools_module = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(tools_module)
                
                # Ajouter les nouvelles fonctions à la toolbox
                for nom, fonction in tools_module.__dict__.items():
                    if callable(fonction) and not nom.startswith('__'):
                        toolbox[nom] = fonction
                        print(f"🔄 Outil dynamique chargé : {nom}")
        except Exception as e:
            print(f"⚠️ Erreur lors du chargement des outils dynamiques : {e}")
    
    def charger_etat(self):
        """Charge l'état du projet depuis le fichier JSON"""
        try:
            if os.path.exists(self.etat_fichier):
                with open(self.etat_fichier, 'r', encoding='utf-8') as f:
                    return json.load(f)
            else:
                return self.etat_initial()
        except Exception as e:
            print(f"Erreur lors du chargement de l'état: {e}")
            return self.etat_initial()
    
    def etat_initial(self):
        """Retourne l'état initial du projet"""
        return {
            "nom_projet": "Auto-Construction de l'Orchestrateur Caméléon",
            "mission_actuelle": "Construire les outils de base pour manipuler des fichiers.",
            "phase_actuelle": "formation",
            "etat_systeme": "en_attente_de_tache",
            "taches_completes": 0,
            "prochaines_taches": [
                {
                    "id": "tache_001",
                    "description": "Construire l'outil : creer_fichier",
                    "statut": "À faire"
                }
            ],
            "outils_disponibles": [],
            "derniere_tache_terminee": "Aucune"
        }
    
    def sauvegarder_etat(self):
        """Sauvegarde l'état du projet dans le fichier JSON"""
        try:
            with open(self.etat_fichier, 'w', encoding='utf-8') as f:
                json.dump(self.etat_projet, f, indent=2, ensure_ascii=False)
        except Exception as e:
            print(f"Erreur lors de la sauvegarde: {e}")
    
    def consulter_llm_via_superviseur(self, prompt):
        """Consulte le LLM via le superviseur de manière interactive"""
        print("\n==================== 🧠 PROMPT POUR LE SUPERVISEUR 🧠 ====================")
        print(prompt)
        print("==========================================================================")
        
        # Attendre la réponse du superviseur
        reponse = input("Copiez/collez la réponse du LLM et appuyez sur Entrée > ")
        
        print(f"🤖 Réponse reçue du LLM : {reponse}")
        return reponse
    
    def demander_prochaine_tache_au_superviseur(self):
        """Construit un prompt qui force le LLM à répondre dans un format strict."""
        prompt = f"""==================== 📋 PROMPT POUR LE PLANIFICATEUR IA 📋 ====================
**Tu es un Planificateur de Projet IA.** Ta seule tâche est de fournir la prochaine instruction pour un agent logiciel, basée sur le contexte ci-dessous.

**Contexte Actuel :**
- Mission : {self.etat_projet.get('mission_actuelle', 'Non définie')}
- Outils Disponibles : {self.etat_projet.get('outils_disponibles', [])}
- Dernière Tâche Terminée : {self.etat_projet.get('derniere_tache_terminee', 'Aucune')}

**Format de Réponse Strict (uniquement la commande) :**
Exemple de réponse attendue : creer_fichier 'index.html'
---
**Prochaine instruction :**
"""
        print(prompt)
        # On ne retourne que la description brute
        return input("Copiez le bloc, obtenez la réponse du LLM, collez-la ici > ").strip()
    
    def extraire_nom_outil(self, description_tache):
        """Extrait le nom de l'outil à partir de la description de la tâche"""
        if "Construire l'outil :" in description_tache:
            # Extraire le nom de l'outil après "Construire l'outil :"
            nom_outil = description_tache.split(":")[1].strip()
            return nom_outil
        return None
    
    def mettre_a_jour_memoire_si_succes(self, tache_reussie):
        """Met à jour l'état du projet APRES une tâche réussie."""
        self.etat_projet["taches_completes"] += 1
        self.etat_projet["derniere_tache_terminee"] = tache_reussie['description']
        self.etat_projet["etat_systeme"] = "operationnel"
        print(f"💾 Mémoire mise à jour. Tâche terminée : {tache_reussie['description']}")
    
    def planifier_nouvelle_tache(self):
        """Déduit et retourne une nouvelle tâche logique selon la phase actuelle"""
        phase_actuelle = self.etat_projet.get("phase_actuelle", "formation")
        mission = self.etat_projet["mission_actuelle"]
        taches_completes = self.etat_projet["taches_completes"]
        outils_disponibles = self.etat_projet.get("outils_disponibles", [])
        derniere_tache_terminee = self.etat_projet.get("derniere_tache_terminee", "Aucune")
        
        print(f"🎯 PHASE ACTUELLE : {phase_actuelle}")
        print(f"📋 MISSION : {mission}")
        print(f"🔄 DERNIÈRE TÂCHE TERMINÉE : {derniere_tache_terminee}")
        
        # SI phase_actuelle est "formation"
        if phase_actuelle == "formation":
            print("🎓 PHASE FORMATION - Recherche d'outils à apprendre")
            
            # Obtenir la liste des outils actuellement chargés dans la toolbox
            outils_charges = list(toolbox.keys())
            print(f"🔍 Outils chargés dans la toolbox : {outils_charges}")
            print(f"📋 Outils disponibles dans l'état : {outils_disponibles}")
            
            # Parcourir la ROADMAP_FORMATION pour trouver la prochaine tâche à apprendre
            for tache_roadmap in ROADMAP_FORMATION:
                nom_outil = self.extraire_nom_outil(tache_roadmap)
                
                if nom_outil:
                    # Vérifier si cet outil est déjà connu
                    if nom_outil not in outils_charges and nom_outil not in outils_disponibles:
                        print(f"🎯 Prochaine tâche identifiée : {tache_roadmap}")
                        print(f"📝 Outil à apprendre : {nom_outil}")
                        
                        nouvelle_tache = {
                            "id": f"tache_{self.etat_projet['taches_completes'] + 1:03d}",
                            "description": tache_roadmap,
                            "statut": "À faire"
                        }
                        
                        print(f"📋 PLANIFICATION : Nouvelle tâche créée - {nouvelle_tache['description']}")
                        return nouvelle_tache
                    else:
                        print(f"✅ Outil '{nom_outil}' déjà maîtrisé, je passe au suivant")
            
            # Si on arrive ici, tous les outils de la roadmap sont maîtrisés
            print("🎓 Tous les outils de la roadmap sont maîtrisés !")
            nouvelle_tache = {
                "id": f"tache_{self.etat_projet['taches_completes'] + 1:03d}",
                "description": "Directive - Passer en phase de production",
                "statut": "À faire"
            }
            
            print(f"📋 PLANIFICATION : Directive de transition - {nouvelle_tache['description']}")
            return nouvelle_tache
        
        # SI phase_actuelle est "production"
        elif phase_actuelle == "production":
            print("🏭 PHASE PRODUCTION - Consultation interactive du superviseur")
            
            # Demander la prochaine tâche au superviseur
            nouvelle_tache_description = self.demander_prochaine_tache_au_superviseur()
            
            if nouvelle_tache_description and nouvelle_tache_description.strip():
                nouvelle_tache = {
                    "id": f"tache_{self.etat_projet['taches_completes'] + 1:03d}",
                    "description": nouvelle_tache_description.strip(),
                    "statut": "À faire"
                }
                
                print(f"📋 PLANIFICATION : Tâche de production créée - {nouvelle_tache['description']}")
                return nouvelle_tache
            else:
                print("⚠️ Aucune tâche reçue du superviseur")
                return None
        
        # Cas par défaut (ne devrait pas arriver)
        else:
            print(f"⚠️ Phase inconnue : {phase_actuelle}")
            return None
    
    def verifier_competence_acquise(self, description_tache):
        """Vérifie si la compétence demandée est déjà acquise"""
        nom_outil = self.extraire_nom_outil(description_tache)
        
        if nom_outil:
            # Vérifier dans la toolbox
            if nom_outil in toolbox:
                return nom_outil
            
            # Vérifier dans les outils disponibles de l'état
            outils_disponibles = self.etat_projet.get("outils_disponibles", [])
            if nom_outil in outils_disponibles:
                return nom_outil
        
        return None
    
    def mode_apprentissage(self, description_tache):
        """Mode d'apprentissage pour enrichir la toolbox via fichier"""
        print(f"🎓 MODE APPRENTISSAGE ACTIVÉ")
        print(f"👨‍🏫 SUPERVISEUR, j'ai besoin d'apprendre : {description_tache}")
        print("📝 Veuillez écrire le code Python complet et fonctionnel pour la fonction dans un fichier nommé 'lecon.py'.")
        print("💡 Une fois le fichier sauvegardé, appuyez simplement sur Entrée ici pour que je l'assimile.")
        print("⏸️ En attente...")
        
        # Attendre que l'utilisateur appuie sur Entrée
        input("Appuyez sur Entrée quand le fichier lecon.py est prêt : ")
        
        try:
            # Vérifier que le fichier lecon.py existe
            if not os.path.exists("lecon.py"):
                print("❌ Fichier lecon.py non trouvé. Apprentissage annulé.")
                return False
            
            # Lire le contenu du fichier lecon.py
            with open("lecon.py", "r", encoding="utf-8") as f:
                code_lecon = f.read()
            
            if not code_lecon.strip():
                print("❌ Fichier lecon.py vide. Apprentissage annulé.")
                return False
            
            print("📖 Lecture du fichier lecon.py...")
            print(f"📄 Contenu lu :\n{code_lecon}")
            
            # Ajouter le contenu à la fin du fichier tools.py
            with open("tools.py", "a", encoding="utf-8") as f:
                f.write(f"\n# Leçon ajoutée dynamiquement\n{code_lecon}\n")
            
            print("✅ Code ajouté à tools.py")
            
            # Supprimer le fichier lecon.py
            os.remove("lecon.py")
            print("🗑️ Fichier lecon.py supprimé")
            
            # Recharger les outils pour vérifier que le nouveau code est valide
            print("🔄 Rechargement de la toolbox...")
            self.charger_tools_dynamiques()
            
            print("✅ Nouvelle compétence assimilée avec succès !")
            return True
            
        except Exception as e:
            print(f"❌ Erreur lors de l'apprentissage : {e}")
            return False
    
    def executer_tache(self, tache):
        """Exécute une tâche de manière propre et séquentielle."""
        description = tache['description']
        print(f"🔧 EXÉCUTION DE : {description}")

        
        # BLOC 1 : GESTION DES DIRECTIVES (changements de phase, fin, etc.)
        if description.startswith("Directive -"):
            print("🎯 Détection d'une directive...")

            # D'abord, on considère que la directive est une tâche réussie et on met à jour la mémoire
            self.mettre_a_jour_memoire_si_succes(tache)

            # Ensuite, on traite la directive spécifique
            if "Terminer le projet" in description:
                print(f"🏆 MISSION ACCOMPLIE : {self.etat_projet.get('nom_projet', 'Projet')} est terminé !")
                
                # On met la phase sur "termine" comme état final
                self.etat_projet['phase_actuelle'] = 'termine'
                
                # On sauvegarde cet état absolument final avant de quitter
                self.sauvegarder_etat()
                
                # Et on arrête le script
                sys.exit("Travail terminé.")

            # Si c'était une autre directive qui ne termine pas le script (ex: changer de mission)
            # on sauvegarde l'état mis à jour avant de continuer le tour suivant.
            else:
                print(f"✅ Directive '{description}' traitée.")
                self.sauvegarder_etat()

            return # On sort de la fonction executer_tache car la directive a été traitée
            
  

        # BLOC 2 : GESTION DE L'APPRENTISSAGE
        if description.startswith("Construire l'outil :"):
            print("🎓 Détection d'une tâche d'apprentissage...")
            if not self.verifier_competence_acquise(description):
                self.mode_apprentissage(description)
            else:
                print("✅ Compétence déjà acquise.")
            self.mettre_a_jour_memoire_si_succes(tache) # On met à jour
            return

        # BLOC 3 : GESTION DES COMMANDES STANDARD (le reste)
        match = re.match(r"(\w+)\s+'([^']*)'", description)
        if not match:
            print(f"❌ ERREUR DE SYNTAXE : La commande '{description}' est invalide.")
            print("   Format attendu : action 'nom_du_fichier'. La tâche est ignorée.")
            return # On ne fait rien et on ne met pas la mémoire à jour

        action, argument_fichier = match.groups()
        print(f"   Action reconnue : '{action}', Fichier : '{argument_fichier}'")

        if action not in toolbox:
            print(f"❌ ERREUR D'OUTIL : L'outil '{action}' est inconnu. La tâche est ignorée.")
            return

        try:
            outil = toolbox[action]
            succes = False

            if action in ["ecrire_dans_fichier", "ajouter_au_fichier"]:
                print(f"💡 L'action '{action}' nécessite du contenu.")
                input(f"   Veuillez coller le contenu pour '{argument_fichier}' dans 'instruction.txt', puis appuyez sur Entrée...")
                
                if os.path.exists("instruction.txt"):
                    with open('instruction.txt', 'r', encoding='utf-8') as f:
                        contenu = f.read()
                    succes = outil(argument_fichier, contenu)
                    os.remove("instruction.txt")
                else:
                    print("❌ ERREUR : Fichier 'instruction.txt' introuvable.")
                    succes = False
            else:
                # Pour creer_fichier, lire_contenu_fichier, supprimer_fichier
                resultat = outil(argument_fichier)
                if action == 'lire_contenu_fichier':
                    print(f"   contenu lu : {resultat}")
                succes = True # Supposant que si ça ne lève pas d'exception, c'est un succès

            if succes:
                print(f"✅ Tâche exécutée avec succès.")
                self.mettre_a_jour_memoire_si_succes(tache) # MISE À JOUR ICI UNIQUEMENT

        except Exception as e:
            print(f"❌ ERREUR INATTENDUE pendant l'exécution de '{action}': {e}")
    
    def tour_du_chef(self):
        """Boucle principale de l'orchestrateur"""
        print("🦎 Orchestrateur Caméléon - Démarrage du Tour du Chef")
        print("=" * 50)
        
        while True:
            try:
                # DÉBUT DE LA BOUCLE INFINIE
                self.etat_projet = self.charger_etat()
                
                # Recharger les outils dynamiques au début de chaque tour
                self.charger_tools_dynamiques()
                
                # Vérification principale
                if not self.etat_projet["prochaines_taches"]:
                    # Il n'y a rien à faire, on doit planifier
                    print("🔄 Liste vide - Mode Planification")
                    nouvelle_tache = self.planifier_nouvelle_tache()
                    
                    if nouvelle_tache is not None:
                        # On a réussi à planifier ! Pas besoin de finir le tour. On continue.
                        self.etat_projet["prochaines_taches"].append(nouvelle_tache)
                        print("✅ Planification réussie - Continuation immédiate")
                    else:
                        # La planification a échoué, on n'a vraiment plus rien à faire.
                        print("❌ Planification échouée. Attente.")
                        self.sauvegarder_etat()
                        time.sleep(10)  # Pause
                        continue  # Passe au tour suivant de la boucle infinie
                
                # Si on arrive ici, ça veut dire qu'il y a (maintenant) au moins une tâche à faire.
                tache_a_faire = self.etat_projet["prochaines_taches"].pop(0)  # On prend la première tâche
                self.executer_tache(tache_a_faire)
                
                # Sauvegarde de l'état
                self.sauvegarder_etat()
                
                # Affichage du statut
                print(f"📊 État: {self.etat_projet['etat_systeme']} | Tâches complétées: {self.etat_projet['taches_completes']}")
                print("-" * 30)
                
                # Pause entre les tours
                time.sleep(2)
                
            except KeyboardInterrupt:
                print("\n🛑 Arrêt demandé par l'utilisateur")
                break
            except Exception as e:
                print(f"❌ Erreur dans le Tour du Chef: {e}")
                time.sleep(5)

if __name__ == "__main__":
    orchestrateur = OrchestrateurCameleon()
    orchestrateur.tour_du_chef()
