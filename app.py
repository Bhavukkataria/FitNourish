import gradio as gr
import pandas as pd

# Load your USDA data
df = pd.read_csv("usda_nutrition_data.csv")
print("Available columns:", df.columns)

# Clean up columns if needed
df.fillna("N/A", inplace=True)

# Create dropdown list
food_names = sorted(df['Food'].unique().tolist())

# Function to return nutrition info
def get_nutrition(food_name):
    row = df[df['Food'] == food_name]
    if row.empty:
        return "Food item not found."

    result = f"**Nutrition Info for {food_name}:**\n\n"
    for col in row.columns:
        if col != "Food":
            result += f"- {col}: {row.iloc[0][col]}\n"
    return result

# Gradio interface
with gr.Blocks() as demo:
    gr.Markdown("## 🍽️ FitNourish – Food Nutrition Search")
    search = gr.Textbox(label="🔍 Search food name", placeholder="e.g., rice, chicken, hummus...")
    dropdown = gr.Dropdown(choices=food_names, label="Or select from the list")
    output = gr.Markdown()

    def search_food(query):
        matches = df[df['Food'].str.contains(query, case=False, na=False)]
        if not matches.empty:
            return sorted(matches['Food'].tolist())
        return ["No matches found"]

    search.change(fn=search_food, inputs=search, outputs=dropdown)
    dropdown.change(fn=get_nutrition, inputs=dropdown, outputs=output)

demo.launch()
