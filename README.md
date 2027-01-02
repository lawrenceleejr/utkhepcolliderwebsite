# UTK High Energy Colliders website

The site for the High Energy Colliders group at the University of Tennessee, Knoxville. It is built with [Hugo](https://gohugo.io/) and the [Blowfish](https://blowfish.page/) theme, and GitHub Actions publishes it to GitHub Pages whenever `main` changes.

## Common edits

You can make all of these in the GitHub web editor.

| To | Edit |
|---|---|
| Add a news item | `data/news.yaml` |
| Add or change a person | `data/people.yaml`, with a square photo in `assets/img/people/` (optional) |
| Add a paper | `data/publications.yaml` |
| Change the research topics | `content/research/_index.md` |
| Add or remove a sponsor | `data/supporters.yaml`, with a logo in `assets/img/sponsors/` |
| Add a conference we organized | `data/conferences.yaml`, with a logo in `assets/img/conferences/` |
| Change a resource page | `content/resources/<name>.md` |
| Change the home page introduction | `content/_index.md` |
| Change the picture at the top of a page | `banner` at the top of the page's file, with the image in `assets/img/banners/` |
| Change the menu | `config/_default/menus.en.toml` |

Each data file starts with a comment that explains its fields. A missing photo, a broken internal link, or a name that isn't in `data/people.yaml` fails the build, so the live site stays as it was.

## Writing news

Each news item is a few lines in `data/news.yaml`. The comment at the top of that file explains every setting. [AGENTS.md](AGENTS.md) has the full style guide, for people and for AI agents.

- `text` is the whole item: a short, casual headline, not a full sentence. Leave off the period, and skip generic praise. Keep the news about what students and postdocs did.
- `url` links the line to an outside page about it. The department often has a story at [physics.utk.edu](https://physics.utk.edu/), so look there first.
- Tova Holmes and Lawrence Lee are just Tova and Larry here. Everyone else gets a full name.
- After a student's or postdoc's name, say whose group they are in: (Holmes Group), (Lee Group), (Spanier Group), or (Holmes and Lee Groups) for someone in both. The `advisors` setting in `data/people.yaml` puts the same thing on the People page.
- `honors` adds each prize to the honors list on the home and News pages, and to the winner's entry on the People page.
- News also goes out as an RSS feed at `/news/index.xml`.
- For a paper, add a representative plot from its arXiv page with `plot`. Check the license on the arXiv page before you reuse a figure.

## Preview on your computer

```sh
git clone --recurse-submodules --shallow-submodules https://github.com/lawrenceleejr/utkhepcolliderwebsite.git
cd utkhepcolliderwebsite
./run.sh serve    # then open http://localhost:1313
```

`run.sh` uses Docker. If you have Hugo extended 0.165.0 installed, `FORCE_HOST=1 ./run.sh serve` skips it.

## First-time setup

In the repository's Settings, under Pages, set Source to **GitHub Actions**. Then push to `main` or run the `pages` workflow by hand.

## Updating the theme

Blowfish is a submodule pinned to a release. To update it, check out a newer tag in `themes/blowfish`, then set `HUGO_VERSION` in both `Dockerfile` and `.github/workflows/pages.yml` to a version that `themes/blowfish/config.toml` allows. Some files in `layouts/` replace the theme's own versions (`layouts/_default/baseof.html`, `layouts/partials/schema.html`, `breadcrumbs.html`, and the mobile menu), so compare those after an update.
