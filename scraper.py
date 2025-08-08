import requests
from bs4 import BeautifulSoup

def get_live_scores():
    url = "https://www.cricbuzz.com/cricket-match/live-scores"
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    matches_data = []
    matches = soup.find_all('div', class_="cb-lv-main")

    for match in matches:
        tour = match.find('h2', class_="cb-lv-grn-strip").text.strip() if match.find('h2', class_="cb-lv-grn-strip") else None
        
        teams_raw = match.find_all('h3', class_="cb-lv-scr-mtch-hdr")
        teams_text = teams_raw[0].text.strip() if teams_raw else ""
        teams = [team.strip().rstrip(',') for team in teams_text.split(' vs ')] if teams_text else []

        score_tag = match.find('div', class_="cb-scr-wll-chvrn")
        score = score_tag.text.strip() if score_tag else "Match not started"

        matches_data.append({
            "tour": tour,
            "teams": teams,
            "score": score
        })

    return matches_data
