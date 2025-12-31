import requests
import random
URL = "https://f-api.ir/api/facts/category/technology"
def get_random_tech_fact():
    try:
        response = requests.get(URL, timeout=10)
        if response.status_code == 200:
            facts = response.json()
            if isinstance(facts, list) and facts:
                fact = random.choice(facts)
                print("\nDid you know?")
                print(f"👉 {fact['fact']}\n")
            else:
                print("No facts found in response!")
        else:
            print("Failed to fetch facts. Status Code: ", response.status_code)
    except Exception as e:
        print("Error", e)
while True:
    user_input = input("Press Enter to get random Technology fact or type 'q' to Quit: ")
    if user_input.lower() == 'q':
        print("Exiting...Goodbye")
        break
    get_random_tech_fact()                            

