from prettytable import PrettyTable
table = PrettyTable()
table.add_column("Pokemon Name",["Charizard", "Pikachu", "Psyduck", "Onix"]) # accessing a class method - and feeding in its input variables/parameters
table.add_column("TYPE", ["fire", "electric", "psychic", "rock"])
table.align = "l" # the attributes can be set via the assignment operator (=) as they are set to default otherwise - 
print(table)