# navSounds

navSounds est un module complémentaire pour NVDA qui joue un son pendant les déplacements et pendant la frappe : un son différent pour chaque type d'élément rencontré, et un son de clavier pour chaque touche. Les deux se changent.

## À propos du module

L'idée vient du module abandonné "objsounds" de Tyler Spivey. Il n'était plus mis à jour depuis longtemps, donc ce module reprend l'idée et suit l'évolution de NVDA.

Créé par Ahmed Samy (AhmedTheBest), ahmedthebest31@gmail.com, avec la contribution de mesteranas.

- [GitHub](https://github.com/ahmedthebest31/navsounds)
- [Faire un don](https://www.paypal.me/ahmedthebest31)

## Fonctionnalités

- Un son pour le rôle et l'état de l'élément rencontré : boutons, liens, titres, cases à cocher, éléments de liste et les autres.
- Des sons de clavier pendant la frappe, avec le pack de son choisi.
- Une page de paramètres pour les packs, le volume et les autres options.
- Vos propres packs s'importent depuis un fichier .zip.
- D'autres packs sont à télécharger dans la boutique de sons.
- Fonctionne à partir de NVDA 2019.3, sous Windows.

## Le raccourci

NVDA+alt+n active et désactive les sons d'objets. Deux appuis changent les sons de frappe et laissent les sons d'objets comme ils sont.

Une autre touche s'attribue dans le menu NVDA, Préférences, Gestes d'entrée, sons de navigation.

## Paramètres

Dans le menu NVDA, Préférences, Paramètres, sons de navigation.

- Le pack de sons pour les éléments et celui de la frappe, chacun avec un bouton pour l'écouter.
- Le volume.
- Si le rôle et l'état de l'élément sont annoncés avec le son.
- Les sons au survol de la souris, et le délai avant de les jouer.
- Si les sons de navigation se jouent aussi avec les flèches.
- Si les sons de frappe se limitent aux champs de texte.
- Des boutons pour ouvrir la boutique, importer un pack depuis un .zip, et ouvrir le dossier des packs importés ou celui des sons fournis.

## Packs de sons

Un pack est un dossier de fichiers wav : un son par type d'élément, ou un jeu de sons de clavier. Le module en fournit plusieurs.

- Pour en avoir d'autres, ouvrez la [boutique de sons](https://ahmedthebest31.github.io/navsounds/store/) et téléchargez-en un, ou appuyez sur le bouton de la boutique dans les paramètres.
- Pour l'installer, appuyez sur « importer un thème de sons... » dans les paramètres, choisissez le .zip téléchargé, indiquez le type de sons qu'il contient, puis sélectionnez le nouveau pack dans la liste et validez.
- Un pack importé reste dans le dossier de configuration de NVDA, donc il survit à une mise à jour du module.

## Installation

Si NVDA est installé sur la machine :

1. Téléchargez la dernière version depuis la page des [versions](https://github.com/ahmedthebest31/navsounds/releases/).
2. Ouvrez le fichier téléchargé et confirmez l'installation.
3. NVDA redémarre seul et navSounds est prêt.

Si vous utilisez une copie portable de NVDA :

1. Téléchargez la dernière version depuis la page des [versions](https://github.com/ahmedthebest31/navsounds/releases/).
2. Ouvrez NVDA.
3. Menu NVDA, Outils, Gérer les modules complémentaires.
4. Appuyez sur Installer et choisissez le fichier téléchargé.
5. Redémarrez NVDA.

Pour savoir ce qu'apporte une nouvelle version, voyez la page des versions sur GitHub ou la section « Nouveautés » de la fenêtre de mise à jour que NVDA affiche quand une mise à jour de module attend.

## Contribuer

Les signalements, les idées et les demandes de modification sont bienvenus sur [GitHub](https://github.com/ahmedthebest31/navsounds). Merci en particulier à [mesteranas](https://github.com/mesteranas/) pour son travail sur ce module.
