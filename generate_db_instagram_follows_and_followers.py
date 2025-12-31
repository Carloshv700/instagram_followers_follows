import urllib.request as urllib2
from bs4 import BeautifulSoup
from datetime import datetime  
import pandas as pd 


# link para descargar data : https://accountscenter.instagram.com/info_and_permissions/dyi/

def create_file(file,url):

    response = urllib2.urlopen(url)
    html_doc = response.read()
    soup = BeautifulSoup(html_doc, 'html.parser')
    mydivs = soup.find_all("div", {"class": "_a6-p"})
    row = ['user_name','link','fecha_desde_que_me_sigue_sin_formato','fecha_desde_que_me_sigue_con_formato']

    # Create an empty DataFrame
    df = pd.DataFrame(columns=row)

    for x in mydivs: 
        row = [
            x.find('div').find('a').string,
            x.find('div').find('a', href=True)['href'],
            x.find('div').find_all('div')[1].string,
            datetime.strptime(
                (x.find('div').find_all('div')[1].string)
                .replace('ago','aug')
                .replace('ene','jan')
                .replace('dic','dec')
                .replace('abr','apr')
            , '%b %d, %Y, %I:%M %p')
        ]

        # Append the row to the DataFrame
        df.loc[len(df)] = row

    # After the loop
    df.to_excel(file, index=False)

create_file(
    r'C:\Users\Carlos\Downloads/seguidores.xlsx',
    r'file:///C:/Users/Carlos/Downloads/Instagram%20Stats/connections/followers_and_following/followers_1.html'
)

create_file(
    r'C:\Users\Carlos\Downloads/seguidos.xlsx',
    r'file:///C:/Users/Carlos/Downloads/Instagram%20Stats/connections/followers_and_following/following.html'
)