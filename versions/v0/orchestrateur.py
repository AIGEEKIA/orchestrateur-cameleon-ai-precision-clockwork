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

# ROADMAP PORTFOLIO - Feuille de route du projet portfolio
ROADMAP_PORTFOLIO = [
    "Créer le fichier 'index.html'",
    "Créer le fichier 'style.css'",
    "Créer le fichier 'script.js'",
    "Écrire le squelette HTML de base dans le fichier 'index.html'",
    "Lier le fichier 'style.css' dans 'index.html'",
    "Ajouter un titre 'Mon Portfolio' dans le body de 'index.html'"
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
    
    def simuler_appel_llm(self, prompt):
        """Simule un appel à un LLM avec le prompt fourni"""
        print(f"🤖 PROMPT LLM : {prompt}")
        
        # Simulation d'un LLM qui comprend la mission et propose des tâches concrètes
        if "site web portfolio" in prompt.lower():
            return "Créer le fichier index.html avec la structure HTML de base"
        elif "fichier" in prompt.lower():
            return "Créer le fichier style.css pour la mise en forme"
        else:
            return "Créer le fichier README.md avec les instructions du projet"
    
    def extraire_nom_outil(self, description_tache):
        """Extrait le nom de l'outil à partir de la description de la tâche"""
        if "Construire l'outil :" in description_tache:
            # Extraire le nom de l'outil après "Construire l'outil :"
            nom_outil = description_tache.split(":")[1].strip()
            return nom_outil
        return None
    
    def parser_tache_standard(self, description_tache):
        """Parse une tâche standard pour extraire l'action et les paramètres"""
        print(f"🔍 PARSING de la tâche : {description_tache}")
        
        # Patterns pour identifier les actions et paramètres
        patterns = {
            "creer_fichier": [
                r"créer le fichier (\S+)",
                r"créer un fichier (\S+)",
                r"créer fichier (\S+)",
                r"créer (\S+)"
            ],
            "ecrire_dans_fichier": [
                r"écrire dans (\S+)",
                r"écrire le contenu (\S+) dans (\S+)",
                r"écrire (\S+) dans (\S+)"
            ],
            "lire_contenu_fichier": [
                r"lire le contenu de (\S+)",
                r"lire (\S+)",
                r"afficher le contenu de (\S+)"
            ],
            "ajouter_au_fichier": [
                r"ajouter (\S+) à (\S+)",
                r"ajouter au fichier (\S+)",
                r"ajouter du contenu à (\S+)"
            ],
            "supprimer_fichier": [
                r"supprimer (\S+)",
                r"supprimer le fichier (\S+)",
                r"effacer (\S+)"
            ]
        }
        
        description_lower = description_tache.lower()
        
        # Chercher le pattern qui correspond
        for nom_outil, pattern_list in patterns.items():
            for pattern in pattern_list:
                match = re.search(pattern, description_lower)
                if match:
                    parametres = match.groups()
                    print(f"🎯 Action identifiée : {nom_outil}")
                    print(f"📝 Paramètres extraits : {parametres}")
                    return nom_outil, parametres
        
        # Si aucun pattern ne correspond, essayer d'extraire un nom de fichier
        # Chercher des mots qui ressemblent à des noms de fichiers
        mots = description_tache.split()
        for mot in mots:
            if '.' in mot and len(mot) > 1:  # Probablement un nom de fichier
                print(f"🎯 Nom de fichier détecté : {mot}")
                return "creer_fichier", [mot]
        
        print("⚠️ Aucun pattern reconnu pour cette tâche")
        return None, []
    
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
            print("🏭 PHASE PRODUCTION - Planification séquentielle basée sur la progression")
            
            # Utiliser la ROADMAP_PORTFOLIO pour la planification séquentielle
            if derniere_tache_terminee == "Aucune" or derniere_tache_terminee not in ROADMAP_PORTFOLIO:
                # Première tâche du projet
                prochaine_tache = ROADMAP_PORTFOLIO[0]
                print(f"🎯 Première tâche du projet : {prochaine_tache}")
            else:
                # Trouver l'index de la dernière tâche terminée
                try:
                    index_derniere = ROADMAP_PORTFOLIO.index(derniere_tache_terminee)
                    # Prendre la tâche suivante
                    if index_derniere + 1 < len(ROADMAP_PORTFOLIO):
                        prochaine_tache = ROADMAP_PORTFOLIO[index_derniere + 1]
                        print(f"🎯 Prochaine tâche séquentielle : {prochaine_tache}")
                    else:
                        # Toutes les tâches du portfolio sont terminées
                        prochaine_tache = "Directive - Terminer le projet"
                        print(f"🎯 Projet terminé - Directive de fin : {prochaine_tache}")
                except ValueError:
                    # La dernière tâche n'est pas dans la roadmap, reprendre au début
                    prochaine_tache = ROADMAP_PORTFOLIO[0]
                    print(f"🎯 Retour au début du projet : {prochaine_tache}")
            
            nouvelle_tache = {
                "id": f"tache_{self.etat_projet['taches_completes'] + 1:03d}",
                "description": prochaine_tache,
                "statut": "À faire"
            }
            
            print(f"📋 PLANIFICATION : Tâche de production créée - {nouvelle_tache['description']}")
            return nouvelle_tache
        
        # Cas par défaut (ne devrait pas arriver)
        else:
            print(f"⚠️ Phase inconnue : {phase_actuelle}")
            return None
    
    def identifier_outil(self, description_tache):
        """Identifie l'outil à utiliser basé sur la description de la tâche"""
        description_lower = description_tache.lower()
        
        if "créer" in description_lower and "fichier" in description_lower:
            return "creer_fichier"
        # Ajouter d'autres correspondances ici à mesure que la toolbox s'agrandit
        else:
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
        """Exécute une tâche en utilisant un dispatcher intelligent"""
        description = tache['description']
        print(f"🔧 EXÉCUTION : {description}")
        
        # DISPATCHER INTELLIGENT - Vérifier la nature de la tâche
        
        # SI la tâche commence par "Construire l'outil :" : Méta-tâche d'apprentissage
        if description.startswith("Construire l'outil :"):
            print("🎓 Détection d'une méta-tâche d'apprentissage")
            
            # Vérifier d'abord si la compétence est déjà acquise
            outil_acquise = self.verifier_competence_acquise(description)
            
            if outil_acquise:
                print(f"✅ Compétence '{outil_acquise}' déjà acquise. Je passe.")
                print(f"🔄 Tâche considérée comme déjà accomplie : {description}")
            else:
                succes = self.mode_apprentissage(description)
                
                if succes:
                    print(f"✅ Apprentissage réussi : {description}")
                else:
                    print(f"❌ Échec de l'apprentissage : {description}")
        
        # SINON SI la tâche commence par "Directive -" : Directive de changement de phase ou fin de projet
        elif description.startswith("Directive -"):
            print("🎯 Détection d'une directive")
            
            if "Passer en phase de production" in description:
                print("🎯 Détection d'une directive de changement de phase")
                
                # Changer la phase actuelle
                self.etat_projet["phase_actuelle"] = "production"
                
                # Mettre à jour la mission actuelle avec la nouvelle mission planifiée
                nouvelle_mission = "Créer la structure de base d'un site web portfolio"
                self.etat_projet["mission_actuelle"] = nouvelle_mission
                
                print("🏭 Transition vers la phase de production")
                print(f"🎯 Nouvelle mission assignée : {nouvelle_mission}")
                print("✅ Phase et mission mises à jour dans l'état du projet")
            
            elif "Terminer le projet" in description:
                print("🏆 Détection d'une directive de fin de projet")
                
                nom_projet = self.etat_projet.get("nom_projet", "Projet inconnu")
                print(f"🏆 MISSION ACCOMPLIE : {nom_projet} est terminé !")
                
                # Réinitialiser l'état du projet
                self.etat_projet["phase_actuelle"] = "en_attente"
                self.etat_projet["mission_actuelle"] = ""
                self.etat_projet["prochaines_taches"] = []
                
                # Sauvegarder l'état final
                self.sauvegarder_etat()
                
                print("✅ État du projet réinitialisé")
                print("🛑 Arrêt du script - Travail terminé.")
                
                # Arrêter le script
                sys.exit("Travail terminé.")
            
            else:
                print(f"⚠️ Directive non reconnue : {description}")
        
        # SINON SI la tâche commence par "Phase projet -" : Directive de mission (ancien format)
        elif description.startswith("Phase projet -"):
            print("🎯 Détection d'une directive de mission (ancien format)")
            
            # Extraire la nouvelle mission
            nouvelle_mission = description.split("Phase projet -")[1].strip()
            
            # Mettre à jour la mission actuelle ET la phase
            self.etat_projet["mission_actuelle"] = nouvelle_mission
            self.etat_projet["phase_actuelle"] = "production"
            
            print(f"🎯 Nouvelle mission assignée : {nouvelle_mission}")
            print("✅ Mission et phase mises à jour dans l'état du projet")
        
        # SINON : Tâche standard avec parsing intelligent
        else:
            print("🛠️ Détection d'une tâche standard - Parsing intelligent")
            
            # Parser la tâche pour extraire l'action et les paramètres
            nom_outil, parametres = self.parser_tache_standard(description)
            
            if nom_outil and nom_outil in toolbox:
                # Appeler l'outil avec les paramètres extraits
                outil = toolbox[nom_outil]
                
                print(f"🛠️ Utilisation de l'outil : {nom_outil}")
                print(f"📝 Paramètres : {parametres}")
                
                # Appeler l'outil avec les paramètres appropriés
                if nom_outil == "creer_fichier" and parametres:
                    succes = outil(parametres[0])
                elif nom_outil == "ecrire_dans_fichier" and len(parametres) >= 2:
                    succes = outil(parametres[1], parametres[0])  # contenu, nom_fichier
                elif nom_outil == "lire_contenu_fichier" and parametres:
                    resultat = outil(parametres[0])
                    succes = resultat is not None
                elif nom_outil == "ajouter_au_fichier" and len(parametres) >= 2:
                    succes = outil(parametres[1], parametres[0])  # contenu, nom_fichier
                elif nom_outil == "supprimer_fichier" and parametres:
                    succes = outil(parametres[0])
                else:
                    # Fallback : utiliser le premier paramètre comme nom de fichier
                    nom_fichier = parametres[0] if parametres else f"fichier_{self.etat_projet['taches_completes'] + 1}.txt"
                    succes = outil(nom_fichier)
                
                if succes:
                    print(f"✅ Tâche exécutée avec succès : {description}")
                else:
                    print(f"❌ Échec de l'exécution : {description}")
            else:
                print(f"⚠️ Aucun outil trouvé pour : {description}")
                print("🔄 Simulation de l'action...")
                print(f"ACTION SIMULÉE : {description}")
        
        # Mise à jour de l'état
        self.etat_projet["taches_completes"] += 1
        self.derniere_tache_completee = tache["description"]
        
        # MISE À JOUR SYSTÉMATIQUE DE LA MÉMOIRE À COURT TERME
        self.etat_projet["derniere_tache_terminee"] = description
        print(f"💾 Mise à jour de la mémoire : {description}")
        
        # Mise à jour de l'état système
        if self.etat_projet["taches_completes"] >= 1:
            self.etat_projet["etat_systeme"] = "operationnel"
    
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
