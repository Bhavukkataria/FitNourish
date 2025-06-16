import gradio as gr
import pandas as pd

# Load the CSV file
df = pd.read_csv("usda_nutrition_data.csv")
df.fillna("N/A", inplace=True)

# Prepare list of food names
food_names = sorted(df['Food Name'].unique().tolist())

# Function to return nutrition info
def get_nutrition(food_name):
    row = df[df['Food Name'] == food_name]
    if row.empty:
        return "Food item not found."
    
    result = f"**Nutrition Info for {food_name}:**\n\n"
    for col in row.columns:
        if col != "Food Name":
            result += f"- {col}: {row.iloc[0][col]}\n"
    return result

# 🔍 Function to filter dropdown as you type
def search_food(query):
    matches = df[df['Food Name'].str.contains(query, case=False, na=False)]
    if not matches.empty:
        return sorted(matches['Food Name'].tolist())
    return ["No matches found"]

# Gradio UI
with gr.Blocks() as demo:
    gr.Markdown("## 🍽️ FitNourish – Food Nutrition Search")
    
    search = gr.Textbox(label="🔍 Search food name", placeholder="e.g., rice, chicken, hummus...")
    dropdown = gr.Dropdown(choices=food_names, label="Select a food")
    output = gr.Markdown()

    search.change(fn=search_food, inputs=search, outputs=dropdown)
    dropdown.change(fn=get_nutrition, inputs=dropdown, outputs=output)

demo.launch()
