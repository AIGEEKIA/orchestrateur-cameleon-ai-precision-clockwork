#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🦎 Démonstration Simple - Orchestrateur Caméléon
===============================================

Ce script démontre les capacités de base de l'Orchestrateur Caméléon
en simulant une session d'utilisation.

Auteur: AIGEEKIA (LM)
"""

import sys
import os
import time

# Ajouter le chemin vers la version v1
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'versions', 'v1'))

def demo_simple():
    """Démonstration simple des capacités de l'orchestrateur"""
    
    print("🦎 DÉMONSTRATION - Orchestrateur Caméléon")
    print("=" * 50)
    print()
    
    print("📋 Cette démonstration va montrer :")
    print("1. 🔄 Chargement des outils dynamiques")
    print("2. 🧠 Auto-diagnostic de la machine")
    print("3. 📊 État actuel du projet")
    print("4. 🎯 Capacités d'exécution")
    print()
    
    # Importer l'orchestrateur
    try:
        from orchestrateur import OrchestrateurCameleon
        print("✅ Import de l'Orchestrateur Caméléon réussi")
    except ImportError as e:
        print(f"❌ Erreur d'import : {e}")
        return
    
    # Créer une instance
    print("🔧 Création d'une instance de l'orchestrateur...")
    orchestrateur = OrchestrateurCameleon()
    
    # Afficher l'état
    print("\n📊 ÉTAT ACTUEL DE LA MACHINE :")
    print("-" * 30)
    etat = orchestrateur.etat_projet
    print(f"🎯 Projet : {etat.get('nom_projet', 'Non défini')}")
    print(f"📋 Mission : {etat.get('mission_actuelle', 'Non définie')}")
    print(f"🔄 Phase : {etat.get('phase_actuelle', 'Non définie')}")
    print(f"⚙️ État système : {etat.get('etat_systeme', 'Non défini')}")
    print(f"📈 Tâches complétées : {etat.get('taches_completes', 0)}")
    print(f"🛠️ Outils disponibles : {len(etat.get('outils_disponibles', []))}")
    
    # Afficher les outils
    print(f"\n🛠️ OUTILS CHARGÉS :")
    print("-" * 20)
    for outil in etat.get('outils_disponibles', []):
        print(f"  ✅ {outil}")
    
    print(f"\n🎯 DERNIÈRE TÂCHE : {etat.get('derniere_tache_terminee', 'Aucune')}")
    
    print("\n" + "=" * 50)
    print("🏆 DÉMONSTRATION TERMINÉE")
    print("💡 La machine est prête à fonctionner !")
    print("🚀 Lancez 'python orchestrateur.py' pour commencer")

if __name__ == "__main__":
    demo_simple()
