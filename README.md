# UTK Collider Physics website

The site for the collider physics group at the University of Tennessee, Knoxville. It is built with [Hugo](https://gohugo.io/) and the [Blowfish](https://blowfish.page/) theme, and GitHub Actions publishes it to GitHub Pages whenever `main` changes.

## Common edits

You can make all of these in the GitHub web editor.

| To | Edit |
|---|---|
| Add a news story | a new file in `content/news/`; copy a recent one |
| Add or change a person | `data/people.yaml`, with a square photo in `assets/img/people/` (optional) |
| Add a paper | `data/publications.yaml` |
| Change a research page | `content/research/<name>.md` |
| Change a resource page | `content/resources/<name>.md` |
| Change the home page introduction | `content/_index.md` |
| Change the menu | `config/_default/menus.en.toml` |

Each data file starts with a comment that explains its fields. A missing photo file or a broken internal link fails the build, so the live site stays as it was.

To add a research page, copy an existing one. Set `program` to one of the headings in `content/research/_index.md`, and use the new file's name as the `area` of its papers.

## Writing news

Each story in `content/news/` is a short Markdown file. The settings at the top do the work:

- `people` adds portraits. Use names exactly as they appear in `data/people.yaml`.
- `honors` adds each prize to the honor roll on the home and News pages, and to the winner’s entry on the People page. Add `alum: true` if the person had already left the group when they won, and `year: 2027` if the award is for a different year than the story date.
- `feature: true` puts the story among the five at the top of the home page. Add `lead: true` to give it the large spot until a newer story is marked `lead`.

After a student's or postdoc's name, say whose group they are in: (Holmes Group), (Lee Group), (Spanier Group), or (Holmes and Lee Groups) for someone in both. The `advisors` setting in `data/people.yaml` puts the same thing on the People page.

When the story announces a paper, add a representative plot from its arXiv page with `plot` (see `archetypes/news.md`). Check the license on the arXiv page before you reuse a figure.

For a longer story, put `<!--more-->` after the first sentence and write the rest below it. The News page shows only the first sentence.

`archetypes/news.md` explains every setting. Write one short, casual sentence under the headline. Put a real fact in it, such as a number, a place, or what the work is about, and skip generic praise. Keep the news about what students and postdocs did.

## Preview on your computer

```sh
git clone --recurse-submodules --shallow-submodules https://github.com/lawrenceleejr/utkhepcolliderwebsite.git
cd utkhepcolliderwebsite
./run.sh serve    # then open http://localhost:1313
```

`run.sh` uses Docker. If you have Hugo extended 0.165.0 installed, `FORCE_HOST=1 ./run.sh serve` skips it.

## Figures

`figures/make_figures.py` draws the data figures in Tufte's style. Run it after changing a figure, and commit what it writes to `assets/figures/` and `static/figures/`.

## First-time setup

In the repository's Settings, under Pages, set Source to **GitHub Actions**. Then push to `main` or run the `pages` workflow by hand.

## Updating the theme

Blowfish is a submodule pinned to a release. To update it, check out a newer tag in `themes/blowfish`, then set `HUGO_VERSION` in both `Dockerfile` and `.github/workflows/pages.yml` to a version that `themes/blowfish/config.toml` allows.
