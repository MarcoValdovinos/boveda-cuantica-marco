# verify.py - Cualquiera puede verificar tu maravilla sin tu contraseña
import json, base64, hashlib, oqs
from pathlib import Path
cert = json.loads((Path.home() / "boveda" / "MARAVILLA_MARCO.json").read_text())
mensaje = cert["mensaje"].encode()
firma = base64.b64decode(cert["firma_ml_dsa_65_b64"])
pub = base64.b64decode(cert["llave_publica_ml_dsa_65_b64"])
print(f"Mensaje: {mensaje.decode()}")
print(f"Llave publica decodificada: {len(pub)} bytes - debe ser 1952: {len(pub)==1952}")
print(f"Firma decodificada: {len(firma)} bytes - debe ser 3309: {len(firma)==3309}")
print(f"SHA256 calculado: {hashlib.sha256(mensaje).hexdigest()}")
print(f"SHA256 en certificado: {cert['sha256_mensaje']}")
print(f"SHA256 coincide: {hashlib.sha256(mensaje).hexdigest()==cert['sha256_mensaje']}")
with oqs.Signature("ML-DSA-65") as sig:
    ok = sig.verify(mensaje, firma, pub)
    print(f"=== VERIFICACION ML-DSA-65: {ok} ===")
    print("Si dice Tru,a firma ES de Marco. Nadie más la pudo hacer." if ok else "FALLO")
