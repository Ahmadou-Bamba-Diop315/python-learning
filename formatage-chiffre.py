running_total = 0

num_of_friends = 4

appetizers = 37.89
main_courses = 57.34
desserts = 39.39
drinks = 64.11

running_total += appetizers + main_courses + desserts + drinks
print(f'Total bill so far: {running_total:.2f}')

tip = running_total * 0.25
print(f'Tip amount: {tip:.2f}')

running_total += tip
print(f'Total with tip: {running_total:.2f}')

final_bill = running_total / num_of_friends
print(f'Bill per person: {final_bill:.2f}')

each_pays = round(final_bill, 2)
print(f'Each person pays: {each_pays:.2f}')
# Cet atelier permet de savoir comment formater un chiffre en python avec la methode round() dont la syntaxe est round(value, 2)
#La methode round renvoie un float qui pourra etre utilise dans d'autres calcul.
#ET l'expression f"{value:.2f} Value est la valeur attendue pour le formatage qui permet de garder 2 chiffres apres la virgule." 