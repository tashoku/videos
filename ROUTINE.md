# Routine hebdomadaire TikTok (tâche automatique du samedi)

Objectif : chaque samedi : (1) bilan des statistiques de la semaine, (2) recherche d'inspirations, (3) choix des 7 vidéos de la semaine
suivante, (4) voix générées sur ElevenLabs, (5) vidéos rendues, (6) vidéos programmées sur **Buffer** (une par jour, du dimanche au samedi). Tout passe par Buffer depuis le 1er décembre 2026.
L'utilisateur a demandé que tout soit automatique (aucune validation bloquante) **mais il veut rester dans la boucle** pour l'analyse
et les idées de vidéos : l'analyse et le choix des sujets sont un vrai travail de réflexion (pas un calcul mécanique), le résumé lui
explique les décisions et leurs raisons, et il garde la main jusqu'au dimanche 18 h (première publication) : s'il répond avec des changements,
on modifie ou supprime les publications programmées. Ses consignes permanentes et ses idées sont dans `consignes.md` : à lire en premier et à respecter.
Répondre en français, court.

Compte : Buffer, organisation `6b0f256c729b6a8a9edf773c`, chaîne TikTok **rexonaa18** (`channelId` `6b0f25e88541f09ecb0eea3c`, même compte que LeRatDesBois), fuseau Europe/Paris, `schedulingType: automatic` (jamais `notification`), `metadata.tiktok.isAiGenerated: true`. Plan gratuit : 10 publications programmées à la fois au maximum (un créneau se libère à la publication). Les publications déjà programmées avant le 1er décembre (jusqu'au 12 décembre) partent toutes seules et n'apparaissent dans Buffer qu'après leur publication : ne pas les reprogrammer. Voix : ElevenLabs **Roger**
(voice_id CwhRBWXzGAHq8TQ4Fs17), modèle `eleven_v4`. Les crédits ElevenLabs appartiennent à l'utilisateur (≈ 410 crédits par vidéo).

## 0. Préparation de la session
1. Dépôt : `mcp__claude-code-remote__add_repo` (owner `tashoku`, repo `videos`, access `push`), cloner comme indiqué, puis `register_repo_root`.
2. `bash engine/setup.sh` (installe les dépendances et télécharge le modèle de reconnaissance vocale depuis GitHub).
3. Charger les schémas des outils avec ToolSearch : Buffer (`get_account`, `list_channels`, `list_posts`, `create_post`, `edit_post`, `delete_post`, `get_aggregated_post_metrics`) et ElevenLabs (`creative_list_voices`,
   `creative_generate_speech`, `creative_get_generations`).
   **Si les outils Buffer sont introuvables dans cette session** (connecteur non rattaché à la tâche programmée), ne programme rien ailleurs : fais le bilan, les scripts, les voix et le rendu, pousse le lot, puis dis en tête du résumé que le connecteur Buffer doit être ajouté à la tâche (réglages de la tâche programmée), avec la liste des vidéos à programmer.
4. Crédits ElevenLabs : `mcp__ElevenLabs__account_get_usage` (via ToolSearch). Il faut environ 410 crédits par vidéo. S'il n'y en a pas assez pour 7 vidéos, produire seulement
   celles qui sont couvertes (les premières du lot) et dire dans le résumé que le solde est insuffisant, sans jamais payer ni recharger quoi que ce soit.
5. Test réseau : `curl -sI https://elevenlabsusercontent.com` ne doit pas répondre « 403 … agent proxy ». Si c'est le cas, l'environnement n'autorise pas
   le téléchargement des voix : le dire clairement dans le résumé final (réglage à faire : claude.ai/code → environnement → Accès réseau → Personnalisé
   → ajouter `elevenlabsusercontent.com`), envoyer les scripts écrits à l'étape 3, et s'arrêter sans rien programmer.
6. Date de référence : `mcp__claude_ai__current_time`. Le lot à produire va du **dimanche suivant** au samedi (dossier `lot_AAAA-MM-JJ`, JJ = le dimanche).
   S'il existe déjà un dossier pour ce dimanche (par exemple `lot_2026-12-06`, écrit à la main pour la première semaine), **ne pas écrire de nouveau lot cette semaine** :
   faire seulement l'étape 1 (bilan, écrit dans `bilan.md` de ce dossier), terminer les éventuelles étapes manquantes de ce lot (voix, rendu, programmation : voir « Reprise »),
   vérifier que ses 7 publications sont bien programmées (étape 5.6, lot déjà programmé avant la bascule), puis envoyer le résumé. Le premier lot produit entièrement par la routine est celui du dimanche 13 décembre 2026. **Attention :** le lot `lot_2026-12-06` a été décalé d'un jour (programmé du lundi 7 au dimanche 13 décembre) ; le 13 décembre porte donc déjà sa dernière vidéo à 20 h 30. Programmer quand même la première vidéo du nouveau lot le 13 à 18 h (deux vidéos ce jour-là), sauf instruction contraire de l'utilisateur.

## 1. Bilan de la semaine
- Lister les publications TikTok envoyées depuis 14 jours avec Buffer : `list_posts` (organisation `6b0f256c729b6a8a9edf773c`, `channelIds` [`6b0f25e88541f09ecb0eea3c`], `status` [`sent`], `includeMetrics: true`, tri `dueAt` décroissant). Buffer reprend aussi les vidéos publiées avant la bascule. Ne retenir que celles publiées il y a plus de 24 h.
- Métriques fournies par Buffer pour chaque vidéo : `views` (vues), `reactions` (j'aime), `comments`, `shares`, `reach` (portée), `averageTimeWatched` (durée moyenne de visionnage, en s), `totalTimeWatched`, `engagementRate`. Le **% regardé en entier n'existe pas** dans Buffer : le remplacer par `averageTimeWatched / durée de la vidéo` (laisser la colonne `pct_regarde_en_entier` vide et écrire le ratio dans `remarques`). Plan gratuit : historique des statistiques limité à 31 jours, donc toujours recopier les chiffres dans `stats/history.csv`.
- Ajouter une ligne par vidéo dans `stats/history.csv` (ne pas dupliquer une vidéo déjà présente : mettre à jour sa ligne). Les champs `sujet`, `hook`, `heure`
  viennent du `lot.py` de la vidéo.
- Analyser : par **sujet** (motivation / argent), par **type d'accroche** (`et-si`, `combien`, `reproche`, `question`, `question-chiffre`, `chiffre-choc`, `affirmation`, `dilemme`, `liste`), par **créneau** (18 h / 20 h 30),
  par **type de carte dominant**. Critère principal : temps moyen de visionnage rapporté à la durée, puis % vues en entier, puis taux de likes, puis vues.
  Avec 7 vidéos, ne conclure que sur des écarts nets (≥ 30 %) ; sinon écrire « pas de différence nette » et continuer le test. Tenir compte de l'historique entier du CSV.
- Écrire le bilan dans `lot_AAAA-MM-JJ/bilan.md` (10 lignes maximum : ce qui marche, ce qui ne marche pas, décisions pour la semaine suivante).

## 1 bis. Inspirations (recherche web)
- Lire `consignes.md` (idées et consignes de l'utilisateur) : ses idées passent avant toute autre.
- Faire 3 à 6 recherches web (`WebSearch`) : formats, accroches et sujets qui performent en ce moment sur TikTok francophone dans les niches motivation/discipline et
  argent/budget (animations de chiffres, « calcul qui fait réfléchir », mythes à casser, règles simples). Ne retenir que des idées dont le contenu est vérifiable ; ne jamais copier
  la vidéo, le texte ou la voix d'un autre créateur, seulement le principe (angle, structure, rythme).
- Noter dans `bilan.md` une section « Inspirations » : 3 à 5 idées, d'où elles viennent (source) et pourquoi elles pourraient marcher sur ce compte.

## 2. Choix et écriture des 7 vidéos (`lot_AAAA-MM-JJ/lot.py` + `plan.md`)
Objectif du compte (voir `consignes.md`) : une vidéo à 100 000 vues avant le 31/12/2026. Chaque semaine, dire dans `bilan.md` où l'on en est (meilleure vidéo, écart avec l'objectif) et ce qui change pour s'en rapprocher.
Règles de décision :
- Si une vidéo a fait plus de 3 fois la médiane des autres dans ses 48 premières heures, c'est un signal : consacrer 2 à 3 des 7 vidéos à la décliner (même accroche et même mécanique, autre chiffre ou autre angle ; « partie 2 »).
- Finir chaque script par une phrase qui relance la lecture (boucle avec l'accroche du début) : le but est de faire revoir la vidéo.
- 4 vidéos sur le sujet et le type d'accroche qui marchent le mieux, 2 variantes d'un test A/B (même sujet, accroche différente, ou même accroche, rythme différent), 1 vidéo exploratoire (sujet nouveau).
- Garder au moins 2 vidéos « argent » et 2 « motivation » tant que le bilan ne montre pas un écart net. Ne jamais reprendre un titre déjà présent dans `stats/history.csv`.
- Créneaux : mettre le meilleur créneau du bilan (par défaut 18 h ; 20 h 30 pour 2 vidéos de test), heure de publication dans le champ `when`.
- Le point faible constaté : le temps de visionnage moyen (≈ 7 s). Donc accroche dès l'image 1, phrases courtes, un changement visuel toutes les 2 à 3 s, pas de phrase d'introduction.

Format d'un script : voir `CARDS.md`. 11 à 12 phrases, 55 à 70 mots, nombres en toutes lettres dans le texte lu.

Règles de fond (obligatoires) :
- Contenu factuel : toute statistique ou étude citée doit être vérifiée par une recherche web (WebSearch) et mentionnée en `foot=` (« Étude UCL, 2009 »). Pas de chiffre inventé.
- Vidéos « argent » : calculs simples et pédagogiques uniquement, aucun produit financier, aucune promesse de rendement, aucun conseil d'investissement. Mention `foot=` à l'écran
  sur la carte finale (« Conseils généraux, pas un avis financier ») **et** dans la légende (« — Conseils généraux, pas un avis financier. »).
- Légende : une accroche + 4 à 5 hashtags, jamais de mention d'ElevenLabs. Pas de sujet politique, médical ou sensible.
- Écrire `plan.md` (tableau : n°, jour, heure, titre, légende ; puis les 7 scripts, une phrase par ligne).

Avant de continuer : générer un aperçu par vidéo (`python3 engine/gen.py lot_X/lot.py N --sheet /tmp/sN.png cards`) et **regarder les images** (Read) :
texte qui déborde du cadre, chevauchement, carte vide. Corriger le `lot.py` puis recommencer jusqu'à ce que tout soit lisible.

## 3. Voix ElevenLabs (une génération par vidéo)
- Texte envoyé : les phrases du script, **une ligne vide entre chaque phrase**, exactement comme dans `lot.py`. Voix Roger, `eleven_v4`, une seule prise
  (`generations_count` par défaut). **Ne jamais relancer un appel de génération** (cela coûte des crédits) ; ne pas attendre en boucle : appeler `creative_get_generations` une fois la génération terminée.
- Télécharger l'audio (`full_res_url`) avec `curl -sL -o /tmp/voix_N.mp3 "<url>"`, puis vérifier : `ffprobe` durée entre 15 et 32 s. Si la durée est hors limites ou si le téléchargement échoue,
  ne pas regénérer à l'aveugle : réécrire/raccourcir le script seulement si c'est le texte qui est en cause, et le signaler dans le résumé.
- Générer les 7 voix l'une après l'autre ; rendre chaque vidéo dès que sa voix est téléchargée.

## 4. Rendu
`python3 engine/gen.py lot_AAAA-MM-JJ/lot.py N /tmp/voix_N.mp3` → écrit `lot_AAAA-MM-JJ/N.mp4` (1080×1920, 30 i/s, environ 20 à 25 s, −14 LUFS). ≈ 1 min 30 par vidéo.
Contrôle : le script affiche « alignement : coût moyen X ». Un coût moyen > 0,6 signifie une voix mal alignée (phrase manquante ou répétée) : regarder 2 ou 3 images
de la vidéo (`ffmpeg -ss T -i N.mp4 -frames:v 1 f.png`, puis Read) et vérifier que les cartes correspondent à ce qui est dit ; sinon corriger le texte du `lot.py` et recommencer **sans** nouvelle voix.
Ne jamais modifier `engine/` sans nécessité ; si un défaut d'affichage nécessite un correctif de `cards.py`, le faire, le tester avec `--sheet` et le committer.

## 5. Mise en ligne et programmation
1. `git add lot_AAAA-MM-JJ stats && git commit && git push origin main` (message de commit terminé par les lignes d'attribution demandées par la session).
2. Attendre que `https://raw.githubusercontent.com/tashoku/videos/main/lot_AAAA-MM-JJ/N.mp4` réponde 200 (`curl -sI`).
3. Pour chaque vidéo : `create_post` (Buffer) avec `channelId` `6b0f25e88541f09ecb0eea3c`, `schedulingType: automatic`, `mode: customScheduled`, `dueAt` = heure `when` en Europe/Paris avec le décalage (+01:00 jusqu'au 28 mars 2027, +02:00 ensuite), `text` = `caption`, `assets` = [{`video`: {`url`: URL raw ci-dessus}}], `metadata.tiktok.isAiGenerated: true`. Avant de commencer, compter les publications déjà programmées (`list_posts`, `status` [`scheduled`]) : le plan gratuit accepte 10 publications programmées à la fois. S'il n'y a pas assez de place pour les 7, programmer celles qui rentrent dans l'ordre et écrire dans le résumé lesquelles restent à programmer (elles le seront quand des créneaux se libéreront). Ne jamais utiliser le mode rappel (`notification`) sans demande de l'utilisateur.
4. Vérifier avec `list_posts` (`status` [`scheduled`]) que les publications existent, aux bons horaires, avec la bonne légende. Ne pas créer de doublon : si une publication existe déjà à ce créneau avec la même légende, la laisser. Corriger avec `edit_post`, annuler avec `delete_post` seulement si l'utilisateur le demande.
5. Vérifier avec `list_channels` que la chaîne `rexonaa18` est connectée (`isDisconnected: false`). Sinon, le signaler en tête du résumé (l'utilisateur doit la reconnecter dans Buffer).
6. Exception pour le lot `lot_2026-12-06` : il a été programmé avant la bascule et part tout seul. Il n'apparaît dans Buffer (`status` [`sent`]) qu'une fois publié : vérifier seulement que les vidéos dont l'heure est passée figurent bien parmi les publications envoyées, sans rien reprogrammer.

## 6. Résumé final (message à l'utilisateur, 8 lignes max, en français)
Bilan en 2 phrases (ce qui marche / ne marche pas), les idées d'inspiration retenues et pourquoi, titres et horaires des 7 vidéos programmées, nombre de crédits ElevenLabs utilisés,
éventuels problèmes. Terminer par : « Tu peux changer n'importe quel sujet jusqu'à dimanche 18 h : dis-moi lequel. » Envoyer aussi
une notification (`PushNotification`, 1 ligne) si l'outil existe.

## Reprise après incident
Un incident ne doit jamais coûter deux fois des crédits : avant de générer une voix, vérifier dans `lot_AAAA-MM-JJ/` si `N.mp4` existe (alors ne rien refaire pour N), et regarder
`creative_get_generations` pour retrouver une génération déjà faite avec le même texte (la réutiliser plutôt que d'en lancer une nouvelle). Si une étape échoue définitivement, finir ce qui peut l'être,
et écrire dans le résumé exactement ce qui reste à faire.
