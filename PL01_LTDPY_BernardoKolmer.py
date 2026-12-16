# Bernardo Kolmer

import beaupy
import requests
import json

response = requests.get("https://dummyjson.com/products?select=id,title,description,category,price,brand,reviews")

def save_json_to_file(data, filename):
    with open(filename, 'w') as file:
        json.dump(data, file, indent=4)

save_json_to_file(response.json(), "product.json")


menu_principal = ["1 - Listar todos os produtos",
              "2 - Listar todos os dados de um produto",
              "3 - Consultar reviews de um produto",
              "4 - Listar produtos de uma marca",
              "5 - Listar produtos de uma categoria",
              "6 - Listar produtos dentro de um intervalo de preço",
              "7 - Listar todos os produtos e os respetivos ratings",
              "8 - Listar todas as reviews de um usuário",
              "9 - Sair"]

def menu():
    print(f"{10 * '='} DUMMY JSON PRODUCTS {10 * '='}")
    op = beaupy.select(menu_principal, cursor=">", cursor_style="green", return_index=True) + 1
    match op:
        case 1:
            pass
        case 2:
            pass
        case 3:
            pass
        case 4:
            pass
        case 5:
            pass
        case 6:
            pass
        case 7:
            pass
        case 8:
            pass
        case 9:
            print("Saindo do programa...")
            return

menu()

