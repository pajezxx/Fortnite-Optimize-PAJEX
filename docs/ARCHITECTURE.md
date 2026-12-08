# Arquitetura do PAJEX

O PAJEX é um conjunto de scripts Bash que rodam dentro do Termux. Não há binário compilado, servidor, banco de dados ou telemetria.

---

## Mapa de arquivos

```text
~/fn/                        # instalação
├── pajex                    # central interativa
├── pajex-adb                # menu e backend sem root
├── pajex-common.sh          # config compartilhada, presets, helpers
├── fnx                      # backend root: aplicar
├── fnr                      # backend root: restaurar
├── ui.sh                    # engine visual (temas, logo, HUD, animações)
├── guard.sh                 # guardião térmico em background
└── fn                       # compatibilidade com o toolkit antigo

~/.pajex.conf                # configurações do usuário
~/.pajex_state/              # estado do modo ADB
├── adb.env                  # baseline original
└── adb.on                   # marcador de sessão ativa

~/.fn_state/                 # estado do modo root
├── saved.v2                 # baseline original
├── apply.env                # variáveis para o guardião
├── on                       # marcador de root ativo
├── guard.pid                # PID do guardião
└── guard.log                # log do guardião
```

## Fluxo — modo root

```text
pajex
  │
  ├─ carrega ~/.pajex.conf
  ├─ exporta FNX_* para o backend
  │
  ▼
fnx  ──► salva baseline (se necessário)
  │
  ├─ 01 display / refresh
  ├─ 02 CPU / scheduler / cpusets / uclamp
  ├─ 03 GPU / memória / I/O
  ├─ 04 processos / GMS
  ├─ 05 GameManager / INI do Fortnite
  ├─ 06 guard.sh em background
  ├─ 07 contagem regressiva
  └─ 08 abre o Fortnite
        │
        ▼
guard.sh (loop)
  ├─ prioridade máxima no jogo
  ├─ monitora thermal_zone20
  ├─ > limite: GPU 390 MHz
  └─ < retomada: GPU 1003 MHz
        │
        ▼
fnr  ──► lê saved.v2 e restaura tudo
```

## Fluxo — modo ADB

```text
pajex → 3 ADB
  │
  ├─ ensure_adb (adb devices)
  │
  ▼
adb_apply
  ├─ salva baseline em adb.env
  ├─ wm size / wm density
  ├─ refresh 60 Hz
  ├─ settings (blur, doze, scans, freezer)
  ├─ force-stop de apps
  ├─ GMS (opcional)
  ├─ cmd game custom + downscale
  ├─ props de SurfaceFlinger
  ├─ contagem regressiva
  └─ am start Fortnite
        │
        ▼
adb_restore  ──► lê adb.env e restaura
```

## Princípios de design

### 1. Reversibilidade first

- O baseline é salvo **antes** de qualquer alteração.
- `fnr` e o RESET do ADB leem esse baseline.
- `saved.v2` não é sobrescrito por resets repetidos.
- O instalador faz backup da instalação anterior.

### 2. Sem alterar o APK

O único arquivo do jogo tocado é `GameUserSettings.ini`, o mesmo que o próprio jogo grava. Não há patch de código, injeção, hook ou mod menu.

### 3. Falhas não fatais

Os comandos usam `2>/dev/null` e `|| true` em nós que podem não existir. Um caminho ausente (GPU de outro chipset, thermal zone diferente) é ignorado em vez de abortar.

### 4. Interface desacoplada

`ui.sh` é uma biblioteca de funções (temas, caixas, gradientes, HUD, contagem). Os backends não dependem de cores específicas para funcionar; `FNX_NO_ANIM=1` permite modo texto.

### 5. Estado fora dos scripts

Configuração e baseline ficam em `$HOME`, não dentro de `~/fn`. Atualizar os scripts não apaga seu estado.

### 6. Sem rede

Nenhum script faz download, upload ou chamada HTTP durante a operação. A instalação usa `pkg`/`git`, mas a otimização é totalmente offline.

## Componentes

### `pajex`

Menu principal. Carrega `ui.sh` e `pajex-common.sh`, lê a configuração, exporta variáveis e chama os backends. Também implementa configurações, créditos e status.

### `pajex-common.sh`

Define padrões, valida valores, salva `~/.pajex.conf`, aplica presets e fornece o helper de pausa.

### `fnx`

Backend root. Detecta resolução, perfil, nós de CPU/GPU, salva o baseline, aplica as fases, inicia o guardião e faz o patch do INI. Aceita `ultra`, `insane`, `safe`.

### `fnr`

Backend de restauração. Lê `saved.v2`, mata o guardião, fecha o jogo e reaplica o estado original em ordem segura (max antes de min nos clocks).

### `guard.sh`

Roda como `sh` do Android (não Bash do Termux) para sobreviver ao ambiente. Ajusta prioridade do jogo, monitora temperatura e alterna a GPU.

### `pajex-adb`

Implementa o modo sem root usando `adb shell`. Salva o baseline em `adb.env` e restaura com o RESET.

### `fn`

Camada de compatibilidade: `fn on`, `fn off`, `fn status`, `fn res`, `fn gms`, entre outros, delegando para `fnx`/`fnr`.

### `ui.sh`

Engine visual: temas roxo/preto/branco, logo, HUD, caixas, gradientes, spinners, contagem. Respeita `PAJEX_PACE`, `FNX_FAST`, `FNX_NO_ANIM` e `NO_COLOR`.

## Ordem de restauração

A ordem importa. Exemplo de CPU MediaTek:

1. Escrever `scaling_max_freq`.
2. Escrever `scaling_min_freq`.
3. Só então trocar o governor.

Se o mínimo for escrito antes do máximo, o driver pode rejeitar. O `fnr` segue a ordem segura.

## Limitações estruturais

- Bash não é um daemon: o guardião é um processo separado.
- Sem root, o acesso é o do usuário `shell`.
- O Android pode reverter settings ao abrir apps ou reiniciar.
- Cada fabricante nomeia nós de kernel de forma diferente.

---

**PAJEX · criado por Pajezx.**
