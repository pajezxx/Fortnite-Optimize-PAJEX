# Modo ROOT — pacote completo

O modo root é o coração do PAJEX. Ele usa o backend testado `fnx` para aplicar o máximo de otimização que o kernel Android permite, e o `fnr` para restaurar tudo.

> **Pré-requisito:** root funcional (KernelSU, Magisk ou APatch) e o comando `su` respondendo.
> O PAJEX **não instala root** e **não altera o APK** do Fortnite.

---

## Como aplicar

```bash
pajex → 1 JOGAR
```

ou

```bash
fnx
```

Perfis:

```bash
fnx            # ULTRA
fnx insane      # máximo absoluto
fnx safe        # conservador
```

### O que acontece, em ordem

1. O baseline é salvo em `~/.fn_state/saved.v2` (somente se ainda não existir).
2. Display e refresh são ajustados.
3. CPU, scheduler, cpusets, uclamp e GPU são configurados.
4. Memória, I/O e F2FS recebem os ajustes.
5. Apps pesados são forçados a parar; GMS pode ser desativado.
6. GameManager e `GameUserSettings.ini` são configurados.
7. O guardião térmico inicia em background.
8. Uma contagem regressiva (10 s por padrão) aparece.
9. O Fortnite é aberto.

---

## O que é alterado

### Display

- Resolução **600×1300 @ 250 dpi** no perfil ULTRA (menos pixels = mais GPU livre).
- Refresh travado em **60 Hz**.
- Animações em **0**, blur de janela **off**, app freezer **on**.
- Som de interface e háptica desativados (o `fnr` restaura).
- `screen_off_timeout` no máximo, `low_power=0`, `adaptive_battery=0`.

### CPU e scheduler

- Governor **performance** nos dois clusters.
- **Driver MediaTek `mtk-cpufreq-hw`:** neste aparelho, `scaling_min_freq` pode seguir `scaling_max_freq` depois da escrita do máximo. Por isso o perfil `high` só coloca o governor em performance e deixa o driver escalar; `max`/`insane` travam no máximo. O `fnr` escreve o **max primeiro** e o **min por último**.
- `top-app` uclamp.min = **100** e `latency_sensitive=1`; o guardião reaplica enquanto o jogo está aberto.
- cpusets:
  - background / system-background / restricted → **0-1**
  - foreground / midground / sf / foreground-boost → **0-3**
  - foreground_window → **0-5**
  - top-app → **0-7** (jogo nos A76)

### I/O e memória

- Scheduler **none**, `read_ahead_kb=2048`, `nr_requests=31`, `iostats=0`.
- F2FS `iostat_enable=0`.
- **MGLRU** ligado.
- `min_free_kbytes=32768`, `swappiness=60`, `vfs_cache_pressure=100`, `watermark_scale_factor=120`.
- `compact_memory` no fim.
- **Sem `drop_caches` e sem `pm trim-caches`**, para preservar shader/texture cache e acelerar o próximo carregamento.

### GPU (Mali-G57 MC2)

- `power_policy=always_on`.
- `dvfs_period=50`.
- **GED `custom_boost_gpu_freq=0`** → trava em **1003 MHz**.
- `gpu_fps=60`.
- `debug.sf.latch_unsignaled=1`, `debug.performance.tuning=1`, `video.accelerate.hw=1`.

### Processos

- Force-stop de GMS, teclado Samsung, VPN, redes sociais, lojas, Game Launcher, gravadores e outros bloat.
- **Google Play Services desativado** por padrão (`pm disable-user --user 0`).
- `am kill-all` apenas; caches de shader/textura são preservados.

### Fortnite

- Patch do `GameUserSettings.ini`:
  - sombras, GI, reflexos, pós, texturas, efeitos, folhagem, shading, paisagem e view distance em **0**;
  - `TemporalSuperResolutionQuality=Low`;
  - `bUseVSync=False`, `bAllowVideoPlayback=False`, `bShowFPS=True`;
  - lobby a **30 fps**; `MobileFPSMode=Mode_30Fps` e `FrameRateLimit=30` por padrão.
- GameManager:
  - modo **custom**;
  - **downscale 0.3**;
  - **FPS 60** (teto do sistema; o INI continua em 30 para segurar o calor).
- Backup automático: `GameUserSettings.ini.vanilla` e `.fnbak`.

### Guardião térmico

O `guard.sh` roda em background e:

- coloca o jogo em `oom_score_adj=-1000`, `renice -20` e `ionice` classe 2;
- protege **todos** os processos do jogo (inclusive o compilador remoto de PSO);
- monitora `thermal_zone20` (`ap_ntc`);
- acima de **92 °C**: **só a GPU** cai para **390 MHz**; a CPU continua em performance;
- ao voltar a **85 °C**: a GPU retorna a **1003 MHz**;
- ao fechar o jogo: restaura o max original (2000/2200 MHz), deixa o min econômico (500/725 MHz) e solta a GPU para 390 MHz.

---

## Variáveis do modo root

| Variável | Padrão | Efeito |
|---|---|---|
| `FNX_RES` | `600` | `540`, `600`, `720` ou `900` |
| `FNX_DOWNSCALE` | `0.3` | `0.3` a `0.9` |
| `FNX_FPS` | `30` | `30` ou `60` no INI |
| `FNX_FLOOR` | `high` | `off`/`high` = performance sem travar; `max` = trava no máximo |
| `FNX_MAX_CLOCKS` | `0` | `1` trava os clocks no máximo |
| `FNX_FIXED` | `0` | `1` ativa fixed performance mode |
| `FNX_KEEP_GMS` | `0` | `1` mantém o Play Services |
| `FNX_THERMAL_GUARD` | `1` | `0` desliga o guardião térmico |
| `FNX_TEMP_MAX` | `92` | temperatura em que só a GPU cai |
| `FNX_TEMP_RESUME` | `85` | temperatura de retomada da GPU |
| `FNX_GUARD_INTERVAL` | `15` | segundos entre checagens |
| `FNX_COUNTDOWN` | `10` | segundos antes de abrir o jogo; `0` desliga |
| `FNX_NO_LAUNCH` | `0` | `1` não abre o jogo |
| `FNX_NO_GUARD` | `0` | `1` não inicia o guardião |
| `FNX_AOT` | `0` | `1` compila o jogo em AOT (`speed`) |
| `FNX_DIM` | `0` | `1` baixa o brilho para 60 |
| `FNX_FAST` | `0` | `1` remove pausas da animação |
| `FNX_NO_ANIM` | `0` | `1` modo texto, sem spinners |
| `FNX_FORCE_SAVE` | `0` | `1` salva o estado mesmo com `on` ativo |
| `FNX_DRY` | `0` | `1` simula sem alterar |
| `PAJEX_PACE` | UI | `1.0` rápido a `2.4` cinematográfico |

`fnr` aceita:

| Variável | Padrão | Efeito |
|---|---|---|
| `FNX_RESTORE_INI` | `1` | restaura o `.vanilla` |
| `FNX_KEEP_INI` | `0` | `1` mantém o INI atual |
| `FNX_DRY` | `0` | simula sem alterar |

---

## Restaurar

```bash
fnr
```

ou

```bash
pajex → 2 RESET
```

O `fnr`:

1. Mata o `guard.sh` e fecha o Fortnite.
2. Restaura `wm size` / `wm density`.
3. Restaura refresh, animações, blur e freezer.
4. Restaura uclamp, cpusets, governor e clocks.
5. Restaura scheduler, readahead, nr_requests, iostats, F2FS, MGLRU, swappiness, min_free, vfs_cache_pressure e watermark.
6. Restaura GPU Mali/GED.
7. Restaura props do SurfaceFlinger.
8. Restaura settings de energia, doze, timeout, brilho, som, háptica e GPU rendering.
9. Reativa pacotes e Google Play Services/GSF.
10. Executa `cmd game reset` e restaura o `GameUserSettings.ini` do `.vanilla`.
11. Compacta memória sem apagar caches do jogo.

### Baseline

- Fica em `~/.fn_state/saved.v2`.
- Resets repetidos usam **sempre o mesmo baseline**.
- Para recoletar do zero (após atualização de sistema, por exemplo):
  ```bash
  fnr
  rm -rf ~/.fn_state/saved.v2
  fnx
  ```
- Nunca apague `~/.fn_state` com o modo root ativo.

---

## Esconder o root do Fortnite

O Fortnite pode detectar root e fechar.

### KernelSU

1. **Superuser → `com.epicgames.fortnite` → Umount modules / Hide**.
2. Opcional:
   ```bash
   su -c 'ksud denylist add com.epicgames.fortnite'
   ```

### Magisk

1. Ative **Zygisk** e **Enforce DenyList**.
2. Adicione `com.epicgames.fortnite` à DenyList.
3. Se o jogo fechar, desative módulos suspeitos e reinicie.

### Módulos de falsificação

Módulos como FFFPS mudam `ro.product.model` para outro aparelho. Se o Fortnite passar a fechar depois de um update, desative o módulo, reinicie e teste.

---

## Riscos e cuidados

- **GMS desativado** quebra Play Store, notificações Google e alguns logins. Volte com `fnr` ou `fn gms on`.
- **`fnx insane`** e `FNX_FIXED=1` travam clocks no máximo e esquentam muito. Use partidas curtas.
- **Driver MTK:** após `fnx`, o `scaling_min_freq` pode ficar igual ao máximo enquanto o aparelho estiver quente. O `fnr` tenta devolver 500/725 MHz; se o thermal ainda estiver ativo (>80 °C), espere esfriar ou reinicie.
- **Carregando** adiciona ~10 °C e antecipa o throttle. Jogue fora do carregador.
- **Térmica é o teto real.** O G99 fica em 75–85 °C fácil; o guardião só mexe na GPU aos 92 °C.
- **Armazenamento:** mantenha 20 GB+ livres.
- **Primeira partida após update:** o Fortnite recompila PSO/shader. A primeira pode engasgar; avalie a segunda.
- **RAM:** 3.7 GB é o limite. Feche OpenCode/Termux e apps pesados depois que o jogo abrir.
- **Atualização do Android:** rode `fnr`, reinicie e aplique de novo.

---

## Expectativa honesta

O G99 + 3.7 GB está abaixo do mínimo ideal do Fortnite. O teto é a **game thread single-core num A76 a 2.2 GHz**.

- ✅ Menos stutter e menos quedas em briga.
- ✅ Carregamento mais rápido com cache quente.
- ✅ CPU não fica capada em 500/725 MHz durante o jogo.
- ✅ Throttle mais tarde.
- ❌ Não vira 60 fps estável. Meta real: **30 fps com quedas menores**.

---

**PAJEX · criado por Pajezx.**
