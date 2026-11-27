---
titre: Tout le robot tient en 25 messages
date: 2026-11-27
pole: info
resume: "Le protocole du bus CAN est écrit. L'arrêt passe avant tout, chaque axe reçoit un point de trajectoire toutes les 20 ms, et le bus reste chargé à 13 %."
---

Six équipements partagent un seul câble : la Raspberry Pi, la carte de puissance, les trois cartes moteur et celle de la raclette. Tout ce qu'elles se disent tient maintenant dans un fichier de 25 messages, le DBC. Les firmwares des cartes et la passerelle de la Pi sont générés à partir de lui, si bien qu'un message absent du fichier n'existe pas.

## L'arrêt d'abord

Sur un bus CAN, quand deux cartes parlent en même temps, celle dont l'identifiant est le plus petit gagne. Les deux premiers identifiants sont donc réservés à l'arrêt : `0x001` quand la carte de puissance lit le bouton d'arrêt d'urgence enfoncé, `0x002` quand la Pi décide d'un arrêt logiciel. Le bouton coupe déjà la puissance sans aucun logiciel ; le message prévient en plus chaque carte, qui serre son frein.

## Un top toutes les 20 ms

Toutes les 20 ms, la Pi envoie à chaque axe le point suivant de sa trajectoire, numéroté, puis un top commun, la SYNC. Chaque carte applique le point au top qui porte le même numéro : les trois axes avancent ensemble, et chaque carte ferme sa boucle sur son propre codeur.

Ce top sert aussi de battement de cœur. Si une carte n'en reçoit plus pendant 100 ms, elle n'attend personne : elle décélère, s'arrête et serre son frein. La Pi peut planter, un câble peut se débrancher, l'axe s'arrête quand même.

## 13 % de charge

Avant d'écrire le moindre calcul, nous avions parié sur une charge de 10 à 20 % et fixé la limite à 40 %. Le calcul, fait au pire cas sur le fichier, donne :

| Régime | Messages par seconde | Charge du bus |
|---|---|---|
| Les trois axes en mouvement | 490 | 12,0 % |
| Pire cas (arrêts actifs, commandes répétées) | 540 | 12,7 % |

Les points de trajectoire et les états des axes en font plus des quatre cinquièmes. Pour vérifier que le test de charge sait échouer, nous l'avons lancé sur une version où ces messages partent toutes les 4 ms : la charge monte à 48 % et le test casse, comme prévu.

Reste ce que le calcul ne voit pas. La Pi tourne sous Linux, sans temps réel : si son top arrive avec quelques millisecondes de retard, les axes le sentiront. Nous le mesurerons sur le banc, dès que la Pi et les cartes seront là.
