---
name: voix-toc
description: Préparer et contrôler une voix off française naturelle et rythmée (« toc toc ») faite dans Google AI Studio (synthèse vocale), puis couper les blancs. À utiliser dès que la personne demande une voix off pour une pub, une vidéo réseaux sociaux ou une leçon, ou dit « prépare la voix » ou « génère la voix ».
---

# Voix off « toc toc »

La recette : une voix naturelle, pas robotique, des phrases lâchées d'un coup et presque plus de blancs entre elles.

## Règles

- **Une seule voix, une seule prise.** Ne pas faire plusieurs voix ou plusieurs prises à comparer. On ne refait la voix que si le contrôle montre une erreur de texte (passage sauté, ajouté ou mot faux).
- **Pas de consigne du type « garde la même hauteur jusqu'au dernier mot »** : elle rend la voix robotique.
- Texte : phrases courtes, nombres écrits en lettres (« trente-huit mille »), aucune indication de scène dans le texte lu.

## 1. Préparer le texte

Écrire seulement le texte lu, sans les indications de scène, dans `public/voix/texte.txt`. Le montrer à la personne pour qu'elle le valide.

## 2. Les réglages à donner pour AI Studio

C'est la personne qui génère la voix dans son navigateur, sur https://aistudio.google.com/generate-speech (sauf si Claude a accès à son navigateur et qu'elle le lui demande). Lui donner ces étapes simplement :

1. Cliquer « Create new dialog » (ou « Créer une nouvelle boîte de dialogue »).
2. **Voix :** dans « Speaker settings » (panneau de droite), cliquer sur la carte de la voix, puis chercher **Zubenelgenubi** (voix d'homme, filtres « Masculine » et « Casual »). Pour une voix de femme pleine d'énergie : **Laomedeia**. Cliquer sur le nom, puis vérifier que « Current voice » affiche bien la voix choisie.
3. **Style :** ouvrir le bouton « Style » du bloc de texte, effacer ce qui s'y trouve et **taper** (un texte collé peut ne pas s'enregistrer, rouvrir « Style » pour vérifier) :

   > Un créateur TikTok africain de 25 ans qui filme une vidéo virale. Il parle comme dans la vraie vie, pas comme un présentateur : décontracté, complice, un peu frimeur. Phrases courtes, lâchées d'un coup, attaque nette sur chaque phrase, rythme rapide et percutant. Il insiste sur les chiffres comme s'il n'y croyait pas lui-même.

   Adapter la personne décrite et la dernière phrase au sujet de la vidéo (décrire une personne et sa façon de parler marche mieux qu'une liste de consignes techniques).
4. **Texte :** coller le texte de `public/voix/texte.txt` dans le bloc de texte.
5. Cliquer « Run » (« Exécuter ») et vérifier que le bouton devient « Stop » (« Arrêter ») : sinon, recliquer. Compter 30 à 40 s pour une minute de voix.
6. Mettre la lecture en pause, puis télécharger avec **le bouton de téléchargement du lecteur** (flèche vers le bas, à droite de la barre de lecture). Le fichier s'appelle « Generated Audio … .wav ».
7. Déposer le fichier dans `public/voix/` (Claude peut le renommer `prise-1-brute.wav`).

Si l'audio téléchargé dure moins d'une seconde, la génération a échoué : relancer, ou réessayer plus tard.

## 3. Contrôler le texte

```
python outils/transcrire.py public/voix/prise-1-brute.wav public/voix/prise-1-brute.mots.json
python outils/comparer.py public/voix/texte.txt public/voix/prise-1-brute.mots.json
```
Vérifier aussi la durée (`ffprobe`) : environ 3 mots par seconde. Une durée double veut dire que la voix a tout lu deux fois (il suffit de couper). Les écarts de forme sont normaux (« 38 000 » pour « trente-huit mille »). Un passage sauté, ajouté ou changé de sens : le signaler avec le moment exact, et refaire la voix.

## 4. Rythme « toc toc »

```
python outils/toc.py public/voix/prise-1-brute.wav public/voix/voix.wav
```
Chaque blanc de plus de 0,09 s est réduit à 0,09 s, avec un fondu de 8 ms (réglages en plus : `[garde_s] [seuil_db]`, par défaut `0.09 -38`). Exemple : 59,6 s deviennent 47,3 s.
Retranscrire `voix.wav` et relancer `comparer.py` pour vérifier qu'aucun mot n'a été mangé. Le `voix.mots.json` de cette version sert à caler les animations.

## 5. Livrer

Noter dans `CLAUDE.md` la voix utilisée, le style et la durée. L'écoute finale revient à la personne : Claude n'entend pas le son.
