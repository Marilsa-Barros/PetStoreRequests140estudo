# 1-  bibliotecas
import json         # leitor e escrito de arq. json
import  pytest       # engine / framework de teste de unidade
import requests     # framework de teste de API

# informações rm comum
url = 'https://petstore.swagger.io/v2/pet'          # endereço
headers = { 'Content-Type': 'application/json' }    # formato dos dados trafegados

# 2 - classe (opcional no python, em muitos casos)

# 2.1 - atributos ou variaveis
# consulta e resultado esperado
pet_id = 256692002          # código do animal
pet_name = "Mag"            # nome do animal
pet_category_id = 1         # código da categoria
pet_category_name = "dog"   # titulo da categoria
pet_tag_id = 1              # código do rótulo
pet_tag_name = "vacinado"   # titulo do rótulo
pet_status = "available"    # status do animal

# 2.2 funções / métodos

def test_post_pet():
    # configura
    # dados de entrada está no json
    pet=open('./fixtures/json/pet1.json')    # abre o arquivo json
    data=json.loads(pet.read())              # ler o contúdo e carrega como json em uma variavel data
    # dados de saída / resultado esperado estão nos atributos acima das funções

    # exucuta
    response = requests.post(   # executa o método post com as infirmaçoes a seguir
        url=url,                # endereço
        headers=headers,        # cabeçalho / informações extras da msg
        data=json.dumps(data),  # a mensagem = json
        timeout=5               # tempo limite da transmissão, em segudos                                
    )

    # valida
    response_body = response.json()     # cria uma variavel e carrega a resposta em formato json

    assert response.status_code == 200
    assert response_body['id']  == pet_id
    assert response_body['name'] == pet_name
    assert response_body['category']['name'] == pet_category_name
    assert response_body['tags'][0]['name'] == pet_tag_name

