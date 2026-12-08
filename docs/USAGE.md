# Como usar o PAJEX

Guia prático da interface e dos comandos. Para instalar, veja [INSTALL.md](INSTALL.md).

---

## Abrir a central

```bash
pajex
```

A tela mostra telemetria (CPU, GPU, RAM, bateria), o menu e a configuração atual. Digite o número e pressione **Enter**.

| Tecla | Ação |
|---|---|
| `1` | Modo root: aplica e abre o Fortnite |
| `2` | Modo root: restaura tudo |
| `3` | Abre o menu ADB (sem root) |
| `4` | Configurações |
| `5` | Créditos |
| `6` | Status do aparelho |
| `0` | Sair |
| `q` | Sair (atalho) |

> A interface é intencionalmente mais lenta. Se quiser acelerar, use `4 CONFIG → 9 UI PACE` e escolha `1.0x`.

---

## 1 JOGAR — modo root

Fluxo:

1. O PAJEX exporta suas configurações para o backend `fnx`.
2. O `fnx` salva o baseline (na primeira vez).
3. Aplica display, refresh, CPU/GPU, memória, I/O e processos.
4. Faz o patch do `GameUserSettings.ini` e do GameManager.
5. Inicia o guardião térmico em segundo plano.
6. Mostra a **contagem regressiva** (padrão 10 s).
7. Abre o Fortnite.

Durante a contagem:

- Feche apps pesados.
- Não bloqueie a tela.
- Não feche o Termux.
- Se quiser pular a abertura, use `FNX_NO_LAUNCH=1 fnx` no terminal.

Ao terminar de jogar:

- Volte ao Termux e rode `pajex → 2 RESET`, ou `fnr`.
- O reset fecha o jogo, mata o guardião e restaura o baseline.

### Perfis

| Perfil | O que muda |
|---|---|
| `ultra` | 600p, downscale 0.3, FPS 30 no INI, GMS desativado, clocks livres com piso alto. **Recomendado.** |
| `insane` | Trava CPU/GPU no máximo e ativa fixed performance. Esquenta mais; use partidas curtas. |
| `safe` | Mantém GMS, downscale 0.5 e clocks sem travar. Para quem precisa de notificações/login Google. |

### Exemplos diretos

```bash
fnx                     # ULTRA
fnx insane              # máximo absoluto
fnx safe                # conservador
FNX_NO_LAUNCH=1 fnx     # aplica sem abrir o jogo
fnr                     # restaura tudo
```

---

## 2 RESET — modo root

Executa `fnr`:

1. Mata o guardião e fecha o Fortnite.
2. Restaura resolução, densidade, refresh e animações.
3. Restaura uclamp, cpusets, governor e clocks.
4. Restaura scheduler, readahead, F2FS, MGLRU, swappiness e watermark.
5. Restaura GPU Mali/GED.
6. Restaura props do SurfaceFlinger.
7. Restaura settings de energia, brilho, som e háptica.
8. Reativa pacotes e Google Play Services.
9. Restaura o `GameUserSettings.ini` do `.vanilla`.
10. Compacta memória sem apagar cache do jogo.

O baseline fica em `~/.fn_state/saved.v2` e **não é sobrescrito** por resets repetidos.

---

## 3 ADB — modo sem root

Menu:

```text
1 APLICAR   otimização máxima via ADB
2 RESET     volta ao padrão
3 SETUP     pareamento passo a passo
4 TESTAR    verificar conexão
0 VOLTAR
```

Antes de aplicar, o PAJEX testa a conexão. Se não houver dispositivo, ele explica como parear.

O que o modo ADB faz:

- Resolução e densidade via `wm size` / `wm density`.
- Refresh mínimo e máximo em 60 Hz.
- Desliga blur, low power, doze, scans de Wi-Fi/BLE e dados sempre ativos.
- Ativa app freezer e force GPU rendering.
- Force-stop de apps pesados.
- Desativa GMS (se configurado).
- GameManager `custom` com downscale e FPS 60.
- Props de SurfaceFlinger.
- Contagem regressiva e abertura do jogo.
- Reset completo usando `~/.pajex_state/adb.env`.

O que **não** faz: CPU/GPU/VM do kernel e INI do jogo. Veja [ADB-MODE.md](ADB-MODE.md).

---

## 4 CONFIG — ajustes

Cada tecla alterna o valor. `S` salva; `0` volta (salva automaticamente).

| Tecla | Opção | Valores |
|---|---|---|
| `1` | Perfil | `ultra` → `insane` → `safe` |
| `2` | Resolução | `540p` → `600p` → `720p` → `900p` |
| `3` | Downscale | `0.3` → `0.4` → `0.5` → `0.6` → `0.7` |
| `4` | FPS do INI | `30` ↔ `60` |
| `5` | GMS | desativar ↔ manter |
| `6` | Térmico | on ↔ off |
| `7` | Temp. máxima | `88` → `90` → `92` → `95 °C` |
| `8` | Contagem | `0` → `5` → `10` → `15` → `20 s` |
| `9` | UI Pace | `1.0x` → `1.6x` → `1.8x` → `2.0x` → `2.2x` → `2.4x` |
| `S` | Salvar | grava em `~/.pajex.conf` |
| `0` | Voltar | menu principal |

### Dicas de ajuste

- **Borrado demais?** Aumente o downscale para `0.4` ou `0.5`, ou use `720p`.
- **Muito calor?** Baixe a temperatura máxima para `88 °C`, mantenha o térmico on e evite `insane`.
- **Login Google quebrado?** Ative “manter GMS” ou use o perfil `safe`.
- **Interface muito lenta?** `UI PACE = 1.0x`.
- **Quer ver a contagem?** Deixe `10 s`; para desligar, `0 s`.

As configurações valem para os próximos `JOGAR`/`APLICAR`.

---

## 5 CRÉDITOS

Mostra autor, versão, modos e tema. **Pajezx** é o criador do projeto.

---

## 6 STATUS

Mostra:

- Modo root ativo ou restaurado.
- Guardião rodando ou parado.
- Estado do modo ADB.
- GMS ativo/desativado.
- Resolução atual (`wm size`).

---

## Comandos avançados

### Root

```bash
FNX_RES=720 FNX_DOWNSCALE=0.4 fnx     # mais nítido
FNX_FPS=60 fnx                        # INI em 60 (esquenta mais)
FNX_NO_GUARD=1 fnx                    # sem guardião térmico
FNX_AOT=1 fnx                         # compila o jogo em AOT (demora)
FNX_DIM=1 fnx                         # brilho em 60
FNX_COUNTDOWN=20 fnx                  # contagem maior
```

### ADB

```bash
PAJEX_ADB_BIN=/caminho/para/adb pajex-adb   # usa outro binário
```

### Simulação

```bash
FNX_DRY=1 FNX_NO_ANIM=1 fnx
FNX_DRY=1 FNX_NO_ANIM=1 fnr
```

`FNX_DRY=1` não altera o sistema, mas ainda cria arquivos de estado. Em teste, use um diretório temporário:

```bash
FN_STATE_DIR="$PREFIX/tmp/fnstate" FNX_DRY=1 FNX_NO_ANIM=1 fnx
```

---

## Rotina recomendada

1. Reinicie o celular se estiver ligado há muitos dias.
2. Feche apps pesados e o carregador.
3. Abra `pajex → 1 JOGAR`.
4. Espere a contagem e o jogo carregar.
5. Jogue a **primeira partida** sabendo que pode haver compilação de shaders.
6. Avalie a **segunda partida**, com cache quente.
7. Ao sair, `pajex → 2 RESET`.
8. Se for jogar de novo no mesmo dia, pode manter o modo root ativo — mas monitore a temperatura.

---

## Expectativa realista

O Fortnite é pesado para celulares de entrada. O PAJEX reduz stutter, melhora o carregamento e evita throttling agressivo, mas **não transforma um Helio G99 em 60 fps fixos**.

- ✅ Menos quedas em briga.
- ✅ Carregamento mais rápido depois do cache.
- ✅ Menos mortes de processo por memória.
- ✅ Throttle mais tarde.
- ❌ Não garante 60 fps.
- ❌ Não compensa RAM insuficiente.
- ❌ Não resolve internet ruim.

---

**PAJEX · criado por Pajezx.**
