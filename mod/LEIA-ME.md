# Mod BepInEx: 2x XP/ouro e balanceamento

Dois plugins [BepInEx 5](https://github.com/BepInEx/BepInEx) para a versão Steam de _Langrisser I & II_. Eles são independentes da tradução e podem ser usados com ou sem ela.

| Arquivo | O que faz |
|---|---|
| `Xp2x.dll` | Dobra a experiência (XP) e o ouro ganhos. Mostra "2x XP e ouro ativo." no log ao iniciar. |
| `Balanceamento.dll` | Ajusta o balanceamento de vida, ataque e defesa dos mercenários e mexe nos textos de bônus mostrados nos dados de classes, magias, habilidades e personagens. Mostra "Balanceamento ativo." no log ao iniciar. |

> Só os `.dll` compilados estão aqui. O código-fonte ainda não foi publicado.
> Os plugins não contêm arquivos do jogo, mas foram feitos para a versão atual da Steam e podem quebrar com uma atualização.

## Como instalar

1. Instale o BepInEx 5 (testado com a 5.4.23.5, x64) na pasta do jogo. O jogo roda em Unity 2018.1, então use a versão Mono.
2. Copie os `.dll` para `BepInEx\plugins` dentro da pasta do jogo.
3. Abra o jogo. O arquivo `BepInEx\LogOutput.log` mostra se os plugins foram carregados.

Para desativar, apague os `.dll` de `BepInEx\plugins`. A tradução (`montar.py`) não precisa de BepInEx.
