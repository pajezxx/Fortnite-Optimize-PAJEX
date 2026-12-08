# FAQ — perguntas frequentes

### O PAJEX é seguro?

Ele altera configurações do Android e faz backup do estado original. O modo root mexe em interfaces do sistema (display, CPU, GPU, memória, processos). Isso **não é isento de risco**: um reset mal feito, uma ROM instável ou um módulo de root problemático podem causar bugs. O PAJEX foi testado em um Galaxy A15 4G com Android 16 e KernelSU, mas **cada aparelho é diferente**. Leia [SECURITY.md](SECURITY.md) e mantenha um backup.

### O PAJEX pode banir minha conta do Fortnite?

Ele **não** modifica o APK, não injeta bibliotecas, não usa mod menu, não altera anticheat e não dá vantagem mecânica. As mudanças são de desempenho: resolução, refresh, configurações gráficas do próprio jogo e processos do Android. Ainda assim, **use por sua conta e risco** e não combine com trapaças. O projeto não tem afiliação com a Epic.

### Preciso de root?

Não. O **modo ADB** funciona sem root, com menos alcance. O **modo root** é mais completo.

### O PAJEX instala root?

Não. Ele usa o root que você já tem. Se não tiver, use ADB.

### Funciona em qualquer celular?

O código é genérico, mas os caminhos de CPU/GPU/térmico são específicos de Android/MediaTek. Em Snapdragon, Exynos ou outros chipsets, alguns ajustes podem não existir e são ignorados. O modo ADB é mais portátil. Veja [COMPATIBILITY.md](COMPATIBILITY.md).

### Funciona no Android 10?

O modo root sim (com root). O modo ADB depende de **Depuração sem fio**, que chegou no Android 11. Em Android 10, use root ou fique sem o modo ADB.

### Vou ter 60 fps?

Provavelmente não de forma estável. O objetivo é **30 fps com menos quedas**. O hardware é o teto. Em aparelhos mais fortes, o ganho pode ser maior.

### Por que o perfil padrão usa 30 fps no INI?

Porque 30 fps com frametime estável esquenta menos e entrega uma experiência mais consistente em celulares de entrada. Você pode mudar para 60 em `4 CONFIG → 4 FPS`, sabendo que esquenta mais.

### O jogo fica borrado. Como melhorar?

Aumente o downscale:

```text
pajex → 4 CONFIG → 3 SCALE → 0.5
```

Ou use 720p. Isso reduz o ganho de desempenho.

### O PAJEX apaga meus dados ou o Fortnite?

Não. Ele não desinstala o jogo, não limpa cache de shader e não apaga contas. O patch é no `GameUserSettings.ini`, com backup `.vanilla` e `.fnbak`.

### Como desfazer tudo?

Root:

```bash
fnr
```

ADB:

```text
pajex → 3 ADB → 2 RESET
```

Depois, se quiser remover os scripts: [UNINSTALL.md](UNINSTALL.md).

### O GMS desativado quebrou a Play Store. E agora?

```bash
fn gms on
```

ou

```bash
adb shell pm enable com.google.android.gms
```

Na próxima vez, use `4 CONFIG → 5 GMS → manter` ou o perfil `safe`.

### O Termux fecha quando abro o jogo

O Android está matando o processo por falta de RAM ou por otimização de bateria.

1. Configure o Termux como **Sem restrições** na bateria.
2. Feche apps pesados.
3. Em Android 12+, desative o monitor de processos fantasma (veja [INSTALL.md](INSTALL.md#android-12--monitor-de-processos-fantasma)).
4. Rode o jogo e só depois feche o Termux — mas o guardião precisa do Termux vivo.

### O guardião térmico é obrigatório?

Não. `FNX_THERMAL_GUARD=0` desliga. Mas ele geralmente **melhora** o desempenho sustained, porque evita que o sistema corte tudo de uma vez.

### Por que a primeira partida depois de um update engasga?

O Fortnite recompila shaders/PSO. A primeira partida paga esse custo; a segunda usa o cache. Não julgue o resultado antes de pousar e andar um pouco.

### Preciso de internet para o PAJEX funcionar?

Só para instalar e para o Fortnite. A otimização em si é offline.

### O PAJEX coleta dados?

Não. Não há telemetria, servidor, analytics ou envio de informações.

### Posso usar com GFX Tool / mod menu?

O projeto **não** usa e não recomenda. Combinações podem causar conflito, banimento ou instabilidade. O PAJEX foi feito para ser autossuficiente.

### Posso usar em emulador?

Não é o alvo. O modo ADB pode conectar em emulador, mas os caminhos de térmico/CPU não fazem sentido. Use por conta e risco.

### Como atualizar?

```bash
cd ~/PAJEX
git pull --ff-only
bash install.sh --deps
```

Suas configurações e baseline são preservados.

### Como contribuir?

Leia [CONTRIBUTING.md](../CONTRIBUTING.md). Relatos de compatibilidade com modelo, chipset e Android são muito úteis.

---

**PAJEX · criado por Pajezx.**
