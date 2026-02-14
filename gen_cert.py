#!/usr/bin/env python3
"""
Generate self-signed certificate for HTTPS development server
"""
import ssl
import socket
from pathlib import Path
import subprocess
import sys

def generate_certificate_with_pyopenssl():
    """Generate certificate using cryptography library"""
    try:
        from cryptography import x509
        from cryptography.x509.oid import NameOID
        from cryptography.hazmat.primitives import hashes
        from cryptography.hazmat.backends import default_backend
        from cryptography.hazmat.primitives.asymmetric import rsa
        from cryptography.hazmat.primitives import serialization
        import datetime
        import ipaddress
        
        # Generate private key
        private_key = rsa.generate_private_key(
            public_exponent=65537,
            key_size=4096,
            backend=default_backend()
        )
        
        # Generate certificate
        subject = issuer = x509.Name([
            x509.NameAttribute(NameOID.COUNTRY_NAME, u"CO"),
            x509.NameAttribute(NameOID.STATE_OR_PROVINCE_NAME, u"Bogota"),
            x509.NameAttribute(NameOID.ORGANIZATION_NAME, u"Development"),
            x509.NameAttribute(NameOID.COMMON_NAME, u"localhost"),
        ])
        
        cert = x509.CertificateBuilder().subject_name(
            subject
        ).issuer_name(
            issuer
        ).public_key(
            private_key.public_key()
        ).serial_number(
            x509.random_serial_number()
        ).not_valid_before(
            datetime.datetime.utcnow()
        ).not_valid_after(
            datetime.datetime.utcnow() + datetime.timedelta(days=365)
        ).add_extension(
            x509.SubjectAlternativeName([
                x509.DNSName(u"localhost"),
                x509.DNSName(u"*.local"),
                x509.IPAddress(ipaddress.IPv4Address(u"127.0.0.1")),
                x509.IPAddress(ipaddress.IPv4Address(u"192.168.10.3")),
            ]),
            critical=False,
        ).sign(private_key, hashes.SHA256(), default_backend())
        
        # Write certificate
        with open("server.pem", "wb") as f:
            f.write(cert.public_bytes(serialization.Encoding.PEM))
        
        # Write private key
        with open("server.key", "wb") as f:
            f.write(private_key.private_bytes(
                encoding=serialization.Encoding.PEM,
                format=serialization.PrivateFormat.TraditionalOpenSSL,
                encryption_algorithm=serialization.NoEncryption()
            ))
        
        print("✓ Certificado HTTPS generado exitosamente")
        return True
    except ImportError:
        print("✗ cryptography no está instalada")
        return False

if __name__ == "__main__":
    if Path("server.pem").exists() and Path("server.key").exists():
        print("Certificado ya existe")
        sys.exit(0)
    
    print("Generando certificado autofirmado para HTTPS...")
    if generate_certificate_with_pyopenssl():
        sys.exit(0)
    else:
        print("✗ Error: No se pudo generar el certificado")
        sys.exit(1)
