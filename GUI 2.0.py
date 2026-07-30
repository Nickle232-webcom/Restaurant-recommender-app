import tkinter as tk
from openai import OpenAI
import json

class RestaurantAssistantApp:
    def __init__(self, master):
        self.master = master
        self.master.title("Nikhil's restaurant assistant")
        self.client = OpenAI(api_key="insert key here")

        self.init_ui()
        self.load_database()

    def init_ui(self):
        self.prompt_label = tk.Label(self.master, text="what can I do for you?")
        self.prompt_label.pack()

        self.user_input = tk.Entry(self.master, width=50)
        self.user_input.pack()

        self.submit_button = tk.Button(self.master, text="Enter", command=self.get_recommendation)
        self.submit_button.pack()

        self.response_area = tk.Text(self.master, wrap=tk.WORD, width=60, height=30, state=tk.DISABLED)
        self.response_area.pack()

    def load_database(self):
        with open("database.json", "r", encoding="utf-8") as data_file:
            dataset = json.load(data_file)
            self.database = dataset["database"]

    def get_recommendation(self):
        user_name = self.user_input.get().strip()
        if user_name:
            prompt = f"Recommend a restaurant for {user_name}."
            response = self.client.responses.create(
                model="gpt-4o-mini",
                input=[{"role": "user", "content": prompt}]
            )
            assistant_response = response.output_text.strip()
            self.show_response(assistant_response)
        else:
            self.show_response("Please enter a name.")

    def show_response(self, response):
        self.response_area.config(state=tk.NORMAL)
        self.response_area.delete(1.0, tk.END)  # Clear previous response
        self.response_area.insert(tk.END, response + "\n")  # Show new response
        self.response_area.config(state=tk.DISABLED)

if __name__ == "__main__":
    root = tk.Tk()
    app = RestaurantAssistantApp(root)
    root.mainloop()