
# Leçon ajoutée dynamiquement
def creer_fichier(nom_fichier: str):
    """
    Crée un fichier vide s'il n'existe pas.
    Utilise pathlib pour une gestion robuste des chemins.
    """
    from pathlib import Path
    
    try:
        chemin_fichier = Path(nom_fichier)
        # Crée les dossiers parents si nécessaire, et ne fait rien si le fichier existe déjà.
        chemin_fichier.parent.mkdir(parents=True, exist_ok=True)
        # Touche le fichier pour le créer s'il n'existe pas.
        chemin_fichier.touch(exist_ok=True)
        print(f"✅ Outil 'creer_fichier' : Fichier '{nom_fichier}' vérifié/créé avec succès.")
        return True
    except Exception as e:
        print(f"❌ Erreur dans l'outil 'creer_fichier' : {e}")
        return False

# Leçon ajoutée dynamiquement
def ecrire_dans_fichier(nom_fichier: str, contenu: str):
    """
    Écrit (ou écrase) le contenu d'un fichier.
    Crée le fichier s'il n'existe pas.
    """
    from pathlib import Path
    
    try:
        chemin_fichier = Path(nom_fichier)
        # Crée les dossiers parents si nécessaire.
        chemin_fichier.parent.mkdir(parents=True, exist_ok=True)
        # Écrit le contenu dans le fichier. 'w' signifie mode écriture (write), 
        # et 'utf-8' est un encodage standard.
        chemin_fichier.write_text(contenu, encoding='utf-8')
        print(f"✅ Outil 'ecrire_dans_fichier' : Contenu écrit avec succès dans '{nom_fichier}'.")
        return True
    except Exception as e:
        print(f"❌ Erreur dans l'outil 'ecrire_dans_fichier' : {e}")
        return False

# Leçon ajoutée dynamiquement
def lire_contenu_fichier(nom_fichier: str):
    """
    Lit et retourne le contenu complet d'un fichier.
    Retourne une chaîne vide si le fichier n'existe pas ou est vide.
    """
    from pathlib import Path
    
    try:
        chemin_fichier = Path(nom_fichier)
        if not chemin_fichier.is_file():
            print(f"⚠️ Outil 'lire_contenu_fichier' : Le fichier '{nom_fichier}' n'existe pas.")
            return ""
            
        contenu = chemin_fichier.read_text(encoding='utf-8')
        print(f"✅ Outil 'lire_contenu_fichier' : Contenu de '{nom_fichier}' lu avec succès.")
        return contenu
    except Exception as e:
        print(f"❌ Erreur dans l'outil 'lire_contenu_fichier' : {e}")
        return "" # Retourne une chaîne vide en cas d'erreur

# Leçon ajoutée dynamiquement
def ajouter_au_fichier(nom_fichier: str, contenu_a_ajouter: str):
    """
    Ajoute du contenu à la fin d'un fichier existant.
    Crée le fichier s'il n'existe pas.
    """
    from pathlib import Path
    
    try:
        chemin_fichier = Path(nom_fichier)
        chemin_fichier.parent.mkdir(parents=True, exist_ok=True)
        # 'a' signifie mode ajout (append). On ajoute un saut de ligne avant pour séparer.
        with chemin_fichier.open(mode='a', encoding='utf-8') as f:
            f.write('\n' + contenu_a_ajouter)
        
        print(f"✅ Outil 'ajouter_au_fichier' : Contenu ajouté avec succès à '{nom_fichier}'.")
        return True
    except Exception as e:
        print(f"❌ Erreur dans l'outil 'ajouter_au_fichier' : {e}")
        return False

# Leçon ajoutée dynamiquement
def supprimer_fichier(nom_fichier: str):
    """
    Supprime un fichier s'il existe.
    """
    from pathlib import Path
    
    try:
        chemin_fichier = Path(nom_fichier)
        if chemin_fichier.is_file():
            chemin_fichier.unlink()
            print(f"✅ Outil 'supprimer_fichier' : Fichier '{nom_fichier}' supprimé avec succès.")
        else:
            print(f"⚠️ Outil 'supprimer_fichier' : Le fichier '{nom_fichier}' n'existe pas, rien à faire.")
        return True
    except Exception as e:
        print(f"❌ Erreur dans l'outil 'supprimer_fichier' : {e}")
        return False

# Leçon ajoutée dynamiquement
# --- Début du code de la leçon ---

def ecrire_dans_fichier(nom_fichier: str, contenu: str):
    """
    Écrit (ou écrase complètement) le contenu d'un fichier.
    Cette fonction crée le fichier s'il n'existe pas.
    """
    # On importe la bibliothèque 'pathlib'
    from pathlib import Path
    
    try:
        # On crée un objet 'Path'
        chemin = Path(nom_fichier)
        
        # On s'assure que le dossier parent existe
        chemin.parent.mkdir(parents=True, exist_ok=True)
        
        # La méthode .write_text() gère l'ouverture, l'écriture et la fermeture du fichier.
        # C'est la manière la plus simple et la plus sûre d'écrire du texte.
        # Elle écrase le contenu existant.
        chemin.write_text(contenu, encoding='utf-8')
        
        # On informe le superviseur du succès
        print(f"✅ Outil 'ecrire_dans_fichier': Contenu écrit dans '{nom_fichier}'.")
        
        # On retourne True pour indiquer le succès
        return True
    except Exception as e:
        # On informe le superviseur en cas d'erreur
        print(f"❌ Erreur dans l'outil 'ecrire_dans_fichier' pour le fichier '{nom_fichier}': {e}")
        
        # On retourne False pour indiquer l'échec
        return False

# --- Fin du code de la leçon ---
