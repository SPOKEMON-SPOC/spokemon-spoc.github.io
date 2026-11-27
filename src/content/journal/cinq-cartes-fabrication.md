---
titre: Cinq cartes prêtes pour la fabrication
date: 2026-11-18
pole: elec
resume: "Carte de puissance, trois cartes moteur et carte de la raclette : routées, vérifiées, fichiers de fabrication sortis."
image: /img/carte-moteur.jpg
imageAlt: Vue 3D de la carte moteur, révision B
---

Le 18 novembre, les fichiers de fabrication des cinq cartes électroniques du SPOC sont sortis. Une carte de puissance, trois cartes moteur et la carte de la raclette.

La carte de puissance fait 146 × 120 mm. Elle reçoit le 48 V, en tire le 24 V et le 5 V, et coupe les deux bus de puissance quand on enfonce l'arrêt d'urgence. Trois capteurs de courant la surveillent.

Les trois cartes moteur sont une seule et même carte de 110 × 57 mm. Sur celle du vérin, les composants du frein ne sont simplement pas soudés : une carte à concevoir, à tester et à garder en rechange au lieu de deux. Chacune porte une ESP32, la commande de son driver, son codeur, ses fins de course et son frein, et elle est placée au plus près de son moteur pour que les câbles restent courts.

La carte de la raclette pilote l'axe linéaire et le servo qui porte la raclette, et lit le retour de position du servo pour savoir s'il a buté contre un obstacle.

Toutes les cartes suivent les règles du fabricant : pistes et isolements de 0,6 mm au moins, avec une seule exception, accordée aux broches très fines des capteurs de courant de la carte de puissance. Avant de sortir les fichiers, chaque schéma passe le contrôle électrique sans erreur, chaque circuit imprimé le contrôle des règles sans erreur ni avertissement, et le circuit imprimé correspond au schéma, connexion par connexion.
