# Documentation ARIG Robotique

Projet de documentation basé sur [Zensical](https://zensical.org/).

## Développement local

Prérequis : Python 3.11 ou plus récent et `pip`.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
zensical serve
```

Ouvrir <http://127.0.0.1:8000/>. Modifier les pages dans `docs/` et la navigation dans `zensical.toml`. Pour vérifier la génération :

```sh
zensical build --clean --strict
```

## Publication GitHub Pages

Chaque push sur `main` publie le site principal. Un push sur une branche `f/...` publie un aperçu distinct ; son URL exacte figure dans le résumé de l'exécution **Actions → Documentation**. Une exécution peut aussi être lancée manuellement depuis l'onglet Actions sur l'une de ces branches.

Le workflow **Nettoyage des aperçus** retire l'aperçu et republie le site lorsqu'une branche `f/...` est supprimée. Le nettoyage est ignoré si la branche a été recréée entre-temps. Ce workflow doit être présent sur la branche par défaut pour recevoir les événements de suppression ; une suppression effectuée avec le `GITHUB_TOKEN` d'un autre workflow ne le déclenche pas automatiquement.

Les workflows conservent les sites générés sur la branche technique `gh-pages`, puis déploient leur ensemble avec GitHub Actions. Ne pas modifier cette branche manuellement ni la choisir comme source Pages. Les publications et les suppressions partagent une même file afin de préserver les autres aperçus. Le chemin `docs/previews/` est réservé aux aperçus.

Le workflow adapte temporairement `site_url` dans `zensical.toml` pour générer l'URL canonique et le sitemap propres à chaque aperçu.
