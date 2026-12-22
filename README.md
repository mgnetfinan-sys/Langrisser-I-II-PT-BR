<div align="center">

# ⚔️ Langrisser I & II — Tradução PT-BR 🇧🇷

**Tradução de fã para português do Brasil da versão Steam (Unity) de _Langrisser I & II_.**

![Status](https://img.shields.io/badge/status-em%20testes-yellow)
![Idioma](https://img.shields.io/badge/idioma-PT--BR-009c3b)
![Plataforma](https://img.shields.io/badge/plataforma-Steam%20%28Windows%29-1b2838?logo=steam)
![Python](https://img.shields.io/badge/python-3.x-3776AB?logo=python&logoColor=white)
![Licença](https://img.shields.io/badge/licen%C3%A7a-MIT%20%2B%20CC%20BY--NC--SA%204.0-blue)

</div>

---

## 📖 Sobre

Este projeto traduz os textos de **Langrisser I** e **Langrisser II** (coletânea lançada na Steam) para o português do Brasil:
diálogos, menus, classes, magias, itens, descrições de fases, perguntas iniciais e finais.

A tradução entra no lugar do **inglês**: no jogo, basta escolher o idioma **ENGLISH** e o texto aparece em português.
O instalador também acrescenta às fontes do jogo as letras acentuadas que faltavam (á, ã, ç, é, õ…).

> [!IMPORTANT]
> Este repositório **não contém nenhum arquivo do jogo**. Ele traz apenas os textos traduzidos e os scripts que aplicam a
> tradução na **sua própria cópia** do jogo.
> O roteiro original em inglês **não é publicado**: a coluna `ingles` das planilhas vem vazia e pode ser preenchida a partir do seu jogo.

---

## ✅ O que está traduzido

| Parte | Planilha | Situação |
|---|---|:---:|
| 💬 Diálogos do Langrisser I | `eventMessage.tsv` | ✅ 4724 / 4724 |
| 💬 Diálogos do Langrisser II | `eventMessage2.tsv` | ✅ 13543 / 13543 |
| 🗺️ Descrições das fases (I e II) | `scenarioInfoData.tsv` | ✅ 1495 / 1495 |
| 🎬 Finais (I e II) | `EndingData.tsv` | ✅ 2492 / 2492 |
| 📋 Menus e termos gerais | `GameWordList.tsv` | ✅ 389 / 389 |
| 🏰 Terrenos do mapa | `mapAttribute.tsv` | ✅ 158 / 158 |
| 🛡️ Classes | `classData.tsv` | ✅ 318 / 318 |
| ✨ Habilidades | `skillData.tsv` | ✅ 300 / 300 |
| 🔮 Magias | `magicData.tsv` | ✅ 126 / 126 |
| 🎒 Itens | `itemData.tsv` | 🟡 383 / 384 |
| 👤 Personagens | `charactorData.tsv` | ✅ 401 / 401 |
| ❓ Perguntas de abertura | `question.tsv` | ✅ 121 / 121 |
| ℹ️ Informações / ajuda | `InfomationList.tsv` | 🟡 812 / 813 |
| ℹ️ Informações / ajuda (Switch) | `InfomationList_SW.tsv` | 🟡 800 / 803 |

> Contagem de células com texto em português, conferida em 21/12/2026.
> A tradução ainda está em **revisão** e os testes dentro do jogo não terminaram. Espere erros de quebra de linha e de texto que não cabe na caixa.

**Fora do escopo por enquanto:** textos que fazem parte de imagens (logos, telas desenhadas) não são traduzidos.

---

## 🧰 Pré-requisitos

- 🎮 **Sua própria cópia de _Langrisser I & II_ na Steam** (versão Windows).
- 🐍 **Python 3** — [python.org](https://www.python.org/downloads/) (marque *“Add Python to PATH”* na instalação).
- 📦 Bibliotecas Python:

```bash
pip install UnityPy numpy Pillow
```

---

## 🚀 Instalação

### 1. Deixe o jogo original

Na Steam, clique com o botão direito no jogo → **Propriedades → Arquivos instalados → Verificar integridade dos arquivos**.
O backup do passo 3 é feito a partir dos arquivos atuais, então eles precisam estar originais.

### 2. Coloque a pasta da tradução dentro da pasta do jogo

Baixe este repositório (**Code → Download ZIP**) e extraia de forma que a pasta `_traducao` fique **dentro da pasta do jogo**:

```text
...\steamapps\common\Langrisser I & II\
├── Langrisser I & II.exe
├── Langrisser I & II_Data\
├── _backup_original\      ← criada sozinha pelo montar.py
└── _traducao\             ← este repositório
```

### 3. Rode o montador

Abra um terminal dentro de `_traducao\ferramentas` e rode:

```bash
python montar.py
```

Na primeira vez, o script cria a pasta `_backup_original` e copia os arquivos originais (`resources.assets`, `sharedassets0.assets` e os atlas das fontes)
para ela. Depois ele **sempre monta a partir desse backup**, então pode ser rodado de novo quantas vezes quiser. Um backup que já existe nunca é sobrescrito.

No fim ele mostra um resumo, por exemplo quantas letras foram adicionadas a cada fonte e quantos textos entraram em cada tabela.

### 4. Jogue! 🎉

Abra o jogo, escolha o idioma **ENGLISH** e divirta-se em português.

> [!NOTE]
> Se a Steam atualizar o jogo ou você verificar a integridade dos arquivos, a tradução some. Basta rodar `python montar.py` de novo.
> Se o jogo receber uma **atualização**, apague o conteúdo de `_backup_original` antes, para o backup ser refeito a partir dos arquivos novos.
> Esse procedimento para atualizações do jogo ainda não foi testado com uma atualização real.

---

## ↩️ Como desinstalar

Dentro de `_traducao\ferramentas`:

```bash
python restaurar.py
```

Ele copia de volta os arquivos de `_backup_original` e restaura os atlas das fontes. Outra opção é simplesmente
**verificar a integridade dos arquivos** pela Steam.

---

## 📁 Estrutura do repositório

```text
_traducao/
├── LEIA-ME.txt        resumo rápido em texto puro
├── textos/            planilhas .tsv com a tradução (linha, coluna, ingles (vazia), portugues)
├── ferramentas/       scripts Python
```

### 🛠️ Scripts em `ferramentas/`

| Script | Para que serve |
|---|---|
| `montar.py` | Gera o jogo traduzido a partir do backup: acentua as fontes e aplica `textos/*.tsv` |
| `restaurar.py` | Volta o jogo ao original |
| `extrair.py` | Preenche a coluna `ingles` com os textos da sua cópia do jogo (preserva a tradução) |
| `limpar_ingles.py` | Esvazia a coluna `ingles` antes de um commit |
| `preencher.py` | Aplica um lote `.json` (`{"Tabela": {"inglês": "português"}}`) onde o inglês bate (rode `extrair.py` antes) |
| `aplicar_linhas.py` | Aplica um arquivo `numero\|texto` pelo número da linha da planilha |
| `aplicar_celulas.py` | Aplica um arquivo `linha\|coluna\|texto` |
| `ajustar_quebras.py` | Ajusta a quantidade de `⏎` para ficar igual ao inglês (rode `extrair.py` antes) |
| `accent.py`, `tmpfont.py`, `csvtools.py` | Módulos auxiliares (fontes TextMeshPro e leitura das tabelas do jogo) |

---

## 📚 Glossário e convenções

### Atributos

| Inglês | Português |
|---|---|
| ATK | ATQ |
| DEF | DEF |
| AGL | AGI |
| DEX | DES |
| MAG | MAG |
| MGR | RMG |
| DMG | DANO |
| MOV | MOV |

### Termos

| Inglês | Português |
|---|---|
| Mercenary | Mercenário |
| Command Area | Área de Comando |
| Commander | Comandante |
| Imperial Officer | Oficial Imperial |

- 👤 **Nomes próprios ficam como estão** (Ledin, Lance, Digos, Volkoff, Chris, Hawking…). Títulos genéricos são traduzidos.

### ✍️ Regras de texto

- 🚫 **Não use vírgula comum.** O jogo usa a vírgula como separador das tabelas. Use `，` (o script troca sozinho).
- ↩️ **Mantenha `⏎`** (quebra de linha) na mesma quantidade do inglês.
- 🏷️ **Não mexa nas tags** `<size=...>`, `<color=...>` etc.
- 🔠 Evite **Õ** e **Ü** maiúsculos em textos de menu: a fonte SkipStd não tem espaço para eles.

---

## 🧪 Mod extra: 2x XP/ouro e balanceamento

Na pasta [`mod/`](mod/LEIA-ME.md) há dois plugins BepInEx opcionais, independentes da tradução: `Xp2x.dll` (dobra XP e ouro) e `Balanceamento.dll` (ajustes de balanceamento). Só os `.dll` compilados estão publicados.

---

## 🤝 Como contribuir

Achou um erro de digitação, uma frase estranha ou um texto que não cabe na tela? Ajude! 💙

1. **Abra uma _issue_** dizendo:
   - qual jogo (I ou II) e em que capítulo/fase;
   - o texto que aparece e a sugestão de correção;
   - se puder, um **print da tela** 📸.
2. Ou mande um **_pull request_** editando a coluna `portugues` da planilha certa em `textos/`.
   - Para ver o original ao lado, rode `python extrair.py`.
   - Edite só a coluna `portugues`. Não altere `linha` nem `coluna`.
   - Siga as [regras de texto](#️-regras-de-texto).
   - Rode `python montar.py` e confira no jogo antes de enviar.
   - **Antes do commit, rode `python limpar_ingles.py`**: o texto original não pode ir para o repositório.

> 💡 Dica: para achar a frase, procure o texto em português (ou em inglês, depois de rodar `extrair.py`) dentro de `textos/*.tsv` com o editor de sua preferência.

---

## ⚖️ Aviso legal

- Este é um **projeto de fã, sem fins lucrativos**, e **não é afiliado, endossado ou patrocinado** pelos donos de _Langrisser_.
- _Langrisser_ e todas as marcas relacionadas pertencem aos seus respectivos donos: ©extreme / ©Chara-ani Corporation, publicado pela NIS America, Inc.
- **Nenhum arquivo do jogo é distribuído aqui.** Para usar a tradução você precisa ter **comprado o jogo**.
- Use por sua conta e risco. Faça backup antes de instalar.

---

## 🙏 Créditos

- 🤖 **Tradução e ferramentas:** **Claude** (Anthropic).
- 📜 **Referência de glossário:** a tradução PT-BR da ROM **Der Langrisser**.
- 🧩 [UnityPy](https://github.com/K0lb3/UnityPy), usado para ler e gravar os arquivos do jogo.

---

## 📄 Licença

- **Scripts** (`.py`): [MIT](LICENSE).
- **Tradução** (textos em português): [CC BY-NC-SA 4.0](LICENSE-TRADUCAO.md). Uso não comercial, com atribuição e compartilhamento pela mesma licença.

As licenças não cobrem o texto original nem outros materiais do jogo.

<div align="center">

Feito com ❤️ para a comunidade brasileira de Langrisser.

</div>
