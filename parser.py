from bs4 import BeautifulSoup
import requests
from fake_useragent import UserAgent
import tkinter as tk

class Weather:
    def __init__(self,url):
        self.url = url
        self.r = ""
        while self.r == '' or 'Обнаружена блокировка рекламы' in self.r:
            self.r = requests.get(self.url,headers={'User-Agent': UserAgent().chrome}).text
        self.soup = BeautifulSoup(self.r,"html.parser")

    def get_cities(self):
        data = self.soup.find_all('a')
        links = {}
        for block in data:
            text = block.__str__()
            city_name = block.get_text()
            text = text[text.find('href='):][6:]
            element = text.find('"')
            text = text[:element]
            exceptions = ['','Мобильная версия','Главная','О сайте','Частые вопросы (FAQ)','Контакты','Литва','Россия','Украина','Все страны',
            'См. на карте','в Магаданской области','на мысе Алевина','в Республике Саха (Якутии)','в Краснодарском крае','>>>','Алтайский край','Амурская область',
            'Забайкальский край','Еврейская АО','Ленинградская обл.','/ им. А. С. Пушкина (аэропорт)','Республика Алтай','Республика Саха (Якутия)',
            'Сахалинская область','Свердловская область','Ямало-Ненецкий автономный округ','Москва (северо-запад, Тушино)','Москва (центр, Балчуг)',
            'Москва (юго-запад, МГУ)','в Сочи / им. В. И. Севастьянова (аэропорт)','в Себян-Кюели','Шереметьево / им. А. С. Пушкина (аэропорт)','Новгородская область','Беларусь','Нальчик (аэропорт)',
            'Москва (ВДНХ)','на Камчатке','в Апуке','на мысе Лопатка','в Сухане','Московская область','Камчатский край']
            if city_name not in exceptions:
                links[city_name] = 'https://rp5.ru' + text
        return links


class Window:
    def __init__(self,links):
        self.root = tk.Tk()
        self.root.geometry('800x600')
        self.root.title('Погода')
        self.links = links
        self.check = []
        self.urls = self.set_text()
        print(self.urls)

        self.label = tk.Label(self.root, wraplength=780,text=self.urls,font=(None,12))
        self.label.grid(row=0,column=0,columnspan=2,padx=10,pady=10)

        self.entry=tk.Entry(self.root,width=30,font=(None,12),justify='center')
        self.entry.grid(row=1,column=0,sticky='E')

        self.btn=tk.Button(self.root,text='Поиск',font=(None,12),command=self.check_input)
        self.btn.grid(row=1,column=1,sticky='W')

        self.label2 = tk.Label(self.root, wraplength=780,font=(None,12))
        self.label2.grid(row=2,column=0,columnspan=2,padx=10,pady=10)

    def parse_weather(self,link):
        new=Weather(link)
        data=new.soup.find('div',{'id':'archiveString'})
        if data:
            temp=data.find('span',{'class':'t_0'}).text
            text=data.find('a',{'class':'ArchiveStrLink'}).text
            if not text:
                text = data.find('div', {'class': 'ArchiveInfo'}).text
            text=text.replace('Архив погоды на метеостанции','')
            self.label2.configure(text=f'{temp} {text}')
        else:
            self.label2.configure(text=f'Невозможно получить информацию')
        

    def set_text(self):
        text = ''
        for city in self.links:
            self.check.append(city)
            text = ', '.join(self.check)
        return text

    def check_input(self):
        choice=self.entry.get()
        if not choice:
            self.label2.configure(text='Город не выбран')
            return
        if choice not in self.check:
            self.label2.configure(text='Не правильный город')
            return
        self.parse_weather(self.links[choice])

    def run(self):
        self.root.mainloop()


if __name__ == '__main__':
    link = "https://rp5.ru/Погода_в_России"
    w = Weather(link)
    data = w.get_cities()
    for item in data.items():
        print(item)
    window = Window(data)
    window.run()