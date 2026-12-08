# Release do PAJEX

O arquivo `PAJEX-v3.0.0-termux.zip` contém o pacote completo para instalar no Termux:

```text
PAJEX/
├── install.sh
├── uninstall.sh
├── update.sh
├── core/
├── config/
├── docs/
├── assets/
├── README.md
├── LICENSE
└── VERSION
```

## Instalar a partir do zip

```bash
pkg install -y unzip
cd ~
unzip ~/storage/downloads/PAJEX-v3.0.0-termux.zip
cd PAJEX
bash install.sh --deps --run
```

## Verificar a integridade

```bash
sha256sum -c SHA256SUMS
```

## Publicar no GitHub

1. Crie o repositório e envie o conteúdo desta pasta (sem a pasta `release/`).
2. Crie uma tag:
   ```bash
   git tag v3.0.0
   git push origin v3.0.0
   ```
3. O workflow `.github/workflows/release.yml` gera e anexa o zip automaticamente.

Ou gere manualmente:

```bash
bash tools/package.sh
```

**PAJEX · criado por Pajezx.**
