"""Fetch the Wikipedia summary behind each (country, decade) story note, so every note is written from its source.
Writes tools/sources.json: {country: {decade: {title, url, extract}}}. Run from the project root."""
import json, sys, time, urllib.parse, urllib.request

ARTICLES = {
    'United States of America': {1900: 'Ragtime', 1910: 'Tin Pan Alley', 1920: 'Jazz Age', 1930: 'Swing music', 1940: 'Bebop', 1950: 'Rock and roll', 1960: 'Motown', 1970: 'Disco', 1980: 'Golden age hip hop', 1990: 'Grunge', 2000: 'Southern hip hop', 2010: 'Trap music', 2020: 'Hyperpop'},
    'Japan': {1900: 'Enka', 1910: 'Kachūsha no Uta', 1920: 'Ryūkōka', 1930: 'Tokyo Ondo', 1940: 'Ringo no Uta', 1950: 'Kayōkyoku', 1960: 'Group Sounds', 1970: 'Happy End (band)', 1980: 'City pop', 1990: 'Shibuya-kei', 2000: 'J-pop', 2010: 'Vocaloid', 2020: 'Yoasobi'},
    'India': {1900: 'Gauhar Jaan', 1910: 'Hindustani classical music', 1920: 'Bal Gandharva', 1930: 'Alam Ara', 1940: 'Playback singer', 1950: 'Filmi', 1960: 'Shankar–Jaikishan', 1970: 'R. D. Burman', 1980: 'Bappi Lahiri', 1990: 'Indipop', 2000: 'A. R. Rahman', 2010: 'Indian hip hop', 2020: 'Arijit Singh'},
    'United Kingdom': {1900: 'Music hall', 1910: "It's a Long Way to Tipperary", 1920: 'Dance band', 1930: 'Al Bowlly', 1940: 'Vera Lynn', 1950: 'Skiffle', 1960: 'British Invasion', 1970: 'Punk rock', 1980: 'Second British Invasion', 1990: 'Britpop', 2000: 'Grime (music genre)', 2010: 'UK drill', 2020: 'Afroswing'},
}


def summary(title):
    url = 'https://en.wikipedia.org/api/rest_v1/page/summary/' + urllib.parse.quote(title.replace(' ', '_'), safe='')
    request = urllib.request.Request(url, headers={'User-Agent': 'periodify-data-build/1.0 (static site build script)'})
    with urllib.request.urlopen(request, timeout=20) as response:
        data = json.load(response)
    return {'title': data.get('title', title), 'url': data.get('content_urls', {}).get('desktop', {}).get('page', ''), 'extract': data.get('extract', '')}


def main():
    try:
        out = json.load(open('tools/sources.json', encoding='utf-8'))
    except (OSError, ValueError):
        out = {}
    for country, rows in ARTICLES.items():
        for decade, title in rows.items():
            have = out.get(country, {}).get(str(decade))
            if have and have.get('extract'):
                continue
            for attempt in range(5):
                try:
                    out.setdefault(country, {})[str(decade)] = summary(title)
                    print('ok  ', country[:6], decade, title, flush=True)
                    break
                except Exception as error:
                    if '404' in str(error):
                        print('FAIL', country[:6], decade, title, error, flush=True)
                        break
                    time.sleep(6 * (attempt + 1))
            time.sleep(2)
    with open('tools/sources.json', 'w', encoding='utf-8') as f:
        json.dump(out, f, ensure_ascii=False, indent=1)


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    main()
