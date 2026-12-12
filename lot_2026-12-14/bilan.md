# Bilan du samedi 12 décembre 2026 (lot du 14 au 20 décembre)

## Bilan
1. Objectif 100 000 vues : record 1 614 (« Les 168 heures », 10/12), il manque ×62 en 19 jours.
2. Marche : « Les 168 heures » fait 2,4 fois la médiane (670 vues, 13 vidéos), sous le seuil de 3 fois. « 35 heures » garde la meilleure rétention (41 %).
3. Ne marche pas : « Les abonnements » (329 vues, rétention 15 %, 2 likes). Le format de 21 s n'a pas encore fait monter la rétention.
4. Engagement : 3,6 likes pour 100 vues (« Tu repousses » 7,3, « Café » 6,7) ; 6 partages et 5 commentaires au total ; abonnés 62 → 69 (29/11 → 10/12).
5. Argent / motivation : pas de différence nette (médiane 565 / 705 vues, rétention 21 % / 23 %).
6. 18 h / 20 h 30 : pas de différence nette (655 / 685 vues, rétention 21 % / 23 %).
7. Levier d'engagement à tester : question à deux camps à la fin (vidéos 4 et 5), « Envoie ça à… » en légende (2 et 3).
8. Décision : lot d'exploration, 7 sujets et 7 heures. Au prochain bilan, comparer aussi commentaires, partages et abonnés.
9. Données : « Lundi » absente de Buffer (chiffres Metricool) ; portée de « Les 168 heures » (232 pour 1 614 vues) incohérente ; « Paye-toi en premier » a moins de 24 h.
10. Crédits ElevenLabs : 1 510 utilisés pour ce lot, 30 351 restants sur la période.

## Inspirations
- **Poser une question, demander une réponse** : Metricool annonce +26 % de commentaires avec une question et −60 % d'engagement quand on demande des likes. Appliqué aux vidéos 4, 5 et 7. ([Metricool, tendances TikTok](https://metricool.com/fr/tendances-tiktok/))
- **Noël en heures de travail** : budget moyen 581 € (sondage CSA pour Cofidis, octobre 2026). Sujet de saison, calcul simple. ([La finance pour tous](https://www.lafinancepourtous.com/2026/12/10/depenses-de-noel-2026-un-budget-en-legere-hausse/))
- **SMIC +24 € net au 1er décembre** : actualité récente, deux camps naturels. ([Service-public](https://www.service-public.gouv.fr/particuliers/actualites/A15811))
- **Progresser avant la fin de l'année** (« The Great Lock In ») : piste pour le lot suivant, « les derniers jours de 2026 ». Aucun chiffre français à l'appui. ([Blog du Modérateur](https://www.blogdumoderateur.com/authenticite-curiosite-emotion-tiktok-strategies-2026/))

## Exploration 14-20 déc.
| Jour | Heure | Sujet | Vidéo | Heure choisie d'après | Pourquoi le sujet |
|---|---|---|---|---|---|
| Lun 14 | 18:00 (témoin) | argent / budget | Noël en heures de travail | Metricool : pic de semaine ; comparable aux vidéos passées | saison des achats ([La finance pour tous](https://www.lafinancepourtous.com/2026/12/10/depenses-de-noel-2026-un-budget-en-legere-hausse/)) |
| Mar 15 | 12:00 | temps / productivité | Les 23 minutes | Metricool : 12 h fort en semaine | chiffre contre-intuitif ([Gallup](https://news.gallup.com/businessjournal/23146/too-many-interruptions-work.aspx)) |
| Mer 16 | 07:30 | confiance / mindset | Personne ne te regarde | [Swello](https://swello.com/fr/blog/quand-poster-sur-tiktok-2025/) : avant 10 h | expérience qui casse une peur ([Deseret News](https://www.deseret.com/1996/8/12/19259726/good-news-about-bad-hair-days-other-people-often-don-t-notice/)) |
| Jeu 17 | 21:30 | **clivant** : salaire | SMIC : 24 € de plus | [Buffer](https://buffer.com/fr/resources/meilleure-heure-pour-publier-sur-tiktok) (jeudi soir) et Swello (après 19 h) | hausse du 1er décembre ([Service-public](https://www.service-public.gouv.fr/particuliers/actualites/A15811)) |
| Ven 18 | 15:00 | **clivant** : études | Les études, ça sert encore ? | Swello : vendredi 13 h-16 h | débat à deux camps, chiffres [Insee](https://www.insee.fr/fr/statistiques/8305516) |
| Sam 19 | 16:30 | ambition / entreprise | Trop tard pour te lancer ? | Buffer : samedi 16 h-17 h | idée reçue sur l'âge ([NBER](https://www.nber.org/papers/w24489), États-Unis) |
| Dim 20 | 10:00 | motivation / discipline | Les résolutions | Metricool (10 h le week-end), Buffer (dimanche matin) | avant janvier ([APA](https://www.apa.org/monitor/jan04/solutions)) |

À savoir : une seule vidéo par heure, et heure et sujet changent en même temps. On aura des pistes à retester, pas des conclusions. Les études d'horaires (Buffer, Swello) sont des moyennes générales, pas celles de ce compte. 20 h 30 n'est pas reprise (déjà testée 4 fois).

## Vérification du lot (12/12)
- 7 publications programmées sur Buffer (lun 18:00, mar 12:00, mer 07:30, jeu 21:30, ven 15:00, sam 16:30, dim 10:00), bonnes légendes, label IA coché, chaîne rexonaa18 connectée.
- 7 vidéos rendues « AVEC DAX » (21 à 24 s). Images contrôlées ; son non écouté.
- `upload_asset` refusé par le connecteur Buffer (autorisation manquante). Vidéos attachées avec l'URL raw dans `create_post` (méthode de l'étape 5.3) : ne pas déplacer ces fichiers avant le 20/12.
- Lot précédent : « Paye-toi en premier » publiée ; « Les 66 jours » (12/12, 18 h) et « La règle des 24 h » (13/12, 18 h) en attente sur Metricool. Rien modifié.
