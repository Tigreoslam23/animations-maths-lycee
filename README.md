# Animations de mathématiques — Lycée

Première séquence : **deux limites égales, mais différentes de l’image**.

- Fonction définie sur `[-2 ; 2]` : `f(x) = x²` si `x ≠ 0` et `f(0) = 2`.
- Deux limites latérales égales à 0 ; image en 0 égale à 2.
- Vidéo muette de **5 secondes**, en **1920 × 1080 à 30 images/s**.
- Grille et repère orthonormé : même échelle sur les deux axes.
- Point plein en `(0 ; 2)` et crochets ouverts autour du point exclu `(0 ; 0)`.
- Les crochets sont légèrement écartés pour être lisibles : seul `0` est exclu
  de la règle `x²`, pas un voisinage de `0`.

## Projeter

Ouvrir `docs/index.html`, ou directement
`docs/videos/continuite_image_differente.mp4`.

La page permet de rejouer, ralentir la vidéo, afficher le bilan et passer en
plein écran. Elle fonctionne sans connexion, une fois tout le dossier téléchargé
et décompressé. L’image finale seule est dans `docs/images/continuite_bilan.png`.

## Modifier et refaire le rendu

Version vérifiée : **Python 3.12 + Manim Community 0.19.0**.

Installer les dépendances natives indiquées par la documentation Manim
(Cairo, Pango, FFmpeg), ainsi qu’une distribution LaTeX et `dvisvgm`.
Sous Windows, une distribution LaTeX telle que MiKTeX peut fournir ces outils.

```bash
python -m pip install -r requirements.txt
python render.py
```

Le script reconstruit la vidéo et les deux images directement dans `docs/`.
Le rendu intermédiaire reste dans `media/videos/continuite/1080p30/ImageDifferente.mp4`.

Pour un essai plus rapide :

```bash
python -m manim -ql sources/continuite.py ImageDifferente
```

Pour extraire le bilan du rendu final :

```bash
ffmpeg -sseof -0.05 -i docs/videos/continuite_image_differente.mp4 -frames:v 1 -update 1 docs/images/continuite_bilan.png
ffmpeg -i docs/videos/continuite_image_differente.mp4 -frames:v 1 -update 1 docs/images/continuite_depart.png
```

Documentation : <https://docs.manim.community/en/stable/installation.html>

## Publier avec GitHub Pages

Sur un dépôt où GitHub Pages est disponible, sélectionner **Settings → Pages →
Deploy from a branch → main → /docs**, puis sauvegarder.

Les sources Python restent dans `sources/`. Seuls les rendus finaux sont suivis
par Git ; le dossier temporaire `media/` est exclu.

## Scénario (5 secondes)

| Temps | Événement |
| --- | --- |
| 0–0,5 s | Courbe, définition et image `f(0) = 2` visibles |
| 0,5–3,3 s | Approche simultanée par la gauche et par la droite |
| 3,3–3,7 s | Retrait des points mobiles et apparition des limites |
| 3,7–4,1 s | Comparaison avec l’image et conclusion |
| 4,1–5 s | Bilan fixe, conservé à l’arrêt de la vidéo |
