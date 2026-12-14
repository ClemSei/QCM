# Entraînement QCM

## Lancer l’application

Dans un terminal ouvert dans ce dossier :

```powershell
py -m pip install -r requirements.txt
py -m streamlit run app.py
```

## Ajouter des matières et des QCM

Modifie `qcm_data.py`. Les matières contiennent des chapitres, eux-mêmes constitués
de questions. Chaque question doit avoir un énoncé, une liste d’options et une réponse exacte
correspondant à une option, ou une liste de réponses exactes si plusieurs choix
sont justes. Une explication doit justifier chaque corrigé.

```python
"Nom de la matière": {
    "Nom du chapitre": [
        {
            "question": "Énoncé de la question ?",
            "options": ["Option A", "Option B", "Option C", "Option D"],
            "answer": ["Option B"],
            "explanation": "Explication qui justifie le corrigé.",
        },
    ],
},
```

Les 160 questions du texte transmis ont été ajoutées à DIP et réparties entre les
quatre chapitres relevés dans le cours. Contrats Spéciaux contient 90 questions
fondées sur les PDF du cours, réparties entre l’introduction et la formation de la
vente, les avant-contrats, les effets et garanties de la vente, et le contrat
d’entreprise. La banque conserve les 56 QCM déjà présents (dont les annales photographiées) et ajoute 235 QCM issus de 150 questions Word distinctes. Le document source contient 44 questions 2019–2020, 42 questions 2023–2024 Session 1 et 79 questions dans ANNALS SYNTHESE ; 15 doublons stricts d’intitulé et de propositions après retrait des annotations de points sont dédupliqués. Ces 150 questions distinctes sont réparties en 50 QCM pour 2019–2020, 57 pour 2023–2024 Session 1 et 128 pour ANNALS SYNTHESE, sans perdre de proposition. Total Procédure Civile : 291 QCM. Les corrigés 2023–2024 s’appuient sur les points positifs ; les blocs non annotés sont corrigés à partir des fiches et notes de cours, en signalant les règles anciennes actualisées, notamment depuis le décret du 18 juillet 2025.

Pour une seule bonne réponse, `answer` peut aussi être une chaîne :
`"answer": "Option B"`.

Les questions sont mélangées au début de chaque session. Après une première bonne
réponse, une question revient une fois pour confirmation ; une bonne réponse à cette
confirmation la valide. Une mauvaise réponse la remet 3 ou 4 fois à des positions
aléatoires. La barre de progression compte les questions uniques validées. La
progression se réinitialise lorsqu’on change de chapitre ou qu’on recommence.
