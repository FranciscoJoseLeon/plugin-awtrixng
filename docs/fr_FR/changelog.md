# Journal des Modifications (Changelog) - Plugin Awtrix NG / Awtrix 3

> **IMPORTANT**
>
> S'il n'y a pas d'information spécifique sur une mise à jour, il s'agit uniquement d'améliorations de documentation, de traductions ou de textes mineurs.

## Version 0.9.2 (25/12/2026) - Version Bêta

- **Compatibilité Jeedom 4.4+** : migration des alertes, modales et mises à jour du widget vers `jeeDialog`, `setJeeValues` et `jeedom.cmd.addUpdateFunction`, ainsi que compatibilité PHP 8.2+.
- **Support Debian 13 (Trixie)** : extension de `os.max` à `13.99` dans `info.json`.
- **Logs lorsque l'horloge est éteinte** : lorsque l'option *Silenciar errores en Centro de Mensajes* est activée, les erreurs de connexion HTTP hors ligne sont enregistrées en `warning` au lieu de `error`.
- **Sécurité** : vérification d'appartenance au plugin `awtrixng` lors de la suppression de commandes prédéfinies, protection `.htaccess` des sauvegardes et validation hôte/port.

## Version 0.9.1 (29/11/2026) - Version Bêta

- **Barre supérieure réorganisée** : menu déroulant **Outils** pour les actions secondaires, gardant les onglets alignés sur une seule ligne.
- **Lisibilité thème sombre et clair** : correction des arrière-plans et contrastes dans l'onglet *Équipement, IP et Taille*, matériel détecté, gestion multi-panneaux et textes d'aide.
- **Onglet *Équipement, IP et Taille* allégé** : sections avancées (*Gestion Multi-Panneaux* et *Testeur de commandes*) repliables par défaut.
- **Onglet *Informations de ce Panneau (Carrousel)*** : ajout d'une aide à l'écran expliquant la mise à jour automatique via *cron*, la suppression automatique si désactivée et la différence avec les scénarios.
- **Testeur en Direct et Assistant de Scénarios** : simulateur LED fixe (*sticky*) au défilement et bouton **Importer du Testeur** pour copier texte, icône et couleur en un clic.
- **Conformité Jeedom** : suppression des balises de fermeture PHP inutiles et de l'icône en double.

## Version 0.9.0 (15/11/2026) - Version Bêta

- **Compatibilité complète AWTRIX NG et AWTRIX 3 / Legacy** : détection automatique du firmware et de la matrice, routage audio intelligent (`/api/sound` pour MP3 et `/api/rtttl` pour RTTTL sur AWTRIX 3), capture d'écran en direct (`/api/v1/display/screen` et `/api/screen`) et message clair pour `tts` (exclusif AWTRIX NG).
- **Widget personnalisé sur le Dashboard** (thème sombre + accent ambre LED) : lien direct vers le panneau, statut, badge firmware/résolution, télémétrie disponible, app active, contrôles rapides (app précédente, allumer/éteindre, fermer notification, app suivante), luminosité et sélecteur de toutes les commandes avec liste des sons.
- **Testeur interactif de commandes et Visualiseur en direct par panneau** : adapté au firmware et à la résolution exacte (`32×8`, `52×16`, `DIY`), avec rafraîchissement fluide et listes déroulantes pour les sons disponibles, les icônes installées et les couleurs.
- **Sélecteur de modèle simplifié** : n'affiche que le modèle correspondant au panneau avec le bouton **Changer de modèle**.
- **Mode Maintenance et Clause de non-responsabilité** : rechargement global des commandes, re-détection du firmware et synchronisation du carrousel sur tous les panneaux depuis la configuration du plugin.
- **Traductions et manuels complets** en espagnol, français et anglais.
