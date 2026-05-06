#https://hackersandslackers.com/extract-data-from-complex-json-python/ --> do optymalizacji

import requests


def create_definition(word):
#function that reaches definition of a word we want to learn
    url = 'https://api.dictionaryapi.dev/api/v2/entries/en/'
    endpoint = url + word

    response = requests.get(endpoint)
    status_code = response.status_code
    if status_code == 200:
        responese_list = response.json()
        definition = responese_list[0]['meanings'][0]['definitions'][0]['definition']
    else:
        definition = None    

    return definition, status_code

def shuffle_random_set(language='en', words = 10):
#create list of random english words
    payload = { 'language' : language, 'words' : words}
    endpoint = r'https://random-words-api.kushcreates.com/api'
    response = requests.get(endpoint, params=payload)

    response_list = response.json() #download set of words
    word_set = []
    for pos in response_list:
        word_set.append(pos['word'])
    return word_set

def generate_table_html():
    open('generated_table.txt', 'w').close() #cleaning the file after last usage
    words = shuffle_random_set()
    for word in words:
        try:
            definition, status_code = create_definition(word)
            if status_code == 200:
                with open("generated_table.txt", 'a') as f:
                    f.write(f''' <tr>
                                    <th>{word}</th>
                                    <th>{definition}</th>
                                </tr>''')

                print(f'{word} - {definition}')
            else:
                while status_code == 404: 
                    new_word = shuffle_random_set(words=1)
                    definition, status_code1 = create_definition(new_word[0])
                    if status_code1 == 200:
                        with open("generated_table.txt", 'a') as f:
                            f.write(f''' <tr>
                                    <th>{word}</th>
                                    <th>{definition}</th>
                                </tr>''')
                        print(f'{word} - {definition}')
                        status_code = status_code1
                    else:
                        status_code = status_code1

        except Exception as e:
            pass



