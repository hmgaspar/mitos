<h1 align="center">Threads of Greek Myth</h1>

<p align="center">
<b>English</b> · <a href="#portugues">Português (Brasil)</a> · <a href="#lietuviskai">Lietuviškai</a>
</p>

<p align="center">
🌐 <b><a href="https://hmgaspar.github.io/mitos/">https://hmgaspar.github.io/mitos/</a></b>
<br><sub><a href="https://hmgaspar.github.io/mitos/">Open the site</a> · <a href="https://hmgaspar.github.io/mitos/?lang=pt">Abrir o site em português</a> · <a href="https://hmgaspar.github.io/mitos/?lang=lt">Atidaryti svetainę lietuviškai</a></sub>
</p>

<p align="center">
<a href="docs/screenshots/timeline.jpg"><img src="docs/screenshots/timeline.jpg" alt="The timeline of Greek myth, with characters and the lines between them" width="100%"></a>
</p>

<p align="center"><i>A free, non-commercial guide to Greek myth: one timeline, three languages, no build step.</i></p>

---

<a id="english"></a>

# English

🌐 **Live site:** <https://hmgaspar.github.io/mitos/>

- [What it is](#what-it-is)
- [A tour](#a-tour)
- [The rule for lines](#the-rule-for-lines)
- [Languages](#languages)
- [Run it on your computer](#run-it-on-your-computer)
- [Publish it on GitHub Pages](#publish-it-on-github-pages)
- [What is in the folder](#what-is-in-the-folder)
- [Credits and honest notes](#credits-and-honest-notes)

## What it is

**Threads of Greek Myth** is a website for reading Greek myth as a *web of people* instead of a list of stories. Every god, hero, monster and mortal is a point on one long timeline, from Chaos at the beginning to the Odyssey at the end. Lines join them by family, love, conflict and help, so you can see at a glance that Odysseus is a son, a husband, a father, a man who blinded a Cyclops and a man who was hated by Poseidon.

It is written for readers who know the names (Zeus, Achilles, Medea) but get lost in who is whose child, who killed whom, and which version of a story is meant. It is **not** a scholarly database. Summaries are short, original and in plain language, and every character links to further reading.

The site has three layers:

1. **The timeline**: 181 characters and 315 connections in the Greek and Roman thread, from the first gods to the return of Odysseus.
2. **Stories**: 35 short stories told chapter by chapter, with a picture, the characters in each scene, a link to the ancient text, and a button that shows the same scene as a map of connections.
3. **Threads**: later works that borrow the Greek myths and have a cast of their own. Each is a timeline of its own, with its own colours and its own map: *Os Lusíadas* (Camões, 1572), the *Divine Comedy* (Dante, about 1308 to 1320) and the *Radivilias* (Radvanas, 1592).

It is a static site: plain HTML, CSS and JavaScript that read JSON files. No server, no database, no framework, no account, no tracking.

## A tour

### The timeline and the lines between people

<p align="center"><img src="docs/screenshots/character.jpg" alt="Odysseus selected: his lines, and a panel with his epithet, summary and a museum picture" width="100%"></p>

The strip at the top is the whole timeline in miniature: drag the red frame, click an era, or use *Earlier* and *Later*. Below it, each character is an icon with a name and a short role ("Odysseus, the clever king"). Lines are coloured by meaning:

| Colour | Meaning |
|---|---|
| Orange | parent to child |
| Blue | love and marriage |
| Red | conflict: killing, betrayal |
| Green | help: a rescue, a guide |
| Grey | other |

Each line carries a label that reads in sentence order: *Daedalus, father of, Icarus*. Click a character and everything unrelated fades back, the panel on the right opens with an epithet, a short summary, titles, symbols, the Roman name, the museum picture when there is one, links to the stories that mention them, and links to further reading. Names inside any sentence are clickable. You can zoom, drag, and search by name.

### Stories

<p align="center"><img src="docs/screenshots/stories.jpg" alt="The library of stories grouped by theme" width="100%"></p>

The library groups the stories: *Gods and beginnings*, *Loves and transformations*, *The age of heroes*, *The Trojan War*, *The way home*, *On the stage* (the plays) and *Later retellings*. Each card shows the number of chapters and the reading time. Your progress is kept in your own browser (nothing is sent anywhere).

<table>
<tr>
<td width="50%"><img src="docs/screenshots/story-reading.jpg" alt="A story chapter: text, the characters involved, a scene, a link to the ancient source"></td>
<td width="50%"><img src="docs/screenshots/story-connections.jpg" alt="The same chapter shown as a map of connections, with everyone else faded out"></td>
</tr>
<tr>
<td><sub><b>Reading.</b> A short chapter, a scene drawn for the site, the characters (click one to open them) and a link to the ancient text with the line numbers.</sub></td>
<td><sub><b>See connections.</b> One click turns the same chapter into the timeline, focused on the people in it. Echo and Narcissus, and the one line between them.</sub></td>
</tr>
</table>

### Places: the real world and the mythical world

<table>
<tr>
<td width="50%"><img src="docs/screenshots/journey-map.jpg" alt="The wanderings of Odysseus drawn on a real map of the Mediterranean"></td>
<td width="50%"><img src="docs/screenshots/mythical-world.jpg" alt="The mythical world: Olympus, the earth, Ocean, Hades and Tartarus"></td>
</tr>
<tr>
<td><sub><b>Real world.</b> A map from public-domain coastlines. Named places and <i>later tradition or guess</i> are marked differently, because Circe's island has no street address. Follow a journey stop by stop.</sub></td>
<td><sub><b>Mythical world.</b> The cosmos as the poets imagined it: the sky, the flat earth ringed by Ocean, Hades below, and Tartarus under that. Poets disagree, and the page says so.</sub></td>
</tr>
</table>

Two journeys are built in: *the flight of Daedalus* and *the wanderings of Odysseus* (15 stops, each linked to its chapter in the Odyssey story).

### Threads: later works with their own cast

<table>
<tr>
<td width="50%"><img src="docs/screenshots/thread-dante.jpg" alt="The Divine Comedy thread: Hell, Purgatory and Paradise as the three eras"></td>
<td width="50%"><img src="docs/screenshots/thread-radivilias.jpg" alt="The Radivilias thread in green: the rulers of Lithuania"></td>
</tr>
<tr>
<td><sub><b>Divine Comedy.</b> The eras are Inferno, Purgatory and Paradise. Odysseus, Aeneas, the Minotaur and others are the same figures as in the Greek thread, placed again here; Virgil, Beatrice and the rest belong to this thread alone.</sub></td>
<td><sub><b>Radivilias.</b> A Latin epic about the rulers of Lithuania. The theme switches colour when you enter a thread, so you always know where you are.</sub></td>
</tr>
</table>

Switch thread with the buttons under the header. People who appear in more than one thread (Aeneas, Odysseus) keep a single entry and are placed again in each. Each thread brings its own atlas to the Places page:

<p align="center"><img src="docs/screenshots/map-lusiadas.jpg" alt="Vasco da Gama's route on a map of Africa and India, in the Os Lusíadas atlas" width="70%"></p>

### Terms, Art and Books

<table>
<tr>
<td width="33%"><img src="docs/screenshots/terms.jpg" alt="Terms from the myths"></td>
<td width="33%"><img src="docs/screenshots/art.jpg" alt="Art gallery"></td>
<td width="33%"><img src="docs/screenshots/books.jpg" alt="Books and sources"></td>
</tr>
<tr>
<td><sub><b>Terms.</b> About 75 everyday words that come from myth (<i>Achilles' heel</i>, <i>amnesia</i>, <i>atlas</i>), plus the Greek-to-Latin table of names. Some are direct, some only share a root, and a few are <i>careful: not quite</i>.</sub></td>
<td><sub><b>Art.</b> Museum pieces used on the site, filterable by age. Click a picture to enlarge it, or a name to open the character. Every picture is credited.</sub></td>
<td><sub><b>Books.</b> The public-domain texts behind the site (Homer, Hesiod, Ovid, Apollodorus, the tragedians, Camões, Dante) with links to free translations. Covers are drawn for this site.</sub></td>
</tr>
</table>

### Also

<table>
<tr>
<td width="68%"><img src="docs/screenshots/dark-mode.jpg" alt="Dark mode"></td>
<td width="32%"><img src="docs/screenshots/mobile.jpg" alt="The site on a phone"></td>
</tr>
<tr>
<td><sub><b>Dark mode</b> follows your device setting.</sub></td>
<td><sub><b>Phones.</b> The same site; the layout adapts to a narrow screen.</sub></td>
</tr>
</table>

Printable sheets are described in the Portuguese section below ([Folhas para imprimir](#folhas-para-imprimir)); they exist in Portuguese only.

## The rule for lines

Most mythology diagrams become a plate of spaghetti, because everyone talks to everyone. This one keeps a rule: **a line is only for a lasting bond that changes the story.**

- **Family**: parent, sibling, spouse.
- **Love**.
- **Violence or betrayal**: killed, betrayed, flayed.
- **A rescue** that saves a life or a soul.

Meeting, talking, seeing, naming, teaching, praising and blocking the way do **not** get a line. They go in the character's summary, and the character stays on the map. A character may have no line at all. The full rule is in the [editing guide](docs/EDITING.md).

## Languages

The whole site is in three languages: **English**, **Português (Brasil)** and **Lietuvių**. Choose with the selector in the header, or open a link with `?lang=pt` or `?lang=lt`. The choice is remembered in your browser.

<table>
<tr>
<td width="50%"><img src="docs/screenshots/pt-character.jpg" alt="Odysseus in Portuguese"></td>
<td width="50%"><img src="docs/screenshots/lt-character.jpg" alt="Odysseus in Lithuanian"></td>
</tr>
</table>

Names are not translated by machine: each language has its own form (Ulisses / Odisseu, Odisėjas) and the Lithuanian version also lists the other grammatical cases of every name, so that names stay clickable inside a sentence. Each language also has its own list of Terms, because words that come from myth differ from language to language.

## Run it on your computer

You need only Python (or any static file server).

```bash
git clone <your-repository-url>
cd <your-repository>
python3 -m http.server 8000
```

Open <http://localhost:8000>. Opening `index.html` with a double click will not work, because browsers do not let a page read local JSON files; a tiny server fixes that.

To check the data after editing: `python3 check.py`. It confirms that every connection points to real characters, every icon exists, every journey is valid and no two nodes overlap. Expected output: `OK: 181 characters, 315 connections, 35 stories, 55 places`.

## Publish it on GitHub Pages

1. Create a repository and upload the **contents** of this folder, so that `index.html` is at the top level (not inside another folder).
2. Make sure the empty file `.nojekyll` is there. It tells GitHub not to process the site.
3. In the repository, go to **Settings → Pages**, choose *Deploy from a branch*, pick your main branch and the `/ (root)` folder, and save.
4. After a minute the site is at `https://hmgaspar.github.io/mitos/`.

All paths in the site are relative, so it works from a sub-folder, and no setting needs to change. The one outside dependency is Google Fonts (Alegreya, Alegreya Sans, GFS Didot); without internet the site falls back to the system fonts.

## What is in the folder

```text
index.html          the whole interface (HTML, CSS and JavaScript in one file)
data/               everything the site shows, as JSON
  characters.json   181 characters of the Greek and Roman thread
  connections.json  the lines between them
  stories.json      the 35 stories, chapter by chapter
  places.json       places on the real map, plus journeys.json
  otherworld.json   the mythical world
  glossary.json     the Terms page
  books.json        the Books page
  threads/          one file per later work, plus its atlas and coastline
  lang/             pt.json and lt.json (the English text is the key)
img/                CC0 museum pictures
print/              printable sheets (Portuguese): 8 trees and 3 maps, PDF + JPG
docs/               the editing guide and the screenshots used here
tools/coast_gen.py  makes a coastline file from Natural Earth
check.py            checks the data
```

To add or change a character, a connection, a story, a place, a word or a whole thread, see the **[editing guide](docs/EDITING.md)**. No build step is ever needed: save the JSON, run `check.py`, reload.

## Credits and honest notes

- **Icons**: [game-icons.net](https://game-icons.net), by many artists, under CC BY 3.0. Each author is credited on the *About* page of the site.
- **Pictures**: CC0 images from the [Cleveland Museum of Art Open Access](https://www.clevelandart.org/open-access) collection. Each picture is credited with its museum number under it. The screenshots above show some of them.
- **Maps**: coastlines from [Natural Earth](https://www.naturalearthdata.com/) (public domain). Places are placed by hand, and the ones from later tradition are marked as guesses.
- **Texts**: the site links to free translations (MIT Internet Classics Archive, Theoi, Project Gutenberg, Wikisource). Nothing from a modern translation is copied; the summaries and retellings are original.
- **Honest notes**: the retellings are written for this site from the ancient texts and can contain mistakes. Where authors disagree, the page says so. **The Portuguese and Lithuanian versions were made with the help of Claude, an AI, and have not yet been reviewed by native speakers.** Corrections are welcome.

---

<a id="portugues"></a>

# Português (Brasil)

<p align="center"><a href="#english">English</a> · <b>Português (Brasil)</b> · <a href="#lietuviskai">Lietuviškai</a></p>

🌐 **Site no ar:** <https://hmgaspar.github.io/mitos/?lang=pt>

- [O que é](#o-que-é)
- [Um passeio](#um-passeio)
- [Folhas para imprimir](#folhas-para-imprimir)
- [A regra das linhas](#a-regra-das-linhas)
- [Idiomas](#idiomas)
- [Rodar no seu computador](#rodar-no-seu-computador)
- [Publicar no GitHub Pages](#publicar-no-github-pages)
- [O que tem na pasta](#o-que-tem-na-pasta)
- [Créditos e avisos honestos](#créditos-e-avisos-honestos)

## O que é

**Tecendo os Mitos Gregos** (*Threads of Greek Myth*) é um site para ler a mitologia grega como uma **teia de pessoas**, e não como uma lista de histórias. Cada deus, herói, monstro e mortal é um ponto numa única linha do tempo, do Caos, no começo, até a Odisseia, no fim. Linhas ligam os personagens por família, amor, conflito e ajuda. Assim dá para ver de relance que Odisseu é filho, marido, pai, o homem que cegou um ciclope e o homem que Posêidon odiava.

Ele é feito para quem conhece os nomes (Zeus, Aquiles, Medeia) mas se perde em quem é filho de quem, quem matou quem e de qual versão da história se está falando. **Não** é uma base de dados acadêmica: os resumos são curtos, originais e em linguagem simples, e cada personagem traz links para ler mais.

O site tem três camadas:

1. **A linha do tempo**: 181 personagens e 315 ligações no fio greco-latino, dos primeiros deuses até a volta de Odisseu.
2. **Histórias**: 35 histórias curtas contadas capítulo por capítulo, com imagem, os personagens de cada cena, link para o texto antigo e um botão que mostra a mesma cena como mapa de ligações.
3. **Fios** (*threads*): obras posteriores que herdam os mitos gregos e têm elenco próprio. Cada uma é uma linha do tempo à parte, com cores e mapa próprios: *Os Lusíadas* (Camões, 1572), a *Divina Comédia* (Dante, c. 1308–1320) e a *Radivilias* (Radvanas, 1592).

É um site estático: HTML, CSS e JavaScript simples que leem arquivos JSON. Sem servidor, sem banco de dados, sem framework, sem conta, sem rastreamento.

## Um passeio

### A linha do tempo e as linhas entre as pessoas

<p align="center"><img src="docs/screenshots/pt-character.jpg" alt="Odisseu selecionado, com suas ligações e o painel com epíteto, resumo e imagem de museu" width="100%"></p>

A faixa no alto é a linha do tempo inteira em miniatura: arraste a moldura vermelha, clique numa era ou use *Antes* e *Depois*. Abaixo, cada personagem é um ícone com nome e uma função curta ("Odisseu, o rei astuto"). As linhas têm cor conforme o sentido:

| Cor | Sentido |
|---|---|
| Laranja | de pais para filhos |
| Azul | amor e casamento |
| Vermelha | conflito: morte, traição |
| Verde | ajuda: um resgate, um guia |
| Cinza | outras |

Cada linha tem um rótulo que se lê na ordem da frase: *Dédalo, pai de, Ícaro*. Clique num personagem e tudo o que não tem relação esmaece. O painel da direita abre com epíteto, resumo, títulos, símbolos, nome romano, imagem de museu (quando há), links para as histórias em que aparece e para leitura adicional. Os nomes dentro de qualquer frase são clicáveis. Dá para dar zoom, arrastar e buscar por nome.

### Histórias

<p align="center"><img src="docs/screenshots/stories.jpg" alt="A biblioteca de histórias, agrupadas por tema" width="100%"></p>

A biblioteca agrupa as histórias: *Deuses e origens*, *Amores e metamorfoses*, *A idade dos heróis*, *A Guerra de Troia*, *O caminho de casa*, *No teatro* (as peças) e *Releituras posteriores*. Cada cartão mostra o número de capítulos e o tempo de leitura. O seu progresso fica guardado no seu próprio navegador (nada é enviado a lugar nenhum).

<table>
<tr>
<td width="50%"><img src="docs/screenshots/story-reading.jpg" alt="Um capítulo: texto, personagens, cena e link para a fonte antiga"></td>
<td width="50%"><img src="docs/screenshots/story-connections.jpg" alt="O mesmo capítulo como mapa de ligações"></td>
</tr>
<tr>
<td><sub><b>Leitura.</b> Um capítulo curto, uma cena desenhada para o site, os personagens (clique para abrir) e o link para o texto antigo com o número dos versos.</sub></td>
<td><sub><b>Ver ligações.</b> Um clique transforma o mesmo capítulo na linha do tempo, com foco nas pessoas dele. Eco e Narciso, e a única linha entre os dois.</sub></td>
</tr>
</table>

### Lugares: o mundo real e o mundo mítico

<table>
<tr>
<td width="50%"><img src="docs/screenshots/journey-map.jpg" alt="As andanças de Odisseu num mapa real do Mediterrâneo"></td>
<td width="50%"><img src="docs/screenshots/mythical-world.jpg" alt="O mundo mítico: Olimpo, a terra, o Oceano, o Hades e o Tártaro"></td>
</tr>
<tr>
<td><sub><b>Mundo real.</b> Mapa feito com linhas de costa de domínio público. Lugares citados na história antiga e lugares de <i>tradição posterior ou palpite</i> têm marcas diferentes, porque a ilha de Circe não tem endereço. Siga uma viagem parada por parada.</sub></td>
<td><sub><b>Mundo mítico.</b> O cosmos como os poetas o imaginaram: o céu, a terra plana cercada pelo Oceano, o Hades embaixo e o Tártaro mais embaixo ainda. Os poetas discordam, e a página avisa.</sub></td>
</tr>
</table>

Há duas viagens prontas: *o voo de Dédalo* e *as andanças de Odisseu* (15 paradas, cada uma ligada ao seu capítulo na história da Odisseia).

### Fios: obras posteriores com elenco próprio

<table>
<tr>
<td width="50%"><img src="docs/screenshots/thread-dante.jpg" alt="O fio da Divina Comédia: Inferno, Purgatório e Paraíso como as três eras"></td>
<td width="50%"><img src="docs/screenshots/thread-radivilias.jpg" alt="O fio da Radivilias, em verde: os governantes da Lituânia"></td>
</tr>
<tr>
<td><sub><b>Divina Comédia.</b> As eras são Inferno, Purgatório e Paraíso. Odisseu, Eneias, o Minotauro e outros são os mesmos do fio grego, colocados de novo aqui; Virgílio, Beatriz e os demais pertencem só a este fio.</sub></td>
<td><sub><b>Radivilias.</b> Uma epopeia latina sobre os governantes da Lituânia. O tema muda de cor quando você entra num fio, para você sempre saber onde está.</sub></td>
</tr>
</table>

Troque de fio com os botões abaixo do cabeçalho. Quem aparece em mais de um fio (Eneias, Odisseu) tem uma só ficha e é colocado de novo em cada um. Cada fio traz o seu atlas para a página Lugares:

<p align="center"><img src="docs/screenshots/map-lusiadas.jpg" alt="A rota de Vasco da Gama num mapa da África e da Índia, no atlas d'Os Lusíadas" width="70%"></p>

### Termos, Arte e Livros

<table>
<tr>
<td width="33%"><img src="docs/screenshots/terms.jpg" alt="Termos que vêm dos mitos"></td>
<td width="33%"><img src="docs/screenshots/art.jpg" alt="Galeria de arte"></td>
<td width="33%"><img src="docs/screenshots/books.jpg" alt="Livros e fontes"></td>
</tr>
<tr>
<td><sub><b>Termos.</b> Cerca de 75 palavras do dia a dia que vêm dos mitos (<i>calcanhar de Aquiles</i>, <i>amnésia</i>, <i>atlas</i>), mais a tabela de nomes grego-latim. Umas são diretas, outras só compartilham a raiz, e algumas são <i>cuidado: não é bem assim</i>.</sub></td>
<td><sub><b>Arte.</b> Peças de museu usadas no site, filtráveis por era. Clique na imagem para ampliar ou no nome para abrir o personagem. Toda imagem tem crédito.</sub></td>
<td><sub><b>Livros.</b> Os textos de domínio público por trás do site (Homero, Hesíodo, Ovídio, Apolodoro, os trágicos, Camões, Dante), com links para traduções gratuitas. As capas foram desenhadas para o site.</sub></td>
</tr>
</table>

### E mais

<table>
<tr>
<td width="68%"><img src="docs/screenshots/dark-mode.jpg" alt="Modo escuro"></td>
<td width="32%"><img src="docs/screenshots/mobile.jpg" alt="O site no celular"></td>
</tr>
<tr>
<td><sub><b>Modo escuro</b> segue a configuração do seu aparelho.</sub></td>
<td><sub><b>Celular.</b> O mesmo site; o layout se adapta à tela estreita.</sub></td>
</tr>
</table>

## Folhas para imprimir

Só na versão em português, no fim da página **Livros**, há uma seção *Folhas para imprimir*: **11 PDFs em A4 horizontal** para imprimir e guardar. Elas usam os mesmos ícones do site.

<p align="center"><img src="docs/screenshots/pt-print-sheets.jpg" alt="A seção Folhas para imprimir, com as miniaturas das folhas e dos mapas" width="100%"></p>

**Árvores genealógicas** (quem é quem, com ícone e cor por tipo: primordiais, titãs, olímpicos, filhos de deuses, mortais e monstros):

| Folha | Conteúdo |
|---|---|
| 1 · Do Caos ao Olimpo | Primórdios, Titãs e os doze deuses |
| 2 · Os filhos de Zeus | Com quem teve filhos, e quem nasceu de cada união |
| 3 · Tebas | A casa de Cadmo, de Édipo e de Antígona |
| 4 · Os Atridas | De Tântalo a Agamêmnon e Orestes |
| 5 · Troia | A casa de Príamo: Heitor, Páris e Eneias |
| 6 · Creta e Atenas | Minos, o labirinto, Egeu e Teseu |
| 7 · Heróis | Perseu, Héracles, Jasão e Aquiles |
| 8 · Ítaca | A família de Odisseu e as 14 paradas da viagem |

**Mapas** (linhas de costa reais): *Mapa 1 · A Grécia e o Egeu*, *Mapa 2 · A viagem de Odisseu* (rota tracejada) e *Mapa 3 · Do Egeu ao Cáucaso e ao Egito*.

Os PDFs estão na pasta `print/`, cada um com uma miniatura em JPG, por exemplo [`print/folha-3-tebas.pdf`](print/folha-3-tebas.pdf). Para acrescentar uma folha, veja o [guia de edição](docs/EDITING.md) (em inglês).

## A regra das linhas

A maioria dos diagramas de mitologia vira um prato de espaguete, porque todo mundo fala com todo mundo. Este segue uma regra: **uma linha só existe para um laço duradouro que muda a história.**

- **Família**: pai ou mãe, irmão, cônjuge.
- **Amor**.
- **Violência ou traição**: matou, traiu, esfolou.
- **Um resgate** que salva uma vida ou uma alma.

Encontrar, conversar, ver, nomear, ensinar, elogiar e barrar o caminho **não** ganham linha. Isso vai no resumo do personagem, e ele continua no mapa. Um personagem pode não ter nenhuma linha. A regra completa está no [guia de edição](docs/EDITING.md) (em inglês).

## Idiomas

O site inteiro está em três idiomas: **English**, **Português (Brasil)** e **Lietuvių**. Escolha no seletor do cabeçalho ou abra um link com `?lang=pt` ou `?lang=lt`. A escolha fica guardada no navegador.

Os nomes não são traduzidos por máquina: cada idioma tem a sua forma (Ulisses / Odisseu, Odisėjas) e a versão lituana lista também os outros casos gramaticais de cada nome, para que os nomes continuem clicáveis dentro das frases. Cada idioma tem ainda a sua lista de Termos, porque as palavras que vêm dos mitos mudam de língua para língua.

## Rodar no seu computador

Basta ter Python (ou qualquer servidor de arquivos estáticos).

```bash
git clone <endereço-do-seu-repositório>
cd <seu-repositório>
python3 -m http.server 8000
```

Abra <http://localhost:8000>. Dar dois cliques em `index.html` não funciona, porque o navegador não deixa uma página ler arquivos JSON locais; um servidor minúsculo resolve.

Para conferir os dados depois de editar: `python3 check.py`. Ele confirma que cada ligação aponta para personagens que existem, que cada ícone existe, que cada viagem é válida e que nenhum nó se sobrepõe. Resultado esperado: `OK: 181 characters, 315 connections, 35 stories, 55 places`.

## Publicar no GitHub Pages

1. Crie um repositório e envie o **conteúdo** desta pasta, de modo que o `index.html` fique no nível de cima (e não dentro de outra pasta).
2. Confira que o arquivo vazio `.nojekyll` está lá. Ele diz ao GitHub para não processar o site.
3. No repositório, vá em **Settings → Pages**, escolha *Deploy from a branch*, selecione a branch principal e a pasta `/ (root)` e salve.
4. Em um minuto o site fica em `https://hmgaspar.github.io/mitos/`.

Todos os caminhos do site são relativos, então ele funciona dentro de uma subpasta, sem mudar nenhuma configuração. A única dependência externa é o Google Fonts (Alegreya, Alegreya Sans, GFS Didot); sem internet, o site usa as fontes do sistema.

## O que tem na pasta

```text
index.html          a interface inteira (HTML, CSS e JavaScript num só arquivo)
data/               tudo o que o site mostra, em JSON
  characters.json   181 personagens do fio greco-latino
  connections.json  as linhas entre eles
  stories.json      as 35 histórias, capítulo por capítulo
  places.json       lugares no mapa real, mais journeys.json
  otherworld.json   o mundo mítico
  glossary.json     a página Termos
  books.json        a página Livros
  threads/          um arquivo por obra posterior, com atlas e linha de costa
  lang/             pt.json e lt.json (o texto em inglês é a chave)
img/                imagens de museu em CC0
print/              folhas para imprimir (português): 8 árvores e 3 mapas, PDF + JPG
docs/               o guia de edição e os screenshots deste README
tools/coast_gen.py  gera a linha de costa a partir do Natural Earth
check.py            confere os dados
```

Para acrescentar ou mudar um personagem, uma ligação, uma história, um lugar, uma palavra ou um fio inteiro, veja o **[guia de edição](docs/EDITING.md)** (em inglês). Nunca precisa de *build*: salve o JSON, rode `check.py`, recarregue a página.

## Créditos e avisos honestos

- **Ícones**: [game-icons.net](https://game-icons.net), de vários artistas, sob CC BY 3.0. Cada autor é creditado na página *Sobre* do site.
- **Imagens**: imagens CC0 da coleção [Cleveland Museum of Art Open Access](https://www.clevelandart.org/open-access). Cada imagem traz o número do museu como crédito. Os screenshots acima mostram algumas delas.
- **Mapas**: linhas de costa do [Natural Earth](https://www.naturalearthdata.com/) (domínio público). Os lugares são posicionados à mão, e os de tradição posterior são marcados como palpite.
- **Textos**: o site aponta para traduções gratuitas (MIT Internet Classics Archive, Theoi, Project Gutenberg, Wikisource). Nada de tradução moderna é copiado; os resumos e recontos são originais.
- **Avisos honestos**: os recontos foram escritos para este site a partir dos textos antigos e podem conter erros. Onde os autores discordam, a página diz. **As versões em português e em lituano foram feitas com a ajuda do Claude, uma IA, e ainda não foram revisadas por falantes nativos.** Correções são bem-vindas.

---

<a id="lietuviskai"></a>

# Lietuviškai

<p align="center"><a href="#english">English</a> · <a href="#portugues">Português (Brasil)</a> · <b>Lietuviškai</b></p>

🌐 **Svetainė internete:** <https://hmgaspar.github.io/mitos/?lang=lt>

- [Kas tai](#kas-tai)
- [Apžvalga](#apžvalga)
- [Linijų taisyklė](#linijų-taisyklė)
- [Kalbos](#kalbos)
- [Paleisti savo kompiuteryje](#paleisti-savo-kompiuteryje)
- [Paskelbti per GitHub Pages](#paskelbti-per-github-pages)
- [Kas yra aplanke](#kas-yra-aplanke)
- [Padėkos ir sąžiningos pastabos](#padėkos-ir-sąžiningos-pastabos)

## Kas tai

**Graikų mitų gijos** (*Threads of Greek Myth*) yra svetainė, kurioje graikų mitai skaitomi kaip **žmonių tinklas**, o ne kaip pasakojimų sąrašas. Kiekvienas dievas, didvyris, pabaisa ir mirtingasis yra taškas vienoje ilgoje laiko juostoje: nuo Chaoso pradžioje iki Odisėjos pabaigoje. Linijos jungia juos pagal šeimą, meilę, konfliktą ir pagalbą, tad iš karto matyti, kad Odisėjas yra sūnus, vyras, tėvas, žmogus, apakinęs kiklopą, ir žmogus, kurio nekentė Poseidonas.

Svetainė skirta tiems, kurie žino vardus (Dzeusas, Achilas, Medėja), bet pasimeta, kas kieno vaikas, kas ką nužudė ir apie kurią istorijos versiją kalbama. Tai **nėra** mokslinė duomenų bazė: santraukos trumpos, originalios ir paprastai parašytos, o prie kiekvieno veikėjo yra nuorodos tolesniam skaitymui.

Svetainė turi tris sluoksnius:

1. **Laiko juosta**: 181 veikėjas ir 315 ryšių graikų ir romėnų gijoje, nuo pirmųjų dievų iki Odisėjo sugrįžimo.
2. **Istorijos**: 35 trumpos istorijos, papasakotos skyrius po skyriaus, su paveikslu, kiekvienos scenos veikėjais, nuoroda į senovės tekstą ir mygtuku, kuris tą pačią sceną parodo kaip ryšių žemėlapį.
3. **Gijos** (*threads*): vėlesni kūriniai, perėmę graikų mitus ir turintys savo veikėjų ratą. Kiekviena yra atskira laiko juosta su savo spalvomis ir žemėlapiu: „Lusiadai“ (*Os Lusíadas*, Kamoenas, 1572), *Dieviškoji komedija* (Dantė, apie 1308–1320) ir *Radviliada* (Radvanas, 1592).

Tai statinė svetainė: paprastas HTML, CSS ir JavaScript, skaitantys JSON failus. Be serverio, be duomenų bazės, be karkaso, be paskyros, be sekimo.

## Apžvalga

### Laiko juosta ir linijos tarp žmonių

<p align="center"><img src="docs/screenshots/lt-character.jpg" alt="Pasirinktas Odisėjas, jo ryšiai ir skydelis su epitetu, santrauka ir muziejaus paveikslu" width="100%"></p>

Juosta viršuje yra visa laiko juosta miniatiūra: tempkite raudoną rėmelį, spustelėkite epochą arba naudokite *Anksčiau* ir *Vėliau*. Žemiau kiekvienas veikėjas yra piktograma su vardu ir trumpu apibūdinimu („Odisėjas, gudrusis karalius“). Linijų spalvos žymi prasmę:

| Spalva | Prasmė |
|---|---|
| Oranžinė | tėvai ir vaikai |
| Mėlyna | meilė ir santuoka |
| Raudona | konfliktas: žmogžudystė, išdavystė |
| Žalia | pagalba: išgelbėjimas, vedlys |
| Pilka | kita |

Kiekviena linija turi užrašą, kuris skaitomas sakinio tvarka: *Dedalas, tėvas, Ikaras*. Spustelėkite veikėją ir viskas, kas nesusiję, išblėsta. Dešinėje atsidaro skydelis su epitetu, trumpa santrauka, titulais, simboliais, romėnišku vardu, muziejaus paveikslu (jei yra), nuorodomis į istorijas, kuriose veikėjas pasirodo, ir į tolesnį skaitymą. Vardai bet kuriame sakinyje yra spaudžiami. Galima keisti mastelį, tempti vaizdą ir ieškoti pagal vardą.

### Istorijos

<p align="center"><img src="docs/screenshots/stories.jpg" alt="Istorijų biblioteka, suskirstyta pagal temas" width="100%"></p>

Biblioteka istorijas sugrupuoja: *Dievai ir pradžia*, *Meilės ir virsmai*, *Didvyrių amžius*, *Trojos karas*, *Kelias namo*, *Scenoje* (pjesės) ir *Vėlesni perpasakojimai*. Kiekviena kortelė rodo skyrių skaičių ir skaitymo laiką. Jūsų pažanga išsaugoma jūsų naršyklėje (niekur nesiunčiama).

<table>
<tr>
<td width="50%"><img src="docs/screenshots/story-reading.jpg" alt="Istorijos skyrius: tekstas, veikėjai, scena ir nuoroda į senovės šaltinį"></td>
<td width="50%"><img src="docs/screenshots/story-connections.jpg" alt="Tas pats skyrius kaip ryšių žemėlapis"></td>
</tr>
<tr>
<td><sub><b>Skaitymas.</b> Trumpas skyrius, svetainei nupiešta scena, veikėjai (spustelėkite, kad atidarytumėte) ir nuoroda į senovės tekstą su eilučių numeriais.</sub></td>
<td><sub><b>Rodyti ryšius.</b> Vienu paspaudimu tas pats skyrius tampa laiko juosta, sutelkta į jo žmones. Echo ir Narcizas, ir vienintelė linija tarp jų.</sub></td>
</tr>
</table>

### Vietos: tikrasis ir mitinis pasaulis

<table>
<tr>
<td width="50%"><img src="docs/screenshots/journey-map.jpg" alt="Odisėjo klajonės tikrame Viduržemio jūros žemėlapyje"></td>
<td width="50%"><img src="docs/screenshots/mythical-world.jpg" alt="Mitinis pasaulis: Olimpas, žemė, Vandenynas, Hadas ir Tartaras"></td>
</tr>
<tr>
<td><sub><b>Tikrasis pasaulis.</b> Žemėlapis iš viešojo domeno pakrančių linijų. Senovės pasakojime įvardytos vietos ir <i>vėlesnės tradicijos ar spėjimo</i> vietos pažymėtos skirtingai, nes Kirkės sala neturi adreso. Sekite kelionę sustojimas po sustojimo.</sub></td>
<td><sub><b>Mitinis pasaulis.</b> Kosmosas, kokį jį įsivaizdavo poetai: dangus, plokščia žemė, apsupta Vandenyno, žemiau Hadas, dar žemiau Tartaras. Poetai nesutaria, ir puslapis tai sako.</sub></td>
</tr>
</table>

Yra dvi paruoštos kelionės: *Dedalo skrydis* ir *Odisėjo klajonės* (15 sustojimų, kiekvienas susietas su savo Odisėjos istorijos skyriumi).

### Gijos: vėlesni kūriniai su savo veikėjais

<table>
<tr>
<td width="50%"><img src="docs/screenshots/thread-dante.jpg" alt="Dieviškosios komedijos gija: Pragaras, Skaistykla ir Rojus kaip trys epochos"></td>
<td width="50%"><img src="docs/screenshots/thread-radivilias.jpg" alt="Radviliados gija žaliai: Lietuvos valdovai"></td>
</tr>
<tr>
<td><sub><b>Dieviškoji komedija.</b> Epochos: Pragaras, Skaistykla ir Rojus. Odisėjas, Enėjas, Minotauras ir kiti yra tie patys veikėjai kaip graikų gijoje, tik pastatyti iš naujo; Vergilijus, Beatričė ir kiti priklauso tik šiai gijai.</sub></td>
<td><sub><b>Radviliada.</b> Lotyniška epopėja apie Lietuvos valdovus. Įėjus į giją pasikeičia spalvų tema, kad visada žinotumėte, kur esate.</sub></td>
</tr>
</table>

Giją keiskite mygtukais po antrašte. Žmonės, kurie pasirodo keliose gijose (Enėjas, Odisėjas), turi vieną kortelę ir kiekvienoje gijoje pastatomi iš naujo. Kiekviena gija į puslapį „Vietos“ atsineša savo atlasą:

<p align="center"><img src="docs/screenshots/map-lusiadas.jpg" alt="Vasco da Gamos maršrutas Afrikos ir Indijos žemėlapyje, Os Lusíadas atlase" width="70%"></p>

### Terminai, Menas ir Knygos

<table>
<tr>
<td width="33%"><img src="docs/screenshots/terms.jpg" alt="Iš mitų kilę terminai"></td>
<td width="33%"><img src="docs/screenshots/art.jpg" alt="Meno galerija"></td>
<td width="33%"><img src="docs/screenshots/books.jpg" alt="Knygos ir šaltiniai"></td>
</tr>
<tr>
<td><sub><b>Terminai.</b> Apie 75 kasdieniai žodžiai, kilę iš mitų (<i>Achilo kulnas</i>, <i>amnezija</i>, <i>atlasas</i>), ir graikiškų bei lotyniškų vardų lentelė. Vieni tiesioginiai, kiti tik turi bendrą šaknį, o keli yra <i>atsargiai: ne visai taip</i>.</sub></td>
<td><sub><b>Menas.</b> Svetainėje naudojami muziejų eksponatai, filtruojami pagal epochą. Spustelėkite paveikslą, kad padidintumėte, arba vardą, kad atvertumėte veikėją. Kiekvienas paveikslas turi nuorodą į šaltinį.</sub></td>
<td><sub><b>Knygos.</b> Viešojo domeno tekstai, kuriais remiasi svetainė (Homeras, Hesiodas, Ovidijus, Apolodoras, tragikai, Kamoenas, Dantė), su nuorodomis į nemokamus vertimus. Viršelius nupiešėme šiai svetainei.</sub></td>
</tr>
</table>

### Dar

<table>
<tr>
<td width="68%"><img src="docs/screenshots/dark-mode.jpg" alt="Tamsusis režimas"></td>
<td width="32%"><img src="docs/screenshots/mobile.jpg" alt="Svetainė telefone"></td>
</tr>
<tr>
<td><sub><b>Tamsusis režimas</b> seka jūsų įrenginio nustatymą.</sub></td>
<td><sub><b>Telefonas.</b> Ta pati svetainė; išdėstymas prisitaiko prie siauro ekrano.</sub></td>
</tr>
</table>

Spausdinami lapai (A4 giminės medžiai ir žemėlapiai) yra tik portugalų kalba, žr. skyrių [Folhas para imprimir](#folhas-para-imprimir).

## Linijų taisyklė

Dauguma mitologijos schemų virsta makaronų lėkšte, nes visi kalba su visais. Čia galioja taisyklė: **linija skirta tik ilgalaikiam ryšiui, kuris keičia istoriją.**

- **Šeima**: tėvai, broliai ir seserys, sutuoktiniai.
- **Meilė**.
- **Smurtas ar išdavystė**: nužudė, išdavė, nudirė odą.
- **Išgelbėjimas**, kuris išsaugo gyvybę ar sielą.

Susitikimas, pokalbis, pamatymas, pavadinimas, mokymas, pagyrimas ir kelio užkirtimas linijos **negauna**. Tai rašoma veikėjo santraukoje, o veikėjas lieka žemėlapyje. Veikėjas gali neturėti jokios linijos. Pilna taisyklė yra [redagavimo vadove](docs/EDITING.md) (angliškai).

## Kalbos

Visa svetainė yra trimis kalbomis: **English**, **Português (Brasil)** ir **Lietuvių**. Pasirinkite antraštės pasirinkimo lauke arba atidarykite nuorodą su `?lang=pt` ar `?lang=lt`. Pasirinkimas įsimenamas naršyklėje.

Vardai nėra verčiami mašina: kiekviena kalba turi savo formą (Ulisses / Odisseu, Odisėjas), o lietuviškoje versijoje išvardyti ir kiti kiekvieno vardo linksniai, kad vardai sakiniuose liktų spaudžiami. Kiekviena kalba turi ir savo Terminų sąrašą, nes iš mitų kilę žodžiai įvairiose kalbose skiriasi.

## Paleisti savo kompiuteryje

Reikia tik Python (arba bet kokio statinių failų serverio).

```bash
git clone <jūsų-saugyklos-adresas>
cd <jūsų-saugykla>
python3 -m http.server 8000
```

Atidarykite <http://localhost:8000>. Dukart spustelėjus `index.html`, svetainė neveiks, nes naršyklė neleidžia puslapiui skaityti vietinių JSON failų; mažas serveris šią problemą išsprendžia.

Duomenims patikrinti po redagavimo: `python3 check.py`. Jis patikrina, ar kiekvienas ryšys rodo į egzistuojančius veikėjus, ar kiekviena piktograma yra, ar kiekviena kelionė teisinga ir ar niekur nesutampa mazgai. Tikėtinas atsakymas: `OK: 181 characters, 315 connections, 35 stories, 55 places`.

## Paskelbti per GitHub Pages

1. Sukurkite saugyklą (repository) ir įkelkite šio aplanko **turinį**, kad `index.html` būtų aukščiausiame lygyje (o ne kitame aplanke).
2. Įsitikinkite, kad yra tuščias failas `.nojekyll`. Jis nurodo GitHub neapdoroti svetainės.
3. Saugykloje eikite į **Settings → Pages**, pasirinkite *Deploy from a branch*, pagrindinę šaką ir aplanką `/ (root)`, tada išsaugokite.
4. Po minutės svetainė bus adresu `https://hmgaspar.github.io/mitos/`.

Visi svetainės keliai santykiniai, todėl ji veikia ir pakatalogyje, nieko nekeičiant. Vienintelė išorinė priklausomybė yra Google Fonts (Alegreya, Alegreya Sans, GFS Didot); be interneto svetainė naudoja sistemos šriftus.

## Kas yra aplanke

```text
index.html          visa sąsaja (HTML, CSS ir JavaScript viename faile)
data/               viskas, ką rodo svetainė, JSON formatu
  characters.json   181 graikų ir romėnų gijos veikėjas
  connections.json  linijos tarp jų
  stories.json      35 istorijos, skyrius po skyriaus
  places.json       vietos tikrajame žemėlapyje, ir journeys.json
  otherworld.json   mitinis pasaulis
  glossary.json     puslapis „Terminai“
  books.json        puslapis „Knygos“
  threads/          vienas failas kiekvienam vėlesniam kūriniui, su atlasu ir pakrante
  lang/             pt.json ir lt.json (raktas yra angliškas tekstas)
img/                CC0 muziejų paveikslai
print/              spausdinami lapai (portugališkai): 8 medžiai ir 3 žemėlapiai, PDF + JPG
docs/               redagavimo vadovas ir šio README ekrano nuotraukos
tools/coast_gen.py  sukuria pakrantės failą iš Natural Earth
check.py            tikrina duomenis
```

Norėdami pridėti ar pakeisti veikėją, ryšį, istoriją, vietą, žodį ar visą giją, žiūrėkite **[redagavimo vadovą](docs/EDITING.md)** (angliškai). Jokio *build* nereikia: išsaugokite JSON, paleiskite `check.py`, perkraukite puslapį.

## Padėkos ir sąžiningos pastabos

- **Piktogramos**: [game-icons.net](https://game-icons.net), daugelio dailininkų, pagal CC BY 3.0. Kiekvienas autorius nurodytas svetainės puslapyje *Apie*.
- **Paveikslai**: CC0 vaizdai iš [Cleveland Museum of Art Open Access](https://www.clevelandart.org/open-access) kolekcijos. Po kiekvienu paveikslu nurodytas muziejaus numeris. Ekrano nuotraukose matyti kai kurie jų.
- **Žemėlapiai**: pakrantės iš [Natural Earth](https://www.naturalearthdata.com/) (viešasis domenas). Vietos išdėliotos rankomis, o vėlesnės tradicijos vietos pažymėtos kaip spėjimas.
- **Tekstai**: svetainė nukreipia į nemokamus vertimus (MIT Internet Classics Archive, Theoi, Project Gutenberg, Wikisource). Iš šiuolaikinių vertimų nieko nekopijuota; santraukos ir perpasakojimai originalūs.
- **Sąžiningos pastabos**: perpasakojimai parašyti šiai svetainei iš senovės tekstų ir gali turėti klaidų. Kai autoriai nesutaria, puslapis tai pasako. **Portugalų ir lietuvių kalbų versijos sukurtos padedant Claude, dirbtiniam intelektui, ir dar nebuvo peržiūrėtos gimtakalbių.** Pataisymų laukiame.
