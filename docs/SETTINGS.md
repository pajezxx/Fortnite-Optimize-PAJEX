# Configurações do PAJEX

Tudo pode ser ajustado pela interface:

```text
pajex → 4 CONFIG
```

As escolhas são salvas em **`~/.pajex.conf`** e usadas no próximo `JOGAR` (root) ou `APLICAR` (ADB).

---

## Arquivo de configuração

```bash
cat ~/.pajex.conf
```

Conteúdo padrão:

```bash
PAJEX_PROFILE='ultra'
PAJEX_RES='600'
PAJEX_DOWNSCALE='0.3'
PAJEX_FPS='30'
PAJEX_KEEP_GMS='0'
PAJEX_THERMAL_GUARD='1'
PAJEX_TEMP_MAX='92'
PAJEX_COUNTDOWN='10'
PAJEX_PACE='1.8'
```

O arquivo tem permissão `600` (só o seu usuário lê). Para editar manualmente:

```bash
nano ~/.pajex.conf
```

Depois abra o PAJEX novamente. Valores inválidos são corrigidos para o padrão ao carregar.

### Resetar configurações

```bash
rm -f ~/.pajex.conf
pajex
```

O PAJEX recria o arquivo com os padrões.

---

## Opções da interface

### 1. Perfil

| Valor | Comportamento |
|---|---|
| `ultra` | Equilíbrio recomendado: downscale 0.3, FPS 30, GMS desativado, térmico on |
| `insane` | Trava CPU/GPU no máximo, fixed performance; mais calor e consumo |
| `safe` | Mantém GMS, downscale 0.5, sem travar clocks |

Ao trocar o perfil, alguns valores são ajustados automaticamente. Você ainda pode alterá-los depois.

**Use `insane` apenas** em partidas curtas, com o aparelho frio e fora do carregador.

### 2. Resolução

| Valor | Resolução | Densidade | Uso |
|---|---|---|---|
| `540p` | 540×1170 | 225 | Máximo desempenho, mais borrado |
| `600p` | 600×1300 | 250 | **Padrão recomendado** |
| `720p` | 720×1560 | 300 | Mais nítido, mais carga |
| `900p` | 900×1950 | 375 | Nitidez alta, exige mais GPU |

A resolução é aplicada via `wm size`/`wm density` (root ou ADB). O Fortnite renderiza em uma resolução interna separada (downscale).

### 3. Downscale

| Valor | Efeito |
|---|---|
| `0.3` | **Padrão** — máximo alívio de GPU, imagem mais suave |
| `0.4` | Um pouco mais nítido |
| `0.5` | Equilíbrio |
| `0.6` | Nitidez maior |
| `0.7` | Próximo do nativo; mais carga |

No root, o downscale vai para o GameManager. No ADB, também via `cmd game set --downscale`.

Se a imagem ficar **borrada demais**, suba para `0.4`/`0.5`. Se o jogo **travar muito**, desça.

### 4. FPS do INI

| Valor | Efeito |
|---|---|
| `30` | **Padrão** — menos calor, frametime mais estável |
| `60` | Teto maior, porém esquenta e pode oscilar |

O GameManager continua em 60 fps como teto do sistema. O INI em 30 segura o calor no perfil recomendado.

### 5. GMS (Google Play Services)

| Valor | Efeito |
|---|---|
| `desativar` | Menos wakeups e ~200 MB de RAM; quebra Play Store/notificações Google |
| `manter` | Login Google e notificações funcionam; menos RAM livre |

Se você precisa de login Google no jogo, use **manter** ou o perfil `safe`.

Para reativar fora do PAJEX:

```bash
fn gms on          # root
adb shell pm enable com.google.android.gms   # ADB
```

### 6. Guardião térmico

| Valor | Efeito |
|---|---|
| `on` | Monitora a temperatura e reduz só a GPU acima do limite |
| `off` | Não monitora; mais risco de throttle agressivo e fechamento |

Desligar não aumenta o desempenho sustained — normalmente piora, porque o sistema térmico entra com tudo.

### 7. Temperatura máxima

| Valor | Comportamento |
|---|---|
| `88 °C` | Conservador; reduz a GPU cedo |
| `90 °C` | Equilibrado |
| `92 °C` | **Padrão** |
| `95 °C` | Agressivo; só para testes curtos |

A histerese de retomada é **7 °C abaixo** (ex.: 92 → 85 °C).

### 8. Contagem regressiva

| Valor | Efeito |
|---|---|
| `0` | Abre imediatamente |
| `5` | Rápido |
| `10` | **Padrão** |
| `15` | Tempo para fechar apps |
| `20` | Bastante calma |

A contagem acontece **depois** da otimização e **antes** de abrir o jogo. Usa segundos reais, independente da velocidade da UI.

> `FNX_NO_LAUNCH=1 fnx` pula a contagem **e** a abertura.

### 9. UI Pace

| Valor | Sensação |
|---|---|
| `1.0x` | Rápida |
| `1.6x` | Leve |
| `1.8x` | **Padrão** |
| `2.0x` | Cinematográfica |
| `2.2x` | Bem lenta |
| `2.4x` | Máxima imersão |

Afeta apenas as animações da interface. A contagem regressiva continua em segundos reais.

### S. Salvar

Grava imediatamente em `~/.pajex.conf`. As teclas `0` e `q` também salvam ao sair.

---

## Variáveis de ambiente

Você pode sobrescrever sem editar o arquivo:

```bash
FNX_RES=720 PAJEX_DOWNSCALE=0.4 pajex
```

### Root (`fnx` / `fnr`)

| Variável | Padrão | Efeito |
|---|---|---|
| `FNX_RES` | `600` | `540`, `600`, `720`, `900` |
| `FNX_DOWNSCALE` | `0.3` | `0.3`–`0.9` |
| `FNX_FPS` | `30` | `30`/`60` no INI |
| `FNX_FLOOR` | `high` | `off`, `high`, `max` |
| `FNX_MAX_CLOCKS` | `0` | `1` trava no máximo |
| `FNX_FIXED` | `0` | `1` fixed performance |
| `FNX_KEEP_GMS` | `0` | `1` mantém GMS |
| `FNX_THERMAL_GUARD` | `1` | `0` desliga guardião |
| `FNX_TEMP_MAX` | `92` | limite térmico |
| `FNX_TEMP_RESUME` | `85` | retomada |
| `FNX_GUARD_INTERVAL` | `15` | intervalo do guardião |
| `FNX_COUNTDOWN` | `10` | contagem antes do jogo |
| `FNX_NO_LAUNCH` | `0` | `1` não abre o jogo |
| `FNX_NO_GUARD` | `0` | `1` sem guardião |
| `FNX_AOT` | `0` | `1` compila AOT |
| `FNX_DIM` | `0` | `1` brilho 60 |
| `FNX_FAST` | `0` | `1` sem pausas |
| `FNX_NO_ANIM` | `0` | `1` modo texto |
| `FNX_DRY` | `0` | `1` simula |
| `FNX_FORCE_SAVE` | `0` | `1` ressalva estado |
| `FNX_RESTORE_INI` | `1` | `fnr` restaura INI |
| `FNX_KEEP_INI` | `0` | `1` mantém INI atual |

### PAJEX / ADB

| Variável | Padrão | Efeito |
|---|---|---|
| `PAJEX_CONF` | `~/.pajex.conf` | arquivo de configuração |
| `PAJEX_STATE` | `~/.pajex_state` | estado ADB |
| `PAJEX_PACE` | `1.8` | velocidade da UI |
| `PAJEX_ADB_BIN` | `adb` | binário ADB alternativo |
| `FNX_COUNTDOWN` | `10` | contagem root |
| `FN_DIR` | `~/fn` | diretório dos scripts |
| `FN_STATE_DIR` | `~/.fn_state` | estado root |
| `PAJEX_UI_NO_SU` | `1` | evita `su` nos menus |
| `PAJEX_ALLOW_NON_TERMUX` | `0` | permite teste do instalador fora do Termux |

---

## Exemplos práticos

### Mais nítido, menos performance

```bash
FNX_RES=720 FNX_DOWNSCALE=0.5 fnx
```

### Máximo desempenho (com cautela)

```bash
pajex → 4 CONFIG → 1 PERFIL → insane
```

### Jogar sem desativar o Google

```bash
pajex → 4 CONFIG → 5 GMS → manter
```

### Interface rápida

```bash
pajex → 4 CONFIG → 9 UI PACE → 1.0x
```

### Testar sem alterar o sistema

```bash
FNX_DRY=1 FNX_NO_ANIM=1 fnx
```

### Ver o que será aplicado

```bash
cat ~/.pajex.conf
```

---

## Prioridade das configurações

1. Variável de ambiente exportada na hora (`FNX_RES=720 fnx`).
2. Valores do `~/.pajex.conf` carregados pelo `pajex`.
3. Padrões internos do script.

O `pajex` exporta as configurações para o `fnx`, então o que está na interface vence os padrões — mas uma variável exportada manualmente ainda pode sobrescrever.

---

**PAJEX · criado por Pajezx.**
