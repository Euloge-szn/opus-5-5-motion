---
name: ia-realiste
description: Écrire des prompts de vidéos IA réalistes (Google Flow, Veo, Kling, Sora ou tout autre outil) où le personnage paraît vraiment humain, grâce à une micro-action naturelle toutes les 2 secondes environ (toucher sa tête, arranger sa tenue, se réinstaller sur sa chaise…). À utiliser dès que l'utilisateur demande une vidéo IA réaliste, un clip parlé, un personnage face caméra, un plan Flow ou une « vidéo qui ne fait pas IA ».
---

# IA réaliste

Le plus gros défaut d'une vidéo IA, c'est un personnage **trop immobile** : il parle, il garde la même posture, il ne fait rien de ses mains. Un vrai humain bouge sans arrêt, sans y penser.

**Règle de base : une nouvelle micro-action toutes les 2 secondes environ.** Le personnage fait toujours quelque chose de petit et de naturel, en plus de parler.


## 1. Découper le plan en tranches de 2 s

Un plan de 8 s, c'est 4 tranches ; un plan de 10 s, 5 tranches. Pour chaque tranche, on écrit :
- **ce qu'il dit** (le morceau de phrase) ;
- **ce qu'il fait** (une seule micro-action).

Mettre deux actions dans la même tranche ou laisser une tranche vide (immobile) donne un rendu artificiel.

## 2. Banque de micro-actions

Choisir des actions **différentes** dans chaque plan, et ne jamais répéter la même deux fois de suite.

| Famille | Exemples |
|---|---|
| Tête et visage | se gratte la tempe, passe la main dans ses cheveux, se touche le menton, se frotte le nez, incline la tête, hausse un sourcil |
| Tenue | remonte sa manche, ajuste son col, tire sur le bas de son t-shirt, remet sa veste en place |
| Posture | se redresse, se penche vers la caméra, se recule contre le dossier, se soulève légèrement et se rassoit mieux, croise puis décroise les bras |
| Mains | compte sur ses doigts, montre quelque chose hors champ, joint les mains, frotte ses paumes, pose la main sur son cœur |
| Regard | regarde en l'air en cherchant ses mots, jette un œil sur le côté, revient à la caméra, cligne naturellement |
| Objets | prend son téléphone, boit une gorgée, pose sa tasse, déplace un objet sur la table |
| Réactions | petit sourire, rire bref, hochement de tête, souffle avant une phrase importante |

## 3. Règles pour que ça reste naturel

- **Petit et lent** : des gestes discrets, à vitesse normale. Pas de grands mouvements de théâtre.
- **Lié à la parole** : le geste accompagne le sens (compter sur ses doigts quand il énumère, main sur le cœur quand il est sincère, se pencher sur la phrase importante).
- **Visage toujours visible** : aucun geste ne cache la bouche plus d'une demi-seconde, sinon la synchronisation labiale se voit.
- **Imperfections** : un regard qui part, une hésitation, une respiration avant de parler. Un humain n'est jamais parfait.
- **Décor et lumière fixes** : caméra stable (comme posée sur un trépied ou tenue à la main avec un très léger tremblement), lumière naturelle, rien qui change dans le décor.
- **Mains** : préférer des gestes simples (les IA ratent encore les doigts dans les gestes compliqués). Vérifier les mains sur chaque clip.

## 4. Modèle de prompt

À adapter à l'outil. Dans Google Flow, ajouter le personnage par « + » (Caractères) et garder le même décor d'un plan à l'autre.

```
Vidéo réaliste, filmée au smartphone, format 9:16, [durée] s.
[Personnage : âge, apparence, tenue], assis [lieu précis], face caméra, lumière naturelle douce, caméra fixe avec un très léger tremblement de main.
Il parle en français, ton naturel et détendu : "[texte exact]"

Gestes naturels, un toutes les 2 secondes, discrets et à vitesse normale :
0-2 s : [micro-action 1] pendant "[mots]"
2-4 s : [micro-action 2] pendant "[mots]"
4-6 s : [micro-action 3] pendant "[mots]"
6-8 s : [micro-action 4] pendant "[mots]"

Le visage reste visible, regard surtout vers la caméra avec de petits regards de côté, respiration et clignements naturels.
Aucun texte à l'écran, aucun sous-titre, aucune musique.
```

### Exemple (8 s)

```
Vidéo réaliste, filmée au smartphone, format 9:16, 8 s.
Homme de 28 ans, peau noire, cheveux courts, pull vert, assis à un bureau en bois dans une pièce claire, face caméra, lumière naturelle de fenêtre, caméra fixe avec un très léger tremblement de main.
Il parle en français, ton naturel et détendu : "Tu sais pourquoi ta page ne décolle pas ? C'est pas ton produit. C'est ta vidéo."

Gestes naturels, un toutes les 2 secondes, discrets et à vitesse normale :
0-2 s : se gratte légèrement la tempe pendant "Tu sais pourquoi"
2-4 s : se penche un peu vers la caméra pendant "ta page ne décolle pas ?"
4-6 s : secoue la tête avec un petit sourire pendant "C'est pas ton produit."
6-8 s : se redresse et ajuste le col de son pull pendant "C'est ta vidéo."

Le visage reste visible, regard surtout vers la caméra avec de petits regards de côté, respiration et clignements naturels.
Aucun texte à l'écran, aucun sous-titre, aucune musique.
```

## 5. Contrôle de chaque clip

Regarder le clip **image par image** sur les passages de gestes, puis à vitesse normale :
- [ ] une action nouvelle environ toutes les 2 s, aucune tranche figée ;
- [ ] mains correctes (5 doigts, pas de doigts fondus) ;
- [ ] la bouche suit les mots, même pendant les gestes ;
- [ ] le texte dit est exactement le texte demandé (transcrire avec `python outils/transcrire.py clip.mp4 clip.mots.json` : Flow invente parfois une phrase à la fin, il faut la couper) ;
- [ ] décor, tenue et lumière identiques d'un plan à l'autre.

Un clip raté sur un seul point se régénère (dans Flow : « Invite à la réutilisation », on ne change que la tranche ratée).

## 6. À noter

Sur Facebook et Instagram, Meta peut ajouter lui-même une mention « Infos IA » aux contenus générés. Ne pas utiliser le visage ou la voix d'une vraie personne sans son accord.
