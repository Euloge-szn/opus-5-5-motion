---
name: bonnes-pratiques-video
description: Les règles qui font passer une vidéo animée de « correcte » à « pro » (méthode par étapes, précision, techniques des vidéos virales, boucle d'auto-critique, pièges à éviter). À utiliser au début de chaque nouvelle vidéo, pub, motion design ou montage, et à chaque fois qu'on améliore une version.
---

# Bonnes pratiques : des vidéos de qualité « pro » avec Claude

Synthèse des vidéos virales faites avec Claude et des guides publiés (sources en bas).

## 1. Le secret n°1 : travailler par étapes, jamais en une seule demande

1. **Brief** : le public, le message unique, la durée, le format (9:16 pour TikTok et Reels, 1:1, 16:9), la plateforme.
2. **Direction artistique** : les couleurs, les polices, la texture, le style, et **ce qu'il faut éviter**.
3. **Plan séquence** : un « temps fort » toutes les 2 à 4 s, avec la durée et le texte exact de chaque plan. Le faire valider **avant** d'animer : corriger un plan va bien plus vite que corriger une vidéo.
4. **Images fixes** : une image par plan, pour valider le visuel avant le mouvement.
5. **Première version animée** : on vérifie le rythme global.
6. **Finition et auto-critique** : voir la section 4.

## 2. Être précis : tout ce qui n'est pas dit, Claude le décide seul

- Donner **les secondes, le format et les tailles**. Exemple : « 15 s, 1080 × 1920, 30 images par seconde ».
- **Nommer la police.**
- Dire **ce qui reste à l'écran** et ce qui disparaît.
- Utiliser **le texte exact** donné par la personne, et ne rien inventer : demander si une information manque.
- Avec **une référence** (capture d'une vidéo qu'on aime), dire ce qu'on copie (couleurs, rythme, typographie) et ce qu'on ne copie pas (le contenu).

## 3. Les techniques qui font « pro »

- **Une accroche forte dans les 2 premières secondes.**
- **Du nouveau toutes les 2 à 4 secondes**, sans temps mort.
- **Un mouvement physique** : rebonds amortis (spring), entrées rapides qui ralentissent (ease-out). Jamais de glissement linéaire.
- **Des transitions par transformation** : chaque scène naît de la précédente, sans fondu ni coupe sèche.
- **Pensé pour être lu sans le son** : chaque idée est écrite à l'écran, car les gens font défiler en muet.
- **Les animations calées sur la voix** (temps des mots du `.mots.json`) ou sur les temps de la musique.
- **Un effet sonore par événement** (whoosh, pop, clic) pour la finition.
- **Découper les visuels** : ne pas poser une capture d'écran brute, la décomposer en éléments et icônes qu'on anime un par un.
- **Une liste d'interdits** : pas d'emojis, pas de fondus enchaînés, pas de look « modèle tout fait », pas de texte dans les coins, pas de titre centré sur un dégradé.
- **Un personnage à l'écran dès la première seconde** quand la vidéo en a un, et un début sans décoration inutile.
- **Une fin sur un appel à l'action clair.**

## 4. La boucle d'auto-critique (ce qui fait passer de « correct » à « pro »)

1. Faire des images de contrôle de 3 à 5 moments clés de la vidéo (`npx remotion still`).
2. Les évaluer comme un directeur artistique exigeant : note sur 10 pour l'accroche, la lisibilité sur téléphone, la qualité du mouvement, la variété et la fidélité à la marque.
3. Donner les 3 plus gros problèmes, puis les corriger.
4. Recommencer jusqu'à une note de 8 sur 10 ou plus.

## 5. Éviter le piège du « déjà-vu »

Le prompt viral en une phrase (« fais une vidéo de motion design dynamique de 15 secondes… ») a été copié par des milliers de personnes, et toutes ces vidéos se ressemblent. **Ce qui distingue une vidéo, ce sont les détails propres au produit, à la marque et à l'histoire.** Toujours partir du vrai produit, des vrais chiffres et du vrai public de la personne.

## 6. Le modèle de demande en balises

Quand la personne décrit une vidéo, ranger sa demande dans cette structure (et demander ce qui manque) :

```
<objectif> Pub de 15 s pour [produit], public : [cible], format 9:16 </objectif>
<contenu> Textes exacts, plan par plan. N'invente rien. </contenu>
<style> Couleurs [..], police [..], référence jointe : copier le rythme et les couleurs </style>
<structure> 0-2 s accroche / 2-10 s 3 bénéfices / 10-15 s appel à l'action </structure>
<interdits> pas d'emojis, pas de fondus, pas de texte dans les coins </interdits>
<méthode> Montre d'abord le plan séquence et les images fixes, attends ma validation </méthode>
```

## Sources

- https://motion-graphics.org/ (vidéos virales et leurs prompts)
- https://growwithaiguide.substack.com/p/claude-makes-the-best-motion-graphics
- https://www.wireflow.ai/blog/claude-motion-graphics
- https://charliehills.substack.com/p/claude-motion-graphics
