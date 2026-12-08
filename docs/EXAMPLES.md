# Exemplos e receitas

Copie, cole e adapte. Todos os comandos assumem Termux com o PAJEX instalado.

---

## Instalação expressa

```bash
pkg update -y && pkg upgrade -y
pkg install -y git bash coreutils procps
git clone https://github.com/SEU-USUARIO/PAJEX.git ~/PAJEX
bash ~/PAJEX/install.sh --deps --run
```

---

## Primeira vez com root

```bash
pajex
# 1 JOGAR
# autorize o su
# espere a contagem de 10 s
```

Depois de jogar:

```bash
pajex
# 2 RESET
```

---

## Sem root (ADB)

```bash
pkg install -y android-tools
pajex
# 3 ADB → 3 SETUP → pareie
# 4 TESTAR
# 1 APLICAR
```

Para reverter:

```bash
pajex
# 3 ADB → 2 RESET
```

---

## Aparelho fraco (3–4 GB RAM)

```text
4 CONFIG → 1 PERFIL  → ultra
4 CONFIG → 2 RES    → 540p
4 CONFIG → 3 SCALE  → 0.3
4 CONFIG → 4 FPS    → 30
4 CONFIG → 5 GMS    → desativar
4 CONFIG → 6 TÉRMICO→ on
4 CONFIG → 7 TEMP   → 90
4 CONFIG → 8 CONTAGEM → 15
```

Objetivo: menos pixels, menos calor, mais RAM livre.

---

## Aparelho mais forte

```text
4 CONFIG → 2 RES   → 720p
4 CONFIG → 3 SCALE → 0.5
4 CONFIG → 4 FPS   → 60
```

Se esquentar, volte para 30 fps ou 600p.

---

## Só testar, sem abrir o jogo

```bash
FNX_NO_LAUNCH=1 fnx
```

## Simular sem alterar nada

```bash
FNX_DRY=1 FNX_NO_ANIM=1 FN_STATE_DIR="$PREFIX/tmp/fnstate" fnx
FNX_DRY=1 FNX_NO_ANIM=1 FN_STATE_DIR="$PREFIX/tmp/fnstate" fnr
```

> `FNX_DRY` ainda grava marcadores no diretório de estado. Use `FN_STATE_DIR` temporário para não sujar `~/.fn_state`.

---

## Reverter tudo

Root:

```bash
fnr
```

ADB:

```bash
pajex → 3 ADB → 2 RESET
```

Manual, se necessário:

```bash
wm size reset
wm density reset
settings delete system min_refresh_rate
settings delete system peak_refresh_rate
pm enable com.google.android.gms
cmd game reset com.epicgames.fortnite
```

---

## Backup antes de mexer

```bash
cp -a ~/.fn_state ~/.fn_state.backup-$(date +%F)
cp -a ~/.pajex_state ~/.pajex_state.backup-$(date +%F)
cp -a ~/.pajex.conf ~/.pajex.conf.backup-$(date +%F)
```

Restaurar:

```bash
cp -a ~/.fn_state.backup-2026-12-07/. ~/.fn_state/
```

---

## Atualizar o PAJEX

```bash
cd ~/PAJEX
git pull --ff-only
bash install.sh --deps
```

Ou:

```bash
bash ~/PAJEX/update.sh
```

---

## Ver a configuração atual

```bash
cat ~/.pajex.conf
```

Ou:

```text
pajex → 6 STATUS
```

---

## Monitorar temperatura e clocks

```bash
cat /sys/class/thermal/thermal_zone20/temp
cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_cur_freq
cat /sys/devices/system/cpu/cpu6/cpufreq/scaling_cur_freq
cat /sys/class/kgsl/kgsl-3d0/devfreq/cur_freq 2>/dev/null || true
```

Com root:

```bash
su -c 'cat /sys/class/thermal/thermal_zone20/temp'
```

---

## Atalho na tela inicial (Termux:Widget)

Instale o app **Termux:Widget** e crie:

```bash
mkdir -p ~/.shortcuts
cat > ~/.shortcuts/PAJEX.sh <<'EOF'
#!/data/data/com.termux/files/usr/bin/bash
exec ~/fn/pajex
EOF
chmod +x ~/.shortcuts/PAJEX.sh
```

Adicione o widget do Termux na tela inicial e escolha `PAJEX.sh`.

### Atalho para jogar direto (root)

```bash
cat > ~/.shortcuts/PAJEX-Jogar.sh <<'EOF'
#!/data/data/com.termux/files/usr/bin/bash
FNX_NO_ANIM=0 ~/fn/fnx
EOF
chmod +x ~/.shortcuts/PAJEX-Jogar.sh
```

### Atalho para restaurar

```bash
cat > ~/.shortcuts/PAJEX-Reset.sh <<'EOF'
#!/data/data/com.termux/files/usr/bin/bash
~/fn/fnr
EOF
chmod +x ~/.shortcuts/PAJEX-Reset.sh
```

---

## Rodar de outro diretório

```bash
FN_DIR="$HOME/meu-pajex" pajex
```

Ou instale em outro lugar:

```bash
bash install.sh --dest "$HOME/meu-pajex"
```

O instalador cria wrappers que fixam o diretório.

---

## Usar outro binário ADB

```bash
PAJEX_ADB_BIN="$PREFIX/bin/adb" pajex-adb
```

---

## Ver logs do guardião

```bash
cat ~/.fn_state/guard.log
ps -A | grep guard.sh
cat ~/.fn_state/guard.pid
```

---

## Coletar informações para suporte

```bash
{
  echo "== PAJEX =="; cat ~/.pajex.conf 2>/dev/null
  echo "== Android =="; getprop ro.product.model; getprop ro.build.version.release
  echo "== Root =="; command -v su; su -c id 2>/dev/null
  echo "== Display =="; wm size; wm density
  echo "== ADB =="; adb devices 2>/dev/null
  echo "== Estado =="; ls -l ~/.fn_state ~/.pajex_state 2>/dev/null
} > ~/pajex-diagnostico.txt
```

Anexe `~/pajex-diagnostico.txt` na issue.

---

## Desinstalar

```bash
fnr
pajex → 3 ADB → 2 RESET
bash ~/PAJEX/uninstall.sh
```

Com remoção total:

```bash
bash ~/PAJEX/uninstall.sh --purge
rm -rf ~/PAJEX
```

---

**PAJEX · criado por Pajezx.**
