# Compatibilidade

## Testado de verdade

| Item | Valor |
|---|---|
| Aparelho | Samsung Galaxy A15 4G (SM-A155M) |
| Chipset | MediaTek Helio G99 (MT6789) |
| CPU | 2× Cortex-A76 @ 2.2 GHz + 6× Cortex-A55 @ 2.0 GHz |
| GPU | Mali-G57 MC2 (1003 MHz máx.) |
| RAM | 3.7 GB |
| Android | 16 |
| Root | KernelSU |
| Termux | F-Droid / GitHub, arm64 |

> O módulo KernelSU usado no teste falsifica `ro.product.model` para `RMX5070`. Isso é configuração do usuário, não do PAJEX.

## Requisitos

### Obrigatórios

- Android 10+
- Termux (F-Droid ou GitHub) — **não** a versão antiga da Play Store
- Bash 4+
- `awk`, `sed`, `grep`, `tr`, `stty` (pacotes `coreutils`/`procps`)
- 5 GB livres (20 GB+ recomendado)

### Modo root

- Root funcional: KernelSU, Magisk ou APatch
- `su` acessível pelo Termux
- Interfaces de CPU/GPU do chipset (MediaTek tem suporte mais completo)

### Modo ADB

- Android 11+ com **Depuração sem fio**
- `android-tools` no Termux
- Sem root

## Chipsets

| Chipset | Modo root | Observação |
|---|---|---|
| MediaTek Helio G99/G96/G88 | ✅ Melhor suporte | Caminhos MTK testados |
| MediaTek Dimensity | ⚠️ Parcial | Alguns nós podem ter nomes diferentes |
| Snapdragon | ⚠️ Parcial | Ajustes de GPU/thermal podem não existir; o script ignora ausentes |
| Exynos | ⚠️ Parcial | Idem |
| Tensor | ⚠️ Parcial | Idem |
| Outros | ⚠️ Genérico | Display/processos/GMS funcionam; kernel varia |

O script **ignora** arquivos inexistentes; não deve quebrar por causa de um nó ausente. Mas o resultado varia.

## Resoluções

| Perfil | Resolução | Densidade |
|---|---|---|
| `540p` | 540×1170 | 225 |
| `600p` | 600×1300 | 250 |
| `720p` | 720×1560 | 300 |
| `900p` | 900×1950 | 375 |

A proporção 9:19.5 combina com a maioria dos celulares atuais. Em telas 9:16 ou tablets, a imagem pode ficar esticada ou com barras — teste e ajuste manualmente.

## ROMs

- **One UI (Samsung):** testado. Alguns nomes de pacotes Samsung são específicos.
- **MIUI/HyperOS:** pode exigir permissões extras e sofrer com o gerenciador de bateria.
- **LineageOS/AOSP:** mais previsível, mas sem apps Samsung.
- **ROMs modificadas:** sem garantia.

## O que pode não funcionar

- Nós de GPU que não sejam Mali (`/sys/devices/platform/soc/*.mali`).
- `thermal_zone20` em aparelhos sem `ap_ntc` (o guardião pode não encontrar a zona).
- GameManager (`cmd game`) em Androids muito antigos ou ROMs sem o serviço.
- Depuração sem fio em Android 10.
- Caminhos de cpuset diferentes.

## Como reportar compatibilidade

Abra uma issue com:

- modelo e chipset;
- versão do Android e da ROM;
- root (ou “sem root”);
- o que funcionou e o que não funcionou;
- saída de `pajex → 6 STATUS`;
- logs de `~/.fn_state/guard.log`, se houver.

Modelos testados podem entrar nesta tabela.

---

**PAJEX · criado por Pajezx.**
