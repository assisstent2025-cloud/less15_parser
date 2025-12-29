import requests
from bs4 import BeautifulSoup


def a_marine_pars():
    a_marine = 'https://automarine.ru/eng/index.html'
    response = requests.get(a_marine)
    soup = BeautifulSoup(response.text, 'html.parser')
    return soup


print(a_marine_pars())


def about_us():
    a_marine = 'https://automarine.ru/eng/index.html'
    response = requests.get(a_marine)
    soup = BeautifulSoup(response.text, 'html.parser')
    id_ = soup.find_all(id='about_us')
    for i in id_:
        print(i.text)


about_us()


def heads():
    a_marine = 'https://automarine.ru/eng/index.html'
    respone = requests.get(a_marine)
    soup = BeautifulSoup(respone.text, 'html.parser')
    title_h2 = soup.find_all('h2')
    title_h3 = soup.find_all('h3')
    i_ = [i.text for i in title_h2]
    j_ = [j.text for j in title_h3]
    print(i_, j_)


heads()
