import interpreteur
from modele import offre

offre = offre()
while True:
    print('--- Menu ---')
    print('1. Créer un diplôme')
    print('2. Sélectionner un diplôme')
    print('3. Sélectionner une année')
    print('4. Créer un type de diplôme')
    print('5. Afficher les diplômes')
    print('6. Afficher le diplôme sélectionné')
    print('7. Afficher l\'année sélectionnée')
    print('8. Afficher les types de diplôme')
    print('9. Afficher l\'offre complète')
    print('0. Quitter')
    choice = input('Choisissez une option : ')
    if choice == '0':
        break
    elif choice == '1':
        command = input('Entrez la commande CREATE DEGREE : ')
        tokens = interpreteur.split_line(command)
        result = interpreteur.execute(offre, tokens)
        print(result)
    elif choice == '2':
        command = input('Entrez la commande SELECT DEGREE : ')
        tokens = interpreteur.split_line(command)
        result = interpreteur.execute(offre, tokens)
        print(result)
    elif choice == '3':
        command = input('Entrez la commande SELECT YEAR : ')
        tokens = interpreteur.split_line(command)
        result = interpreteur.execute(offre, tokens)
        print(result)
    elif choice == '4':
        command = input('Entrez la commande CREATE TYPE : ')
        tokens = interpreteur.split_line(command)
        result = interpreteur.execute(offre, tokens)
        print(result)
    elif choice == '5':
        command = input('Entrez la commande DISPLAY DEGREES : ')
        tokens = interpreteur.split_line(command)
        result = interpreteur.execute(offre, tokens)
        print(result)
    elif choice == '6':
        command = input('Entrez la commande DISPLAY SELECTED DEGREE : ')
        tokens = interpreteur.split_line(command)
        result = interpreteur.execute(offre, tokens)
        print(result)
    elif choice == '7':
        command = input('Entrez la commande DISPLAY SELECTED YEAR : ')
        tokens = interpreteur.split_line(command)
        result = interpreteur.execute(offre, tokens)
        print(result)
    elif choice == '8':
        command = input('Entrez la commande DISPLAY TYPES : ')
        tokens = interpreteur.split_line(command)
        result = interpreteur.execute(offre, tokens)
        print(result)
    elif choice == '9':
        command = input('Entrez la commande DISPLAY OFFER : ')
        tokens = interpreteur.split_line(command)
        result = interpreteur.execute(offre, tokens)
        print(result)


