import nltk
from nltk import word_tokenize

# для первого запуска
# nltk.download('punkt')

def normal_symbol(message: str):
    words = word_tokenize(message.lower(),language='russian')
    return [t for t in words if t.isalpha()]

def get_response(message: str) -> str:
    words = normal_symbol(message)

    greetings = {'привет', 'здравствуйте', 'здорово', }
    weater = {'погода', 'погоды', 'дождь', 'снег', 'погоде'}
    goodbay = {'пока', 'до', 'свидания'}
    umeet = {'умею','умеешь','ум','умеет','умеют'}

    centr_office = {'фбу', 'центральный', 'центрального', 'офис', 'офиса', 'контакт', 'контакты'}
    shrgsis = {'шргсис', 'шргсиса'}
    vrgsis = {'вргсис', 'вргсиса'}
    jobs = {'работа', 'вакансии', 'работу'}
    chief = {'руководитель', 'директор', 'начальник'}

    if greetings & set(words):
        return 'Привет! чем могу помочь?'
    if weater & set(words):
        return 'Сейчас посмотрю ... Идет снег'
    if goodbay & set(words):
        return 'Пока! Пиши, если нужна помощь'
    if umeet & set(words):
        return 'Я могу показать информацию: Контакты офиса, погода или просто напиши привет!'
    if centr_office & set(words):
        return ('Контакты центрального офиса: адрес: 191014, город Санкт-Петербург, Виленский пер., дом 15, литера Б | телефон: +7 (812) 415-4220 | почта: gbu@volgo-balt.ru')
    if shrgsis & set(words):
        return ('Контакты ШРГСиС: 162562,Вологодская обл., пос. Шексна-2, ул. Шлюзовая, дом 3 | телефон: 8 (81751) 2-50-58 | почта: shrgsis.secretar@volgo-balt.ru')
    if vrgsis & set(words):
        return ('Контакты ВРГСиС: 162900, г. Вытегра, Вологодская обл., ул. Ленина, дом 62 | телефон: 8 (81746) 2-19-76 | почта: allvrgsis@volgo-balt.ru')
    if jobs & set(words):
        return 'Посмотреть вакансии можно здесь: https://www.volgo-balt.ru/org/vacancy/ '
    if chief & set(words):
        return 'Руководитель ФБУ "Администрация "Волго-Балт": Шахмарданов Олег Юнусович | Узнать подробнее перейдите по ссылке: https://www.volgo-balt.ru/org/chief/ '

    return "Прошу прощения, пока что я не могу ответить на этот вопрос. Попробуй спросить про погоду или поздороваться."

if __name__ == "__main__":
    print("Бот запущен")
    while True:
        user_input = input("Гость задавай вопрос: ")
        if user_input.lower() in ['выход', 'quit', 'exit']:
            print("До свидания Гость, если еще нужна помощь, рад буду помочь!")
            break
        print("Гость： ", get_response(user_input))
