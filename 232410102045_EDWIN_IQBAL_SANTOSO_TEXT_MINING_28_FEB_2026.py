import requests
from bs4 import BeautifulSoup

url = "https://www.antaranews.com/terkini"
headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'}

response = requests.get(url, headers=headers)
soup = BeautifulSoup(response.text, 'html.parser')

print("=== MENGAMBIL BERITA TERBARU DARI ANTARA NEWS ===\n")

list_link = []
for heading in soup.find_all(['h2', 'h3']):
    a_tag = heading.find('a')
    if a_tag and 'href' in a_tag.attrs:
        link = a_tag['href']
        if link not in list_link and "antaranews.com/berita" in link:
            list_link.append(link)
    
    if len(list_link) >= 3:
        break

for i, link_berita in enumerate(list_link, 1):
    res = requests.get(link_berita, headers=headers)
    detail_soup = BeautifulSoup(res.text, 'html.parser')
    
    judul_tag = detail_soup.find('h1')
    judul = judul_tag.text.strip() if judul_tag else "Judul tidak ditemukan"
    
    link = link_berita
    
    tgl_tag = detail_soup.find('span', class_='article-date') 
    if not tgl_tag:
        tgl_tag = detail_soup.find('time')
    tgl_publikasi = tgl_tag.text.strip() if tgl_tag else "Tanggal tidak ditemukan"
    
    konten_berita = ""
    content_area = detail_soup.find('div', class_='post-content')
    if not content_area:
        content_area = detail_soup.find('div', class_='wrap__article-detail')
        
    if content_area:
        for p in content_area.find_all('p'):
            teks = p.get_text(strip=True)
            if 'baca juga' not in teks.lower() and 'pewarta:' not in teks.lower():
                konten_berita += teks + " "
                
    print(f"Berita Ke-{i}")
    print(f"Judul    : {judul}")
    print(f"Tanggal  : {tgl_publikasi}")
    print(f"Link     : {link}")
    print(f"Konten   : {konten_berita[:200]}...\n")
    print("-" * 50)

print("Scraping Selesai!")