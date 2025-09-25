import telebot
from telebot import types
import random
import db_connector
import config

bot_token = config.BOT_TOKEN

bot = telebot.TeleBot(bot_token, parse_mode=None)

max_number = config.max_number
cont_test = config.cont_test
question = config.question
answer = config.answer


def generate_random_test(level):
    znak = ''
    if level == '1':
        config.number_one = random.randint(1, 10)
        config.number_two = random.randint(1, 10)
        znak = ['-', '+',][random.randint(0, 1)]
    elif level == '2':
        config.number_one = random.randint(1, 20)
        config.number_two = random.randint(1, 20)
        znak = ['-', '+', '*'][random.randint(0, 2)]
    elif level == '3':
        config.number_one = random.randint(1, 100)
        config.number_two = random.randint(1, 100)
        znak = ['-', '+', '*', '/'][random.randint(0, 3)]

    if znak == '/':
        while (config.number_one % config.number_two) != 0:
            config.number_one = random.randint(1, 100)
            config.number_two = random.randint(1, 10)
    elif znak == '-':
        while config.number_one <= config.number_two:
            config.number_one = random.randint(1, max_number)
            config.number_two = random.randint(1, max_number)

    elif znak == '*':
        while config.number_one >= 10 or config.number_two >= 10:
            config.number_one = random.randint(1, 10)
            config.number_two = random.randint(1, 10)

    question = f'{config.number_one} {znak} {config.number_two }'
    return question, eval(question)

def statistics(message):
    data = db_connector.statistics(message.text)
    bot.send_message(message.from_user.id,
                     f'Всего решено {data[1] * 10} из них правильных {data[0]}, неправильных {int(data[1]) * 10 - int(data[0])}')
    run(message)
def run(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    button1 = types.KeyboardButton('Поддержать проект')
    button2 = types.KeyboardButton('Статистика')
    button3 = types.KeyboardButton('Обратная связь')
    button4 = types.KeyboardButton('Решать')
    button5 = types.KeyboardButton('Выбрать уровень сложности')
    markup.add(button1, button2, button3, button4, button5)
    bot.send_message(message.from_user.id, 'Выбери пункт, нажми кнопку',  reply_markup=markup)

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.from_user.id, f'Привет {message.from_user.username}')
    run(message)

@bot.message_handler(commands=['stat'])
def start(message):
    if  str(message.from_user.id) == "719333690":
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
        button1 = types.KeyboardButton('5198668625')
        button2 = types.KeyboardButton('5164327118')
        markup.add(button1, button2)
        sent = bot.send_message(message.from_user.id, f'Введите id: ', reply_markup=markup)
        bot.register_next_step_handler(sent, statistics)
    else:
        bot.send_message(message.from_user.id, f'Вы не можете пользоваться этой командой {message.from_user.username}')
        run(message)

@bot.message_handler(commands=['test'])
def start(message):
    bot.send_message(message.from_user.id, f'Привет это тест {message.from_user.username}')

@bot.message_handler(content_types=["text"])
def handle_text(message):
    if message.text == 'Решать':
        run_up(message)

    elif message.text == 'Статистика':
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
        button1 = types.KeyboardButton('Обнулить статистику')
        button2 = types.KeyboardButton('Показать статистику')
        markup.add(button1, button2)
        sent = bot.send_message(message.from_user.id, 'Выбери пункт, нажми кнопку', reply_markup=markup)
        bot.register_next_step_handler(sent, handle_text_two)

    elif message.text == 'Поддержать проект':
        help(message)

    elif message.text == 'Обратная связь':
        sent = bot.send_message(message.from_user.id, f'Что хотите спросить или заметили ошибку?', reply_markup=types.ReplyKeyboardRemove())
        bot.register_next_step_handler(sent, feedback)

    elif message.text == 'Выбрать уровень сложности':
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=3)
        button1 = types.KeyboardButton('1')
        button2 = types.KeyboardButton('2')
        button3 = types.KeyboardButton('3')
        markup.add(button1, button2, button3)
        sent = bot.send_message(message.from_user.id, 'Выбери пункт, нажми кнопку', reply_markup=markup)
        bot.register_next_step_handler(sent, handle_level)

    else:
        # Действия при получении другого сообщения
        bot.send_message(message.from_user.id, 'Нужно выбрать кнопкой!!!')
        run(message)

# Выбор уровня
def handle_level(message):
    config.level = message.text
    if message.text == '1':
        config.level = message.text
    elif message.text == '2':
        config.level = message.text
    elif message.text == '3':
        config.level = message.text
    bot.send_message(message.from_user.id, f'Вы выбрали уровень {message.text}')
    run(message)

def handle_text_two(message):
    if message.text == 'Обнулить статистику':
        db_connector.delete_statistic(message)
        bot.send_message(message.from_user.id,f'Вы обнулили статистику')
        run(message)

    elif message.text == 'Показать статистику':
        data = db_connector.statistic(message)
        bot.send_message(message.from_user.id,
                         f'Всего решено {data[1] * 10} из них правильных {data[0]}, неправильных {int(data[1]) * 10 - int(data[0])}')
        run(message)
    else:
        # Действия при получении другого сообщения
        bot.send_message(message.from_user.id, 'Нужно выбрать кнопкой')
        run(message)

def run_up(message):
    right_answers = 0
    counter = 0
    login = str(message.from_user.id)
    question, answer = generate_random_test(config.level)
    sent = bot.send_message(message.from_user.id, f'Реши пример: {question}', reply_markup=types.ReplyKeyboardRemove())
    bot.register_next_step_handler(sent, start_test, question, answer, right_answers, counter, login)

def start_test(message, question, answer, right_answers, counter, login):

    if cont_test > counter:
        my_answer = message.text
        counter += 1
        try:
            user_answer = int(my_answer)
            if answer == user_answer:
                bot.send_message(message.from_user.id, f'Правильно')
                right_answers += 1

            else: 
                bot.send_message(message.from_user.id, f'Не правильно, привильный ответ {int(answer)}')

        except Exception as e:
            bot.send_message(message.from_user.id, f'Вы ввели ерунду и потеряли шанс получить баллы привильный ответ {answer}')

        if cont_test > counter:
            question, answer = generate_random_test(config.level)
            sent = bot.send_message(message.from_user.id, f'Реши пример: {question}')
            bot.register_next_step_handler(sent, start_test, question, answer, right_answers, counter, login)

        else:
            mark = right_answers
            bot.send_message(message.from_user.id,
                             f'Ты ответил правильно на {mark} примеров')
            try:
                key = db_connector.save_marks(message, mark)

                if key == 0:
                    bot.send_message(719333690,
                                 f'{message.from_user.username} {message.from_user.id} Подключился к решению')
            except Exception as e:
                print(f'Ошибка: {e}')
            run(message)

def help(message):
    bot.send_message(message.from_user.id, f'Можете поддержать проект, помощь нужна на оплату сервера добавления новых возможностей (можете предложить новый функционал через обратную связь). 1 рубль или 1 цент тоже помощь, не стесняйтесь. Хороших людей больше!!!')
    bot.send_message(message.from_user.id, f'Номер карты Тинькофф банк для рублей РФ')
    bot.send_message(message.from_user.id, f'2200700854379830')
    bot.send_message(message.from_user.id, f'Реквизиты МТбанк для рублей РБ карта и договор')
    bot.send_message(message.from_user.id, f'5351041085095444')
    bot.send_message(message.from_user.id, f'32316233')
    bot.send_message(message.from_user.id, f'USDT сеть BSC BEP20')
    bot.send_message(message.from_user.id, f'0xfe5a22f77e1193f54fafab58f90ca31eb4ba26d5')
    bot.send_message(message.from_user.id, f'Другие варианты поддержки через "Обратную связь"')
    run(message)

def feedback(message):
    bot.send_message(719333690, f'@{message.from_user.username}')
    bot.send_message(719333690, f'{message.from_user.id}')
    bot.send_message(719333690, f'{message.from_user.first_name}')
    bot.send_message(719333690, f'{message.text}')
    run(message)



bot.infinity_polling()