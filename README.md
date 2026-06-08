# GradgoCipher — Secure File Encryption System

A Python command-line application implementing real-world 
cryptographic security for file protection and user authentication.

## What it does
- Encrypts and decrypts files using AES-256-CBC (symmetric encryption)
- Protects AES keys using RSA-3072 (asymmetric encryption) — hybrid encryption model
- Authenticates users with Argon2 password hashing (industry-standard)
- Verifies file integrity using SHA-256 checksums
- Role-based user system (candidate / admin)

## Why this matters
This project implements the same cryptographic principles used in 
real enterprise security systems — combining symmetric speed with 
asymmetric key protection, the standard approach in TLS and secure 
file storage systems.

## Technologies
- Python 3
- cryptography (AES-256, RSA-3072, OAEP padding)
- argon2-cffi (Argon2 password hashing)
- hashlib (SHA-256 integrity)

## Project structure
