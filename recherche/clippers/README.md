# Comptes de « clippers » — premier repérage (26/11/2026)

Objectif : trouver des comptes YouTube / TikTok / Instagram qui **repostent en volume** des extraits de
quatre influenceurs (Alex Hitchens, La Menace, Le Raptor / Raptor Dissident, Thaïs d'Escufon), pour
pouvoir ensuite les aspirer en masse via l'API (Supadata).

## Critères retenus (objectifs)

Un compte est retenu comme **clipper** si :

1. ce n'est **pas** un compte officiel de l'influenceur, ni un média, ni une chaîne de critique/réaction ;
2. il a publié **au moins ~20 vidéos** mettant en scène l'influenceur, mesuré par :
   - le nom de l'influenceur dans le **titre / la légende / les hashtags**, ou
   - un compte **dédié** (nom du compte = nom de l'influenceur + « clips », « shorts », etc.) dont
     l'échantillon de titres confirme le contenu ;
3. pour un compte dédié, l'influenceur représente **la majorité** du contenu.

⚠️ Le comptage par titre **sous-estime** les comptes dédiés : beaucoup ne remettent pas le nom de
l'influenceur dans chaque titre (ex. « Alex Hitchens Clips » : 409 vidéos, 22 seulement avec
« Hitchens » dans le titre, mais 100 % du contenu porte sur lui).

## Résultat — comptes clippers retenus

| Influenceur | Plateforme | Compte | Vidéos lues* | Avec le nom | Abonnés | Remarque |
|---|---|---|---|---|---|---|
| Alex Hitchens | YouTube | [Alex Hitchens Clips](https://www.youtube.com/channel/UCSyZv6apV22rYAteo8Av_5w) | 409 | 22 (dédié) | 66 k | **Le plus gros.** Statut à vérifier : peut-être géré par son équipe |
| Alex Hitchens | YouTube | [Alex Hitchens 2.0 react](https://www.youtube.com/channel/UCGrdc2XKyQZZpajOCQQZF1A) | 435 | 353 | 5,8 k | Reposte ses lives de réaction (politique, féminisme…) |
| Alex Hitchens | YouTube | [Savy Hitchens](https://www.youtube.com/channel/UCWrm-CSDuvAEXq-u2FkwQ9A) | 93 | 47 | 3,4 k | FR + EN |
| Alex Hitchens | YouTube | [Alex Hitchens Shorts](https://www.youtube.com/channel/UCQucHttA8yfrIK214O018oA) | 39 | 20 | 0,4 k | Petit, limite |
| Alex Hitchens | TikTok | [@alexhitchensclips](https://www.tiktok.com/@alexhitchensclips) | 44 | 43 | ? | Dédié |
| Alex Hitchens | TikTok | [@alexhitchens_clips](https://www.tiktok.com/@alexhitchens_clips) | 21 | 21 | ? | Dédié, petit |
| La Menace (+ Hitchens) | TikTok | [@lamenace.clips](https://www.tiktok.com/@lamenace.clips) | 200+ | 15 Menace / 35 Hitchens | ? | Clipper **multi-influenceurs** |
| La Menace | YouTube | [« Redouane Bougheraba »](https://www.youtube.com/channel/UCXF0nJP-TasI6fpoGaOGuAg) | 45 | 44 | 0,7 k | Nom trompeur : compte fan qui ne reposte que La Menace |
| La Menace | TikTok | [@lamenace.shorts](https://www.tiktok.com/@lamenace.shorts) | 14 | 9 | ? | Petit |
| Le Raptor | YouTube | [PluralismeClipping](https://www.youtube.com/channel/UCHVG8bDikeFolazzj_JsQfA) | 537 | 96 | 8 | Quasi 0 abonné mais **gros volume** (« LE RAPTOR : … ») |
| Le Raptor | TikTok | [@leraptor_clips](https://www.tiktok.com/@leraptor_clips) | 11 | 9 | ? | Extraits de podcast, petit |
| Thaïs d'Escufon | — | **aucun trouvé** | | | | voir limites |

\* Plafonds de lecture : 400 vidéos par onglet YouTube (vidéos + shorts), 200 par compte TikTok.

### Comptes officiels (pour mémoire, exclus)

- Alex Hitchens : [YouTube](https://www.youtube.com/channel/UC2aGFv3pcFCBHnoS6BxzLiA) (408 k), [Alex Hitchens Business](https://www.youtube.com/channel/UClVyMN6jS5GMyUwJQNFeQQA). Son TikTok principal a été banni en juin 2025.
- La Menace : [LA MENACE](https://www.youtube.com/channel/UCiO5VSN1t7pQl-CMGb2DMmA) (636 k, « chaîne officielle »), [La Menace](https://www.youtube.com/channel/UC0OYqr2dqI4kDhDN6dA1BPg) (268 k ; Insta/TikTok `@lamenace.yt`), « La Menace Games » (casino, hors sujet).
- Le Raptor : [Le Raptor](https://www.youtube.com/channel/UC_i-uMpN1lEyuoUGDq-dajQ) (684 k).
- Thaïs d'Escufon : [YouTube](https://www.youtube.com/channel/UCWS3mpxBmS9HXBcKymKfCRA) (279 k), TikTok `@thaisdescufon` (probablement le sien).

### Écartés (faux positifs notables)

Chaînes de critique/réaction (Zawa Prod, PaduTeam, Doomit…), médias (TPMP, HuffPost, LCP…), homonymes
(« Raptor » = pick-up Ford, Jurassic Park, NBA ; « La Menace » = DJ, rappeurs…).

## Méthode

- **YouTube** : 60 recherches (`yt-dlp ytsearch50`, nom + « clip », « shorts », « extrait », « live »…)
  → 3 250 résultats → 99 chaînes candidates (≥ 2 résultats citant l'influenceur) → listing complet de
  chaque chaîne (titres, abonnés, description) et comptage. Scripts : `scripts/discover.py`, `scripts/vet.py`.
- **TikTok** : la recherche et les pages hashtag de TikTok sont **bloquées** depuis le cloud. En revanche,
  on peut lire la liste des vidéos d'un compte **dont on connaît le nom**. J'ai donc testé ~65 noms
  plausibles (`<nom>clips`, `<nom>.clips`, `<nom>_clips`, `.shorts`, `.edit`…) puis compté les mentions
  dans les légendes. Script : `scripts/probe.sh`.
- **Instagram** : profils bloqués (429) ; les pages hashtag publiques ne montrent que ~4 posts sans
  connexion. Rien d'exploitable.

Données brutes dans `donnees/`.

## Limites — à garder en tête

1. **TikTok : on ne trouve que les noms qu'on devine.** Les comptes au nom libre (ex. « mindset_alpha_fr »)
   nous échappent. C'est le gros trou de ce repérage.
2. **Instagram : zéro.** Il faudra soit l'outil `metadata` de Supadata (coûte des crédits), soit que tu
   fournisses des comptes.
3. **Thaïs d'Escufon : aucun clipper** — ni YouTube, ni TikTok. Soit il y en a peu (elle publie beaucoup
   elle-même), soit ils sont sous des noms non devinables.
4. Les nombres d'abonnés TikTok n'ont pas été relevés.
