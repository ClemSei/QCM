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
sont justes. L’explication est facultative.

```python
"Nom de la matière": {
    "Nom du chapitre": [
        {
            "question": "Énoncé de la question ?",
            "options": ["Option A", "Option B", "Option C"],
            "answer": ["Option B"],
            "explanation": "Explication facultative de la réponse.",
        },
    ],
},
```

Les 160 questions du texte transmis ont été ajoutées à DIP et réparties entre les
quatre chapitres relevés dans le cours. Contrats Spéciaux contient 90 questions
fondées sur les PDF du cours, réparties entre l’introduction et la formation de la
vente, les avant-contrats, les effets et garanties de la vente, et le contrat
d’entreprise. Procédure Civile reste en attente de ses chapitres et QCM.

Pour une seule bonne réponse, `answer` peut aussi être une chaîne :
`"answer": "Option B"`.

Les questions sont mélangées au début de chaque session. Après une première bonne
réponse, une question revient une fois pour confirmation ; une bonne réponse à cette
confirmation la valide. Une mauvaise réponse la remet 3 ou 4 fois à des positions
aléatoires. La barre de progression compte les questions uniques validées. La
progression se réinitialise lorsqu’on change de chapitre ou qu’on recommence.
