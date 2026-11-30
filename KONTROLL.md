Koik ulesanded said tehtud, mis vaja oli. Koige keerulisem oli ORM ja QuerySet kuna ma olin unustanud, kuidas shell'i saada. 
Model (Mudel): Haldab andmeid ja suhtleb andmebaasiga (models.py).
View (Vaade): Tegeleb äriloogikaga – võtab kasutaja päringu vastu, küsib mudelilt vajalikud andmed ja saadab need edasi (views.py).
Template (Mall): Vastutab kujunduse eest ehk kuvab saadud andmed kasutajale HTML-lehena (*.html).
DJango esitab andmebaasile paringu, andmebaas saadab andmed djangole ja django paigutab need veebilehele.