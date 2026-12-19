# Routine hebdomadaire TikTok (tâche automatique du samedi)

Objectif : chaque samedi : (1) bilan des statistiques de la semaine, (2) recherche d'inspirations, (3) choix des 7 vidéos de la semaine
suivante, (4) voix générées sur ElevenLabs, (5) vidéos rendues, (6) vidéos programmées sur **Buffer** (une par jour, du lundi au dimanche). Tout passe par Buffer depuis le 1er décembre 2026.
L'utilisateur a demandé que tout soit automatique (aucune validation bloquante) **mais il veut rester dans la boucle** pour l'analyse
et les idées de vidéos : l'analyse et le choix des sujets sont un vrai travail de réflexion (pas un calcul mécanique), le résumé lui
explique les décisions et leurs raisons, et il garde la main jusqu'au lundi 18 h (première publication du lot) : s'il répond avec des changements,
on modifie ou supprime les publications programmées. Ses consignes permanentes et ses idées sont dans `consignes.md` : à lire en premier et à respecter.
Répondre en français, court.

Compte : Buffer, organisation `6b0f256c729b6a8a9edf773c`, chaîne TikTok **rexonaa18** (`channelId` `6b0f25e88541f09ecb0eea3c`, même compte que LeRatDesBois), fuseau Europe/Paris, `schedulingType: automatic` (jamais `notification`), `metadata.tiktok.isAiGenerated: true` (« contenu généré par IA » toujours coché : TikTok exige le label pour la voix de synthèse ; l'utilisateur l'a confirmé le 11/12/2026). Plan gratuit : 10 publications programmées à la fois au maximum (un créneau se libère à la publication). Les publications déjà programmées avant le 1er décembre (jusqu'au 13 décembre) partent toutes seules et n'apparaissent dans Buffer qu'après leur publication : ne pas les reprogrammer. Voix : ElevenLabs **Roger**
(voice_id CwhRBWXzGAHq8TQ4Fs17), modèle `eleven_v4`. Les crédits ElevenLabs appartiennent à l'utilisateur (≈ 410 crédits par vidéo).

## 0. Préparation de la session
**0.0 Buffer d'abord (avant tout le reste, avant même de cloner le dépôt).** Charger les outils avec `ToolSearch` et la requête exacte
`select:mcp__Buffer__get_account,mcp__Buffer__list_channels,mcp__Buffer__list_posts,mcp__Buffer__create_post,mcp__Buffer__edit_post,mcp__Buffer__delete_post,mcp__Buffer__get_aggregated_post_metrics`,
puis faire tout de suite un appel de test : `list_channels` (organisation `6b0f256c729b6a8a9edf773c`) doit montrer `rexonaa18` avec `isDisconnected: false`.
Les identifiants (organisation, chaîne) sont déjà dans ce fichier : ne pas chercher avec `get_account`. Si `ToolSearch` ne trouve pas les outils : réessayer avec la requête `buffer`,
puis appeler `RefreshMcpTools` (serveur `Buffer` ; l'outil se charge avec `ToolSearch` si besoin) et recommencer le chargement. Si c'est encore introuvable, suivre le cas
« outils Buffer introuvables » de l'étape 0.3.
1. Dépôt : `mcp__claude-code-remote__add_repo` (owner `tashoku`, repo `videos`, access `push`), cloner comme indiqué, puis `register_repo_root`.
   Si l'outil `add_repo` est absent de la session, le dépôt est déjà cloné dans le dossier de travail (`/home/claude/videos`, accès GitHub limité à `tashoku/videos`) : continuer avec celui-ci.
2. `bash engine/setup.sh` (installe les dépendances et télécharge le modèle de reconnaissance vocale depuis GitHub).
3. Charger avec ToolSearch les schémas ElevenLabs (`creative_list_voices`, `creative_generate_speech`, `creative_get_generations`) ; Buffer est déjà chargé à l'étape 0.0.
   **Si les outils Buffer sont introuvables dans cette session** (connecteur non rattaché à la tâche programmée), ne programme rien ailleurs : fais le bilan, les scripts, les voix et le rendu, pousse le lot, puis dis en tête du résumé que le connecteur Buffer doit être ajouté à la tâche (réglages de la tâche programmée), avec la liste des vidéos à programmer.
4. Crédits ElevenLabs : `mcp__ElevenLabs__account_get_usage` (via ToolSearch). Il faut environ 410 crédits par vidéo. S'il n'y en a pas assez pour 7 vidéos, produire seulement
   celles qui sont couvertes (les premières du lot) et dire dans le résumé que le solde est insuffisant, sans jamais payer ni recharger quoi que ce soit.
5. Test réseau : `curl -sI https://elevenlabsusercontent.com` ne doit pas répondre « 403 … agent proxy ». Si c'est le cas, l'environnement n'autorise pas
   le téléchargement des voix : le dire clairement dans le résumé final (réglage à faire : claude.ai/code → environnement → Accès réseau → Personnalisé
   → ajouter `elevenlabsusercontent.com`), envoyer les scripts écrits à l'étape 3, et s'arrêter sans rien programmer.
6. Date de référence : `mcp__claude_ai__current_time`. Le lot à produire va du **lundi suivant** au dimanche (dossier `lot_AAAA-MM-JJ`, JJ = le lundi) : décision de l'utilisateur du 11 décembre 2026 (avant : dimanche → samedi).
   Le premier lot produit entièrement par la routine est `lot_2026-12-14` (lundi 14 → dimanche 20 décembre 2026) ; le dimanche 13 décembre ne porte que « La règle des 24 h » (20 h 30), dernière vidéo du lot précédent (`lot_2026-12-06`, programmée sur Metricool avant la bascule) : une seule vidéo ce jour-là.
   S'il existe déjà un dossier pour ce lundi, **ne pas écrire de nouveau lot cette semaine** :
   faire seulement l'étape 1 (bilan, écrit dans `bilan.md` de ce dossier), terminer les éventuelles étapes manquantes de ce lot (voix, rendu, programmation : voir « Reprise »),
   vérifier que ses 7 publications sont bien programmées (étape 5.4), puis envoyer le résumé.
7. **Musique de Dax J.** L'utilisateur veut le morceau « Speedball » de Dax J sous la voix sur toutes les vidéos. Seul un extrait de 38 s (du 2e drop) est utilisé, il est dans le Google Drive de l'utilisateur
   (jamais dans le dépôt, qui est public, et jamais lu dans la conversation) : `mcp__Google_Drive__search_files` (requête `title = 'dax_speedball_extrait.mp3' and trashed = false` ; id connu `1LYPMShGREgJKLmRd6BuLv7ELDAtCcj2e`),
   puis `mcp__Google_Drive__download_file_content` avec cet id : l'outil enregistre le mp3 dans un fichier et donne son chemin (« saved to … »). Ensuite `mkdir -p /tmp/dax && cp <chemin> /tmp/dax/extrait.mp3`
   et contrôle : `ffprobe` durée ≈ 38 s, taille 1 522 587 octets. S'il est introuvable, les vidéos gardent la musique synthétique : le dire dans le résumé, sans bloquer le reste.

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
- **Pour le lot d'exploration du 14 au 20 décembre (demande du 11/12/2026), la recherche web sert à choisir les 7 sujets ET les 7 heures :**
  1. Sujets : 4 à 6 recherches (`WebSearch`, mode standard) sur ce qui marche en ce moment sur TikTok francophone dans les niches motivation/discipline, argent/budget, productivité, habitudes, mindset, études/travail (thèmes de saison compris : fin d'année, bonnes résolutions, rentrée de janvier, primes et budget de fêtes). Retenir 7 sujets réellement différents les uns des autres, chacun avec une accroche chiffrée ou contradictoire dès la première seconde. Contenu factuel vérifié (voir étape 2).
  2. Heures : 2 à 3 recherches sur les meilleurs horaires de publication TikTok en France (semaine et week-end), puis croiser avec `mcp__Metricool_Social_Media_Management__getBestTimeToPostByNetwork` (réseau tiktok, blogId 8448287) si l'outil est disponible, et avec les heures déjà testées dans `stats/history.csv` (colonne `heure`) : ne pas reprendre une heure déjà testée plus de 2 fois. Noter dans `plan.md` la source de chaque heure choisie.
  3. Écrire dans `bilan.md`, section « Exploration 14-20 déc. » : le tableau jour / heure / sujet / pourquoi (source), pour que l'utilisateur voie ce qui est testé.

## 2. Choix et écriture des 7 vidéos (`lot_AAAA-MM-JJ/lot.py` + `plan.md`)
Objectif du compte (voir `consignes.md`) : une vidéo à 100 000 vues avant le 31/12/2026. Chaque semaine, dire dans `bilan.md` où l'on en est (meilleure vidéo, écart avec l'objectif) et ce qui change pour s'en rapprocher.
Règles de décision :
- **LOT D'EXPLORATION : lundi 14 → dimanche 20 décembre 2026 uniquement (demande de l'utilisateur du 11/12/2026).** Pour ce lot, les règles ci-dessous (4/2/1, « 2 argent + 2 motivation », créneaux 18 h / 20 h 30) sont suspendues. À la place :
  (a) **7 sujets tous différents** (par exemple motivation/discipline, argent/budget, temps/productivité, habitudes, confiance et mindset, études/travail, ambition/entrepreneuriat) dont **2 sujets clivants** (demande de l'utilisateur du 11/12/2026 : « la politique ou des sujets clivants peuvent marcher »). Un sujet clivant = un débat de société ou d'économie qui fait réagir et partager, présenté comme une QUESTION à deux camps, avec un fait vérifié (WebSearch, source en `foot=`) et une question finale pour les commentaires. Exemples : retraite à 64 ans ou plus tôt, SMIC et salaire minimum, faut-il quitter un CDI, les études servent-elles encore, travailler plus pour gagner plus, les riches paient-ils assez d'impôts, télétravail. Cadre obligatoire : aucun nom de parti, de candidat ou de personnalité politique, aucun appel à voter, aucune attaque contre un groupe de personnes, aucune rumeur ni chiffre non sourcé. Toujours exclus : médical, religion, sujets haineux ou violents ;
  (b) **7 heures de publication toutes différentes**, réparties sur la journée : 18 h une seule fois (vidéo témoin), les 6 autres parmi 07:30, 10:00, 12:00, 13:30, 15:00, 16:30, 20:00, 21:30 (10 h, 12 h et 18 h sont les plus forts d'après Metricool) ; mélanger jours de semaine et week-end, ne pas placer les sujets les plus forts aux mêmes heures ;
  (c) écrire l'heure et le sujet de chaque vidéo dans `plan.md` et dans `stats/history.csv` pour l'analyse. Au bilan suivant, comparer par heure et par sujet en disant clairement qu'avec une seule vidéo par heure on ne conclut rien de ferme : seulement des pistes à retester.
- Si une vidéo a fait plus de 3 fois la médiane des autres dans ses 48 premières heures, c'est un signal : consacrer 2 à 3 des 7 vidéos à la décliner (même accroche et même mécanique, autre chiffre ou autre angle ; « partie 2 »).
- Finir chaque script par une phrase qui relance la lecture (boucle avec l'accroche du début) : le but est de faire revoir la vidéo.
- 4 vidéos sur le sujet et le type d'accroche qui marchent le mieux, 2 variantes d'un test A/B (même sujet, accroche différente, ou même accroche, rythme différent), 1 vidéo exploratoire (sujet nouveau).
- Garder au moins 2 vidéos « argent » et 2 « motivation » tant que le bilan ne montre pas un écart net. Ne jamais reprendre un titre déjà présent dans `stats/history.csv`.
- Créneaux : mettre le meilleur créneau du bilan (par défaut 18 h ; 20 h 30 pour 2 vidéos de test), heure de publication dans le champ `when`.
- **Ton** (décision de l'utilisateur du 11/12/2026) : « coach énervé mais qui motive », version intermédiaire : ferme et intense, phrases courtes, impératif et « tu », conviction dans chaque phrase ; jamais d'insulte ni de moquerie envers le spectateur. Voir `consignes.md`, section « Ton de la voix ».
- Le point faible constaté : le temps de visionnage moyen (≈ 7 s). Donc accroche dès l'image 1, phrases courtes, un changement visuel toutes les 2 à 3 s, pas de phrase d'introduction.

Format d'un script : voir `CARDS.md`. 11 à 12 phrases, 55 à 70 mots, nombres en toutes lettres dans le texte lu.

Règles de fond (obligatoires) :
- Contenu factuel : toute statistique ou étude citée doit être vérifiée par une recherche web (WebSearch) et mentionnée en `foot=` (« Étude UCL, 2009 »). Pas de chiffre inventé.
- Vidéos « argent » : calculs simples et pédagogiques uniquement, aucun produit financier, aucune promesse de rendement, aucun conseil d'investissement. Mention `foot=` à l'écran
  sur la carte finale (« Conseils généraux, pas un avis financier ») **et** dans la légende (« — Conseils généraux, pas un avis financier. »).
- Légende : une accroche + 4 à 5 hashtags, jamais de mention d'ElevenLabs. Pas de sujet médical, religieux ou haineux. Sujet clivant autorisé uniquement dans le cadre fixé à l'étape 2 (lot d'exploration).
- Écrire `plan.md` (tableau : n°, jour, heure, titre, légende ; puis les 7 scripts, une phrase par ligne).

Avant de continuer : générer un aperçu par vidéo (`python3 engine/gen.py lot_X/lot.py N --sheet /tmp/sN.png cards`) et **regarder les images** (Read) :
texte qui déborde du cadre, chevauchement, carte vide. Corriger le `lot.py` puis recommencer jusqu'à ce que tout soit lisible.

## 3. Voix ElevenLabs (une génération par vidéo)
- Texte envoyé : les phrases du script, **mots identiques à `lot.py`**, **une ligne vide entre chaque phrase**, avec le style de voix décrit dans `consignes.md` (section « Ton de la voix » : `[firm]` au début, `[intense]` devant la phrase pivot, `[firm]` devant la dernière phrase, 1 à 3 mots en MAJUSCULES, jamais `[angry]` ni `[shouting]`). Les balises et les majuscules vont seulement dans le texte envoyé à ElevenLabs, jamais dans `lot.py` (l'alignement se fait sur les mots). Voix Roger, `eleven_v4`, une seule prise
  (`generations_count` par défaut). **Ne jamais relancer un appel de génération** (cela coûte des crédits) ; ne pas attendre en boucle : appeler `creative_get_generations` une fois la génération terminée.
- Télécharger l'audio (`full_res_url`) avec `curl -sL -o /tmp/voix_N.mp3 "<url>"`, puis vérifier : `ffprobe` durée entre 15 et 32 s. Si la durée est hors limites ou si le téléchargement échoue,
  ne pas regénérer à l'aveugle : réécrire/raccourcir le script seulement si c'est le texte qui est en cause, et le signaler dans le résumé.
- Générer les 7 voix l'une après l'autre ; rendre chaque vidéo dès que sa voix est téléchargée.

## 4. Rendu
`python3 engine/render_dax.py lot_AAAA-MM-JJ/lot.py N /tmp/voix_N.mp3` → écrit `lot_AAAA-MM-JJ/N.mp4` (1080×1920, 30 i/s, environ 20 à 25 s, ≈ −12 LUFS) avec la musique de Dax J (extrait de l'étape 0.7).
**Rendre les vidéos une par une, jamais en parallèle** : `gen.py` et `remix.py` écrivent tous deux dans `/tmp/_gen_voice.wav`, deux rendus simultanés se cassent mutuellement (« Format not recognised »). Compter environ 1 à 1,5 min par vidéo.
Le script rend d'abord la vidéo avec `engine/gen.py` (≈ 1 min 30), puis refait seulement le mixage audio avec l'extrait (≈ 10 s, l'image n'est pas re-rendue) et affiche « AVEC DAX » ou « SANS DAX ».
« SANS DAX » = la vidéo est gardée avec l'ancienne musique synthétique (extrait absent ou remix en échec) : le signaler dans le résumé. (`python3 engine/gen.py …` seul reste possible pour un rendu sans Dax.)
Si le script affiche « alignement impossible avec des silences de 0.20 s : on essaie plus court », c'est normal (voix intense, phrases serrées) : il réessaie seul avec des silences plus courts, sans nouvelle voix.
Contrôle : le script affiche « alignement : coût moyen X ». Un coût moyen > 0,6 signifie une voix mal alignée (phrase manquante ou répétée) : regarder 2 ou 3 images
de la vidéo (`ffmpeg -ss T -i N.mp4 -frames:v 1 f.png`, puis Read) et vérifier que les cartes correspondent à ce qui est dit ; sinon corriger le texte du `lot.py` et recommencer **sans** nouvelle voix.
Ne jamais modifier `engine/` sans nécessité ; si un défaut d'affichage nécessite un correctif de `cards.py`, le faire, le tester avec `--sheet` et le committer.

## 5. Mise en ligne et programmation
1. `git add lot_AAAA-MM-JJ stats && git commit && git push origin main` (message de commit terminé par les lignes d'attribution demandées par la session).
2. Attendre que `https://raw.githubusercontent.com/tashoku/videos/main/lot_AAAA-MM-JJ/N.mp4` réponde 200 (`curl -sI`).
3. Pour chaque vidéo : `create_post` (Buffer) avec `channelId` `6b0f25e88541f09ecb0eea3c`, `schedulingType: automatic`, `mode: customScheduled`, `dueAt` = heure `when` en Europe/Paris avec le décalage (+01:00 jusqu'au 28 mars 2027, +02:00 ensuite), `text` = `caption`, `assets` = [{`video`: {`url`: URL raw ci-dessus}}], `metadata.tiktok.isAiGenerated: true` (toujours coché). Avant de commencer, compter les publications déjà programmées (`list_posts`, `status` [`scheduled`]) : le plan gratuit accepte 10 publications programmées à la fois. S'il n'y a pas assez de place pour les 7, programmer celles qui rentrent dans l'ordre et écrire dans le résumé lesquelles restent à programmer (elles le seront quand des créneaux se libéreront). Ne jamais utiliser le mode rappel (`notification`) sans demande de l'utilisateur.
4. Vérifier avec `list_posts` (`status` [`scheduled`]) que les publications existent, aux bons horaires, avec la bonne légende. Ne pas créer de doublon : si une publication existe déjà à ce créneau avec la même légende, la laisser. Corriger avec `edit_post`, annuler avec `delete_post` seulement si l'utilisateur le demande.
5. Vérifier avec `list_channels` que la chaîne `rexonaa18` est connectée (`isDisconnected: false`). Sinon, le signaler en tête du résumé (l'utilisateur doit la reconnecter dans Buffer).
6. Exception pour le lot `lot_2026-12-06` : il a été programmé avant la bascule et part tout seul. Il n'apparaît dans Buffer (`status` [`sent`]) qu'une fois publié : vérifier seulement que les vidéos dont l'heure est passée figurent bien parmi les publications envoyées, sans rien reprogrammer.

## 6. Résumé final (message à l'utilisateur, 8 lignes max, en français)
Bilan en 2 phrases (ce qui marche / ne marche pas), les idées d'inspiration retenues et pourquoi, titres et horaires des 7 vidéos programmées, musique (Dax J ou, si « SANS DAX », musique synthétique), nombre de crédits ElevenLabs utilisés,
éventuels problèmes. Terminer par : « Tu peux changer n'importe quel sujet jusqu'à lundi 18 h : dis-moi lequel. » Envoyer aussi
une notification (`PushNotification`, 1 ligne) si l'outil existe.

## Reprise après incident
Un incident ne doit jamais coûter deux fois des crédits : avant de générer une voix, vérifier dans `lot_AAAA-MM-JJ/` si `N.mp4` existe (alors ne rien refaire pour N), et regarder
`creative_get_generations` pour retrouver une génération déjà faite avec le même texte (la réutiliser plutôt que d'en lancer une nouvelle). Si une étape échoue définitivement, finir ce qui peut l'être,
et écrire dans le résumé exactement ce qui reste à faire.
