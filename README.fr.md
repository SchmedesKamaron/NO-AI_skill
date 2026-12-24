# NO-AI_skill

[中文](README.md) | [English](README.en.md) | [Français](README.fr.md)

[![Agent Skill](https://img.shields.io/badge/Agent%20Skill-Compatible-2563eb)](no-ai-skill/SKILL.md)

[![Version](https://img.shields.io/badge/Version-1.1.1-2563eb)](changelog/v1.1.1.md)

[![Documentation](https://img.shields.io/badge/Docs-中文%20%7C%20English%20%7C%20Français-64748b)](README.md)

[![Tests](https://img.shields.io/badge/Tests-9%20passing-16a34a)](no-ai-skill/tests)

[![License](https://img.shields.io/badge/License-MITNC--1.0-red.svg)](LICENSE)

> La version chinoise fait foi. En cas de différence avec une traduction, la version chinoise prévaut.

Transformez un premier jet produit par l’IA en un texte clair, naturel et responsable. Préservez les faits et les conditions, ainsi que la voix de l’auteur.

`no-ai-skill` est un Agent Skill installable pour la rédaction en chinois et en anglais.
Il réunit trois capacités dans un même flux de travail :

- Contraintes rédactionnelles : réduire le remplissage, les faux contrastes et les énumérations.
- Diagnostic approfondi : utiliser 22 caractéristiques de dbs-ai-check pour expliquer les problèmes.
- Édition sécurisée : préserver les nombres, les versions, le code, les citations et la certitude.

Il ne détermine pas l’identité de l’auteur, ne produit pas de « score d’IA » et ne garantit
pas le passage d’un détecteur. L’objectif est un texte plus précis et plus lisible, qui conserve
la voix de l’auteur.

## Installation rapide

```bash
npx skills add SchmedesKamaron/NO-AI_skill --skill no-ai-skill
```

Vous pouvez également copier `no-ai-skill/` dans le répertoire de compétences utilisé par
un outil compatible avec les Agent Skills.

Une fois installé, formulez votre demande directement. Aucune configuration supplémentaire
n’est nécessaire.

## Cas d’usage

| Cas d’usage | Objectif habituel |
|---|---|
| Articles et publications WeChat | Supprimer les ouvertures stéréotypées et les conclusions vagues |
| Documentation technique et README | Préserver commandes, paramètres et versions ; supprimer le jargon |
| Rapports hebdomadaires et projets | Distinguer progrès, prévisions et résultats sans inventer de données |
| Issues et réponses de discussion | Supprimer les politesses ; préserver conditions et engagements |
| Entretiens et communiqués | Préserver les locuteurs, les citations, les sources et l’attribution |
| Textes en anglais | Supprimer le remplissage, le ton promotionnel et les transitions mécaniques |

## Six modes de travail

| Mode | Quand l’utiliser | Résultat fourni |
|---|---|---|
| Diagnostic approfondi | « Vérifie les traces d’IA » | Passages, caractéristiques, gravité et pistes de révision |
| Révision guidée par l’intention | « Je veux modifier ce passage » | Une question ouverte à la fois |
| Révision directe | « Enlève le style IA » | Modifications minimales, version utilisable par défaut |
| Liste de révisions | « Liste les modifications » | Liste détaillée, hypothèses regroupées séparément |
| Rédaction à partir de notes | « Transforme ces points en… » | Texte fondé sur les notes, avec `[À compléter : élément]` |
| Relecture de fichier | « Vérifie ce fichier, ne le modifie pas » | Problèmes et suggestions ; aucune modification |

En cas de demande ambiguë, la révision prudente est appliquée par défaut. Une question n’est
posée que si l’intention influence réellement la révision et ne peut pas être déduite du contexte.

## Exemples d’utilisation

### 1. Diagnostiquer sans réécrire

```text
Vérifie ce brouillon avec les 22 caractéristiques de dbs. Donne d’abord le rapport de diagnostic, sans le modifier.
```

Le résultat identifie les passages, les caractéristiques et les niveaux de gravité dans l’ordre
du texte. Si aucun problème évident n’est relevé, il le indique au lieu d’inventer des constats.

### 2. Confirmer l’intention avant de réviser

```text
Je veux modifier le point 2 du rapport. Demande-moi d’abord pourquoi je l’ai écrit ainsi.
```

Le Skill pose une question à la fois et attend la réponse avant de proposer une piste de révision.
Il ne fournit de modification concrète qu’après une demande explicite telle que
« modifie-le pour moi ».

### 3. Supprimer directement les formules convenues

```text
Rends ce passage plus naturel. Conserve les nombres, les conditions et la conclusion, sans le développer.
```

### 4. Produire une liste de révisions réversibles

```text
Liste les révisions et regroupe les hypothèses séparément. Ne modifie ni le code, ni les liens, ni les citations.
```

### 5. Rédiger à partir des points clés

```text
Transforme ces trois mises à jour en note de version. Indique les données manquantes comme éléments à compléter.
```

## Principes fondamentaux

### Préserver l’information avant le style

Tranchez les conflits dans l’ordre suivant :

1. **Faits et sens** : préserver les faits, nombres, citations, sources, responsabilités,
   conditions, négations, périmètres, dates et états d’avancement.
2. **Autorisation et périmètre** : ne pas modifier les fichiers lors d’une simple relecture.
3. **Voix de l’auteur et genre** : préserver l’attitude, l’humour, l’ironie et le genre.
4. **Économie d’expression** : ne traiter que les problèmes qui gênent réellement la lecture.

### Les régularités ne sont pas des listes noires

Un mot isolé, un signe de ponctuation, une liste de trois éléments ou un tiret ne suffit jamais
à justifier une modification. Évaluez chaque correspondance dans son contexte : est-elle vague,
répétitive, ambiguë, mécanique ou inadaptée au genre ?

### Ne pas fabriquer d’« authenticité »

N’ajoutez ni expériences, ni émotions, ni personnes, ni données, ni mécanismes, ni conclusions
absents du texte original. Si les éléments sont insuffisants, restez général ou indiquez ce
qu’il faut compléter. N’utilisez pas de détails inventés pour donner un aspect plus humain au texte.

## Contenus protégés

Sauf demande explicite de modification, les éléments suivants restent inchangés :

- Blocs de code, code en ligne, commandes, chemins, URL, cibles de liens et métadonnées YAML.
- Nombres, unités, versions, paramètres, définitions d’indicateurs, dates et états d’avancement.
- Citations, références, spécifications, textes d’interface et formulations analysées.
- Concepts, rôles et noms de méthodes définis par l’auteur.
- Conditions d’applicabilité, avertissements, responsabilités, engagements et négations.
- Texte hors de la zone indiquée, y compris titres, ancres et ordre des listes.

## Script de vérification déterministe

```bash
python no-ai-skill/scripts/audit_text.py article.md
python no-ai-skill/scripts/audit_text.py article.md --format json
```

Le script ignore les blocs de code, le code en ligne et les URL. Il signale des indices d’édition
sans modifier les fichiers ni déterminer l’identité de l’auteur.

La vérification par script est un outil d’appui. L’Agent effectue le diagnostic selon les
22 caractéristiques, préserve le sens et évalue la voix de l’auteur en contexte. Chaque résultat
doit être revu par un humain.

Les trois README (chinois, anglais, français) sont maintenus en parallèle. Un script de vérification
de structure garantit que leurs niveaux de titre, tableaux et blocs de code ne divergent pas :

```bash
python no-ai-skill/scripts/check_readmes.py
```

## Structure du projet

```text
no-ai-skill/
├── SKILL.md                    # Règles fondamentales, modes et flux de livraison
├── references/
│   ├── patterns.md             # 15 régularités d’expression et limites de préservation
│   ├── diagnosis.md            # Méthode de diagnostic générale
│   ├── dbs-features.md         # 22 caractéristiques dbs et guidage par l’intention
│   ├── revision.md             # Listes de révisions et sécurité des fichiers
│   └── examples.md             # Exemples avant/après
├── scripts/
│   ├── audit_text.py           # Audit déterministe du texte
│   └── check_readmes.py        # Vérification de la structure des trois README
└── tests/
    ├── test_audit_text.py
    └── test_check_readmes.py
```

## Développement et vérification

```bash
python -m unittest discover -s no-ai-skill/tests -v
python no-ai-skill/scripts/audit_text.py README.md
python no-ai-skill/scripts/audit_text.py README.en.md
python no-ai-skill/scripts/audit_text.py README.fr.md
```

Consultez le [journal des modifications](changelog/README.md) pour l’historique des versions.

## Questions fréquentes

### Le Skill détermine-t-il si un article a été écrit par l’IA ?

Non. Il repère des problèmes d’expression sans déduire l’identité de l’auteur ni produire
de « score d’IA ».

### Permet-il de passer un détecteur d’IA ?

Aucune garantie n’est possible. Les détecteurs varient en précision et en critères.
Ce Skill ne vise pas à contourner la détection.

### Faut-il que les 22 caractéristiques soient toutes présentes ?

Non. Les caractéristiques sont des indices de diagnostic, pas une grille de notation.
En l’absence de problème évident, le résultat correct est « Aucun problème évident relevé ».

### Le Skill modifie-t-il le code ou les paramètres techniques ?

Pas par défaut. Le code, les commandes, les chemins, les versions, les paramètres, les URL
et les données structurées sont protégés. Ils ne sont traités que sur demande explicite.

### Peut-on redistribuer le projet ?

Oui. Le contenu original et les adaptations utilisent MITNC-1.0, qui autorise l’utilisation,
la modification, la redistribution et la vente, mais exclut Anthropic, PBC et les parties
définies dans ses conditions. Toute redistribution doit conserver `LICENSE`,
`THIRD_PARTY_NOTICES.md` et les mentions MIT des projets sources. Le contenu de dbs-ai-check
est inclus sous une autorisation écrite distincte. Toute redistribution doit préserver
l’attribution à dontbesilent, la source et la mention de l’autorisation.

## Sources et licences

Le contenu original et les adaptations utilisent la [MIT + NO CLAUDE License (MITNC-1.0)](LICENSE).
Elle autorise l’usage commercial, mais exclut Anthropic, PBC et les parties définies dans ses
conditions. Il s’agit d’une licence à code source disponible, et non d’une licence open source
approuvée par l’OSI.

Ce Skill synthétise les projets suivants :

- [hardikpandya/stop-slop](https://github.com/hardikpandya/stop-slop), MIT
- [op7418/Humanizer-zh](https://github.com/op7418/Humanizer-zh), MIT
- [MrGeDiao/shuorenhua](https://github.com/MrGeDiao/shuorenhua), MIT
- [dontbesilent2025/dbskill](https://github.com/dontbesilent2025/dbskill), contenu de dbs-ai-check

Le propriétaire du dépôt a obtenu de dontbesilent une autorisation écrite de publier et de
redistribuer le contenu de dbs-ai-check. `references/dbs-features.md` conserve l’attribution
originale, le commit fixé et la description des 22 caractéristiques.

Les commits fixés, les informations de droit d’auteur et les limites de licence sont détaillés
dans [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) et [LICENSE](LICENSE).

## Contact

Si vous avez des questions, écrivez à [zoexiong@fantastic-studio.top](mailto:zoexiong@fantastic-studio.top).
