# Solução de problemas — PAJEX

Encontre o sintoma, siga a solução. Se nada funcionar, colete as informações da última seção e abra uma issue.

> **Regra de ouro:** se algo deu errado no modo root, rode `fnr`. Se deu errado no ADB, rode `pajex → 3 ADB → 2 RESET`. Em último caso, reinicie o celular.

---

## Instalação

### `pkg: command not found`

Você não está no Termux. Abra o aplicativo **Termux** (não o terminal do sistema, nem o ADB shell).

### `Failed to fetch` / downloads lentos

```bash
termux-change-repo
pkg update -y && pkg upgrade -y
```

Escolha outro espelho. Se persistir, teste outra rede/VPN.

### `bash: install.sh: No such file or directory`

```bash
ls ~/PAJEX
cd ~/PAJEX
bash install.sh
```

Se a pasta não existir, o clone falhou. Confira o nome do repositório e a internet.

### `Permission denied` ao rodar o instalador

Use `bash install.sh` em vez de `./install.sh`. O instalador ajusta as permissões dos scripts.

### `pajex: command not found`

1. Feche e abra o Termux (o PATH é recarregado).
2. Confira o link:
   ```bash
   ls -l "$PREFIX/bin/pajex"
   ```
3. Se não existir:
   ```bash
   ln -sf ~/fn/pajex "$PREFIX/bin/pajex"
   ```
4. Alternativa direta:
   ```bash
   bash ~/fn/pajex
   ```

### `ui.sh não encontrado`

A instalação está incompleta ou o `FN_DIR` aponta para o lugar errado.

```bash
ls ~/fn/ui.sh
bash ~/PAJEX/install.sh --force
```

Se você moveu a pasta, use:

```bash
FN_DIR=/caminho/da/pasta pajex
```

### Instalador sai com código 3

Existe uma otimização root ativa. Restaure primeiro:

```bash
fnr
bash ~/PAJEX/install.sh
```

Ou force (não recomendado):

```bash
bash ~/PAJEX/install.sh --force
```

### ZIP não extrai

```bash
pkg install -y unzip
unzip -l ~/storage/downloads/PAJEX-v3.0.0-termux.zip
unzip ~/storage/downloads/PAJEX-v3.0.0-termux.zip -d ~/
```

---

## Root

### `su: not found` / `Permission denied`

- O aparelho não tem root, ou o gerenciador negou o pedido.
- Abra o KernelSU/Magisk e autorize o Termux.
- Sem root, use o **modo ADB**.

Teste:

```bash
su -c id
```

Deve mostrar `uid=0(root)`.

### O modo root aplica mas o jogo não abre

```bash
FNX_COUNTDOWN=0 fnx
```

Se abrir, o problema era só timing. Se não abrir:

```bash
am start -n com.epicgames.fortnite/com.epicgames.unreal.SplashActivity
```

Verifique se o Fortnite está instalado:

```bash
pm list packages | grep fortnite
```

### O jogo fecha sozinho depois de um update

1. Desative módulos que falsificam o aparelho (ex.: FFFPS).
2. Reinicie.
3. Esconda o root do Fortnite (DenyList/Umount).
4. Se persistir, rode `fnr` e teste o jogo **sem** otimização para isolar a causa.

### `insane` esquenta demais

Volte ao `ultra`:

```bash
pajex → 4 CONFIG → 1 PERFIL → ultra
```

Ou aplique direto:

```bash
fnx
```

### Clocks presos em 500/725 MHz depois do reset

O driver MediaTek pode segurar o mínimo igual ao máximo enquanto estiver quente.

1. Espere esfriar (abaixo de 80 °C).
2. Rode `fnr` de novo.
3. Se não resolver, reinicie o celular.

```bash
su -c 'cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_min_freq'
su -c 'cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_max_freq'
```

### O guardião não inicia / morre

```bash
cat ~/.fn_state/guard.log
cat ~/.fn_state/guard.pid
```

Causas comuns:

- Android matou o processo → configure o Termux como “Sem restrições”.
- Monitor de processos fantasma → veja abaixo.
- `fnx` foi rodado com `FNX_NO_GUARD=1`.

Reative o Termux em segundo plano e rode `fnx` de novo.

### Android 12+ mata o Termux

Com ADB conectado:

```bash
adb shell settings put global settings_enable_monitor_phantom_procs false
```

Para reverter:

```bash
adb shell settings delete global settings_enable_monitor_phantom_procs
```

Também desative a otimização de bateria do Termux nas configurações do Android.

---

## Display e tela

### Resolução errada / tela cortada

Root:

```bash
fnr
```

ADB:

```bash
pajex → 3 ADB → 2 RESET
```

Manual (root ou ADB):

```bash
wm size reset
wm density reset
```

### Tela muito borrada

Aumente o downscale ou a resolução:

```bash
pajex → 4 CONFIG → 3 SCALE → 0.5
pajex → 4 CONFIG → 2 RES → 720p
```

### Refresh não volta ao normal

```bash
settings delete system min_refresh_rate
settings delete system peak_refresh_rate
```

Ou reinicie o celular.

### Cores estranhas no Termux

- Use um tema de terminal compatível com 24 bits.
- Teste `TERM=xterm-256color pajex`.
- Se o terminal não suportar RGB, use `FNX_NO_ANIM=1 pajex`.
- Ajuste a fonte do Termux para uma monoespaçada.

### A interface trava ou fica lenta demais

```bash
pajex → 4 CONFIG → 9 UI PACE → 1.0x
```

Ou:

```bash
PAJEX_PACE=1.0 pajex
```

---

## Jogo e desempenho

### Continua com stutter

1. A primeira partida após update compila shaders. Avalie a **segunda**.
2. Feche apps pesados e o Termux depois que o jogo abrir.
3. Mantenha 20 GB+ livres.
4. Jogue fora do carregador.
5. Teste `insane` apenas com o aparelho frio.
6. Verifique a temperatura:
   ```bash
   cat /sys/class/thermal/thermal_zone20/temp
   ```

### O jogo demora a carregar

- Cache de shader pode ter sido limpo pelo Android por falta de espaço.
- Não use “limpar cache”/“acelerar” antes de jogar.
- Deixe a primeira partida terminar de compilar.

### 30 fps não é suficiente

O hardware é o limite. O PAJEX prioriza **estabilidade** em 30 fps. Para tentar 60:

```bash
FNX_FPS=60 fnx
```

Mas espere mais calor e quedas. Não há garantia.

### Play Store / login Google quebrado

O GMS foi desativado.

Root:

```bash
fn gms on
```

ADB:

```bash
adb shell pm enable com.google.android.gms
```

Ou use `pajex → 4 CONFIG → 5 GMS → manter` antes de aplicar.

### Notificações pararam

Mesmo motivo do GMS. Reative ou configure para manter.

### RAM insuficiente

3.7 GB é o limite do aparelho. Feche OpenCode, Termux, navegador e redes sociais depois que o jogo abrir. O guardião protege o jogo, mas não cria memória.

### Armazenamento cheio

```bash
df -h /data
```

Apague downloads, vídeos e apps que não usa. Evite “limpar cache” do Fortnite — isso apaga shaders.

---

## ADB

### `adb: command not found`

```bash
pkg install -y android-tools
```

### `adb devices` vazio

1. Confirme que a **Depuração sem fio** está ligada.
2. Veja a porta atual (muda a cada reconexão).
3. Pareie de novo:
   ```bash
   adb pair 127.0.0.1:PORTA
   adb connect 127.0.0.1:PORTA
   ```
4. `adb kill-server` antes de tentar de novo.

### `offline`

```bash
adb kill-server
adb start-server
adb connect 127.0.0.1:PORTA
```

Se persistir, desligue e religue a depuração sem fio, e pareie novamente.

### `unauthorized`

Aceite o popup no celular. Se não aparecer, revogue as autorizações em **Opções do desenvolvedor → Revogar autorizações de depuração USB** e reconecte.

### `more than one device/emulator`

```bash
adb devices
adb -s 127.0.0.1:PORTA shell wm size
```

### O reset ADB não funciona

```bash
ls -l ~/.pajex_state/adb.env
```

Se não existir, o baseline não foi salvo (a aplicação falhou antes). Reconecte, aplique e resete. Se perdeu a conexão, reinicie o celular e reative o GMS manualmente se necessário.

### Display continua alterado após reset

```bash
adb shell wm size reset
adb shell wm density reset
```

---

## Estado e arquivos

### Onde ficam as coisas?

| Caminho | Conteúdo |
|---|---|
| `~/fn/` | scripts instalados |
| `~/.pajex.conf` | configurações |
| `~/.pajex_state/adb.env` | baseline ADB |
| `~/.pajex_state/adb.on` | marcador de ADB ativo |
| `~/.fn_state/saved.v2` | baseline root |
| `~/.fn_state/on` | marcador de root ativo |
| `~/.fn_state/guard.log` | log do guardião |
| `~/.pajex_backup/` | backups do instalador |

### Apagar tudo e começar de novo

```bash
fnr                                   # root
pajex → 3 ADB → 2 RESET               # ADB
bash ~/PAJEX/uninstall.sh --purge
rm -rf ~/PAJEX
```

Depois reinstale. **Nunca** apague `~/.fn_state` com o root ativo.

### O instalador fez backup. Como voltar?

```bash
ls ~/.pajex_backup/
cp -a ~/.pajex_backup/fn-AAAAMMDD-HHMMSS/. ~/fn/
```

---

## Coletar informações para uma issue

Rode e copie a saída:

```bash
echo "== PAJEX =="
cat ~/.pajex.conf 2>/dev/null
echo "== Termux =="
termux-info 2>/dev/null | head -20
echo "== Android =="
getprop ro.product.model
getprop ro.build.version.release
getprop ro.product.cpu.abi
echo "== Root =="
command -v su && su -c id 2>/dev/null
echo "== Display =="
wm size 2>/dev/null
wm density 2>/dev/null
echo "== Estado =="
ls -l ~/.fn_state 2>/dev/null
ls -l ~/.pajex_state 2>/dev/null
echo "== ADB =="
adb devices 2>/dev/null
echo "== Temperatura =="
cat /sys/class/thermal/thermal_zone20/temp 2>/dev/null
```

Inclua na issue:

- modelo e Android;
- versão do Termux;
- root (KernelSU/Magisk/APatch) ou “sem root”;
- o comando exato que falhou;
- a mensagem de erro completa;
- se o problema é root ou ADB.

---

**PAJEX · criado por Pajezx.**
