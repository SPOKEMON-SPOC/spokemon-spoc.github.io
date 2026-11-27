---
titre: Le journal de démarrage partait sur le bus CAN
date: 2026-11-15
pole: elec
casse: true
resume: "Deux broches mal choisies sur la première carte moteur. Trouvé en revue, avant la fabrication."
---

Sur la première version de la carte moteur, les deux fils qui relient l'ESP32 à son émetteur CAN arrivaient sur les broches 43 et 44. Sur le papier, deux broches libres comme les autres.

Elles ne le sont pas. Sur la carte de développement que nous utilisons, ces deux broches forment le port série de programmation, relié à la prise USB. Au démarrage, l'ESP32 y écrit son journal de démarrage : il serait parti directement sur le bus CAN, au milieu des messages des autres cartes. Et pendant la programmation, l'émetteur CAN aurait perturbé le port série.

La revue des cartes du 15 novembre l'a relevé avant l'envoi en fabrication. Dans la révision B, le CAN passe sur les broches 15 et 16, et toute l'affectation des broches a été reprise d'un bloc.

Ce que nous en retenons : une broche « libre » sur le schéma de la puce ne l'est pas forcément sur la carte de développement qui la porte. Nous vérifions maintenant chaque broche contre le schéma de la carte de développement, pas seulement contre celui de l'ESP32.
