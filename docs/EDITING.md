# Editing guide: how the data works

(Back to the [README](../README.md).)

A static site: `index.html` reads the files in `data/`. No build step.

## Add or change information
- **Character** (`data/characters.json`): `id`, `name`, `greek`, `icon`, `when` (earlier to later, up to the end of the last era in `data/eras.json`), `row` (0 to 6, top to bottom), `role`, `summary`, `wikipedia`; optional `theoi`, `ancient`, `versions`.
- **Connection** (`data/connections.json`): `from`, `to`, `type` (parent, love, conflict, help, kin, then), `label` (shown on the line), `text` (the full sentence), optional `ref` (such as Iliad 6). It must read "from label to": Daedalus, father of, Icarus.
- **Story** (`data/stories.json`): a title, `blurb` and steps, each with `title`, `text`, `focus` (character ids) and optional `long` (paragraphs shown on the reading page), `art` ({src, caption, url}) and `emblem` (icon name). A picture showing two characters gets `shared: true`.
- **Tale name** (`data/tales.json`): a `title` and `who` (character ids). It is listed on each of those characters.
- **Picture**: put the file in `img/` and add `image` to a character: `{"src", "title", "date", "credit"}`.
- **New icon**: copy its SVG body from game-icons.net (512 x 512) into `data/icons.json`.

Then run `python3 check.py`. To preview locally: `python3 -m http.server` in the project root and open http://localhost:8000.

## Credits
Icons from game-icons.net by their authors, CC BY 3.0 (credited on the About page). Pictures are CC0 images from the Cleveland Museum of Art, credited under each one. Summaries are original; each character links to further reading.

## Story scenes

Every story step has a `scene`: `{"set": "sea|land|hall|maze|night", "caption": "...", "items": [[icon, x, y, size, "f"?]]}`.
The panel is 400 x 320, `x`/`y` is the centre of the icon, `"f"` mirrors it. Icon names come from game-icons.net
and their SVG must be in `data/icons.json`.

## Adding a story to the library

Add it to `data/stories.json` with a `group` (an id from `data/groups.json`) and optionally `cover`
(index of the step whose scene is the thumbnail). On a step, `part` starts a new heading in the chapter
list and `more` links to another story. A new group is one line in `data/groups.json`; empty groups are hidden.
Reading progress is kept in the reader's own browser.

## Character introductions

Besides `role` and `summary` (what happens), a character can have `intro` (who they are), `aka` (titles),
`symbols`, `home` and `roman`. Parents, partners and children in the panel come from `connections.json`.

## Plays

A play is a story in the `stage` group. Add `by` (author and date) to show it on the library card and chapter pages. Characters list these under "On the stage".

## Map

- `data/places.json`: id, name, lon, lat, kind (`known` or `traditional`), rank (1 is shown first), icon, characters, note.
- A story chapter points to a place with `"place": "id"`.
- `data/journeys.json`: stops in order, each with place, title, text, story and step. `via` adds sea waypoints on the way to that stop.
- `data/coast.json` is generated from Natural Earth (public domain) and does not need editing.
- `data/otherworld.json` is the mythical world: places use `x`, `y` on a 2000 by 1500 drawing, plus `source` and optional `chapters` (`[story, step]`). The drawing itself is `cosmos()` in `index.html`.

## Words

`data/glossary.json`: word, kind (`name`, `same` or `mixup`), from, text and an optional `who` (character id).

## Languages

The site is in English, Brazilian Portuguese and Lithuanian (selector in the header, or `?lang=pt` / `?lang=lt`).
Translations live in `data/lang/<code>.json`:

- `ui`: interface text, keyed by the English string.
- `s`: story, character, connection and map text, keyed by the English string. If you change an English
  sentence, change its key here too, otherwise that sentence shows in English.
- `forms`: other grammatical forms of names (Lithuanian), so that names stay clickable inside sentences.
- `words`: the glossary for that language. It is its own list, because the words that come from myth differ.

## Source links

`data/sources.json` holds the links to the ancient texts: `stories` lists them per story, and `cites` turns a citation such as "Iliad 3" into a link.

## Art gallery

The Art page collects every picture in `characters.json` and `stories.json`. Add a picture that belongs to neither in `data/art.json`: `{"src","title","date","credit","url","who":[ids]}`.

## Threads: later works with their own cast

The main timeline is the Greek and Roman thread. Later works such as Os Lusíadas and the Divine Comedy are **threads** of their own, shown as buttons under the header, next to "Greek-Latin thread". Each one has a file in `data/threads/`, and its name is listed in `data/threads.json`.

A thread file has:

- `title`, `author`, `date`, `blurb`: shown above the timeline.
- `eras`: the sections along the bottom (for example the three parts of the Divine Comedy), with `from` and `to` positions.
- `characters`: people who exist only in this work (Vasco da Gama, Virgil). They have the same fields as in `characters.json`, with `when` and `row` for the position in this thread.
- `nodes`: Greek and Roman characters from the main thread who also appear, as `"id": [when, row]`. They keep one entry in `characters.json` and are placed again here.
- `connections`: the lines of this thread, same fields as in `connections.json`.
- `story` (optional): the id of a story in the library that belongs to this thread. Opening it opens the thread.
- `hub` (optional): the main character, whose lines are drawn faintly until you select it.
- `scale` (optional): stretches the timeline, for crowded threads.

- `palette` (optional): colours for this thread, as `{"light": {...}, "dark": {...}}` with CSS variables without the dashes: `ground`, `panel`, `ink`, `soft`, `line`, `clay` (the main accent), `sea` (love lines), plus `land` and `seabg` for the map. The theme switches when the thread opens. Eras can also have a `color`.
- `atlas` (optional): the name of a file in `data/threads/` with this thread's own Places panel (below).

### Places per thread

The Places panel follows the thread you are in. The Greek thread keeps its real map of Greece and its mythical cosmos. Other threads bring their own worlds in an atlas file, which can hold a `real` world, a `myth` world, or both (the toggle only appears when there are two):

- `real`: `coast` (a coastline file made with `tools/coast_gen.py` from Natural Earth: name, west, east, south, north limit, simplification, reference latitude), `home` (two `[lon, lat]` corners for the first view), `homeLabel`, `pz` (zoom when a place opens), `title`, `intro`, `places` (with `lon`, `lat`) and `journeys`.
- `myth`: `art` (the name of a drawing function in `index.html`, for example `dante`), `width`, `height`, `places` (with `x`, `y`), `journeys` and `badge`.

Place ids must be unique across the site, so threads prefix theirs (`l-`, `d-`, `r-`). `python3 check.py` checks the characters, icons and journeys of every atlas.

**What earns a line (all threads).** A line is only for a lasting bond that changes the story: family (`parent`, `kin` for siblings and spouses), `love`, and violence or betrayal (`conflict`: killed, betrayed, flayed), or a rescue that saves a life or soul (`help`). Meeting, talking, seeing, naming, comparing, teaching, praising, blocking the way and examples do not get a line. Put them in the character's summary or in an "In this work" note, and keep the character on the map. A character may have no line at all.

To add a thread: copy a file in `data/threads/`, add its name to `data/threads.json`, and add a book in `data/books.json` with `"thread": "its-id"` to link them. Run `python3 check.py`; it checks that every character and connection exists and that nodes do not overlap.

## Pages
Timeline, Stories, Places, Terms (words and the Greek-to-Latin table), Art, Books (public-domain texts) and About (credits). Each is a panel in `index.html` fed by a file in `data/`.

## Printable sheets (Portuguese only)

`print/` holds 11 A4 landscape PDFs (8 family-tree sheets and 3 map sheets) with a JPG thumbnail each. They are listed at the end of the Books page when the language is Portuguese: the list is the array `P` inside `if(LANG==='pt')` in `index.html`. To add a sheet, put the PDF and a 560 px JPG in `print/` and add one line to that array.

## Screenshots

`docs/screenshots/` holds the pictures used in the README (1280 px JPGs, taken with Playwright at 1440 x 900).
