# 1-  bibliotecas
import json         # leitor e escrito de arq. json
import  pytest       # engine / framework de teste de unidade
import requests     # framework de teste de API

from utils.utils import ler_csv     # importar a função de leitura do cvs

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

def test_get_pet():
    # configrua
    # dado de entrada e saída / resultado esperado estão na seção de atributos antes das funções

    # executa
    response = requests.get(
        url=f'{url}/{pet_id}',     # chama o endereço  do get/consulta passando o código do animal
        headers=headers
        # não tem  corpo mensagem /  body
    )

    # valida
    response_body = response.json()

    assert response.status_code == 200
    assert response_body['name'] == pet_name
    assert response_body['category']['id']  == pet_category_id
    assert response_body['tags'][0]['id'] == pet_tag_id
    assert response_body['status'] == 'available'


def test_put_pet():
    # configura
    # dados de entrada vem de um arquivo json
    pet = open('./fixtures/json/pet2.json')
    data = json.loads(pet.read())
    # dados de saída / resultado esperado vem dos atributos descritos antes das funções

    # executa
    response = requests.put(
        url=url,
        headers=headers,
        data=json.dumps(data),
        timeout=5
    )

    # valida
    response_body = response.json()

    assert response.status_code == 200
    assert response_body['id']  == pet_id
    assert response_body['name'] == pet_name  
    assert response_body['category']['id']  == pet_category_id
    assert response_body['category']['name'] == pet_category_name   
    assert response_body['tags'][0]['id'] == pet_tag_id
    assert response_body['tags'][0]['name'] == pet_tag_name
    assert response_body['status'] == 'sold'

def test_delete_pet():
    # confugura
    # dados de entrada e saída virão atributos

    # executa
    response = requests.delete(
        url=f'{url}/{pet_id}',
        headers=headers
    )
  
    # valida
    response_body = response.json()

    assert response.status_code == 200
    assert response_body['code'] == 200
    assert response_body['type'] == 'unknown'
    assert response_body['message'] == str(pet_id)


@pytest.mark.parametrize('pet_id,category_id,category_name,pet_name,tags,status',
                         ler_csv('./fixtures/csv/pets.csv'))                        #  informa quais são colunas 
def test_post_pet_dinamico(pet_id,category_id,category_name,pet_name,tags,status):   # variaveis para receber as colunas
   
   # Configura
    pet = {}        # variavel que recebe {}, cria uma lista vazia chamada pet
    pet['id'] = int(pet_id)
    pet['category'] = {}
    pet['category']['id'] = int(category_id)
    pet['category']['name'] = category_name
    pet['name'] = pet_name
    pet['photoUrls'] = []
    pet['photoUrls'].append('')
    pet['tags'] = []

    tags = tags.split(';')
    for tag in tags:
        tag = tag.split('-')
        tag_formatada = {}
        tag_formatada['id'] = int(tag[0])
        tag_formatada['name'] = tag[1]
        pet['tags'].append(tag_formatada)   #inclui a tag formatada

    pet['status'] = status  

    pet = json.dumps(obj=pet, indent=4)
    print('\n' + pet)   # visulaiza como ficou o josn criado dinamicamente

    # Executa
    response = requests.post(
    url=url,
    headers=headers,
    data=pet,
    timeout=5

  )
   
    # Compara
    response_body = response.json()

    assert response.status_code == 200
    assert response_body['id'] == int(pet_id)
    assert response_body['name'] == pet_name
    assert response_body ['status'] == status

  
   