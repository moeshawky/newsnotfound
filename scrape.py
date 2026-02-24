import requests
from bs4 import BeautifulSoup
from requests_html import HTMLSession


def headlines_links(urls):
    """
    This function scrapes headlines and links from various news websites and returns
    them in a dictionary.
    """
    all_headlines_links = {}

    for url in urls:
        try:
            response = requests.get(url, headers={'User-Agent': 'Mozilla/5.0'})
            soup = BeautifulSoup(response.text, 'html.parser')

            if 'telegraph.co.uk' in url:
                for headline in soup.find_all('a', class_='list-headline__link u-clickable-area__link'):
                    headline_text = headline.find('span', class_='list-headline__text').find('span').text
                    headline_link = 'https://www.telegraph.co.uk' + headline.get('href')
                    all_headlines_links[headline_text] = headline_link

            if 'bbc.co.uk' in url and '/topics/' not in url:
                for article in soup.find_all('div', class_='gs-c-promo-body'):
                    headline = article.find('h3')
                    headline_text = headline.text
                    headline_link = article.find('a')['href']
                    video = article.find('span', class_='qa-offscreen gs-u-vh')
                    if video:
                        continue
                    if headline_link[0] == '/':
                        headline_link = 'https://www.bbc.co.uk' + headline_link
                    all_headlines_links[headline_text] = headline_link

            if 'bbc.co.uk' in url and '/topics/' in url:
                article_div = soup.find('main', id="main-content")
                for article in article_div.find_all('a', class_="ssrcss-i9iip6-PromoLink e1f5wbog1"):
                    headline_text = article.text
                    headline_link = article['href']
                    if '/sounds/' in headline_link or 'Video,' in headline_text:
                        continue
                    if headline_link[0] == '/':
                        headline_link = 'https://www.bbc.co.uk' + headline_link
                    all_headlines_links[headline_text] = headline_link

            if 'washingtonpost.com' in url:
                for headline in soup.find_all('a', class_='flex hover-blue'):
                    headline_text = headline.find('h3', class_='font-md font-bold font--headline lh-sm gray-darkest hover-blue mb-0 antialiased mb-xxs').text
                    headline_link = headline.get('href')
                    all_headlines_links[headline_text] = headline_link

            if 'theguardian.com' in url:
                for article in soup.find_all('div', class_='fc-item__container'):
                    headline = article.find('a', class_='u-faux-block-link__overlay js-headline-text')
                    headline_text = headline.text
                    headline_link = headline['href']
                    if '/live/' in headline_link.lower() or 'first thing:' in headline_text.lower():
                        continue
                    all_headlines_links[headline_text] = headline_link

            if 'independent.co.uk' in url:
                loop_count = 0
                for article in soup.find_all('a', class_='title'):
                    if loop_count > 16:
                        break
                    headline_text = article.text
                    headline_link = 'https://www.independent.co.uk' + article['href']
                    all_headlines_links[headline_text] = headline_link
                    loop_count += 1

            if 'newscientist.com' in url:
                for article in soup.find_all('a', class_='CardLink'):
                    headline_text = article.find('h3', class_='Card__Title').text
                    headline_link = article['href']
                    if headline_link[0] == '/':
                        headline_link = 'https://www.newscientist.com' + headline_link
                    all_headlines_links[headline_text] = headline_link

            if 'scitechdaily.com' in url:
                for article in soup.find_all('h3', class_='entry-title'):
                    headline = article.find('a')
                    headline_text = headline.text
                    headline_link = headline['href']
                    all_headlines_links[headline_text] = headline_link

            if 'reuters.com' in url and '/archive/' not in url and '/markets/' not in url:
                for article in soup.find_all('a', attrs={"data-testid": "Heading"}):
                    try:
                        headline_text = article.select_one('span').text
                    except:
                        headline_text = article.text
                    headline_link = 'https://www.reuters.com' + article['href']
                    all_headlines_links[headline_text] = headline_link

            if 'apnews.com' in url:
                for article in soup.find_all('a', attrs={"data-key": "card-headline"}):
                    headline_text = article.find('h2').text
                    headline_link = 'https://apnews.com' + article['href']
                    all_headlines_links[headline_text] = headline_link

            if 'news.sky.com' in url:
                for article in soup.find_all('h3', class_='sdc-site-tile__headline'):
                    headline = article.find('a', class_='sdc-site-tile__headline-link')
                    headline_text = headline.find('span').text
                    headline_link = 'https://news.sky.com' + headline['href']
                    if '/video/' in headline_link:
                        pass
                    else:
                        all_headlines_links[headline_text] = headline_link

            if 'eu.usatoday.com' in url:
                try:
                    # Get hero item
                    main_hero = soup.find('div', class_='section-helper-flex section-helper-row p12-container')
                    headline_text = main_hero.find('div', class_='display-4 p12-title').text
                    headline_link = main_hero.find('a', class_='p12-container-link')['href']
                    all_headlines_links[headline_text] = 'https://eu.usatoday.com' + headline_link

                    # Get secondary hero items
                    hero_two = soup.find('div', class_='hero-slot-two')
                    headline_text = hero_two.find('div', class_='display-6 p13-title').text
                    headline_link = hero_two.find('a', class_='section-helper-flex section-helper-row p13-container')['href']
                    all_headlines_links[headline_text] = 'https://eu.usatoday.com' + headline_link

                    # Get third hero items
                    hero_three = soup.find('div', class_='hero-slot-three')
                    headline_text = hero_three.find('div', class_='display-6 p13-title').text
                    headline_link = hero_three.find('a', class_='section-helper-flex section-helper-row p13-container')['href']
                    all_headlines_links[headline_text] = 'https://eu.usatoday.com' + headline_link

                    # Get all other headlines
                    for article in soup.find_all('a', class_='p1-container'):
                        headline = article.find('div', class_='p1-title-spacer')
                        headline_text = headline.text
                        headline_link = 'https://eu.usatoday.com' + article['href']
                        all_headlines_links[headline_text] = headline_link
                except:
                    continue

            if 'newsnotfound.com' in url:
                article_div = soup.find('div', class_='main-banner-block-posts banner-trailing-posts')
                for article in article_div.find_all('h2', class_="post-title"):
                    headline_text = article.find('a').text
                    headline_link = article.find('a')['href']
                    all_headlines_links[headline_text] = headline_link

            if 'thehindu.com' in url:
                for article in soup.find_all('h3', class_="title"):
                    headline_text = article.find('a').text
                    headline_link = article.find('a')['href']
                    all_headlines_links[headline_text] = headline_link

            if 'indianexpress.com' in url:
                for article in soup.find_all('h2', class_="title"):
                    headline_text = article.find('a').text
                    headline_link = article.find('a')['href']
                    all_headlines_links[headline_text] = headline_link

            if 'aljazeera.com' in url:
                for article in soup.find_all('a', class_="u-clickable-card__link"):
                    headline_text = article.find('span').text
                    headline_link = 'https://www.aljazeera.com' + article['href']
                    all_headlines_links[headline_text] = headline_link

            if 'reuters.com' in url and '/archive/' in url and '/markets/' not in url:
                article_div = soup.find('div', class_="column1")
                for article in article_div.find_all('div', class_="story-content"):
                    headline_text = article.find('h3').text
                    headline_link = 'https://www.reuters.com' + article.find('a')['href']
                    all_headlines_links[headline_text] = headline_link

            if 'brazilian.report' in url:
                article_div = soup.find('div', class_="col-main")
                for article in article_div.find_all('div', class_="news-card"):
                    headline_text = article.find('h3').text
                    headline_link = article.find('a')['href']
                    all_headlines_links[headline_text] = headline_link

            if 'folha.uol.com.br' in url:
                # Get hero item
                for article in soup.find_all('a', class_='c-main-headline__wrapper'):
                    headline_text = article.find('h2').text
                    headline_link = article.find('a', class_='c-main-headline__url')['href']
                    all_headlines_links[headline_text] = headline_link

                loop_count = 0
                for article in soup.find_all('div', class_="c-headline__content"):
                    if loop_count > 16:
                        break
                    headline_text = article.find('h2').text
                    headline_link = article.find('a')['href']
                    all_headlines_links[headline_text] = headline_link
                    loop_count += 1

            if 'huffingtonpost.co.uk' in url:
                for article in soup.find_all('div', class_="card__headlines"):
                    headline_text = article.find('h3').text
                    headline_link = article.find('a')['href']
                    all_headlines_links[headline_text] = headline_link

            if 'ft.com' in url:
                news_div = soup.find('ul', class_="o-teaser-collection__list js-stream-list")
                for article in news_div.find_all('li', class_="o-teaser-collection__item o-grid-row"):
                    headline_text = article.find('a', class_='js-teaser-heading-link')
                    if headline_text is None:
                        continue
                    headline_text = headline_text.text
                    headline_link = 'https://www.ft.com' + article.find('a', class_='js-teaser-heading-link')['href']
                    all_headlines_links[headline_text] = headline_link

            if 'yahoo.com' in url and '/topics/' in url:
                for article in soup.find_all('a', class_="stream-title"):
                    headline_text = article.text
                    headline_link = article['href']
                    if headline_link[0] == '/':
                        headline_link = 'https://www.yahoo.com' + headline_link
                    all_headlines_links[headline_text] = headline_link

            if 'yahoo.com' in url and '/topics/' not in url:
                for article in soup.find_all('a', class_="mega-item-header-link"):
                    headline_text = article.text
                    headline_link = article['href']
                    if headline_link[0] == '/':
                        headline_link = 'https://www.yahoo.com' + headline_link
                    all_headlines_links[headline_text] = headline_link

            if 'standard.co.uk' in url:
                for article in soup.find_all('a', class_="title"):
                    headline_text = article.text
                    headline_link = article['href']
                    if headline_link[0] == '/':
                        headline_link = 'https://www.standard.co.uk' + headline_link
                    all_headlines_links[headline_text] = headline_link

            if 'businessgreen.com' in url:
                article_div = soup.find('div', class_="platformheading")
                for article in soup.find_all('a', class_="lock"):
                    headline_text = article.text
                    headline_link = article['href']
                    if headline_link[0] == '/':
                        headline_link = 'https://www.businessgreen.com' + headline_link
                    all_headlines_links[headline_text] = headline_link

            if 'aibusiness.com' in url:
                article_div = soup.find('div', class_="LatestFeatured-Content LatestFeatured-Content_left")
                for article in article_div.find_all('a', class_="ListPreview-Title"):
                    headline_text = article.text
                    headline_link = article['href']
                    if headline_link[0] == '/':
                        headline_link = 'https://aibusiness.com' + headline_link
                    all_headlines_links[headline_text] = headline_link

            if 'venturebeat.com' in url:
                loop_count = 0
                article_div = soup.find('div', class_="story-river MainBlock__river")
                for article in article_div.find_all('a', class_="ArticleListing__title-link"):
                    if loop_count > 16:
                        break
                    headline_text = article.text
                    headline_link = article['href']
                    if headline_link[0] == '/':
                        headline_link = 'https://venturebeat.com' + headline_link
                    all_headlines_links[headline_text] = headline_link
                    loop_count += 1

            if 'thehackernews.com' in url:
                article_div = soup.find('div', class_="blog-posts clear")
                for article in article_div.find_all('div', class_="body-post clear"):
                    headline_text = article.find('h2', class_="home-title").text
                    headline_link = article.find('a', class_="story-link")['href']
                    if headline_link[0] == '/':
                        headline_link = 'https://thehackernews.com' + headline_link
                    all_headlines_links[headline_text] = headline_link

            if 'securityweek.com' in url:
                article_div = soup.find('div', class_="zox-widget-side-trend-wrap left zoxrel zox100")
                for article in article_div.find_all('div', class_="zox-art-title"):
                    headline_text = article.find('a').text
                    headline_link = article.find('a')['href']
                    if headline_link[0] == '/':
                        headline_link = 'https://securityweek.com' + headline_link
                    all_headlines_links[headline_text] = headline_link

            if 'bleepingcomputer.com' in url:
                loop_count = 0
                article_div = soup.find('ul', id="bc-home-news-main-wrap")
                for article in article_div.find_all('h4'):
                    if loop_count > 8:
                        break
                    headline_text = article.find('a').text
                    headline_link = article.find('a')['href']
                    if headline_link[0] == '/':
                        headline_link = 'https://www.bleepingcomputer.com' + headline_link
                    all_headlines_links[headline_text] = headline_link
                    loop_count += 1

            if 'krebsonsecurity.com' in url:
                for article in soup.find_all('h2', class_='entry-title'):
                    link = article.find('a')
                    if link:
                        headline_text = link.text
                        headline_link = link['href']
                        all_headlines_links[headline_text] = headline_link

            if 'therecord.media' in url:
                for article in soup.find_all('h2'):
                    link = article.find('a')
                    if link:
                        headline_text = link.text.strip()
                        headline_link = link['href']
                        if headline_link.startswith('/'):
                            headline_link = 'https://therecord.media' + headline_link
                        all_headlines_links[headline_text] = headline_link
                for article in soup.find_all('h3'):
                    link = article.find('a')
                    if link:
                        headline_text = link.text.strip()
                        headline_link = link['href']
                        if headline_link.startswith('/'):
                            headline_link = 'https://therecord.media' + headline_link
                        all_headlines_links[headline_text] = headline_link

            if 'cyberscoop.com' in url:
                for article in soup.find_all('h3'):
                    link = article.find('a')
                    if link:
                        headline_text = link.text.strip()
                        headline_link = link['href']
                        all_headlines_links[headline_text] = headline_link

            if 'meduza.io' in url:
                for article in soup.find_all('a'):
                    if not article.get('href'):
                        continue
                    if '/en/feature/' in article['href'] or '/en/news/' in article['href']:
                        headline_text = article.text.strip()
                        if not headline_text or len(headline_text) < 10:
                            continue
                        headline_link = article['href']
                        if headline_link.startswith('/'):
                            headline_link = 'https://meduza.io' + headline_link
                        all_headlines_links[headline_text] = headline_link

            if 'themoscowtimes.com' in url:
                for article in soup.find_all('h3', class_='article-excerpt-default__headline'):
                    link = article.find('a')
                    if link:
                        headline_text = link.text.strip()
                        headline_link = link['href']
                        all_headlines_links[headline_text] = headline_link
                # Fallback for Moscow Times
                if not all_headlines_links:
                    for link in soup.find_all('a'):
                        h3 = link.find('h3')
                        if h3:
                            headline_text = h3.text.strip()
                            headline_link = link['href']
                            all_headlines_links[headline_text] = headline_link

        except Exception as e:
            print(f"Error scraping {url}: {e}")
            continue

    return all_headlines_links


def get_urls(headlines, headlines_links):
    """
    This function takes in a list of headlines and a dictionary of headline and links, removes backslashes
    from the headlines, and returns a list of URLs corresponding to the headlines found in the
    dictionary.
    """
    # Remove backslashes from headlines
    headlines = [headline.replace('\\', '') for headline in headlines]

    urls = []
    for headline in headlines:
        # print('HEADLINE IN SCRAPE ARTICLES')
        # print(headline)
        for key, value in headlines_links.items():
            if headline in key:
                urls.append(value)

    if len(urls) == 0:
        # raise Exception('URL list empty. Could not locate headlines in dictionary of links.')
        print('URL list empty. Could not locate headlines in dictionary of links.')
        return []
    
    return urls


def scrape_articles(headlines, headlines_links):
    """
    This function scrapes articles from various news websites based on the provided headlines and their
    corresponding links.
    """
    print(headlines)

    urls = get_urls(headlines, headlines_links)

    print('URLS')
    print(urls)

    articles = []

    for url in urls:
        try:
            response = requests.get(url, headers={'User-Agent': 'Mozilla/5.0'})
            soup = BeautifulSoup(response.text, 'html.parser')

            temp_article = ""

            if 'telegraph.co.uk' in url:
                article_div = soup.find("div", {"data-js": "article-body"})
                for p in article_div.find_all("p"):
                    text = p.get_text()
                    temp_article += "\n\n" + text

            if 'bbc.co.uk' in url:
                text_block_divs = soup.find_all("div", {"data-component": "text-block"})
                for div in text_block_divs:
                    p = div.find("p")
                    text = p.get_text()
                    if 'click here' in text.lower() or '':
                        continue
                    temp_article += "\n\n" + text

            if 'washingtonpost.com' in url:
                for div in soup.find_all("div", class_="article-body"):
                    for p in div.find_all("p"):
                        text = p.get_text()
                        if "Sign up to get the rest free, including news from around the globe and interesting ideas and opinions to know, sent to your inbox every weekday." in text:
                            continue
                        temp_article += "\n\n" + text

            if 'theguardian.com' in url:
                article_div = soup.find("div", class_='article-body-commercial-selector')
                for p in article_div.find_all('p'):
                    text = p.get_text()
                    temp_article += "\n\n" + text

            if 'independent.co.uk' in url:
                article_div = soup.find('div', id='main')
                for p in article_div.find_all('p'):
                    text = p.get_text()
                    temp_article += "\n\n" + text

            if 'newscientist.com' in url:
                article_div = soup.find('section', class_='ArticleContent zephr-article-content')
                for p in article_div.find_all('p'):
                    if not p.attrs:
                        text = p.get_text()
                        temp_article += "\n\n" + text

            if 'scitechdaily.com' in url:
                article_div = soup.find('div', class_='entry-content clearfix')
                for p in article_div.find_all('p'):
                    text = p.get_text()
                    if "Reference:" in text:
                            continue
                    temp_article += "\n\n" + text

            if 'reuters.com' in url:
                article_div = soup.find('div', class_='article-body__content__17Yit')
                if not article_div:
                     article_div = soup.find('div', class_='article-body__content') # fallback
                if article_div:
                    for p in article_div.find_all('p'):
                        text = p.get_text()
                        if "Our Standards:" in text:
                                continue
                        temp_article += "\n\n" + text

            if 'apnews.com' in url:
                article_div = soup.find('div', class_='Article')
                for p in article_div.find_all('p'):
                    text = p.get_text()
                    if "This article was published" in text or '___' in text:
                            continue
                    temp_article += "\n\n" + text

            if 'news.sky.com' in url:
                article_div = soup.find('div', class_='sdc-article-body')
                for p in article_div.find_all('p'):
                    text = p.get_text()
                    if "Read more" in text or 'Please use Chrome browser' in text or 'Click to subscribe' in text:
                            continue
                    temp_article += "\n\n" + text

            if 'eu.usatoday.com' in url:
                article_div = soup.find('article', class_='primary-content')
                for p in article_div.find_all('p'):
                    text = p.get_text()
                    if "Read more" in text or 'Please use Chrome browser' in text or 'Click to subscribe' in text:
                            continue
                    temp_article += "\n\n" + text

            if 'thehindu.com' in url:
                article_div = soup.find('div', class_='articlebodycontent')
                for p in article_div.find_all('p'):
                    if p.get('class') is None:
                        text = p.get_text()
                        if 'also read: ' in text.lower():
                            continue
                        temp_article += '\n\n' + text

            if 'indianexpress.com' in url:
                article_div = soup.find('div', id='pcl-full-content')
                for p in article_div.find_all('p'):
                    text = p.get_text()
                    temp_article += '\n\n' + text

            if 'aljazeera.com' in url:
                article_div = soup.find('main', id='main-content-area')
                for p in article_div.find_all('p'):
                    text = p.get_text()
                    temp_article += '\n\n' + text

            if 'folha.uol.com.br' in url:
                article_div = soup.find('div', class_='c-news__body')
                for p in article_div.find_all('p'):
                    text = p.get_text()
                    if 'translated by' in text.lower() or 'read the article in the original language' in text.lower():
                        continue
                    temp_article += '\n\n' + text

            if 'huffingtonpost.co.uk' in url:
                article_div = soup.find('section', class_='entry__content-list js-entry-content js-cet-subunit')
                for p in article_div.find_all('div', class_='primary-cli'):
                    text = p.get_text()
                    temp_article += '\n\n' + text

            if 'ft.com' in url:
                article_div = soup.find('div', class_='article__content-body n-content-body js-article__content-body')
                for p in article_div.find_all('p'):
                    text = p.get_text()
                    temp_article += '\n\n' + text

            if 'yahoo.com' in url:
                article_div = soup.find('div', class_='caas-body')
                for p in article_div.find_all('p'):
                    text = p.get_text()
                    if '(reporting by' in text.lower():
                        continue
                    temp_article += '\n\n' + text
            
            if 'standard.co.uk' in url:
                article_div = soup.find('div', id='main')
                for p in article_div.find_all('p'):
                    text = p.get_text()
                    temp_article += '\n\n' + text

            if 'businessgreen.com' in url:
                article_div = soup.find('div', class_='article-body')
                for p in article_div.find_all('p'):
                    text = p.get_text()
                    temp_article += '\n\n' + text

            if 'aibusiness.com' in url:
                article_div = soup.find('div', class_='ContentModule-Wrapper')
                for child in article_div.children:
                    if child.name == 'p':
                        text = child.get_text()
                        temp_article += '\n\n' + text

            if 'venturebeat.com' in url:
                article_div = soup.find('div', class_='article-content')
                for child in article_div.children:
                    if child.name == 'p':
                        text = child.get_text()
                        temp_article += '\n\n' + text

            if 'thehackernews.com' in url:
                article_div = soup.find('div', id='articlebody')
                for child in article_div.children:
                    if child.name == 'p':
                        text = child.get_text()
                        temp_article += '\n\n' + text

            if 'securityweek.com' in url:
                article_div = soup.find('div', class_='theiaPostSlider_preloadedSlide')
                for child in article_div.children:
                    if child.name == 'p':
                        text = child.get_text()
                        temp_article += '\n\n' + text

            if 'bleepingcomputer.com' in url:
                article_div = soup.find('div', class_='articleBody')
                for child in article_div.children:
                    if child.name == 'p':
                        text = child.get_text()
                        temp_article += '\n\n' + text

            if 'krebsonsecurity.com' in url:
                article_div = soup.find('div', class_='entry-content')
                for p in article_div.find_all('p'):
                    text = p.get_text()
                    temp_article += '\n\n' + text

            if 'therecord.media' in url:
                # Assuming standard structure or checking main
                article_div = soup.find('main')
                if article_div:
                    for p in article_div.find_all('p'):
                        text = p.get_text()
                        temp_article += '\n\n' + text

            if 'cyberscoop.com' in url:
                article_div = soup.find('div', class_='article-content')
                if not article_div:
                    article_div = soup.find('main')
                if article_div:
                    for p in article_div.find_all('p'):
                        text = p.get_text()
                        temp_article += '\n\n' + text

            if 'meduza.io' in url:
                article_div = soup.find('div', class_='GeneralMaterial-article')
                if not article_div:
                    article_div = soup.find('main')
                if article_div:
                    for p in article_div.find_all('p'):
                        text = p.get_text()
                        temp_article += '\n\n' + text

            if 'themoscowtimes.com' in url:
                article_div = soup.find('div', class_='article__content')
                if not article_div:
                    article_div = soup.find('div', class_='article-content')
                if article_div:
                    for p in article_div.find_all('p'):
                        text = p.get_text()
                        temp_article += '\n\n' + text

            articles.append(temp_article)
        except Exception as e:
            print(f"Error scraping article {url}: {e}")
            pass

    for article in articles:
        if article == '':
            articles.remove(article)

    if articles == []:
        from app import mark_covered
        mark_covered(headlines)
        # raise Exception('No articles found. Could not locate article text in dictionary of links.')
        print('No articles found. Could not locate article text in dictionary of links.')
        return []

    return articles


def get_article_images(urls):
    """
    This function takes a list of URLs, scrapes each URL for images, and returns a list of image URLs
    for articles on a specific website.
    """
    imgs = []
    for url in urls:
        response = requests.get(url)
        soup = BeautifulSoup(response.content, 'html.parser')

        if 'newsnotfound.com' in url:
            img = soup.find('img', class_='attachment-post-thumbnail')
            imgs.append(img.get('src'))
    return imgs
