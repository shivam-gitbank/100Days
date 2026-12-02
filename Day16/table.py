from prettytable import PrettyTable
table = PrettyTable()
table.add_column("Pokemon Name",["Charizard", "Pikachu", "Psyduck", "Onix"])
table.add_column("TYPE", ["fire", "electric", "psychic", "rock"])
print(table)