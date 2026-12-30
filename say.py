import pyttsx3


def say(rate, volume, index, text):
    """
    функция получает параметры скорости громкости индекса голоса и текста и синтезирует голос
    """
    engine = pyttsx3.init()  # object creation
    engine.setProperty("rate", rate)  # setting up new voice rate
    engine.setProperty("volume", volume)  # setting up volume level  between 0 and 1
    voices = engine.getProperty("voices")  # getting details of current voice
    engine.setProperty("voice", voices[index].id)  # changing index, changes voices. 1 for female\
    engine.say(text)
    engine.runAndWait()
    engine.stop()


def voice():
    """
    функция показывает доступные голоса для синтеза речи
    """
    engine = pyttsx3.init()  # object creation
    voices = engine.getProperty("voices")  # getting details of current voice
    for i in voices:
        print(i.id, i.name, i.languages)
    engine.stop()
