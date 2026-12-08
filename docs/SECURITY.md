# Segurança

## Resumo

O PAJEX é um conjunto de scripts Bash transparentes. Ele **não** contém binários, não se conecta à internet durante a otimização e não modifica o APK do Fortnite.

Mesmo assim, ele altera configurações do sistema. Use com consciência.

---

## O que o PAJEX pode fazer

### Com root

- Alterar resolução/densidade e refresh rate.
- Escrever em nós de CPU, GPU, memória e I/O.
- Ativar/desativar pacotes (incluindo Google Play Services).
- Editar o `GameUserSettings.ini` do Fortnite.
- Iniciar um processo em background (guardião).

### Com ADB (sem root)

- `wm size`, `wm density`, `settings put`, `cmd game`, `am force-stop`, `pm disable-user`, `setprop`.
- Tudo dentro das permissões do usuário `shell`.

## O que o PAJEX **não** faz

- Não instala root.
- Não baixa ou instala APK.
- Não injeta bibliotecas, hooks ou mod menus.
- Não contorna anticheat, pagamentos ou assinaturas.
- Não envia dados para servidores.
- Não abre portas de rede.
- Não instala certificados.
- Não apaga seus arquivos pessoais.
- Não limpa o cache de shaders do Fortnite.

---

## Riscos reais

| Risco | Gravidade | Mitigação |
|---|---|---|
| Tela/resolução estranha | Baixa | `fnr`, `wm size reset` ou reboot |
| GMS desativado quebra login | Média | `fn gms on` / `pm enable` |
| Superaquecimento com `insane` | Média | Use `ultra`, térmico on, fora do carregador |
| Clock preso após reset | Média | Espere esfriar, `fnr`, reboot |
| Root detectado pelo jogo | Média | DenyList/Umount |
| Módulo de root incompatível | Alta | Desative módulos suspeitos, tenha recovery |
| ADB aberto em rede pública | Alta | Desligue a depuração sem fio após usar |
| Apagar `~/.fn_state` com root ativo | Alta | Rode `fnr` antes |

---

## Depuração sem fio

A depuração sem fio dá a qualquer dispositivo pareado o poder de executar comandos como `shell`. Portanto:

- Pareie apenas no seu aparelho/rede.
- Desative a depuração sem fio quando terminar.
- Não aceite popups de depuração de dispositivos desconhecidos.
- Revogue autorizações antigas em Opções do desenvolvedor.
- Em redes públicas, prefira não usar.

O PAJEX usa `adb` local (`127.0.0.1`) e não configura acesso remoto.

---

## Root

Root é poder total. O PAJEX assume que você já entende os riscos.

- Mantenha um backup e saiba reinstalar o gerenciador.
- Não conceda root permanente ao Termux sem necessidade; autorize sob demanda.
- Não use módulos desconhecidos só para “falsificar” o aparelho.
- Esconda o root do Fortnite para evitar fechamentos.
- Após updates do Android, rode `fnr`, reinicie e reaplique.

---

## Privacidade

- Nenhuma telemetria.
- Nenhum analytics.
- Nenhuma conta.
- Nenhum servidor.
- Configurações e logs ficam apenas no seu aparelho (`~/.pajex.conf`, `~/.pajex_state`, `~/.fn_state`).

O único acesso à rede acontece se você usar `git clone`, `pkg install` ou o próprio Fortnite.

---

## Integridade dos scripts

Você pode auditar tudo:

```bash
less ~/fn/pajex
less ~/fn/fnx
less ~/fn/pajex-adb
less ~/fn/ui.sh
```

Não há código ofuscado, `curl | bash` interno ou download em tempo de execução.

### Verificar o zip

Cada release inclui `SHA256SUMS`:

```bash
sha256sum -c SHA256SUMS
```

### Instalar de fonte confiável

Baixe do repositório oficial ou de uma release assinada. Desconfie de zips repassados em grupos.

---

## Reportar uma vulnerabilidade

Se encontrar algo sério (ex.: comando destrutivo, exposição de dados, injeção), **não abra uma issue pública**. Envie um relato privado ao mantenedor com:

- descrição;
- passos para reproduzir;
- impacto;
- versão do PAJEX e do Android.

Correções de segurança têm prioridade.

---

## Aviso legal

Projeto independente, sem afiliação com Epic Games, Samsung, Google, Termux ou fabricantes. Uso por conta e risco. Root e alterações de sistema podem afetar a garantia e a estabilidade.

---

**PAJEX · criado por Pajezx.**
