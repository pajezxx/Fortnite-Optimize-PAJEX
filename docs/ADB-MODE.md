# Modo ADB — máximo sem root

O modo ADB existe para quem **não tem root**. Ele usa a **Depuração sem fio** do Android para rodar comandos como o usuário `shell` — o mesmo tipo de acesso que um PC com ADB teria.

> **Não é root.** O PAJEX não mexe em CPU, GPU, tensões, VM do kernel nem no INI do Fortnite sem root.
> Ainda assim, display, refresh, GameManager e processos podem melhorar bastante o frametime.

---

## Requisitos

| Item | Observação |
|---|---|
| Android 11+ | O pareamento sem fio apareceu no Android 11 |
| Depuração sem fio | **Opções do desenvolvedor → Depuração sem fio** |
| Termux | Com `android-tools` instalado |
| Wi-Fi ou rede local | O pareamento usa `127.0.0.1` no próprio celular |
| Mesmo aparelho | Você pareia o Android consigo mesmo, sem PC |

> Em Android 10 ou anterior, o modo ADB pode não funcionar. Use root ou fique sem esta opção.

---

## Instalar o ADB no Termux

```bash
pkg install -y android-tools
adb version
```

Se `adb` não for encontrado:

```bash
pkg update -y
pkg install -y android-tools
```

---

## Parear passo a passo

### 1. Ativar opções do desenvolvedor

1. **Ajustes → Sobre o telefone → Informações do software**.
2. Toque **7 vezes** em **Número da versão**.
3. Volte e abra **Opções do desenvolvedor**.
4. Ative **Depuração USB** (ajuda em alguns aparelhos).
5. Ative **Depuração sem fio**.

### 2. Abrir o pareamento

1. Toque em **Parear dispositivo com código**.
2. Anote:
   - IP (normalmente `127.0.0.1` ou o IP da rede);
   - **porta de pareamento**;
   - código de 6 dígitos.
3. Mantenha essa tela aberta.

### 3. Parear no Termux

```bash
adb pair 127.0.0.1:PORTA_DE_PAREAMENTO
```

Digite o código de 6 dígitos quando pedir.

Saída esperada:

```text
Enter pairing code: 123456
Successfully paired to 127.0.0.1:37421 [guid=adb-...]
```

### 4. Conectar

Feche a tela de pareamento e veja a **porta de conexão** em **Depuração sem fio** (é diferente da porta de pareamento):

```bash
adb connect 127.0.0.1:PORTA_DE_CONEXAO
adb devices
```

Saída esperada:

```text
List of devices attached
127.0.0.1:41235    device
```

### 5. Pelo menu do PAJEX

```text
pajex → 3 ADB → 3 SETUP
```

O menu mostra o passo a passo e permite testar. Depois:

```text
4 TESTAR   → mostra serial, modelo, Android e display
1 APLICAR  → aplica a otimização
2 RESET    → restaura o estado salvo
```

---

## O que o modo ADB altera

### Display

- `wm size` e `wm density` para a resolução escolhida:
  - `540p` → 540×1170 @ 225
  - `600p` → 600×1300 @ 250
  - `720p` → 720×1560 @ 300
  - `900p` → 900×1950 @ 375
- `min_refresh_rate` e `peak_refresh_rate` em 60 Hz.

### Sistema

- Blur de janela desligado.
- `low_power=0` e `adaptive_battery=0`.
- Doze light/deep desativados durante a sessão.
- Scans de Wi-Fi/BLE e dados sempre ativos desligados.
- App freezer ativado.
- Force GPU rendering.
- Timeout de tela no máximo; som de interface e háptica desativados durante a sessão (o RESET restaura).

### Processos

- Force-stop de apps pesados (redes sociais, lojas, navegadores, gravadores, Game Launcher etc.).
- Google Play Services desativado **se** a configuração permitir.
- Caches de shader/textura preservados (sem `pm trim-caches`).

### Jogo

- `cmd game mode custom com.epicgames.fortnite`.
- `cmd game set --downscale <valor> --fps 60`.
- Props `debug.sf.latch_unsignaled`, `debug.performance.tuning`, `video.accelerate.hw`.
- Contagem regressiva e abertura via `am start`.

### Contagem e abertura

A contagem usa o valor de `~/.pajex.conf` (`PAJEX_COUNTDOWN`, padrão 10 s). Para pular a abertura, use o backend root com `FNX_NO_LAUNCH=1`; no modo ADB, a abertura faz parte do fluxo.

---

## O que o modo ADB **não** altera

- Governor, `scaling_min_freq`, `scaling_max_freq`, uclamp, cpusets.
- GPU Mali/GED, `power_policy`, `dvfs_period`, `custom_boost_gpu_freq`.
- Tensões, VM, `swappiness`, `min_free_kbytes`, I/O scheduler, F2FS.
- `GameUserSettings.ini` do Fortnite.
- Qualquer partição ou APK.

Esses controles exigem root. O modo ADB é o **máximo possível** dentro das permissões do usuário `shell`.

---

## Estado e restauração

Na primeira aplicação, o PAJEX salva o estado original em:

```text
~/.pajex_state/adb.env
```

Esse arquivo contém display, densidade, refresh, GMS, doze, props, timeout, som, háptica, freezer, blur e flags de energia.

Para restaurar:

```text
pajex → 3 ADB → 2 RESET
```

O reset:

1. Confere a conexão ADB.
2. Restaura `wm size` / `wm density`.
3. Restaura refresh e settings.
4. Reativa GMS se estava ativo.
5. Restaura doze, props e GameManager (`cmd game reset`).
6. Remove o marcador `~/.pajex_state/adb.on`.

### Recoletar o baseline

Se você mudou a resolução manualmente depois de aplicar, o baseline pode ficar errado. Para recoletar:

```bash
pajex → 3 ADB → 2 RESET
rm -f ~/.pajex_state/adb.env
pajex → 3 ADB → 1 APLICAR
```

Só faça isso com o estado do aparelho já restaurado.

### Se perder a conexão

O `adb.env` fica no aparelho. Reconecte o ADB e rode o RESET. Se não conseguir reconectar:

- Reinicie o celular (display e refresh voltam ao normal).
- Reative a depuração sem fio e tente de novo.

Display e refresh **não** sobrevivem a um reboot. Settings como GMS desativado **sim** — reative manualmente se necessário:

```bash
adb shell pm enable com.google.android.gms
```

---

## Segurança da depuração sem fio

- A depuração sem fio permite acesso poderoso ao aparelho. **Desative** quando não estiver usando.
- O pareamento exige código e fica restrito à rede local.
- Evite parear em Wi-Fi público.
- O PAJEX não abre portas, não instala certificados e não envia dados para servidores.
- Se `adb devices` mostrar um dispositivo desconhecido, rode `adb disconnect` e re pareie.

---

## Problemas comuns

| Sintoma | Causa | Solução |
|---|---|---|
| `adb: command not found` | Pacote ausente | `pkg install -y android-tools` |
| `failed to connect` | Porta errada/expirada | Veja a porta atual em Depuração sem fio |
| `offline` | Conexão travada | `adb kill-server`, pareie e conecte de novo |
| `unauthorized` | Popup não aceito | Aceite “Permitir depuração USB?” no celular |
| `adb devices` vazio | Sem conexão | Repita o pareamento; confirme que a tela está aberta |
| `more than one device` | Emulador/outro device | `adb -s 127.0.0.1:PORTA shell ...` |
| Reset não restaura | `adb.env` ausente | Reaplique e resete; ou reinicie o celular |
| GMS continua desativado | Reset sem ADB | `adb shell pm enable com.google.android.gms` |
| Display estranho após reboot | Override não persistiu | `adb shell wm size reset && adb shell wm density reset` |

### Comandos de diagnóstico

```bash
adb devices -l
adb shell getprop ro.product.model
adb shell getprop ro.build.version.release
adb shell wm size
adb shell wm density
adb shell settings get system peak_refresh_rate
adb shell pm list packages -e | grep gms
```

---

## Limitações honestas

- Sem root, o ganho vem de **display, refresh, GameManager e processos**.
- Não há controle de clocks, governor, GPU ou memória do kernel.
- O Fortnite pode reverter o GameManager ao abrir; o PAJEX aplica antes do launch.
- A primeira partida após update ainda compila shaders.
- Não espere o mesmo resultado do modo root.

---

**PAJEX · criado por Pajezx.**
