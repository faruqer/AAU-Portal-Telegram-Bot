import requests
from bs4 import BeautifulSoup

login_url = "https://portal.aau.edu.et/login"
grade_rep_url = "https://portal.aau.edu.et/Grade/GradeReport"


def get_request_verification_token():
    response_login = requests.get(login_url)
    soup = BeautifulSoup(response_login.text, "html.parser")
    input_field = soup.find("input", {"name": "__RequestVerificationToken"})
    return input_field["value"], response_login.cookies


def main(ID, PASSWORD):
    return []
