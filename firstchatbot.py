import json
import google.generativeai as genai
from google.api_core.exceptions import ResourceExhausted
from numpy import diff

api_key = "AIzaSyCxL34M2NU9732VTQAvpi2mytFhwEhhrl0"
genai.configure(api_key=api_key)
model = genai.GenerativeModel("gemini-2.5-flash")

print("Enter your account number:")
accountnumber = input()
print("Hello! I am your virtual assistant.")
print("How can I help you today?")
print("1. Get account details")
print("2. Make a recharge")
print("3. Add a channel")
print("4. Drop a channel")
print("5. Ask something else")
userchoice = input()

with open("accounts.json", "r") as f:
    data = json.load(f)

if userchoice == "1":
    print("Your account details are:", data[accountnumber])

elif userchoice == "2":
    print("Select an option below or enter a custom amount:")
    print("1. 100")
    print("2. 500")
    print("3. 1000")
    rechargechoice = input()

    if rechargechoice == "1":
        data[accountnumber]["balance"] += 100
        print("Recharge successful! Your new balance is:", data[accountnumber]["balance"])
    elif rechargechoice == "2":
        data[accountnumber]["balance"] += 500
        print("Recharge successful! Your new balance is:", data[accountnumber]["balance"])
    elif rechargechoice == "3":
        data[accountnumber]["balance"] += 1000
        print("Recharge successful! Your new balance is:", data[accountnumber]["balance"])
    else:
        data[accountnumber]["balance"] += int(rechargechoice)
        print("Recharge successful! Your new balance is:", data[accountnumber]["balance"])
elif userchoice == "3":
    print("Enter the channel number you want to add:")
    channeladd = input()
    data[accountnumber]["channels"].append(int(channeladd))
elif userchoice == "4":
    print("Enter the channel number you want to drop:")
    channelremove = input()
    if int(channelremove in data[accountnumber]["channels"]):
        data[accountnumber]["channels"].remove(int(channelremove))
    else:
        print("Channel not found in your account.")

elif userchoice == "5":
    print("Enter your question:")
    userquestion = input()

    prompt = f"""
    You are an expert customer support agent for a cable TV service provider. You have access to the following account information:
    {data}
    Question: {userquestion}
    
    Generate the answer to the question based on the provided account information in super simple terms in which the response is simple to understand.
    
    Requirements:
    1. Use the account information to answer the question.
    2. Return ONLY the answer to the question.
    3. Do not include any explanations or additional information.
    4. Return your answer in a file called customer_support_response.txt  
    """
    response = model.generate_content(prompt)
    generated_code = response.text.strip()

    with open("customer_support_response.txt", "w", encoding="utf-8") as f:
                f.write(generated_code)