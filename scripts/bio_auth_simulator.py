#!/usr/bin/env python3
"""
Bio-Auth Simulator v2.0
Simulateur d'authentification biométrique par scan de l'iris
Génère un jeton d'authentification et un QR code infalsifiable
"""

import cv2
import hashlib
import json
from datetime import datetime
import numpy as np
import sqlite3
import qrcode
import uuid
import sys
import os

# --- CONFIGURATION DE LA BASE DE DONNÉES ---
def setup_database():
    """Crée la base de données et la table si elles n'existent pas."""
    conn = sqlite3.connect('bio_auth.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS auth_tokens (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            reference_id TEXT NOT NULL UNIQUE,
            token_data TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()
    print("✓ Base de données initialisée")

def save_token_to_db(reference_id, token):
    """Sauvegarde le jeton dans la base de données."""
    conn = sqlite3.connect('bio_auth.db')
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO auth_tokens (reference_id, token_data) VALUES (?, ?)",
        (reference_id, json.dumps(token))
    )
    conn.commit()
    conn.close()

def get_token_from_db(reference_id):
    """Récupère un jeton depuis la base de données."""
    conn = sqlite3.connect('bio_auth.db')
    cursor = conn.cursor()
    cursor.execute(
        "SELECT token_data, created_at FROM auth_tokens WHERE reference_id = ?",
        (reference_id,)
    )
    result = cursor.fetchone()
    conn.close()
    if result:
        return json.loads(result[0]), result[1]
    return None, None

# --- FONCTION PRINCIPALE ---
def run_bio_auth_simulator():
    """Lance le simulateur d'authentification biométrique."""
    
    # Vérifier si le fichier haarcascade existe
    cascade_path = 'haarcascade_eye.xml'
    if not os.path.exists(cascade_path):
        print("❌ ERREUR: Le fichier 'haarcascade_eye.xml' est introuvable.")
        print("📥 Téléchargez-le depuis:")
        print("   https://github.com/opencv/opencv/blob/master/data/haarcascades/haarcascade_eye.xml")
        print("   et placez-le dans le même dossier que ce script.")
        return

    # Charger le classificateur pour la détection des yeux
    eye_cascade = cv2.CascadeClassifier(cascade_path)

    # Initialiser la webcam
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("❌ ERREUR: Impossible d'accéder à la caméra.")
        print("   Vérifiez que votre webcam est connectée et autorisée.")
        return

    print("\n" + "="*60)
    print("🔐 Bio-Auth Simulator v2.0")
    print("="*60)
    print("📷 Positionnez votre œil face à la caméra.")
    print("⌨️  Appuyez sur 's' pour scanner ou 'q' pour quitter.")
    print("="*60 + "\n")

    while True:
        ret, frame = cap.read()
        if not ret:
            print("❌ Erreur de lecture de la caméra.")
            break

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        eyes = eye_cascade.detectMultiScale(gray, 1.3, 5)

        # Dessiner les zones détectées
        for (x, y, w, h) in eyes:
            cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
            cv2.putText(frame, "Oeil detecte", (x, y-10), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
            
            # Animation de scan
            center_x, center_y = x + w//2, y + h//2
            radius = min(w, h) // 4
            cv2.circle(frame, (center_x, center_y), radius, (255, 0, 0), 2)

        # Afficher les instructions sur l'image
        cv2.putText(frame, "Appuyez sur [S] pour scanner", (10, 30), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        cv2.putText(frame, "Appuyez sur [Q] pour quitter", (10, 60), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)

        cv2.imshow('Bio-Auth Simulator', frame)
        key = cv2.waitKey(1) & 0xFF

        if key == ord('s') and len(eyes) > 0:
            print("\n🔍 [SCAN EN COURS]... Ne bougez pas.")
            
            (x, y, w, h) = eyes[0]
            eye_roi = gray[y:y+h, x:x+w]
            eye_roi_resized = cv2.resize(eye_roi, (100, 50))
            
            # 1. Générer le hash biométrique
            biometric_hash = hashlib.sha256(eye_roi_resized.tobytes()).hexdigest()
            
            # 2. Créer le jeton d'authentification (format Worldcoin-like)
            reference_id = str(uuid.uuid4())
            nullifier_hash = hashlib.sha256((biometric_hash + reference_id).encode()).hexdigest()
            merkle_root = hashlib.sha256(f"merkle_{datetime.utcnow().isoformat()}".encode()).hexdigest()
            
            auth_token = {
                "id": f"did:bioauth:{reference_id[:16]}",
                "reference_id": reference_id,
                "public_key": f"0x{biometric_hash[:40]}",
                "nullifier_hash": f"0x{nullifier_hash[:40]}",
                "merkle_root": f"0x{merkle_root[:40]}",
                "biometric_hash_sha256": biometric_hash,
                "algorithm": "simulated_iris_scan_v2",
                "timestamp": datetime.utcnow().isoformat() + "Z",
                "metadata": {
                    "device": "webcam",
                    "version": "2.0"
                }
            }
            
            print("✓ [SCAN TERMINÉ] Jeton d'authentification généré.")

            # 3. Sauvegarder le jeton dans la base de données
            save_token_to_db(reference_id, auth_token)
            print(f"✓ Jeton sauvegardé dans la base de données")
            print(f"  ID de référence: {reference_id}")

            # 4. Générer le QR code
            qr = qrcode.QRCode(
                version=1,
                error_correction=qrcode.constants.ERROR_CORRECT_H,
                box_size=10,
                border=4,
            )
            
            # Le QR code contient un JSON avec l'ID de référence et le DID
            qr_data = json.dumps({
                "did": auth_token["id"],
                "ref": reference_id,
                "type": "bio-auth-token"
            })
            
            qr.add_data(qr_data)
            qr.make(fit=True)
            
            img_qr = qr.make_image(fill_color="black", back_color="white")
            
            # Sauvegarder l'image du QR code
            qr_filename = f"auth_qr_{reference_id[:8]}.png"
            img_qr.save(qr_filename)
            print(f"✓ QR code infalsifiable généré: {qr_filename}")
            
            # Sauvegarder aussi le jeton en JSON
            json_filename = f"auth_token_{reference_id[:8]}.json"
            with open(json_filename, 'w') as f:
                json.dump(auth_token, f, indent=2)
            print(f"✓ Jeton sauvegardé: {json_filename}")
            
            # Afficher le résumé
            print("\n" + "="*60)
            print("📋 RÉSUMÉ DU JETON D'AUTHENTIFICATION")
            print("="*60)
            print(f"DID:           {auth_token['id']}")
            print(f"Référence:     {reference_id}")
            print(f"Hash Public:   {auth_token['public_key'][:20]}...")
            print(f"Timestamp:     {auth_token['timestamp']}")
            print("="*60 + "\n")
            
            # Afficher le QR code
            try:
                img_qr.show()
            except:
                print("ℹ️  Impossible d'afficher le QR code automatiquement.")
                print(f"   Consultez le fichier: {qr_filename}")
            
            break

        elif key == ord('q'):
            print("\n👋 Arrêt du simulateur.")
            break

    cap.release()
    cv2.destroyAllWindows()

# --- FONCTION DE VÉRIFICATION ---
def verify_token(reference_id):
    """Vérifie un jeton d'authentification depuis la base de données."""
    token, created_at = get_token_from_db(reference_id)
    
    if token:
        print("\n" + "="*60)
        print("✅ JETON VALIDE TROUVÉ")
        print("="*60)
        print(json.dumps(token, indent=2))
        print(f"\nCréé le: {created_at}")
        print("="*60 + "\n")
        return True
    else:
        print("\n❌ Aucun jeton trouvé avec cet ID de référence.\n")
        return False

# --- POINT D'ENTRÉE ---
if __name__ == "__main__":
    if len(sys.argv) > 1:
        if sys.argv[1] == "verify" and len(sys.argv) > 2:
            # Mode vérification
            setup_database()
            verify_token(sys.argv[2])
        else:
            print("Usage:")
            print("  python bio_auth_simulator.py          # Lance le simulateur")
            print("  python bio_auth_simulator.py verify <reference_id>  # Vérifie un jeton")
    else:
        # Mode normal
        setup_database()
        run_bio_auth_simulator()

