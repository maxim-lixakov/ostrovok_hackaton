#!/usr/bin/env python3
"""
Script to scrape real hotel URLs from Ostrovok
"""
import requests
import json
import time
import re
from urllib.parse import urljoin, quote
from bs4 import BeautifulSoup

def scrape_moscow_hotels():
    """Scrape Moscow hotels from Ostrovok"""
    base_url = "https://ostrovok.ru/hotel/russia/moscow/"
    
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
        'Accept-Language': 'ru-RU,ru;q=0.8,en-US;q=0.5,en;q=0.3',
        'Accept-Encoding': 'gzip, deflate',
        'Connection': 'keep-alive',
        'Upgrade-Insecure-Requests': '1',
    }
    
    try:
        response = requests.get(base_url, headers=headers, timeout=10)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.content, 'html.parser')
        
        hotels = []
        
        # Look for hotel links in the page
        hotel_links = soup.find_all('a', href=re.compile(r'/hotel/russia/moscow/'))
        
        for link in hotel_links:
            href = link.get('href')
            if href and '/hotel/russia/moscow/' in href:
                full_url = urljoin(base_url, href)
                
                # Extract hotel name from the link text or title
                hotel_name = link.get_text(strip=True)
                if not hotel_name:
                    # Try to get name from title attribute
                    hotel_name = link.get('title', '')
                
                if hotel_name and full_url not in [h['url'] for h in hotels]:
                    hotels.append({
                        'name': hotel_name,
                        'url': full_url
                    })
        
        return hotels[:20]  # Limit to first 20 hotels
        
    except Exception as e:
        print(f"Error scraping Moscow hotels: {e}")
        return []

def scrape_st_petersburg_hotels():
    """Scrape St. Petersburg hotels from Ostrovok"""
    base_url = "https://ostrovok.ru/hotel/russia/st-petersburg/"
    
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
        'Accept-Language': 'ru-RU,ru;q=0.8,en-US;q=0.5,en;q=0.3',
        'Accept-Encoding': 'gzip, deflate',
        'Connection': 'keep-alive',
        'Upgrade-Insecure-Requests': '1',
    }
    
    try:
        response = requests.get(base_url, headers=headers, timeout=10)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.content, 'html.parser')
        
        hotels = []
        
        # Look for hotel links in the page
        hotel_links = soup.find_all('a', href=re.compile(r'/hotel/russia/st-petersburg/'))
        
        for link in hotel_links:
            href = link.get('href')
            if href and '/hotel/russia/st-petersburg/' in href:
                full_url = urljoin(base_url, href)
                
                # Extract hotel name from the link text or title
                hotel_name = link.get_text(strip=True)
                if not hotel_name:
                    # Try to get name from title attribute
                    hotel_name = link.get('title', '')
                
                if hotel_name and full_url not in [h['url'] for h in hotels]:
                    hotels.append({
                        'name': hotel_name,
                        'url': full_url
                    })
        
        return hotels[:10]  # Limit to first 10 hotels
        
    except Exception as e:
        print(f"Error scraping St. Petersburg hotels: {e}")
        return []

def scrape_other_cities():
    """Scrape hotels from other major cities"""
    cities = [
        ("ekaterinburg", "Екатеринбург"),
        ("novosibirsk", "Новосибирск"),
        ("kazan", "Казань")
    ]
    
    all_hotels = []
    
    for city_code, city_name in cities:
        base_url = f"https://ostrovok.ru/hotel/russia/{city_code}/"
        
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': 'ru-RU,ru;q=0.8,en-US;q=0.5,en;q=0.3',
            'Accept-Encoding': 'gzip, deflate',
            'Connection': 'keep-alive',
            'Upgrade-Insecure-Requests': '1',
        }
        
        try:
            response = requests.get(base_url, headers=headers, timeout=10)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Look for hotel links in the page
            hotel_links = soup.find_all('a', href=re.compile(f'/hotel/russia/{city_code}/'))
            
            for link in hotel_links:
                href = link.get('href')
                if href and f'/hotel/russia/{city_code}/' in href:
                    full_url = urljoin(base_url, href)
                    
                    # Extract hotel name from the link text or title
                    hotel_name = link.get_text(strip=True)
                    if not hotel_name:
                        # Try to get name from title attribute
                        hotel_name = link.get('title', '')
                    
                    if hotel_name and full_url not in [h['url'] for h in all_hotels]:
                        all_hotels.append({
                            'name': hotel_name,
                            'url': full_url,
                            'city': city_name
                        })
            
            time.sleep(2)  # Be respectful to the server
            
        except Exception as e:
            print(f"Error scraping {city_name} hotels: {e}")
            continue
    
    return all_hotels[:15]  # Limit to first 15 hotels

def main():
    """Main function to scrape all hotels"""
    print("Starting hotel URL scraping...")
    
    all_hotels = []
    
    # Scrape Moscow hotels
    print("Scraping Moscow hotels...")
    moscow_hotels = scrape_moscow_hotels()
    for hotel in moscow_hotels:
        hotel['city'] = 'Москва'
        hotel['country_code'] = 'RU'
    all_hotels.extend(moscow_hotels)
    
    time.sleep(3)  # Be respectful to the server
    
    # Scrape St. Petersburg hotels
    print("Scraping St. Petersburg hotels...")
    spb_hotels = scrape_st_petersburg_hotels()
    for hotel in spb_hotels:
        hotel['city'] = 'Санкт-Петербург'
        hotel['country_code'] = 'RU'
    all_hotels.extend(spb_hotels)
    
    time.sleep(3)  # Be respectful to the server
    
    # Scrape other cities
    print("Scraping other Russian cities...")
    other_hotels = scrape_other_cities()
    all_hotels.extend(other_hotels)
    
    # Save results
    with open('scraped_hotels.json', 'w', encoding='utf-8') as f:
        json.dump(all_hotels, f, ensure_ascii=False, indent=2)
    
    print(f"Scraped {len(all_hotels)} hotels")
    print("Results saved to scraped_hotels.json")
    
    return all_hotels

if __name__ == "__main__":
    main()
