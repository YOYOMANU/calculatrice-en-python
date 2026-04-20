import tkinter

# creation de la fenêtre
app = tkinter.Tk()
app.title("Calculatrice")
app.resizable(width=False, height=False)

# Dimensions de la fenêtre
largeur = 400
hauteur = 380

# Dimensions de l'écran
largeur_ecran = app.winfo_screenwidth()
hauteur_ecran = app.winfo_screenheight()

# Calcul de la position
x = (largeur_ecran // 2) - (largeur // 2)
y = (hauteur_ecran // 2) - (hauteur // 2)

# Appliquer la taille + position (centrer la fenêtre)
app.geometry(f"{largeur}x{hauteur}+{x}+{y}")


# actions
def cliquer(val):
    entry.insert(tkinter.END, val)
    entry.icursor(tkinter.END)


def reset():
    entry.delete(0, tkinter.END)


def supprimer():
    texte = entry.get()
    entry.delete(0, tkinter.END)
    entry.insert(0, texte[:-1])

def calculer():
    try:
        expression = entry.get()
        resultat = eval(expression)
        entry.delete(0, tkinter.END)
        entry.insert(tkinter.END, str(resultat))
    except:
        entry.delete(0, tkinter.END)
        entry.insert(tkinter.END, "Erreur")


# creation des widgets
entry = tkinter.Entry(app, width=45, font=("Arial", 9), justify="center")
# Boutons de la calculatrice
touches = [
    ['C', '⌫', '/', '*'],
    ['7', '8', '9', '-'],
    ['4', '5', '6', '+'],
    ['1', '2', '3', '='],
    ['0', '.']
]


# affichage des widgets
entry.grid(row=0, column=0, columnspan=4, padx=20, pady=20, ipadx=20, ipady=
           10)
# boutons
for row_index, ligne in enumerate(touches):
    for col_index, valeur in enumerate(ligne):
        if valeur == "=":
            btn = tkinter.Button(
                app,
                text=valeur,
                width=11,
                height=2,
                command=calculer
            )
        elif valeur == "⌫":
            btn = tkinter.Button(
                app,
                text=valeur,
                width=11,
                height=2,
                command=supprimer
            )
        elif valeur == "C":
            btn = tkinter.Button(
                app,
                text=valeur,
                width=11,
                height=2,
                command=reset
            )
        else:
            btn = tkinter.Button(
                app,
                text=valeur,
                width=11,
                height=2,
                command=lambda v=valeur: cliquer(v)
            )
        btn.grid(row=row_index + 1, column=col_index, padx=5, pady=5)
    
# boucle principal
app.mainloop()
