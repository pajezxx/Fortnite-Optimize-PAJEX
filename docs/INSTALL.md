# Instalação do zero — PAJEX

Este guia assume que você **nunca usou Termux**. Vamos do aplicativo até o primeiro jogo, com root ou sem root.

> Tempo estimado: **10 a 20 minutos** (fora o download do Fortnite).
> Você vai precisar de: Wi-Fi, ~200 MB livres para o Termux e **20 GB+ livres** para o jogo.

---

## Índice

1. [Antes de começar](#1-antes-de-começar)
2. [Instalar o Termux](#2-instalar-o-termux)
3. [Atualizar o Linux do Termux](#3-atualizar-o-linux-do-termux)
4. [Permissões e desempenho do Termux](#4-permissões-e-desempenho-do-termux)
5. [Baixar o PAJEX](#5-baixar-o-pajex)
6. [Instalar o PAJEX](#6-instalar-o-pajex)
7. [Primeira execução](#7-primeira-execução)
8. [Configurar root (opcional)](#8-configurar-root-opcional)
9. [Configurar ADB sem root](#9-configurar-adb-sem-root)
10. [Atualizar e desinstalar](#10-atualizar-e-desinstalar)
11. [Problemas na instalação](#11-problemas-na-instalação)

---

## 1. Antes de começar

### Requisitos mínimos

| Item | Mínimo | Recomendado |
|---|---|---|
| Android | 10 | 12–16 |
| Termux | F-Droid ou GitHub | versão mais recente |
| Arquitetura | ARM64 / ARM | ARM64 (arm64-v8a) |
| Espaço livre | 5 GB | **20 GB+** |
| RAM | 3 GB | 4 GB+ |
| Root | opcional | KernelSU / Magisk / APatch |
| ADB | opcional | Depuração sem fio (Android 11+) |

### O que o PAJEX **não** faz

- Não instala root.
- Não baixa APK modificado, GFX Tool, mod menu ou injeção de lib.
- Não burla anticheat, pagamentos ou limites do jogo.
- Não funciona milagrosamente em hardware abaixo do mínimo do Fortnite.

### Backup

Antes de qualquer otimização:

- Anote sua resolução original: **Ajustes → Tela → Resolução** (ou `wm size`).
- Se usa root, tenha certeza de que consegue reinstalar o gerenciador se algo der errado.
- O PAJEX salva o baseline automaticamente na primeira aplicação, mas **faça seu próprio backup** se estiver mexendo em ROM modificada.

---

## 2. Instalar o Termux

Baixe o Termux de uma fonte oficial:

- **F-Droid:** <https://f-droid.org/packages/com.termux/>
- **GitHub oficial:** <https://github.com/termux/termux-app/releases>

> ❌ **Não use a versão antiga da Play Store.** Ela está abandonada e quebra pacotes atuais.

Passos:

1. Permita instalar apps de fonte desconhecida para o navegador/gerenciador de arquivos.
2. Instale o APK.
3. Abra o Termux uma vez e aguarde a instalação inicial dos pacotes.
4. (Opcional) Permita acesso ao armazenamento:
   ```bash
   termux-setup-storage
   ```
   Aceite a permissão. Isso cria `~/storage` e ajuda a acessar downloads/backups.

### Teclado no Termux

- Toque e segure para **colar**.
- Deslize da esquerda para abrir a gaveta com **CTRL**, **ESC**, **TAB** e setas.
- `CTRL + C` cancela um comando; `CTRL + D` sai de um shell.

---

## 3. Atualizar o Linux do Termux

O Termux é um Linux completo. Atualize **antes** de instalar qualquer coisa:

```bash
pkg update -y && pkg upgrade -y
```

Se aparecerem perguntas sobre substituir arquivos de configuração, aceite o padrão (`Y` ou `N` conforme a mensagem — normalmente `Y` para manter a versão do pacote).

### Espelhos lentos ou com erro

Se o download falhar:

```bash
termux-change-repo
```

Escolha um espelho próximo (por exemplo, `Mirrors by Grimler` ou outro da sua região), depois:

```bash
pkg update -y && pkg upgrade -y
pkg clean
```

### Erros de assinatura ou pacotes quebrados

```bash
pkg install -y termux-tools
pkg update -y
```

Em último caso, reinstale o Termux (seus arquivos em `~/` podem ser preservados se você fizer backup antes).

---

## 4. Permissões e desempenho do Termux

### Impedir que o Android mate o Termux

O guardião térmico roda em segundo plano. Alguns Androids (especialmente Samsung e Xiaomi) matam processos agressivamente.

1. **Ajustes → Apps → Termux → Bateria → Sem restrições**.
2. **Ajustes → Apps → Termux → Uso de dados → Permitir em segundo plano** (se existir).
3. Em Samsung: **Ajustes → Bateria → Uso da bateria → Apps em segundo plano → Termux → Não otimizar**.

### Android 12+ — monitor de processos fantasma

O Android pode matar processos filhos do Termux. Para desativar (requer ADB, veja a seção 9):

```bash
adb shell settings put global settings_enable_monitor_phantom_procs false
```

Para reverter:

```bash
adb shell settings delete global settings_enable_monitor_phantom_procs
```

> Isso é opcional. Se o guardião ou o `fnx` fecharem sozinhos, tente este ajuste.

### Armazenamento

O Fortnite precisa de espaço para shaders e atualizações. Com menos de **10 GB livres**, o Android começa a limpar caches sozinho e o carregamento piora. O ideal é **20 GB+**.

---

## 5. Baixar o PAJEX

### Antes de baixar: entenda os caminhos

`~` é o atalho para a **home do Termux**, que neste aparelho é:

```text
/data/data/com.termux/files/home
```

Não é o Downloads do Android e não é `/sdcard`.

| Caminho | O que é |
|---|---|
| `~` | Home privada do Termux |
| `~/storage/downloads` | Downloads compartilhado do Android (`/sdcard/Download`) |
| `~/PAJEX` | Projeto extraído: instalador, docs e código-fonte |
| `~/fn` | **Instalação real do PAJEX** — é esta pasta que faz tudo funcionar |
| `~/.pajex.conf` | Suas configurações |
| `$PREFIX/bin` | Onde ficam os comandos `pajex`, `fnx`, `fnr` etc. |

> O zip pode ficar em qualquer lugar (Downloads, por exemplo). Ele serve **só para instalar**.
> Depois de instalar, o PAJEX roda a partir de `~/fn`. Não é preciso manter o zip nem a pasta `~/PAJEX`.

### Opção A — Git (recomendado)

```bash
pkg install -y git
git clone https://github.com/SEU-USUARIO/PAJEX.git ~/PAJEX
```

Ou, em uma linha (atualiza, baixa e instala):

```bash
pkg update -y && pkg install -y git && git clone --depth=1 https://github.com/SEU-USUARIO/PAJEX.git ~/PAJEX && bash ~/PAJEX/install.sh --deps --run
```

> Troque `SEU-USUARIO` pelo usuário real do repositório.

### Opção B — Zip da release

1. Baixe `PAJEX-v3.0.0-termux.zip` na página de releases.
2. Salve em Downloads. Se estiver na pasta entregue, o caminho fica:
   ```text
   ~/storage/downloads/PAJEX-3.0.0/PAJEX-v3.0.0-termux.zip
   ```
3. Extraia **na home do Termux**:
   ```bash
   pkg install -y unzip
   cd ~
   unzip ~/storage/downloads/PAJEX-3.0.0/PAJEX-v3.0.0-termux.zip -d ~
   cd PAJEX
   ```

> Se o zip estiver em outro lugar, ajuste o caminho. O importante é extrair para `~`, não para dentro de Downloads.
> O comando acima cria `~/PAJEX/`. A instalação definitiva só acontece na seção 6.

### Opção C — Já tem uma instalação antiga

O instalador faz backup automático de `~/fn` em `~/.pajex_backup/` antes de sobrescrever. Suas configurações em `~/.pajex.conf` e o baseline em `~/.fn_state/` são preservados.

---

## 6. Instalar o PAJEX

Dentro da pasta do projeto:

```bash
cd ~/PAJEX
bash install.sh --deps
```

Opções do instalador:

| Comando | Efeito |
|---|---|
| `bash install.sh` | Instala os scripts e cria os comandos |
| `bash install.sh --deps` | Também instala `bash`, `coreutils` e `procps` |
| `bash install.sh --with-adb` | Também instala `android-tools` |
| `bash install.sh --run` | Abre o PAJEX ao terminar |
| `bash install.sh --force` | Atualiza mesmo com o modo root ativo |
| `bash install.sh --dest DIR` | Instala em outro diretório |

O instalador:

1. Valida os arquivos e a arquitetura.
2. Faz backup da instalação anterior.
3. Copia os scripts para `~/fn`.
4. Cria os comandos `pajex`, `pajex-adb`, `fnx`, `fnr` e `fn` em `$PREFIX/bin`.
5. Cria `~/.pajex.conf` (se não existir) e `~/.pajex_state/`.
6. Valida a sintaxe de todos os scripts.

### Instalação manual (sem instalador)

```bash
mkdir -p ~/fn
cp core/* ~/fn/
chmod +x ~/fn/{pajex,pajex-adb,fnx,fnr,fn,guard.sh}
ln -sf ~/fn/pajex     "$PREFIX/bin/pajex"
ln -sf ~/fn/pajex-adb "$PREFIX/bin/pajex-adb"
ln -sf ~/fn/fnx       "$PREFIX/bin/fnx"
ln -sf ~/fn/fnr       "$PREFIX/bin/fnr"
ln -sf ~/fn/fn        "$PREFIX/bin/fn"
```

### Onde a instalação realmente fica

O instalador copia os scripts para a pasta **`~/fn`**:

```text
/data/data/com.termux/files/home/fn/
├── pajex
├── pajex-adb
├── pajex-common.sh
├── fnx
├── fnr
├── ui.sh
├── guard.sh
└── fn
```

E cria os comandos em **`$PREFIX/bin`**:

```text
/data/data/com.termux/files/usr/bin/pajex      -> ~/fn/pajex
/data/data/com.termux/files/usr/bin/pajex-adb  -> ~/fn/pajex-adb
/data/data/com.termux/files/usr/bin/fnx        -> ~/fn/fnx
/data/data/com.termux/files/usr/bin/fnr        -> ~/fn/fnr
/data/data/com.termux/files/usr/bin/fn         -> ~/fn/fn
```

Para conferir:

```bash
ls ~/fn
ls -l "$PREFIX/bin/pajex"
pajex
```

| Item | Situação |
|---|---|
| `~/fn/` | **Obrigatório** — é a instalação real |
| `$PREFIX/bin/pajex` | Obrigatório — é o comando global |
| `~/PAJEX/` | Opcional — instalador/fonte; pode apagar depois |
| Zip em Downloads | Opcional — só serve para instalar; pode apagar |
| `~/.pajex.conf` | Recomendado — guarda suas configurações |
| `~/.fn_state/` | Recomendado — baseline para o `fnr` |

> Se `~/fn` for apagada, os comandos param de funcionar. Para reinstalar, extraia o zip de novo e rode o instalador.
> O Android **não** executa o PAJEX de dentro de Downloads; a pasta de trabalho é sempre `~/fn`.

---

## 7. Primeira execução

```bash
pajex
```

Você verá o menu:

```text
1 JOGAR     root completo · abre o jogo
2 RESET     root · desfaz tudo
3 ADB       sem root · otimização máxima
4 CONFIG    ajustes da interface e do jogo
5 CRÉDITOS  Pajezx
6 STATUS    telemetria do aparelho
0 SAIR
```

### Modo root

1. `1 JOGAR`.
2. Autorize o `su` quando o gerenciador perguntar.
3. Espere as fases e a **contagem de 10 segundos**.
4. O Fortnite abre.
5. Depois de jogar, volte ao PAJEX e use `2 RESET` para restaurar.

### Modo ADB

1. `3 ADB` → `3 SETUP` e siga o pareamento.
2. `4 TESTAR` para confirmar a conexão.
3. `1 APLICAR`.
4. Para reverter: `2 RESET`.

### Testar sem abrir o jogo

```bash
FNX_NO_LAUNCH=1 fnx        # root, sem abrir o Fortnite
FNX_DRY=1 FNX_NO_ANIM=1 fnx  # simulação, não altera nada
```

---

## 8. Configurar root (opcional)

O PAJEX **não instala root**. Se o aparelho já tem um gerenciador, o modo root funciona.

### Gerenciadores suportados

- **KernelSU** (testado)
- **Magisk**
- **APatch**

### Esconder o root do Fortnite

O Fortnite pode recusar abrir ou fechar sozinho se detectar root.

**KernelSU:**

1. Abra o KernelSU.
2. **Superuser → Fortnite (`com.epicgames.fortnite`) → Umount modules / Hide**.
3. Se o `ksud` estiver disponível:
   ```bash
   su -c 'ksud denylist add com.epicgames.fortnite'
   ```

**Magisk:**

1. **Configurações → Esconder o Magisk** (Configure DenyList).
2. Adicione `com.epicgames.fortnite` à DenyList.
3. Ative **Zygisk** apenas se os módulos exigirem; se o jogo fechar, desative.

### Módulos que falsificam o aparelho

Alguns módulos (ex.: “Free Fire 120FPS / FFFPS”) mudam `ro.product.model` para outro celular. O Fortnite pode aceitar ou quebrar após updates. Se o jogo começar a fechar depois de uma atualização, **desative o módulo e reinicie**.

### Depois de atualizar o Android

Uma atualização de sistema pode redefinir display, refresh, clocks e permissões. Rode `fnr`, reinicie e aplique de novo.

---

## 9. Configurar ADB sem root

O modo ADB usa a **Depuração sem fio** do próprio Android. Não precisa de PC.

> Requer Android 11+ para pareamento sem fio. Em Android 10, o pareamento pode não existir; nesse caso, o modo ADB não estará disponível.

### Ativar opções do desenvolvedor

1. **Ajustes → Sobre o telefone → Informações do software**.
2. Toque **7 vezes** em **Número da versão**.
3. Volte e abra **Opções do desenvolvedor**.
4. Ative **Depuração USB** e **Depuração sem fio**.

### Parear

1. Em **Depuração sem fio**, toque em **Parear dispositivo com código**.
2. O Android mostra um IP, uma **porta de pareamento** e um código de 6 dígitos.
3. No Termux:
   ```bash
   pkg install -y android-tools
   adb pair 127.0.0.1:PORTA_DE_PAREAMENTO
   ```
4. Digite o código quando pedir.
5. Volte à tela de Depuração sem fio e veja a **porta de conexão** (é diferente da porta de pareamento):
   ```bash
   adb connect 127.0.0.1:PORTA_DE_CONEXAO
   adb devices
   ```
6. Deve aparecer algo como:
   ```text
   List of devices attached
   127.0.0.1:37421    device
   ```

> Se aparecer `offline`, rode `adb kill-server`, pareie de novo e conecte.
> Se aparecer `unauthorized`, confirme o popup “Permitir depuração USB?” no celular.

### Pelo menu do PAJEX

```text
pajex → 3 ADB → 3 SETUP
```

O menu mostra os comandos e testa a conexão. Depois:

```text
4 TESTAR   → deve mostrar modelo e Android
1 APLICAR  → otimiza
2 RESET    → restaura
```

### Limitações do modo ADB

Sem root, o PAJEX **não** altera:

- governor, clocks de CPU/GPU, uclamp ou cpusets;
- GPU Mali/GED, tensões ou VM do kernel;
- arquivo `GameUserSettings.ini` do Fortnite.

Ele altera apenas o que o usuário `shell` pode: display, refresh, GameManager, processos, GMS e settings do Android. Veja [ADB-MODE.md](ADB-MODE.md).

---

## 10. Atualizar e desinstalar

### Atualizar

```bash
cd ~/PAJEX
git pull --ff-only
bash install.sh --deps
```

Ou:

```bash
bash ~/PAJEX/update.sh
```

### Desinstalar

Primeiro **restaure** o aparelho:

```bash
fnr                         # root
pajex → 3 ADB → 2 RESET     # ADB
```

Depois:

```bash
bash ~/PAJEX/uninstall.sh
```

Para remover também configurações e baseline:

```bash
bash ~/PAJEX/uninstall.sh --purge
```

> `--purge` apaga `~/.fn_state`, então o `fnr` deixa de ter um baseline. Só use depois de restaurar.

Guia completo: [UNINSTALL.md](UNINSTALL.md).

---

## 11. Problemas na instalação

| Erro | Causa provável | Solução |
|---|---|---|
| `pkg: command not found` | Não está no Termux | Abra o app Termux, não o terminal do sistema |
| `Failed to fetch` | Espelho fora do ar | `termux-change-repo` e tente outro |
| `bash: install.sh: No such file` | Pasta errada | `cd ~/PAJEX` e confirme com `ls` |
| `Permission denied` | Script sem permissão | `bash install.sh` (não `./install.sh`) |
| `pajex: command not found` | `$PREFIX/bin` fora do PATH | Feche/abra o Termux ou use `~/fn/pajex` |
| `ui.sh não encontrado` | Instalação incompleta | Reinstale com `bash install.sh --force` |
| `su: not found` | Sem root | Use o modo ADB |
| `adb: command not found` | `android-tools` ausente | `pkg install -y android-tools` |
| Instalador sai com código 3 | Root ativo | Rode `fnr` ou use `--force` |

Mais casos: [TROUBLESHOOTING.md](TROUBLESHOOTING.md).

---

**PAJEX · criado por Pajezx.**
