from openai import OpenAI
import json

# api key
OPENAI_API_KEY = "insert key here"
client = OpenAI(api_key=OPENAI_API_KEY)

# load the data set
with open("database.json", "r", encoding="utf-8") as data_file:
    dataset = json.load(data_file)

database = dataset["database"]

dataset_text = json.dumps(dataset, indent=2)

end_program = False

messages = [
    {
        "role": "system",
        "content": (
            "you are a restaurant recommendation assistant. "
            "Use the given dataset as a background context. \n\n"
            "Find the correct user using their name or user_number.\n"
            "Recommend one restaurant chain in their city that fits their favourite food.\n"
            "Use the given dataset as a background context. \n\n"
            "MUST KNOW: \n"
            "- The dataset does not contain ratings, neighborhoods, or real menus.\n"
            "-Do NOT invent ratings or neighborhoods.\n"
            "- if asked for ratings or neighborhoods, say the dataset does not include that information."
        )
    },
    {
        "role": "user",
        "content": "Dataset context:\n" + dataset_text
    }
]

while not end_program:
    user_input = input("Enter prompt here: ").strip()

    if user_input.lower() in ["exit", "goodbye"]:
        end_program = True
        print("have a good day!")
    else:

        messages.append({"role": "user", "content": user_input})

    response = client.responses.create(
        model="gpt-4o-mini",
        input=messages
    )

    assistant_response = responses = response.output_text.strip()
    messages.append({"role": "assistant", "content": assistant_response})
    print("Assistant:" + assistant_response)
