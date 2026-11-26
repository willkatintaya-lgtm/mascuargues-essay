# Journal des transcriptions

## 2026-11-26 — YouTube, corpus de départ GoldenBoy (6 vidéos)

Méthode : connecteur Supadata, `supadata_transcript`, mode `native` (sous-titres existants, pas de transcription IA), `lang=fr`, une requête par vidéo, en série.
Texte copié tel quel depuis la réponse de Supadata (aucune ressaisie). Titre et chaîne via noembed.com.

| Vidéo | Titre | Langue | Mots |
|---|---|---|---|
| USAYD4Vw28M | GOLDEN BOY Vs IXTRAT (non binaire) | fr (en dispo aussi) | 10 744 |
| ABjQuBl6G6I | GOLDENBOY VS 3 FEMINISTES | fr | 12 462 |
| MSIsuW03LDo | GOLDENBOY VS FEMINISTE | fr | 10 298 |
| ifQ-prHxmcA | Mascu VS Feministes | fr | 9 398 |
| w-KTr0vTuPU | LES DIFFÉRENCES HOMMES/FEMMES SELON LES WOKES… | fr | 14 822 |
| 3J4bWxtHxpY | Etre VIRIL c'est etre TOXIQUE ??? | fr | 8 998 |

Crédits : 6 requêtes natives, soit ~6 crédits attendus (non vérifiable depuis la session ; à confirmer sur le tableau de bord). Cumul session : ~7 (avec le test itAGglYggHQ).
Non vérifié : sous-titres manuels ou automatiques (erreurs typiques de l'auto-génération YouTube visibles) ; fidélité à la vidéo (comparaison par l'utilisateur).

### Contrôle de cohérence mots / durée (durées via `supadata_metadata`)

| Vidéo | Durée | Mots | Mots/min |
|---|---|---|---|
| USAYD4Vw28M | 44 min 04 s | 10744 | 244 |
| ABjQuBl6G6I | 48 min 47 s | 12462 | 255 |
| MSIsuW03LDo | 44 min 32 s | 10298 | 231 |
| ifQ-prHxmcA | 38 min 47 s | 9398 | 242 |
| w-KTr0vTuPU | 56 min 01 s | 14822 | 265 |
| 3J4bWxtHxpY | 36 min 07 s | 8998 | 249 |

Débit homogène (231 à 265 mots/min, écart d'environ ±7 %) : aucun texte tronqué en apparence. Débit élevé mais cohérent avec un montage serré (silences coupés), des voix qui se chevauchent et des hésitations transcrites.
Crédits : 6 requêtes metadata réussies (+2 refusées en 429 pour cause de requêtes parallèles, normalement non facturées). Cumul session estimé : ~13.
