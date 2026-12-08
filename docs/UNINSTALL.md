# Desinstalação

## Antes de remover

Restaure o aparelho **primeiro**:

```bash
fnr                         # modo root
pajex → 3 ADB → 2 RESET     # modo ADB
```

Se o modo root estiver ativo e você remover os scripts sem restaurar, o aparelho pode ficar com display, clocks, GMS ou INI alterados — e sem o baseline para desfazer.

---

## Desinstalação normal

```bash
bash ~/PAJEX/uninstall.sh
```

O que ele faz:

1. Confere se o modo root está ativo (e bloqueia se estiver).
2. Remove os links `pajex`, `pajex-adb`, `fnx`, `fnr` e `fn` de `$PREFIX/bin`.
3. Move `~/fn` para `~/.pajex_backup/uninstalled-AAAAMMDD-HHMMSS`.
4. **Mantém** `~/.pajex.conf`, `~/.pajex_state` e `~/.fn_state`.

### Forçar

```bash
bash ~/PAJEX/uninstall.sh --force
```

Use apenas se você tem certeza de que o aparelho já está restaurado ou se vai reinstalar.

---

## Remover tudo (`--purge`)

```bash
fnr
bash ~/PAJEX/uninstall.sh --purge
rm -rf ~/PAJEX
```

`--purge` remove também:

- `~/.pajex.conf`
- `~/.pajex_state/`
- `~/.fn_state/` (baseline root)

> Depois do `--purge` não há como usar `fnr`. Só faça isso com o aparelho restaurado.

---

## Desinstalação manual

```bash
# 1. restaurar
fnr
# e/ou
pajex → 3 ADB → 2 RESET

# 2. remover links
rm -f "$PREFIX/bin/pajex" "$PREFIX/bin/pajex-adb" \
      "$PREFIX/bin/fnx" "$PREFIX/bin/fnr" "$PREFIX/bin/fn"

# 3. remover scripts
rm -rf ~/fn

# 4. (opcional) remover configurações e baseline
rm -f ~/.pajex.conf
rm -rf ~/.pajex_state ~/.fn_state
```

---

## O que fazer se algo ficou alterado

### Tela/resolução

```bash
wm size reset
wm density reset
```

### Refresh

```bash
settings delete system min_refresh_rate
settings delete system peak_refresh_rate
```

### Google Play Services

```bash
pm enable com.google.android.gms
```

### GameManager do Fortnite

```bash
cmd game reset com.epicgames.fortnite
```

### INI do Fortnite

Com root, restaure o backup:

```bash
su -c 'cd /data/data/com.epicgames.fortnite/files/UnrealGame/FortniteGame/FortniteGame/Saved/Config/Android && cp GameUserSettings.ini.vanilla GameUserSettings.ini'
```

### Último recurso

Reinicie o celular. Display, refresh e props voláteis voltam ao normal. Ajustes persistentes (GMS, settings) precisam ser revertidos manualmente.

---

## Reinstalar depois

```bash
git clone https://github.com/SEU-USUARIO/PAJEX.git ~/PAJEX
bash ~/PAJEX/install.sh --deps --run
```

Se você guardou o backup:

```bash
ls ~/.pajex_backup/
cp -a ~/.pajex_backup/fn-AAAAMMDD-HHMMSS/. ~/fn/
```

---

**PAJEX · criado por Pajezx.**
