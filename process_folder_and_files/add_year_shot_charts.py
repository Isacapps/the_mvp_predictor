import os
import pandas as pd

def add_year_column_to_shot_charts(base_path):
    """
    Ajoute une colonne Year à toutes les dataframes des fichiers CSV dans les sous-dossiers
    en se basant sur le nom du dossier (ex: 2019-20 = 2020)
    
    Args:
        base_path (str): Chemin vers le dossier nba_shot_charts
        
    Returns:
        dict: Statistiques sur les fichiers traités
    """
    stats = {
        'folders_processed': 0,
        'files_processed': 0,
        'errors': []
    }
    
    try:
        # Parcourir tous les sous-dossiers
        for season_folder in os.listdir(base_path):
            season_path = os.path.join(base_path, season_folder)
            
            # Vérifier que c'est un dossier et qu'il suit le format attendu (YYYY-YY)
            if os.path.isdir(season_path) and len(season_folder) == 7:
                try:
                    # Extraire l'année de fin de la saison
                    year = int("20" + season_folder[-2:])
                    stats['folders_processed'] += 1
                    
                    # Parcourir tous les fichiers CSV du dossier
                    for filename in os.listdir(season_path):
                        if filename.endswith('.csv'):
                            file_path = os.path.join(season_path, filename)
                            try:
                                # Lire le CSV
                                df = pd.read_csv(file_path)
                                
                                # Ajouter la colonne Year
                                df['Year'] = year
                                
                                # Sauvegarder le fichier modifié
                                df.to_csv(file_path, index=False)
                                stats['files_processed'] += 1
                                
                            except Exception as e:
                                error_msg = f"Erreur avec le fichier {filename}: {str(e)}"
                                stats['errors'].append(error_msg)
                                
                except ValueError as e:
                    error_msg = f"Format de dossier invalide {season_folder}: {str(e)}"
                    stats['errors'].append(error_msg)
                    
        return stats
        
    except Exception as e:
        raise Exception(f"Erreur lors du traitement des dossiers: {str(e)}")

# Exemple d'utilisation
if __name__ == "__main__":
    base_path = r"C:\Users\carlf\Documents\GitHub\The_Great_MVP_Predictor\data\nba_shot_charts"
    
    try:
        # Exécuter la fonction
        results = add_year_column_to_shot_charts(base_path)
        
        # Afficher les résultats
        print(f"\nTraitement terminé :")
        print(f"Dossiers traités : {results['folders_processed']}")
        print(f"Fichiers traités : {results['files_processed']}")
        
        if results['errors']:
            print("\nErreurs rencontrées :")
            for error in results['errors']:
                print(f"- {error}")
                
    except Exception as e:
        print(f"Erreur générale : {str(e)}")